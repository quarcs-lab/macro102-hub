# 6. Growth and Ideas

Source: [6. Growth and Ideas](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html) · [Quarto source](https://github.com/quarcs-lab/macro102-site/blob/main/src/ch06-growth-and-ideas.qmd). Faithful Markdown adaptation for reading and tutor knowledge uploads. Saved results are reproduced from the accompanying notebook; code is not executed by this document. Source book: Carlos Mendez, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

**Contents**

- [Learning goals](#learning-goals)
- [Model overview](#model-overview)
  - [The economics of ideas](#the-economics-of-ideas)
  - [The Romer model](#the-romer-model)
  - [Combining Solow and Romer](#combining-solow-and-romer)
  - [Growth accounting](#growth-accounting)
- [Model in code](#model-in-code)
  - [Setup](#setup)
  - [Type the two models](#type-the-two-models)
  - [The models in one line](#the-models-in-one-line)
  - [Checking the key results](#checking-the-key-results)
- [Why ideas are different](#why-ideas-are-different)
  - [Fig. 1: A fixed cost leads to increasing returns](#fig-1-a-fixed-cost-leads-to-increasing-returns)
- [The Romer model: growth from ideas](#the-romer-model-growth-from-ideas)
  - [Fig. 2: The balanced growth path in the Romer model](#fig-2-the-balanced-growth-path-in-the-romer-model)
  - [Fig. 3: A rise in research productivity](#fig-3-a-rise-in-research-productivity)
  - [Fig. 4: A rise in the research share](#fig-4-a-rise-in-the-research-share)
- [Ideas and growth in the data](#ideas-and-growth-in-the-data)
  - [Fig. 5: The real price of industrial commodities](#fig-5-the-real-price-of-industrial-commodities)
  - [Fig. 6: A slowdown in U.S. economic growth?](#fig-6-a-slowdown-in-us-economic-growth)
- [Fixed costs in practice: software](#fixed-costs-in-practice-software)
  - [Fig. 7: The word processor production function](#fig-7-the-word-processor-production-function)
- [Combining Solow and Romer](#combining-solow-and-romer-1)
  - [Fig. 8: Output after a rise in the investment rate](#fig-8-output-after-a-rise-in-the-investment-rate)
- [Concluding remarks](#concluding-remarks)
- [Practice problems](#practice-problems)
  - [Conceptual problems](#conceptual-problems)
  - [Data-based problems](#data-based-problems)
  - [Modeling problems](#modeling-problems)


![Mind map of Chapter 6: Growth and Ideas](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-mind-map.webp)

Chapter mind map: Mind map of Chapter 6: Growth and Ideas. The original overview image is reproduced locally.

[Open AI Notebook](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch06-growth-and-ideas.ipynb) [Open Lecture Slides](https://quarcs-lab.github.io/macro102-site/slides/ch06/) [Open Video Overview](https://quarcs-lab.github.io/macro102-hub/videos.html#chapter-6) [Open AI Podcast](https://quarcs-lab.github.io/macro102-hub/podcasts.html#chapter-6) [Open Data Apps](https://quarcs-lab.github.io/macro102-site/apps/ch06-data-apps.html) [Open Model Apps](https://quarcs-lab.github.io/macro102-site/apps/ch06-model-apps.html) [Open Quiz](https://quarcs-lab.github.io/macro102-site/quizzes/ch06.html) [Open AI Gemini Notebook](https://quarcs-lab.github.io/macro102-hub/tutors.html) [Open Japanese Podcast](https://quarcs-lab.github.io/macro102-site/podcasts/ja/study/chapter-06.html) [Open PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html) [Open GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html)

## Learning goals

The Solow model of Chapter 5 could not explain sustained growth. This chapter adds the missing
engine: new **ideas**. By the end of the chapter you will be able to:

- explain why ideas are **nonrival**, show with exponents that nonrivalry means **increasing returns**, and
  show with a fixed cost why prices must lie above marginal cost if anyone is to pay for research;
- derive the **Romer model**'s balanced growth path step by step: the stock of ideas, the level of income
  per person and the long-run growth rate $g_y^* = \gamma\bar{n}$, and the transition after a parameter change;
- read the **comparative statics** as **growth effects** and **level effects**, including the hump-shaped
  effect of the research share, and run experiments with the Romer model and the combined Solow–Romer model;
- derive the combined model's growth rate $\tfrac{3}{2}\gamma\bar{n}$, its capital-output ratio and its level, and
  derive the **growth-accounting** decomposition;
- read long-run data on commodity prices, U.S. growth and growth accounting;
- type both models as equations in Python, and run an experiment with one line of code, with **pymacro102**, the Python
  library of this book;
- go beyond the textbook's data: compare any of 40 commodities and 185 countries.

## Model overview

In [Chapter 5](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html), **Islandia** got richer by building tools, but each extra boat added less than the one before, so tool building alone ran out of steam. Now an islander draws a better hull design. Harbor Boatworks can use that one drawing in every yard on the island at the same time, and the drawing never wears out. Can a steady stream of new ideas like this one keep Islandia getting richer year after year? This section answers with Paul Romer's model of ideas, and we follow Islandia through every step.

**The big idea**

**The question.** Capital alone cannot sustain growth. What can keep income per person rising decade after decade?

**The answer in one sentence.** New **ideas**: because an idea is **nonrival**, it raises the output of every worker at once, so a research workforce that keeps growing keeps income per person growing.

**What goes in and what comes out.** We choose how productive research is, the share of people who do research, population growth, how much ideas matter in production and, once capital is back, the investment and depreciation rates. The model gives back the stock of ideas, the level of income per person on its balanced growth path, its long-run growth rate, and the path from any starting point.

**Road map.**

1. [The economics of ideas](#the-economics-of-ideas): what makes ideas special, and why [solving the model](#solving-the-model) leads to increasing returns and prices above marginal cost.
2. [The Romer model](#the-romer-model): the [assumptions](#assumptions-1), the [solution](#solving-the-model-1) for the stock of ideas and long-run growth, and [what the model predicts](#what-the-model-predicts-1) when research changes.
3. [Combining Solow and Romer](#combining-solow-and-romer): capital comes back and amplifies the growth that ideas create.
4. [Growth accounting](#growth-accounting): splitting measured growth into capital, labor composition and productivity.
5. [Model in code](#model-in-code): the same equations in Python, checked with numbers. Every later section uses them in one line.

**Notation.** A bar over a letter marks a **parameter**, a number we choose from outside the model; the exponent $\gamma$ (gamma) is a parameter too, written without a bar. Letters without a bar are **endogenous variables**, which the model determines. In the code we write `z`, `l`, `n`, `gamma`, `s` and `d`.

| Symbol | Meaning | Type |
|---|---|---|
| $Y_t, A_t, N_t$ | output, the stock of ideas and population in year $t$ | endogenous |
| $L_{yt}, L_{at}$ | workers who make goods and researchers who make ideas | endogenous |
| $K_t$ | capital (combined model and growth accounting) | endogenous |
| $y_t, k_t$ | output and capital per person, $Y_t/N_t$ and $K_t/N_t$ | endogenous |
| $\gamma$ | how much ideas matter: the degree of increasing returns | parameter |
| $\bar{z}$ | research productivity: new ideas per researcher per year | parameter |
| $\bar{\ell}$ | research share: the fraction of people who do research | parameter |
| $\bar{n}$ | population growth rate | parameter |
| $\bar{s}, \bar{d}$ | investment and depreciation rates (combined model) | parameters |
| $\bar{A}_0, \bar{N}_0, \bar{K}_0$ | starting ideas, population and capital | parameters |
| $\bar{F}, c$ | research (fixed) cost and the cost of each unit (first block) | parameters |
| $y_t^*, A_t^*$ | a star marks the **balanced growth path** (BGP) | endogenous |
| $\Delta x_{t+1}$, $g_{xt}$ | the change $x_{t+1}-x_t$, and the growth rate $\Delta x_{t+1}/x_t$ | notation |

### The economics of ideas

#### Definitions

**Objects and ideas.** Romer splits all goods into two kinds. **Objects** are physical: land, oil, machines, buildings, workers. **Ideas** are instructions for arranging objects: a phone design, the formula of a medicine, a piece of software. On Islandia, the boats and nets are objects; the hull design is an idea.

**Rival and nonrival.** A good is **rival** when one person's use leaves less of it for everyone else: a boat out at sea with one crew cannot carry a second crew at the same moment. Objects are rival, and that is why they are scarce. A good is **nonrival** when any number of people can use it at once without using it up. Ideas are nonrival: when a second yard builds from the hull design, the first yard has lost nothing. (Do not mix this up with **excludability**, the legal power to stop others from using a good. A patent can make an idea excludable, but it cannot make it rival.)

**Production with ideas.** Take the production function of Chapters 4 and 5 and put the stock of ideas $A_t$ where the productivity parameter $\bar{A}$ used to be:

$$Y_t = A_tK_t^{1/3}L_t^{2/3}.$$

Productivity now carries a time subscript, because new ideas keep adding to it.

Objects get used up when shared; ideas do not. Everything else in this chapter grows out of that difference.

#### Solving the model

**Step 1: constant returns to objects.** Scale both objects, capital and labor, by the same factor $\lambda > 0$, and hold the ideas fixed. The exponent rules ([Appendix C.3](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.3-exponents-and-exponential-growth)) give $(\lambda K)^{1/3} = \lambda^{1/3}K^{1/3}$, so

$$A(\lambda K)^{1/3}(\lambda L)^{2/3} = \lambda^{1/3}\lambda^{2/3}\cdot AK^{1/3}L^{2/3} = \lambda^{1/3+2/3}\,Y = \lambda Y.$$

**In words: the replication argument**

To build twice as many boats, Harbor Boatworks can open a second yard that copies the first: new sheds, new tools, new workers. What it does **not** need is a second hull design. The one it already has is nonrival, so both yards work from the same drawing.

**Step 2: increasing returns to objects and ideas together.** Now scale the ideas too:

$$(\lambda A)(\lambda K)^{1/3}(\lambda L)^{2/3} = \lambda\cdot\lambda\cdot AK^{1/3}L^{2/3} = \lambda^2\,Y.$$

The logic needs nothing beyond nonrivalry. If copying the objects already doubles output, then also doubling the ideas must give more than double.

**Key result: increasing returns**

$$(\lambda A)(\lambda K)^{1/3}(\lambda L)^{2/3} = \lambda^2\,Y \tag{1}$$

Once ideas count as an input, scaling every input by $\lambda$ multiplies output by $\lambda^2$.

**Islandia in numbers.** If Islandia doubles its tools, its workers and its designs ($\lambda = 2$), it makes 4 times as much; if it triples all three, it makes 9 times as much.

**Step 3: a fixed cost gives the same result.** An idea is costly to discover and cheap to use afterwards. Let a firm pay a research cost $\bar{F}$ once, and then make each unit at a constant cost $c$. If it spends $X > \bar{F}$ in total, it makes $Y = (X-\bar{F})/c$ units. Dividing by $X$ gives the **average product**, output per dollar spent:

$$\frac{Y}{X} = \frac{X-\bar{F}}{cX} = \frac{1}{c}\left(1 - \frac{\bar{F}}{X}\right).$$

As spending grows, the fraction $\bar{F}/X$ shrinks, so output per dollar **rises** with scale. With no fixed cost, $Y/X = 1/c$ would never change. The antibiotic of Fig. 1 has $\bar{F}$ = 2.5 billion dollars and $c$ = 10 dollars a dose. Spending 3.6 billion buys 110 million doses, about 31 million per billion dollars. Spending twice that, 7.2 billion, buys 470 million doses, about 65 million per billion. Twice the input yields more than four times the output.

**Step 4: pricing at marginal cost loses the fixed cost.** The firm sells its $Y$ units at a price $p$. Its profit is revenue minus every cost:

$$\pi = pY - \bar{F} - cY = (p - c)\,Y - \bar{F}.$$

If competition drives the price down to marginal cost, $p = c$, profit is $-\bar{F}$: the research money is simply lost. Setting $\pi = 0$ and solving for $p$ gives the break-even price,

$$p = c + \frac{\bar{F}}{Y},$$

the marginal cost plus the research cost shared out over every unit sold. At the larger scale above, with $Y = 470$ million doses and $\bar{F} = 2{,}500$ million dollars, the firm needs at least $10 + 2{,}500/470 \approx 15.3$ dollars a dose.

Nonrival ideas mean increasing returns, and increasing returns mean that a price equal to marginal cost cannot pay for invention.

**Check your understanding**

**1.** Islandia scales its tools, its workers and its stock of designs all by $\lambda = 1.5$. By how much does output rise? And if only tools and workers grow by that factor?

**Answer**

By equation (1), output is multiplied by $1.5^2 = 2.25$ when all three grow. With the designs held fixed, step 1 gives constant returns to objects, so output is multiplied by just 1.5.

**2.** A rival copies the formula of the Fig. 1 antibiotic and sells it at 10 dollars, the marginal cost. Why can the inventor not match that price at 470 million doses?

**Answer**

At $p = c$ the inventor's profit is $(p-c)Y - \bar{F} = -\bar{F}$, a loss of the whole 2.5 billion dollars spent on research. To break even it needs $p = c + \bar{F}/Y = 10 + 2{,}500/470 \approx 15.3$ dollars a dose. The copier never paid $\bar{F}$, which is why patents exist.

#### What the model predicts

| Scale ... | by | Output is multiplied by | Why |
|---|---|---|---|
| capital and labor only | 2 | 2 | constant returns to objects (step 1) |
| the stock of ideas only | 2 | 2 | output is proportional to $A$ |
| objects **and** ideas | 2 | 4 | increasing returns, equation (1) |
| objects **and** ideas | 3 | 9 | increasing returns, equation (1) |

- **Ideas, then nonrivalry, then increasing returns.** Each link follows from the one before. Increasing returns are not assumed separately: they come out of nonrivalry as soon as ideas are counted as an input.
- **Average cost falls with scale.** The cost of each unit is $X/Y = c + \bar{F}/Y$, so a bigger market spreads the research cost more thinly. The larger the market, the more ideas are worth inventing.
- **Perfect competition cannot pay for ideas.** Research needs some wedge between price and marginal cost: patents and copyrights, trade secrets, or money from elsewhere, such as public research funding or prizes.
- **The wedge has a cost.** A price above marginal cost turns away buyers who value the good at more than the cost of one more unit, but at less than the price. No single price can both reward the inventor and spread an existing idea as widely as possible.

Ideas need a reward above marginal cost, and that reward keeps some people from using them.

### The Romer model

#### Assumptions

To see what ideas do on their own, the Romer model leaves capital out. Time runs in years, and Islandia has five endogenous variables: output $Y_t$, the stock of ideas $A_t$, workers who make goods $L_{yt}$, researchers $L_{at}$ and population $N_t$.

**1. Making goods.** Workers combine with the whole stock of ideas:

$$Y_t = A_t^{\gamma}L_{yt}.$$

With ideas held fixed, returns to the one object, workers, are constant: twice the workers make twice the goods. Scaling ideas and workers together by $\lambda$ multiplies output by $\lambda^{\gamma}\cdot\lambda = \lambda^{1+\gamma}$. The extra $\gamma$ is the **degree of increasing returns**, and it also tells us how much ideas matter in production.

**2. Making ideas.** Each researcher adds $\bar{z}$ new ideas a year to a stock that starts at $\bar{A}_0$:

$$\Delta A_{t+1} \equiv A_{t+1} - A_t = \bar{z}L_{at}.$$

Picture $A_t$ as Islandia's library of blueprints. Researchers add new drawings every year, and since ideas do not wear out, no drawing is ever thrown away.

**3. Using people.** Every islander either makes goods or does research:

$$L_{yt} + L_{at} = N_t.$$

**4. Population.** The population grows at a constant rate $\bar{n}$ from its starting level $\bar{N}_0$, so $N_t = \bar{N}_0(1+\bar{n})^t$:

$$\frac{\Delta N_{t+1}}{N_t} = \bar{n}.$$

**5. Allocation.** A fixed share $\bar{\ell}$ of the population works in research:

$$L_{at} = \bar{\ell}N_t.$$

This rule of thumb plays the part of the constant investment rate $\bar{s}$ in the Solow model. In Romer's original work, markets with patents and monopoly profits decide how many people do research, and they tend to pick too few.

| Equation | Name | Parameters it uses |
|---|---|---|
| $Y_t = A_t^{\gamma}L_{yt}$ | production of goods | $\gamma$ |
| $\Delta A_{t+1} = \bar{z}L_{at}$ | production of ideas | $\bar{z}$, and $\bar{A}_0$ to start |
| $L_{yt} + L_{at} = N_t$ | resource constraint for people | none |
| $\Delta N_{t+1}/N_t = \bar{n}$ | population growth | $\bar{n}$, and $\bar{N}_0$ to start |
| $L_{at} = \bar{\ell}N_t$ | allocation of people | $\bar{\ell}$ |

Islanders either make goods or make ideas, and the library of ideas only ever grows.

#### Solving the model

**Step 1: the two kinds of workers.** The allocation rule gives $L_{at} = \bar{\ell}N_t$ directly. Substituting it into the resource constraint gives $L_{yt} = N_t - \bar{\ell}N_t = (1-\bar{\ell})N_t$. Both groups depend only on population, which grows at $\bar{n}$.

**Step 2: output per person.** Divide the production of goods by $N_t$ and use step 1:

$$y_t \equiv \frac{Y_t}{N_t} = \frac{A_t^{\gamma}(1-\bar{\ell})N_t}{N_t} = A_t^{\gamma}(1-\bar{\ell}).$$

**In words: the whole library counts**

An islander's income depends on the **whole** stock of ideas, not on ideas per person. One new hull design helps every yard on the island, however many islanders there are. In the Solow model it was the other way round: $y = \bar{A}k^{1/3}$ depends on capital **per person**, because a boat helps only the crew that sails it.

**Step 3: the growth rate of ideas.** Divide the production of ideas by $A_t$ and use $L_{at} = \bar{\ell}N_t$:

$$g_{At} \equiv \frac{\Delta A_{t+1}}{A_t} = \frac{\bar{z}L_{at}}{A_t} = \frac{\bar{z}\bar{\ell}N_t}{A_t}.$$

Multiplying both sides by $A_t$ and dividing by $g_{At}$ writes the stock of ideas as $A_t = \bar{z}\bar{\ell}N_t/g_{At}$: the yearly flow of new ideas divided by their growth rate.

**Step 4: the balanced growth path.** On a **balanced growth path** (BGP), every growth rate stays constant. With a constant $g_A^*$, the expression above makes $A_t$ a fixed number, $\bar{z}\bar{\ell}/g_A^*$, times $N_t$. A constant times $N_t$ grows exactly as fast as $N_t$, so $g_A^* = \bar{n}$: ideas grow as fast as the number of researchers, and the number of researchers grows as fast as the population. Putting $g_A^* = \bar{n}$ back in gives $A_t^* = \bar{z}\bar{\ell}N_t/\bar{n}$.

The result also holds exactly in yearly steps: $A_{t+1}^* - A_t^* = \bar{z}\bar{\ell}(N_{t+1}-N_t)/\bar{n} = \bar{z}\bar{\ell}\,\bar{n}N_t/\bar{n} = \bar{z}\bar{\ell}N_t$, which is precisely the number of new ideas that researchers produce.

**Key result: income per person and the stock of ideas**

$$y_t = A_t^{\gamma}(1-\bar{\ell}) \tag{2}$$

$$A_t^* = \frac{\bar{z}\bar{\ell}N_t}{\bar{n}} \tag{3}$$

Equation (2) holds in every year. Equation (3) says that on the BGP the stock of ideas is proportional to the number of researchers, $\bar{\ell}N_t$: more people at work on ideas means more ideas.

**Step 5: the level of income per person.** Substitute equation (3) into equation (2):

$$y_t^* = (1-\bar{\ell})\left(\frac{\bar{z}\bar{\ell}N_t}{\bar{n}}\right)^{\gamma}.$$

Because $(ab)^{\gamma} = a^{\gamma}b^{\gamma}$, this is also $y_t^* = (1-\bar{\ell})\,\bar{\ell}^{\gamma}\left(\bar{z}N_t/\bar{n}\right)^{\gamma}$, where $\bar{\ell}$ shows up twice. Income per person rises with the number of researchers to the power $\gamma$. And since researchers are a fixed share of the population, it also rises with the size of the population itself.

**Step 6: the long-run growth rate.** Apply the growth rule for powers, $g_{x^a} = a\,g_x$ ([Appendix C.5](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.5-growth-rates-and-the-growth-rules)), to equation (2). The factor $1-\bar{\ell}$ is constant and adds nothing, so $g_{yt} = \gamma\,g_{At}$. On the BGP $g_A^* = \bar{n}$, so $g_y^* = \gamma\bar{n}$. Equation (4) agrees: its only part that changes over time is $N_t^{\gamma}$, which grows at $\gamma\bar{n}$.

**Key result: the balanced growth path**

$$y_t^* = (1-\bar{\ell})\left(\frac{\bar{z}\bar{\ell}N_t}{\bar{n}}\right)^{\gamma} \tag{4}$$

$$g_y^* = \gamma\bar{n} \tag{5}$$

Long-run growth is the degree of increasing returns times the growth rate of the research workforce.

**Islandia in numbers.** With $\gamma = 0.6$ and $\bar{n} = 0.05$ (Figs. 3 and 4), output per person grows by $0.6\times0.05 = 3$ percent a year; with $\gamma = 0.7$ (Fig. 2) it grows by 3.5 percent. In yearly steps the exact factor is $(1+\bar{n})^{\gamma}$, for example $1.05^{0.6} \approx 1.0297$.

**In words: the engine the Solow model lacked**

Each year Islandia has more people, so it has more researchers, so it adds more blueprints to the library. Every blueprint helps every islander at once. Growth never runs out, because the library has no diminishing returns of its own: it keeps pace with a research workforce that keeps growing.

**Step 7: off the balanced growth path.** Step 3 holds every year, on the BGP or off it. Multiply and divide its right side by $\bar{n}$, and use equation (3):

$$g_{At} = \frac{\bar{z}\bar{\ell}N_t}{A_t} = \bar{n}\cdot\frac{\bar{z}\bar{\ell}N_t/\bar{n}}{A_t} = \bar{n}\,\frac{A_t^*}{A_t}. \tag{6}$$

When the stock of ideas is below its BGP value ($A_t < A_t^*$), ideas grow faster than $\bar{n}$; when it is above, they grow more slowly. Either way the gap closes, because the fast growth pushes $A_t$ toward $A_t^*$. This is the Romer model's form of the **principle of transition dynamics**: the further an economy falls short of its BGP, the faster it grows, and above the BGP it grows more slowly. Output per person then grows at $g_{yt} = \gamma\,g_{At}$ (exactly, in yearly steps, by the factor $(1+g_{At})^{\gamma}$).

Ideas grow as fast as the research workforce, so income per person grows at gamma times population growth, for ever.

**Check your understanding**

**1.** With $\gamma = 0.6$, Islandia's population growth slows from 5 percent to 2 percent a year. What happens to long-run growth of output per person?

**Answer**

By equation (5), $g_y^* = \gamma\bar{n}$ falls from $0.6\times0.05 = 3$ percent to $0.6\times0.02 = 1.2$ percent a year. Fewer new islanders each year means fewer new researchers, so fewer new ideas.

**2.** Islandia's starting population $\bar{N}_0$ were twice as large, with every parameter unchanged. Would it grow faster in the long run? Would it be richer?

**Answer**

It would not grow faster: $\bar{N}_0$ does not appear in equation (5). It would be richer: $N_t$ doubles in every year, so by equation (4) the BGP is higher by the factor $2^{\gamma} = 2^{0.6} \approx 1.52$. Twice the people means twice the researchers, and their ideas serve everyone.

#### What the model predicts

**Growth effects and level effects.** A **growth effect** changes the long-run growth rate of equation (5). A **level effect** moves the BGP of equation (4) up or down without changing its slope on a ratio scale. Taking logs of equation (4) ([Appendix C.4](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.4-logarithms)),

$$\ln y_t^* = \ln(1-\bar{\ell}) + \gamma\ln\bar{\ell} + \gamma\ln\bar{z} + \gamma\ln N_t - \gamma\ln\bar{n}.$$

Each coefficient is an elasticity: the percentage change in $y_t^*$ when that parameter rises by 1 percent. For $\bar{\ell}$, use $\frac{d\ln(1-\bar{\ell})}{d\ln\bar{\ell}} = -\frac{\bar{\ell}}{1-\bar{\ell}}$ ([Appendix C.7](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.7-derivatives-and-marginal-thinking)).

| A permanent rise in ... | Long-run growth $g_y^*$ | Elasticity of the BGP level $y_t^*$ | Output per person on impact |
|---|---|---|---|
| research productivity $\bar{z}$ | unchanged | $+\gamma$ | unchanged |
| research share $\bar{\ell}$ | unchanged | $\gamma - \dfrac{\bar{\ell}}{1-\bar{\ell}}$ (positive for small $\bar{\ell}$) | falls by the factor $\dfrac{1-\bar{\ell}'}{1-\bar{\ell}}$ |
| population growth $\bar{n}$ | rises by $\gamma\,\Delta\bar{n}$ | $-\gamma$, at a given $N_t$ | unchanged |
| initial population $\bar{N}_0$ | unchanged | $+\gamma$ | unchanged |

**Experiment 1: Islandia's researchers become more productive (Fig. 3).** Long-run growth stays at $\gamma\bar{n}$, because $\bar{z}$ does not enter equation (5). By equation (4), the BGP rises by the factor $(\bar{z}'/\bar{z})^{\gamma}$: with $\gamma = 0.6$, an eightfold rise in $\bar{z}$ lifts it by $8^{0.6} \approx 3.48$. At the moment of the change, the library holds only what past research put there, so output per person does not jump. But $A_t^*$ is now eight times $A_t$, and by equation (6) ideas grow by $0.05\times8 = 40$ percent in the first year. Output per person grows by $1.40^{0.6} - 1 \approx 22$ percent, then more and more slowly as $A_t$ catches up with $A_t^*$.

**Experiment 2: more islanders go into research (Fig. 4).** Long-run growth is again unchanged. The BGP level contains $\bar{\ell}$ twice: more researchers make more ideas ($\bar{\ell}^{\gamma}$), but fewer islanders are left to make goods ($1-\bar{\ell}$). The elasticity $\gamma - \bar{\ell}/(1-\bar{\ell})$ equals zero where $\bar{\ell}/(1-\bar{\ell}) = \gamma$, that is, at

$$\bar{\ell} = \frac{\gamma}{1+\gamma},$$

which is $0.6/1.6 = 0.375$ for $\gamma = 0.6$ ([Appendix C.8](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.8-optimization)). Below that share, a larger $\bar{\ell}$ lifts the BGP; above it, the BGP falls. The relationship is **hump shaped**. On impact the stock of ideas is given, so by equation (2) output per person falls with $1-\bar{\ell}$. Raising $\bar{\ell}$ from 0.03 to 0.35 cuts output per person at once by the factor $0.65/0.97 \approx 0.67$, about 33 percent. In the long run the BGP is higher by $\dfrac{0.65\times0.35^{0.6}}{0.97\times0.03^{0.6}} \approx 2.93$. In between, Islandia sits far below its new BGP and grows fast.

**A model of the world's ideas.** Equation (4) seems to say that a populous country should be far richer than a small one. That reading is wrong, because ideas travel through trade, multinational firms, licenses and migration. Islandia builds from designs drawn on Mainland as well as its own. So the Romer model describes the ideas of the whole world, and $N_t$ counts everyone, anywhere, who can create them. Why countries grow at different rates is a question for the combined model below.

**Why ideas grow with the number of researchers, not faster.** Romer's original version let research raise the **growth rate** of ideas instead of their number: $\Delta A_{t+1}/A_t = \bar{z}L_{at}$. Then $g_{At} = \bar{z}\bar{\ell}N_t$ would itself grow at the rate $\bar{n}$, and growth of income per person would keep speeding up without limit. U.S. growth has stayed close to 2 percent a year for more than a century, with no such acceleration. The version used here keeps the insights and removes this problem.

Better or more research raises the level of Islandia's path; only faster population growth changes its slope.

**Check your understanding**

**1.** Islandia's research productivity doubles, with $\gamma = 0.6$ and $\bar{n} = 0.05$. How much higher is the new BGP? How fast do ideas and output per person grow in the first year?

**Answer**

By equation (4), the BGP rises by $2^{0.6} \approx 1.52$. Right after the change, $A_t^* = 2A_t$, so by equation (6) ideas grow by $0.05\times2 = 10$ percent, and output per person by $1.10^{0.6} - 1 \approx 5.9$ percent. Long-run growth stays at 3 percent.

**2.** With $\gamma = 0.6$, Islandia already has 40 percent of its people in research. Would moving more islanders into research raise its BGP?

**Answer**

No. The level effect peaks at $\bar{\ell} = \gamma/(1+\gamma) = 0.375$. At 40 percent Islandia is already past the top of the hump, so the goods lost from fewer workers outweigh the extra ideas.

### Combining Solow and Romer

#### Assumptions

Now Islandia's tools come back. The combined model has six endogenous variables, $Y_t$, $K_t$, $A_t$, $L_{yt}$, $L_{at}$ and $N_t$, and six equations:

| Equation | Name | Comes from |
|---|---|---|
| $Y_t = A_t^{\gamma}K_t^{1/3}L_{yt}^{2/3}$ | production of goods | both models |
| $\Delta K_{t+1} = \bar{s}Y_t - \bar{d}K_t$ | capital accumulation, from $\bar{K}_0$ | Solow |
| $\Delta A_{t+1} = \bar{z}L_{at}$ | production of ideas, from $\bar{A}_0$ | Romer |
| $L_{yt} + L_{at} = N_t$ | resource constraint for people | Romer |
| $L_{at} = \bar{\ell}N_t$ | allocation of people | Romer |
| $\Delta N_{t+1}/N_t = \bar{n}$ | population growth, from $\bar{N}_0$ | Romer |

Returns to the two objects, capital and workers, are constant (the exponents $1/3$ and $2/3$ sum to one), and they become increasing once ideas are counted. Research uses only people. Letting it use tools too would lengthen the algebra without changing any result.

#### Solving the model

**Step 1: output per person.** Divide the production function by $N_t$, written as $N_t = N_t^{1/3}N_t^{2/3}$, and use $L_{yt} = (1-\bar{\ell})N_t$:

$$y_t = \frac{A_t^{\gamma}K_t^{1/3}L_{yt}^{2/3}}{N_t^{1/3}N_t^{2/3}} = A_t^{\gamma}\left(\frac{K_t}{N_t}\right)^{1/3}\left(\frac{L_{yt}}{N_t}\right)^{2/3} = A_t^{\gamma}k_t^{1/3}(1-\bar{\ell})^{2/3},$$

where $k_t \equiv K_t/N_t$ is capital per person.

**Step 2: growth rates.** By the growth rules for a product and for a power ([Appendix C.5](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.5-growth-rates-and-the-growth-rules)), the growth rate of $y_t$ adds up the growth rates of its factors, each multiplied by its exponent. The constant $(1-\bar{\ell})^{2/3}$ contributes nothing:

$$g_{yt} = \gamma\,g_{At} + \tfrac{1}{3}\,g_{kt}.$$

**Step 3: ideas.** Producing ideas and allocating people work exactly as in the Romer model, so the same steps give $g_A^* = \bar{n}$ and the BGP stock of ideas in equation (3).

**Step 4: capital.** Divide capital accumulation by $K_t$:

$$g_{Kt} = \frac{\Delta K_{t+1}}{K_t} = \bar{s}\,\frac{Y_t}{K_t} - \bar{d}.$$

On a BGP $g_{Kt}$ is constant, and so are $\bar{s}$ and $\bar{d}$, so $Y_t/K_t$ must be constant as well. A ratio stays put only when its top and bottom grow at the same rate, so $g_K^* = g_Y^*$. Subtracting $\bar{n}$ from both sides (the growth rule for a ratio) gives $g_k^* = g_y^*$: capital per person grows as fast as output per person.

**Step 5: the long-run growth rate.** Put $g_A^* = \bar{n}$ and $g_k^* = g_y^*$ into step 2, and solve for $g_y^*$:

$$g_y^* = \gamma\bar{n} + \tfrac{1}{3}g_y^* \quad\Longrightarrow\quad \tfrac{2}{3}\,g_y^* = \gamma\bar{n} \quad\Longrightarrow\quad g_y^* = \tfrac{3}{2}\gamma\bar{n}.$$

**Key result: growth in the combined model**

$$g_y^* = \tfrac{3}{2}\gamma\bar{n} \tag{7}$$

Ideas still set long-run growth, but capital multiplies it by $3/2$.

**Islandia in numbers.** With the values of Fig. 8, $\gamma = 2/3$ and $\bar{n} = 0.03$, output per person grows by $\tfrac{3}{2}\times\tfrac{2}{3}\times0.03 = 3$ percent a year, against $\gamma\bar{n} = 2$ percent in the Romer model. Total output grows at $g_Y^* = g_y^* + \bar{n}$, about 6 percent (exactly $1.03\times1.03 - 1 = 6.09$ percent in yearly steps).

**In words: capital as an amplifier**

A new design lets Islandia make more. Part of the extra output becomes new tools, and the new tools raise output again, by a third as much. Part of that is turned into tools in turn, and so on. The rounds add up to $1 + \tfrac{1}{3} + \tfrac{1}{9} + \dots = \tfrac{3}{2}$. Tools cannot drive growth on their own, but they magnify whatever ideas do.

**Step 6: the capital-output ratio.** On the BGP $g_K^* = g_Y^*$. Put this into step 4, $g_Y^* = \bar{s}\,Y_t^*/K_t^* - \bar{d}$, add $\bar{d}$ to both sides and solve for $K_t^*/Y_t^*$:

$$\frac{K_t^*}{Y_t^*} = \frac{\bar{s}}{g_Y^* + \bar{d}}. \tag{8}$$

This is the Solow capital-output ratio $\bar{s}/\bar{d}$ of Chapter 5, with $g_Y^* + \bar{d}$ in place of $\bar{d}$. Investment now has to replace the tools that wear out **and** keep the stock of tools growing as fast as output. With $\bar{s} = 0.05$, $\bar{d} = 0.02$ and $g_Y^* = 0.0609$, the ratio is $0.05/0.0809 \approx 0.62$.

**Step 7: the level of income per person.** Equation (8) says $K_t^* = \frac{\bar{s}}{g_Y^*+\bar{d}}\,Y_t^*$. Substitute it into the production function:

$$Y_t^* = (A_t^*)^{\gamma}\left(\frac{\bar{s}}{g_Y^*+\bar{d}}\right)^{1/3}(Y_t^*)^{1/3}L_{yt}^{2/3}.$$

Divide both sides by $(Y_t^*)^{1/3}$, leaving $(Y_t^*)^{2/3}$ on the left, and raise both sides to the power $3/2$. The exponents multiply: $\gamma\times\tfrac{3}{2}$, $\tfrac{1}{3}\times\tfrac{3}{2} = \tfrac{1}{2}$ and $\tfrac{2}{3}\times\tfrac{3}{2} = 1$:

$$Y_t^* = (A_t^*)^{3\gamma/2}\left(\frac{\bar{s}}{g_Y^*+\bar{d}}\right)^{1/2}L_{yt}.$$

Finally, divide by $N_t$ with $L_{yt}/N_t = 1-\bar{\ell}$:

$$y_t^* = \left(\frac{\bar{s}}{g_Y^*+\bar{d}}\right)^{1/2}(A_t^*)^{3\gamma/2}\,(1-\bar{\ell}).$$

The textbook prints this result with the exponent $3/2$ on $A_t^*$ (and with a constant labor force in the denominator), which holds only in the special case $\gamma = 1$. For any $\gamma$, the derivation above gives $3\gamma/2$.

**Key result: the level of the balanced growth path**

$$y_t^* = \left(\frac{\bar{s}}{g_Y^*+\bar{d}}\right)^{1/2}(A_t^*)^{3\gamma/2}\,(1-\bar{\ell}) \tag{9}$$

With $A_t^*$ from equation (3), the full solution in parameters and population is

$$y_t^* = \left(\frac{\bar{s}}{g_Y^*+\bar{d}}\right)^{1/2}(1-\bar{\ell})\left(\frac{\bar{z}\bar{\ell}N_t}{\bar{n}}\right)^{3\gamma/2}.$$

Its only part that changes over time, $N_t^{3\gamma/2}$, grows at $\tfrac{3}{2}\gamma\bar{n}$, which confirms equation (7). As in the Romer model, income rises with the whole stock of ideas; as in the Solow model, it rises with $\bar{s}^{1/2}$.

**Islandia in numbers.** If Islandia invested twice as much, its income per person would rise only by the factor $2^{1/2} \approx 1.41$.

Ideas set the long-run growth rate; saving and depreciation, as in Solow, only set how high the path lies.

**Check your understanding**

**1.** Suppose ideas mattered less in Islandia, with $\gamma = 1/3$ instead of $2/3$, and $\bar{n} = 0.03$. What is long-run growth in the combined model, and in the Romer model without capital?

**Answer**

By equation (7), $g_y^* = \tfrac{3}{2}\times\tfrac{1}{3}\times0.03 = 1.5$ percent a year. Without capital, equation (5) gives $\gamma\bar{n} = 1$ percent. Capital multiplies the growth from ideas by $3/2$ in both cases.

**2.** Islandia starts saving a larger share of its output. Why does that not change its long-run growth rate?

**Answer**

The investment rate $\bar{s}$ does not appear in equation (7). A higher $\bar{s}$ raises the capital-output ratio of equation (8), and so the level of the path in equation (9), but tools still face diminishing returns. Only new ideas keep growth going.

#### What the model predicts

**Comparative statics.** Take logs of the full solution: $\ln y_t^* = \tfrac{1}{2}\ln\bar{s} - \tfrac{1}{2}\ln(g_Y^*+\bar{d}) + \ln(1-\bar{\ell}) + \tfrac{3\gamma}{2}\left(\ln\bar{z} + \ln\bar{\ell} + \ln N_t - \ln\bar{n}\right)$.

| A permanent rise in ... | Long-run growth $g_y^*$ | Elasticity of the BGP level $y_t^*$ | With the Fig. 8 values |
|---|---|---|---|
| investment rate $\bar{s}$ | unchanged | $+\tfrac{1}{2}$ | $+0.5$ |
| depreciation rate $\bar{d}$ | unchanged | $-\tfrac{1}{2}\cdot\dfrac{\bar{d}}{g_Y^*+\bar{d}}$ | $-0.12$ |
| research productivity $\bar{z}$ | unchanged | $+\tfrac{3\gamma}{2}$ | $+1$ |
| research share $\bar{\ell}$ | unchanged | $\tfrac{3\gamma}{2} - \dfrac{\bar{\ell}}{1-\bar{\ell}}$ | $+0.89$ |
| population growth $\bar{n}$ | rises by $\tfrac{3}{2}\gamma\,\Delta\bar{n}$ | changes the path's slope | — |
| starting capital $\bar{K}_0$ or ideas $\bar{A}_0$ | unchanged | none: only the transition | — |

Every parameter other than $\gamma$ and $\bar{n}$ has only a **level effect**. Each level elasticity tied to ideas is $3/2$ times its Romer value, for the same reason as in equation (7): capital amplifies whatever ideas do.

**Transition dynamics.** Step 4 holds in every year, and on the BGP $\bar{s} = (g_Y^*+\bar{d})\,K_t^*/Y_t^*$ by equation (8). Substituting,

$$g_{Kt} = \bar{s}\,\frac{Y_t}{K_t} - \bar{d} = (g_Y^*+\bar{d})\,\frac{K_t^*/Y_t^*}{K_t/Y_t} - \bar{d}.$$

When capital is low relative to output ($K_t/Y_t$ below its BGP value), capital grows faster than $g_Y^*$, and output with it; when it is high, both grow more slowly. That is the combined model's **principle of transition dynamics**: the larger the percentage gap below the BGP, the faster the growth, and above the BGP growth is slower. Suppose Islandia raises $\bar{s}$ from 0.05 to 0.6 (Fig. 8). The BGP capital-output ratio becomes 12 times larger overnight, while the actual ratio has not moved. In the first year capital grows by $0.0809\times12 - 0.02 \approx 95$ percent, and output per person by about 26 percent (the code below confirms both). Growth then slows back toward 3 percent, and in the long run output per person is $(0.6/0.05)^{1/2} = \sqrt{12} \approx 3.46$ times its old path.

**Why growth rates differ across countries.** In the long run every country shares the growth rate of world ideas, equation (7). Over any decade, though, countries differ in how far they are from their BGPs, and policies that change $\bar{s}$, $\bar{\ell}$ or other parameters open new gaps. So the model accounts both for the steady growth of the richest countries and for decades of fast catch-up growth in countries such as Japan or South Korea.

A country far below its balanced growth path grows fast for a while, then settles back to the world's pace.

**Check your understanding**

**1.** Instead of 0.6, Islandia raises its investment rate from 0.05 to 0.2, with the Fig. 8 values otherwise. How much higher is its new path in the long run, and what is long-run growth of output per person?

**Answer**

By equation (9), the path rises by $(0.2/0.05)^{1/2} = 2$: Islandia ends up twice as rich. Long-run growth does not change: by equation (7) it stays at $\tfrac{3}{2}\times\tfrac{2}{3}\times0.03 = 3$ percent a year. In between, growth is faster than 3 percent while capital catches up.

### Growth accounting

#### Definitions

Growth accounting uses the combined production function with $\gamma = 1$, so that $A_t$ is plain **total factor productivity (TFP)**:

$$Y_t = A_tK_t^{1/3}L_{yt}^{2/3}.$$

Here $L_t$ is the total number of **hours** worked, and $L_{yt}$ is the effective labor input, which also changes when Islandia's workforce becomes more educated or more experienced. As before, $g_{Xt} \equiv \Delta X_{t+1}/X_t$ for each variable $X$.

#### Solving the model

**Step 1: the growth rate of output.** Take logs of the production function ([Appendix C.4](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.4-logarithms)): $\ln Y_t = \ln A_t + \tfrac{1}{3}\ln K_t + \tfrac{2}{3}\ln L_{yt}$. A change in a log is approximately a growth rate ([Appendix C.5](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.5-growth-rates-and-the-growth-rules)), so the change of both sides from one year to the next is

$$g_{Yt} = g_{At} + \tfrac{1}{3}g_{Kt} + \tfrac{2}{3}g_{L_yt}.$$

Each input contributes its growth rate times its exponent; exponents below one reflect diminishing returns to each input.

**Step 2: per hour worked.** Subtract $g_{Lt}$ from both sides. On the right, write it as $g_{Lt} = \tfrac{1}{3}g_{Lt} + \tfrac{2}{3}g_{Lt}$, so that each input gives up its share:

$$\underbrace{g_{Yt}-g_{Lt}}_{\text{output per hour}} = \underbrace{\tfrac{1}{3}(g_{Kt}-g_{Lt})}_{\text{capital per hour}} + \underbrace{\tfrac{2}{3}(g_{L_yt}-g_{Lt})}_{\text{labor composition}} + \underbrace{g_{At}}_{\text{TFP growth}}.$$

**Key result: growth accounting**

$$g_{Yt}-g_{Lt} = \tfrac{1}{3}(g_{Kt}-g_{Lt}) + \tfrac{2}{3}(g_{L_yt}-g_{Lt}) + g_{At} {}\tag{10}$$

Growth of output per hour splits into three parts: more capital per hour, a better-skilled workforce, and TFP growth.

**Islandia in numbers.** If output per hour grows by 2.0 percent a year, capital per hour by 2.4 percent, and labor composition adds 0.2 points, capital per hour contributes $\tfrac{1}{3}\times2.4 = 0.8$ points, and TFP growth is $2.0 - 0.8 - 0.2 = 1.0$ point: half of all growth.

**Step 3: TFP as the residual.** Output, capital, hours and labor composition can all be measured; TFP cannot. So equation (10) is read the other way round: TFP growth is what remains of output-per-hour growth once the two measured contributions are taken out,

$$g_{At} = (g_{Yt}-g_{Lt}) - \tfrac{1}{3}(g_{Kt}-g_{Lt}) - \tfrac{2}{3}(g_{L_yt}-g_{Lt}).$$

That is why TFP growth is also called the **Solow residual**.

**In words: what is left over**

Islandia's statisticians can count hours, tools and schooling, but nobody can count blueprints. So they measure everything they can, credit each piece its share of growth, and call whatever is left over TFP growth. The residual is our best gauge of new ideas, and also of everything else we failed to measure.

**Check your understanding**

**1.** Islandia's output per hour grows by 1.5 percent a year, capital per hour by 1.8 percent, and labor composition adds 0.3 points. How much is TFP growth, and what share of growth is it?

**Answer**

By equation (10), capital per hour contributes $\tfrac{1}{3}\times1.8 = 0.6$ points, so TFP growth is $1.5 - 0.6 - 0.3 = 0.6$ points, or 40 percent of the growth in output per hour.

#### What the model predicts

- **A worked example.** The numbers in the box above: with output per hour up 2.0 percent and TFP growth of 1.0 point, ideas and other unmeasured gains account for half of all growth.
- **Slowdowns are TFP slowdowns.** In the U.S. data of Fig. 6, periods of slow productivity growth are mostly periods of slow TFP growth: the part that the Romer model ties to new ideas.
- **Accounting is not causation.** On the BGP of the combined model with $\gamma = 1$, step 5 above gives $g_y^* = \tfrac{3}{2}g_A^*$, and capital per hour grows as fast as output per hour. Equation (10) would then credit one third of growth to capital, $\tfrac{1}{3}\times\tfrac{3}{2}g_A^* = \tfrac{1}{2}g_A^*$, although ideas cause all of it: the tools exist only because TFP growth made them worth building.
- **A test for balanced growth.** On a BGP, output per hour and capital per hour grow at the same rate. An economy whose capital per hour grows much faster than its output per hour is still in transition, below its BGP.

TFP is the growth left unexplained by measured inputs, and much of what capital seems to explain is really caused by ideas.

**Recap**

- **Ideas are nonrival:** sharing them costs nothing, so objects and ideas together have increasing returns ([Fig. 1](#fig-1-a-fixed-cost-leads-to-increasing-returns)), and a price equal to marginal cost cannot cover a fixed research cost.
- **The Romer model:** ideas grow as fast as the research workforce, so output per person grows at $g_y^* = \gamma\bar{n}$ for ever (the straight line on a ratio scale in [Figs. 2–4](#the-romer-model-growth-from-ideas)).
- **Growth effects and level effects:** better research or a different research share moves the level of the path, not its slope, and the research share has a hump-shaped effect ([Fig. 3](#fig-3-a-rise-in-research-productivity), [Fig. 4](#fig-4-a-rise-in-the-research-share)).
- **Capital amplifies ideas:** in the combined model $g_y^* = \tfrac{3}{2}\gamma\bar{n}$, and saving more lifts only the level ([Fig. 8](#fig-8-output-after-a-rise-in-the-investment-rate)).
- **Growth accounting** splits growth into capital, labor composition and the TFP residual; slowdowns are mostly TFP slowdowns ([Fig. 6](#fig-6-a-slowdown-in-us-economic-growth)).

## Model in code

The models of this chapter are ready to use in [pymacro102](https://quarcs-lab.github.io/pymacro102/), the Python library of this book. You do not
have to write their functions, and you do not have to read them. This chapter only calls them, and it says in a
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

### Type the two models

Python can read the Romer model almost as we write it on paper. The function [`pm.learn.romer`](https://quarcs-lab.github.io/pymacro102/reference/learn-romer.html)
takes the model as text: first the numbers of Islandia, and then the equations. A space means "times", `^` means "to the power of",
and `Δ` means "change". The command [`check`](https://quarcs-lab.github.io/pymacro102/reference/command-check.html) then compares your equations with the model of the book.

```python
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

**Saved notebook output**

```text
✓ y = 1.36. Your equation is right, also with other numbers.
✓ ΔA = 0.1. Your equation is right, also with other numbers.
✓ ΔN = 0.05. Your equation is right, also with other numbers.
```

The command [`steps`](https://quarcs-lab.github.io/pymacro102/reference/command-steps.html) puts the numbers into your equations, one line for each. The stock of ideas
grows from 2 by 0.1, which is 5 percent, as fast as the population. So Islandia is on its balanced growth path.

```python
islandia.steps()
```

**Saved notebook output**

```text
y = A^γ × (1 − l) = 2^0.6 × (1 − 0.1) = 1.36   # equation (2): output per person
ΔA = z l N = 1 × 0.1 × 1 = 0.1                 # new ideas: each researcher finds z of them
ΔN = n N = 0.05 × 1 = 0.05                     # new people
```

Now capital comes back. The function [`pm.learn.solow_romer`](https://quarcs-lab.github.io/pymacro102/reference/learn-solow_romer.html) takes the combined model in
the same way. Production gets capital, and the equation for `ΔK` is the one of the Solow model. The two equations for ideas and
people do not change. The numbers are those of Fig. 8.

```python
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

**Saved notebook output**

```text
✓ Y = 2.36. Your equation is right, also with other numbers.
✓ ΔK = 0.0888. Your equation is right, also with other numbers.
✓ ΔA = 0.1. Your equation is right, also with other numbers.
✓ ΔN = 0.03. Your equation is right, also with other numbers.
```

**Your turn.** In the Romer model, write `y = (A / N)^gamma (1 - l)`, as if ideas were shared out like tools, and run the
cell again. What does `check` tell you? Explain in one sentence why the whole stock of ideas counts.

### The models in one line

You do not need to type the equations every time. The function [`pm.romer`](https://quarcs-lab.github.io/pymacro102/reference/romer.html) opens the Romer model in one
line, with the values of Islandia. Without a start for the stock of ideas, the economy begins on its balanced growth path. The command
[`table`](https://quarcs-lab.github.io/pymacro102/reference/command-table.html) shows all its numbers, with equations (3), (4) and (5) at the end.

```python
pm.romer().table()
```

**Saved notebook output**

Table: Islandia

| Symbol | Meaning | Value |
| --- | --- | --- |
| z | research productivity | 1 |
| l | research share | 0.1 |
| γ | importance of ideas | 0.6 |
| n | population growth rate | 0.05 |
| N | population | 1 |
| A | stock of ideas | 2 |
| L\_a | researchers | 0.1 |
| L\_y | workers who produce output | 0.9 |
| Y | output | 1.36 |
| y | output per person | 1.36 |
| ΔA | new ideas in one year | 0.1 |
| ΔN | new people in one year | 0.05 |
| g\_A | growth rate of ideas | 0.05 |
| g\_y | growth rate of output per person until the next year | 0.0297 |
| A\* | stock of ideas on the balanced growth path | 2 |
| y\* | output per person on the balanced growth path | 1.36 |
| g\_y\* | growth rate on the balanced growth path | 0.03 |

To change a parameter, write it in the parentheses, such as `pm.romer(gamma=0.7)`. To take a single number, write its
letter in square brackets, such as `pm.romer()["y*"]`. The function [`pm.solow_romer`](https://quarcs-lab.github.io/pymacro102/reference/solow_romer.html) opens the
combined model in the same way, with the values of Fig. 8.

### Checking the key results

The formulas came from algebra. Now we check them with numbers, one Key result at a time. First, equation (1):
doubling objects alone doubles output, but doubling objects and ideas together quadruples it. The last line
counts how many ideas a few words can hold: the number of paragraphs of 100 words that 20,000 words allow.

```python
for K, L, A in [(1, 1, 1), (2, 2, 1), (2, 2, 2), (3, 3, 3)]:
    print(f"K = {K}, L = {L}, A = {A}:   Y = {A * K ** (1 / 3) * L ** (2 / 3):.2f}")
print(f"Possible idea paragraphs: 10 to the power {100 * np.log10(20000):.1f}")
```

**Saved notebook output**

```text
K = 1, L = 1, A = 1:   Y = 1.00
K = 2, L = 2, A = 1:   Y = 2.00
K = 2, L = 2, A = 2:   Y = 4.00
K = 3, L = 3, A = 3:   Y = 9.00
Possible idea paragraphs: 10 to the power 430.1
```

**Check 1: the fixed cost.** With $\bar{F} = 2{,}500$ million dollars and $c = \$10$ a dose, output per dollar
should rise with spending, and the break-even price should be $c + \bar{F}/Y$. The function
[`pm.fixed_cost`](https://quarcs-lab.github.io/pymacro102/reference/fixed_cost.html) is production with a fixed cost, $Y = b\,(X - \bar{F})$. Here `b` is the
output for each dollar after the fixed cost is paid, $1/c = 0.1$ doses. `Y` is output, `AP` is the average product $Y/X$, and `profit` is the
revenue at the price `p` minus all the spending.

```python
for X in (3600, 7200):                                       # spending, in millions of dollars
    firm = pm.fixed_cost(F=2500, b=0.1, X=X, p=10)           # a price equal to the marginal cost
    print(f"X = {X}: {firm['Y']:.0f} million doses, {1000 * firm['AP']:.1f} million per billion dollars, "
          f"profit at p = c: {firm['profit']:.0f} million")
print(f"Break-even price at X = 7200: {10 + 2500 / firm['Y']:.2f} dollars a dose")
```

**Saved notebook output**

```text
X = 3600: 110 million doses, 30.6 million per billion dollars, profit at p = c: -2500 million
X = 7200: 470 million doses, 65.3 million per billion dollars, profit at p = c: -2500 million
Break-even price at X = 7200: 15.32 dollars a dose
```

**Check 2: the long-run growth rate.** With yearly steps, output per person on the BGP grows by the factor
$(1+\bar{n})^{\gamma}$ each year, very close to $1 + \gamma\bar{n}$ from equation (5). It should be the same in
the first year and in the last one. The command [`simulate`](https://quarcs-lab.github.io/pymacro102/reference/command-simulate.html) applies the equations of the
model one year at a time.

```python
y = pm.romer(gamma=0.7, n=0.05).simulate(years=75).data.y
print(f"Simulated growth of y: {100 * (y[1] / y[0] - 1):.2f}% in the first year, {100 * (y[75] / y[74] - 1):.2f}% in the last year")
print(f"Exact factor (1 + n)^gamma: {100 * (1.05 ** 0.7 - 1):.2f}%,  equation (5), gamma * n: {100 * 0.7 * 0.05:.2f}%")
```

**Saved notebook output**

```text
Simulated growth of y: 3.47% in the first year, 3.47% in the last year
Exact factor (1 + n)^gamma: 3.47%,  equation (5), gamma * n: 3.50%
```

Equation (5) also gives the two cases of the textbook. Growth is 2 percent with $\gamma = 2$ and $\bar{n} = 1$ percent, and
it is 2 percent again with $\gamma = 1/2$ and $\bar{n} = 4$ percent.

**Check 3: transition dynamics and level effects.** After $\bar{z}$ rises from 1 to 8, equation (6)
predicts growth of $(1 + 0.05\times8)^{0.6} - 1$ in the first year, and equation (4) a new BGP $8^{0.6}$ times
the old one. After $\bar{\ell}$ rises from 0.03 to 0.35, equation (2) predicts an impact factor $0.65/0.97$. The command
[`change`](https://quarcs-lab.github.io/pymacro102/reference/command-change.html) runs these experiments. Islandia starts on its old BGP, and the parameter changes in
year 0. The letter `g_y` is the growth rate of output per person until the next year.

```python
before, after = pm.romer(), pm.romer().change(z=8)
print(f"Rise in z, first-year growth: {after['g_y']:.2%} (simulated), {1.4 ** 0.6 - 1:.2%} (equation 6)")
print(f"Rise in z, new BGP / old:     {after['y*'] / before['y*']:.3f} (model), {8 ** 0.6:.3f} (equation 4)")
before, after = pm.romer(l=0.03), pm.romer(l=0.03).change(l=0.35)
formula = (0.65 * 0.35 ** 0.6) / (0.97 * 0.03 ** 0.6)                            # equation (4)
print(f"Rise in l, impact in year 0:  {after['y'] / before['y']:.3f} (model), {0.65 / 0.97:.3f} (equation 2)")
print(f"Rise in l, new BGP / old:     {after['y*'] / before['y*']:.3f} (model), {formula:.3f} (equation 4)")
```

**Saved notebook output**

```text
Rise in z, first-year growth: 22.37% (simulated), 22.37% (equation 6)
Rise in z, new BGP / old:     3.482 (model), 3.482 (equation 4)
Rise in l, impact in year 0:  0.670 (model), 0.670 (equation 2)
Rise in l, new BGP / old:     2.926 (model), 2.926 (equation 4)
```

**Check 4: the elasticities and the best research share.** Raise $\bar{z}$ by 1 percent and the BGP level should
rise by about $\gamma = 0.6$ percent. The research-share part of equation (4), $(1-\bar{\ell})\bar{\ell}^{\gamma}$,
should peak at $\bar{\ell} = \gamma/(1+\gamma) = 0.375$. We try 981 shares, from 0.01 to 0.99, and take the best one.

```python
print(f"1% higher z: BGP level changes by {100 * (pm.romer(z=1.01)['y*'] / pm.romer()['y*'] - 1):+.3f}%")
shares = np.linspace(0.01, 0.99, 981)
level = (1 - shares) * shares ** 0.6
print(f"Best research share: {shares[level.argmax()]:.3f}   (formula: {0.6 / 1.6:.3f})")
```

**Saved notebook output**

```text
1% higher z: BGP level changes by +0.599%
Best research share: 0.375   (formula: 0.375)
```

**Check 5: the combined model converges to its BGP.** We start with ideas on their BGP but with very little
capital, apply the six equations for 300 years, and compare with equations (7), (8) and (9). The values are
those of Fig. 8. In the table, `y*` is the level of equation (9) and `KY` is the capital-output ratio.

```python
pm.solow_romer(K0=0.01).simulate(years=300).table("y", "y*", "KY", "g_y", every=50)
```

**Saved notebook output**

Table: Islandia, 300 years

| Year | y (output per person) | y\* (output per person on the balanced growth path) | KY (capital-output ratio) | g\_y (growth rate of output per person until the next year) |
| --- | --- | --- | --- | --- |
| 0 | 0.45 | 2.36 | 0.022 | 0.491 |
| 50 | 9.95 | 10.34 | 0.572 | 0.032 |
| 100 | 45.20 | 45.33 | 0.615 | 0.030 |
| 150 | 198.67 | 198.71 | 0.618 | 0.030 |
| 200 | 871.10 | 871.12 | 0.618 | 0.030 |
| 250 | 3,818.89 | 3,818.90 | 0.618 | 0.030 |
| 300 | 16,741.69 | 16,741.69 | 0.618 | 0.030 |

The table shows one year of 50. With every=1, it shows all of them.

After 50 years output per person is 4 percent below its BGP, and after 300 years the two are equal. The capital-output ratio reaches
$0.05/0.0809 \approx 0.618$, as in equation (8), and growth settles at the 3 percent of equation (7).

**Check 6: the first year after a rise in the investment rate.** Start on the BGP with $\bar{s} = 0.05$ and raise it
to 0.6. The transition formula for $g_{Kt}$ predicts about 95 percent growth of capital.

```python
before, after = pm.solow_romer(), pm.solow_romer().change(s=0.6)
print(f"K/Y before the change: {before['KY']:.4f}   (equation 8: {0.05 / (0.0609 + 0.02):.4f})")
print(f"Growth of K: {after['ΔK'] / after['K']:.1%} (simulated), {0.0809 * 12 - 0.02:.1%} (formula)")
print(f"Growth of y: {after['g_y']:.1%}")
print(f"Long-run level effect: {after['y*'] / before['y*']:.2f}   (equation 9: {(0.6 / 0.05) ** 0.5:.2f})")
```

**Saved notebook output**

```text
K/Y before the change: 0.6180   (equation 8: 0.6180)
Growth of K: 95.1% (simulated), 95.1% (formula)
Growth of y: 26.2%
Long-run level effect: 3.46   (equation 9: 3.46)
```

**Check 7: growth accounting.** Plug the worked example into equation (10) and confirm that the contributions add
up. Then check the BGP claim: with $\gamma = 1$, capital per hour accounts for one third of growth.

```python
output_per_hour, capital_per_hour, composition = 2.0, 2.4, 0.2                   # percent a year
tfp = output_per_hour - capital_per_hour / 3 - composition                       # the residual
print(f"TFP growth: {tfp:.1f} points, {tfp / output_per_hour:.0%} of growth")
print(f"Sum of the three contributions: {capital_per_hour / 3 + composition + tfp:.1f}% = output per hour")

g_y = 1.5 * 1.0                                 # equation (7) with gamma = 1 and TFP growth of 1 percent
print(f"BGP: output per hour {g_y:.1f}%, credited to capital {g_y / 3:.1f}, residual {g_y - g_y / 3:.1f} = TFP growth")
```

**Saved notebook output**

```text
TFP growth: 1.0 points, 50% of growth
Sum of the three contributions: 2.0% = output per hour
BGP: output per hour 1.5%, credited to capital 0.5, residual 1.0 = TFP growth
```

## Why ideas are different

Ideas cost a lot to discover and almost nothing to copy. A simple example with a new antibiotic shows how that fixed cost creates increasing returns.

### Fig. 1: A fixed cost leads to increasing returns

**Goal.** See why a fixed cost of research turns a constant-returns technology into one with
increasing returns.

Once a new antibiotic has been invented, making it is ordinary production: each \$10 buys one
dose, so $Y = X/10$ when $X$ dollars are spent. Doubling spending doubles the doses, and the
**average product** $Y/X$ is constant. But first someone must pay the research cost
$\bar{F} = \$2.5$ billion. Including it, $Y = (X-\bar{F})/10$ for $X > \bar{F}$, and

$$\frac{Y}{X} = \frac{1}{10}\left(1 - \frac{\bar{F}}{X}\right),$$

which **rises** with the scale of production $X$.

In the chart, $X$ is in billions of dollars and $Y$ in millions of doses, so $Y = 100\,(X - \bar{F})$.

The command [`plot`](https://quarcs-lab.github.io/pymacro102/reference/command-plot.html) draws output against spending. In the code, `b` is the
100 of this equation. The slopes of the two dotted lines are the
average product at half of the spending and at all of it. Move the sliders and watch the two slopes.

```python
pm.fixed_cost(F=2.5, b=100, X=7.2).plot()
```

![Output with a fixed cost of 2.5: twice the input, 7.2 and not 3.6, gives 4.27 times the output, so there are increasing returns.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig01-increasing-returns-with-a-fixed-cost.webp)

Static view: Output with a fixed cost. An input of 3.6 gives an output of 110. Twice the input, 7.2, gives an output of 470, which is 4.27 times as much. Output for each unit of input rises from 30.56 to 65.28, so there are increasing returns to scale. Move F to zero. How many times as large is output then, with twice the input? Horizontal axis: Input, X. Vertical axis: Output, Y. The slopes of the two dotted lines are the average products at X/2 and at X. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#fig.-1-a-fixed-cost-leads-to-increasing-returns) has live sliders for F (fixed cost, the input before the first unit of output), b (output for each unit of input above the fixed cost), and X (input, all the spending of the firm).

**Source.** Adapted from Fig. 6.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The first \$2.5 billion produce nothing. Doubling the input from 3.6 to 7.2 billion
  multiplies output by more than four, and the dotted line to the larger scale is steeper: the
  average product rises with scale.
- Set $\bar{F} = 0$. Now output is a straight line through the origin, and doubling the input exactly doubles
  the doses. That is constant returns to scale. The increasing returns come only from the fixed cost.

#### Key numbers: pricing at marginal cost

If the firm had to sell each dose at its marginal cost of \$10, the revenue would just cover the
production cost of the doses, and nothing would be left to pay for the research.

```python
doses = pm.fixed_cost(F=2.5, b=100, X=5)["Y"]           # 2.5 billion on research, and 2.5 billion on production
revenue = doses * 10 / 1000                             # billions of dollars, at a price of $10 a dose
print(f"Spending 5 billion gives {doses:.0f} million doses")
print(f"Revenue at marginal cost: {revenue:.1f} billion; profit: {revenue - 5:.1f} billion")
```

**Saved notebook output**

```text
Spending 5 billion gives 250 million doses
Revenue at marginal cost: 2.5 billion; profit: -2.5 billion
```

The firm loses exactly the research cost. This is why new ideas need a gap between price and marginal
cost (from patents, for example), or another way of paying for research, such as public funding or prizes.

**Your turn.** At what price per dose would the firm in the cell above just break even? Compute it in the
empty cell below. Then keep $X = 7.2$ in the graph and set $\bar{F}$ to 1.0 and then to 3.5. How does the output gain
from twice the input, in the sentence above the graph, change, and why?

**Hint**

The firm breaks even when the price times the number of doses equals the total spending of 5 billion.
For the second part, the gain is $(7.2-\bar{F})/(3.6-\bar{F})$: the closer the smaller scale is to the fixed
cost, the less output it produces.

## The Romer model: growth from ideas

We first draw the balanced growth path of the Romer model and then run two experiments: more productive researchers and more of them.

**Explore the long record.** Open the [GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html#c=USA&y=1800-2031&p=gdppc) to see the steady growth of US real GDP per capita since 1800 (a nearly straight line on a ratio scale), or any other country.

### Fig. 2: The balanced growth path in the Romer model

**Goal.** See that the Romer model produces **sustained** growth in output per person, at the rate
$g_y^* = \gamma\bar{n}$.

More people means more researchers, and more researchers find more ideas. Because ideas are nonrival,
every new idea raises the income of *everyone*. So as long as the population grows, output per person
grows too, at a constant rate.

On a **ratio scale** a variable that grows at a constant rate is a straight line, and the slope of the
line is the growth rate. The graph starts on this scale, and you can switch it off under the graph.

```python
pm.romer(gamma=0.7).plot()
```

![Output per person in the Romer model on a ratio scale: a straight line, so growth is constant.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig02-balanced-growth-path-in-the-romer-model.webp)

Static view: Output per person in Islandia. From year 0 to year 1, output per person grows by 3.47 percent. On the balanced growth path, it grows by 3.47 percent a year (γ n = 3.5 percent is the approximation for small rates). Move z, and then n. Which one changes the level of the path, and which one changes its slope? Horizontal axis: Year. Vertical axis: Output per person, y (ratio scale). The economy is on its balanced growth path. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#fig.-2-the-balanced-growth-path-in-the-romer-model) has live sliders for z (research productivity), l (research share), gamma (importance of ideas), n (population growth rate), and A0 (stock of ideas in year 0) and a switch to a ratio scale.

**Source.** Adapted from Fig. 6.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- On the ratio scale the path is a straight line: output per person grows at the same rate every year.
  With $\gamma = 0.7$ and $\bar{n} = 0.05$ it grows about 3.5 percent a year, and after 75 years it is almost 13 times
  its level in year 0.
- Switch off the ratio scale: the same path now curves upward, because a constant *percentage*
  growth adds more and more *dollars* each year.
- Growth rises with both $\gamma$ (how important ideas are) and $\bar{n}$ (how fast the number of
  researchers grows). With $\bar{n} = 0$ there would be no long-run growth at all.

**Your turn.** The United States has grown at about 2 percent a year for more than 150 years. Find two
combinations of $\gamma$ and $\bar{n}$ on the sliders that give a growth rate of about 2 percent.

**Hint**

You need $\gamma \times \bar{n} \approx 0.02$. Try $\bar{n} = 0.04$ first, then $\bar{n} = 0.025$.

### Fig. 3: A rise in research productivity

**Goal.** Run the first experiment: in year 0, research productivity $\bar{z}$ rises permanently, for
example because artificial intelligence makes it easier to find new ideas.

**Step 1: the long run.** The growth rate $g_y^* = \gamma\bar{n}$ does not depend on $\bar{z}$, so long-run
growth is unchanged. But the BGP level in equation (4) is proportional to $\bar{z}^{\gamma}$, so the new BGP
is higher by the factor $(\bar{z}'/\bar{z})^{\gamma}$: a **level effect**.

**Step 2: the transition.** In year 0 the stock of ideas has not changed yet, so the economy is
suddenly *below* its new BGP. By the **principle of transition dynamics**, it grows fast at first,
and then more and more slowly as it gets close to the new path.

In the graph, the solid line is output per person, and the dashed line is the economy without the change, which stays on the
old BGP. The dotted line is the new BGP. Press **Step by step** under the graph to follow the experiment one step at a time.

```python
pm.romer().change(z=8).plot()
```

![Research productivity rises from 1 to 8: output grows fast at first and then follows a higher path that is parallel to the old one.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig03-rise-in-research-productivity.webp)

Static view: Output per person in Islandia. From year 0 to year 1, output per person grows by 22.37 percent. On the balanced growth path, it grows by 2.97 percent a year (γ n = 3 percent is the approximation for small rates). With z = 8 instead of 1, output per person after 75 years is 42.1, and not 12.26. Horizontal axis: Year. Vertical axis: Output per person, y (ratio scale). A dotted line shows the balanced growth path. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#fig.-3-a-rise-in-research-productivity) has live sliders for z (research productivity), l (research share), gamma (importance of ideas), n (population growth rate), and A0 (stock of ideas in year 0) and a switch to a ratio scale.

**Source.** Adapted from Fig. 6.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- With $\gamma = 0.6$, an eightfold rise in $\bar{z}$ lifts the BGP by $8^{0.6} \approx 3.48$. Output per person
  jumps onto a steep path: growth is about 22 percent in the first year, then it falls back toward the old
  3 percent as the economy approaches the new BGP.
- The change has a permanent effect on the **level** of income but not on its long-run **growth rate**.
- Move $\bar{z}$ below 1, for example to 0.6: research becomes less productive, growth slows for a while, and the economy
  settles on a lower BGP.

**Your turn.** Suppose research productivity falls by 10 percent. Draw it in the empty cell below with
`pm.romer().change(z=0.9).plot()`. By what percentage is the new BGP below the old one?

**Hint**

Divide `pm.romer(z=0.9)["y*"]` by `pm.romer()["y*"]`, and compare the result with $0.9^{0.6}$.

### Fig. 4: A rise in the research share

**Goal.** Run the second experiment: in year 0 the economy permanently puts a larger share
$\bar{\ell}$ of its people into research.

**Step 1: the long run.** Again $g_y^* = \gamma\bar{n}$ does not change. The BGP level, equation (4), can be
written $y_t^* = (1-\bar{\ell})\,\bar{\ell}^{\gamma}\,(\bar{z}N_t/\bar{n})^{\gamma}$, so $\bar{\ell}$ enters twice:
more researchers mean more ideas ($\bar{\ell}^{\gamma}$), but fewer workers making goods ($1-\bar{\ell}$).
For a research share that is not too large, the first effect wins and the new BGP is higher.

**Step 2: the transition.** In year 0 the stock of ideas is still the same, but fewer people produce
goods. So output per person **falls** on impact. After that, the economy is far below its new BGP
and grows fast to catch up.

```python
pm.romer(l=0.03).change(l=0.35).plot()
```

![The share of researchers rises from 0.03 to 0.35: output per person is lower at the very start and much higher later.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig04-rise-in-the-research-share.webp)

Static view: Output per person in Islandia. From year 0 to year 1, output per person grows by 31.75 percent. On the balanced growth path, it grows by 2.97 percent a year (γ n = 3 percent is the approximation for small rates). With l = 0.35 instead of 0.03, output per person after 75 years is 18.5, and not 6.41. Horizontal axis: Year. Vertical axis: Output per person, y (ratio scale). A dotted line shows the balanced growth path. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#fig.-4-a-rise-in-the-research-share) has live sliders for z (research productivity), l (research share), gamma (importance of ideas), n (population growth rate), and A0 (stock of ideas in year 0) and a switch to a ratio scale.

**Source.** Adapted from Fig. 6.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- When $\bar{\ell}$ rises from 0.03 to 0.35, output per person first falls by 33 percent: many workers have
  left goods production, and their new ideas have not arrived yet.
- Then output grows very fast, and in the long run the new BGP is about 2.9 times the old one.
- Move the research share to 0.65 or 0.75. The impact drop is deeper and the level effect *smaller*: too many
  researchers leave too few workers to use the ideas.

#### Key numbers: the best research share

The level effect $\dfrac{(1-\bar{\ell}')\,\bar{\ell}'^{\,\gamma}}{(1-\bar{\ell})\,\bar{\ell}^{\gamma}}$ is
**hump shaped** in the new share $\bar{\ell}'$. The table computes it for several shares, starting
from $\bar{\ell} = 0.03$ with $\gamma = 0.6$. When a parameter of `table` is a list, the table has one row for each value.

```python
levels = pm.romer(l=0.03).table("y*", l=[0.03, 0.10, 0.20, 0.30, 0.35, 0.40, 0.50, 0.65, 0.80]).data
(levels / levels.loc[0.03]).round(2)
```

**Saved notebook output**

| l | y\* |
| --- | --- |
| 0.03 | 1.00 |
| 0.10 | 1.91 |
| 0.20 | 2.57 |
| 0.30 | 2.87 |
| 0.35 | 2.93 |
| 0.40 | 2.93 |
| 0.50 | 2.79 |
| 0.65 | 2.28 |
| 0.80 | 1.48 |

The level effect is largest at $\bar{\ell}' = \gamma/(1+\gamma) = 0.375$. To see the whole hump, draw `pm.romer(l=0.03).plot("research share")`.

**Your turn.** Suppose that, with $\gamma = 2/3$, the research share falls from
0.10 to 0.05. Use `pm.romer` with `gamma=2/3` to find how much poorer the economy is on its new BGP.

**Hint**

Compute `pm.romer(l=0.05, gamma=2/3)["y*"] / pm.romer(l=0.10, gamma=2/3)["y*"]`. A result below 1 means a lower BGP.

## Ideas and growth in the data

Two long time series put the theory to work: a century of commodity prices, and the growth rate of U.S. GDP per person decade by decade.

**Explore any country.** Open the [PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html#c=USA,JPN,DEU,GBR&b=LEV&p=tfp) to follow TFP over time in the United States, Japan, Germany and the United Kingdom, or any other country.

### Fig. 5: The real price of industrial commodities

**Goal.** Ask whether a growing world economy must run out of natural resources, using a century of
commodity prices.

The world's supply of aluminum, coal or copper is finite, and in the twentieth century the demand for
them rose enormously. Simple supply and demand would predict rising prices. The Romer model suggests
another possibility: new ideas, such as new ways to find, extract and use resources, can expand
supply faster than demand.

The function [`pm.facts.commodity_prices`](https://quarcs-lab.github.io/pymacro102/facts/commodity_prices.html) draws real prices since 1900. Without a name, it
shows an index of six industrial commodities: aluminum, coal, copper, lead, iron ore and zinc. Each price is divided by the U.S.
consumer price index and set to 100 in 1900, and the index combines the six with equal weights. The years 2021–2025 were added from
a second source (World Bank prices). The textbook uses proprietary data, so our index differs somewhat in levels but has the same
ups and downs.

```python
pm.facts.commodity_prices().plot()
```

![The real price of industrial commodities from 1900 to 2025, with 1900 as 100: it is 58.9 in 2025, after large ups and downs.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig05-real-price-of-industrial-commodities.webp)

Static view: Real price of industrial commodities in the world market. The world market: from 100 in 1900 to 58.9 in 2025. The largest number is 124.1 in 1916 and the smallest number is 30.1 in 2002. The numbers are an index, with 1900 = 100. This index is the geometric mean of six metals and fuels: aluminum, coal, copper, lead, iron ore, and zinc. A real price is the price in dollars, divided by the consumer prices of the United States. Did commodities become scarce and expensive, or did new ideas make them cheaper? Horizontal axis: Year. Vertical axis: 1900 = 100. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#fig.-5-the-real-price-of-industrial-commodities) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: Jacks (2019), ["From Boom to Bust: A Typology of Real Commodity Prices in the Long Run"](https://doi.org/10.1007/s11698-018-0173-5), *Cliometrica* 13(2), data file "Real commodity prices, 1850–2020" ([archived copy of the author's data page](https://web.archive.org/web/20221007161341/http://www.sfu.ca/~djacks/data/boombust/)), for 1900–2020; extended to 2025 with the [World Bank, Commodity Price Data (The Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets), deflated by the [U.S. Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers (`CPIAUCSL`), via FRED](https://fred.stlouisfed.org/series/CPIAUCSL). The textbook's figure uses proprietary Global Financial Data, so our index is built from these open sources instead.
Prepared file: [`data/ch06/fig6-5.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/fig6-5.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/README.md)).
Chart: inspired by Fig. 6.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Hover over the line. Apart from the World War I spike, prices fell for most of the century, with a
  trough in 2002.
- After 2002 prices rose steeply, which the textbook links to the fast growth of China and India.
  The latest years have fallen back again.

#### Key numbers: the fall and the rise

The `.data` of a figure is the table behind it, with one row for each year.

```python
index = pm.facts.commodity_prices().data["the world market"]
print(f"Peak during World War I, 1916: {index[1916]:.1f}")
print(f"Lowest value, {index.idxmin()}: {index.min():.1f}")
print(f"Fall from 1900 to 2000: factor {index[1900] / index[2000]:.1f} (textbook: almost 5)")
print(f"Rise from 2000 to 2011: factor {index[2011] / index[2000]:.2f}")
print(f"Latest year, 2025: {index[2025]:.1f}")
```

**Saved notebook output**

```text
Peak during World War I, 1916: 124.1
Lowest value, 2002: 30.1
Fall from 1900 to 2000: factor 2.9 (textbook: almost 5)
Rise from 2000 to 2011: factor 2.43
Latest year, 2025: 58.9
```

With our data, prices fell by a factor of about 3 between 1900 and 2000, rather than the textbook's
"almost five", but the main point stands: during a century of massive industrialization, the real
price of these raw materials fell rather than rose.

#### Inside the index: six commodities

How was the index built? A simple average of the six prices is not a good choice: one commodity
whose price shoots up would dominate it. The index here is a **geometric mean**: the average of the
*logarithms* of the prices, turned back into a price with `np.exp`. Let us check that this rebuilds
the index, and compare it with a simple (arithmetic) mean.

```python
six = ["aluminum", "coal", "copper", "lead", "iron ore", "zinc"]
prices = pm.facts.commodity_prices(six).data
means = pd.DataFrame({"index": index, "geometric mean": np.exp(np.log(prices).mean(axis=1)), "arithmetic mean": prices.mean(axis=1)})
means.loc[[1900, 1950, 2000, 2022, 2025]].round(1)
```

**Saved notebook output**

| year | index | geometric mean | arithmetic mean |
| --- | --- | --- | --- |
| 1900 | 100.0 | 100.0 | 100.0 |
| 1950 | 68.0 | 68.0 | 83.4 |
| 2000 | 34.5 | 34.5 | 46.3 |
| 2022 | 83.8 | 83.8 | 190.8 |
| 2025 | 58.9 | 58.9 | 85.9 |

The geometric mean reproduces the index exactly. The arithmetic mean is much higher in 2022 because of
a single commodity. The chart below shows which one. It uses a ratio scale (`form="log"`), because the six prices
differ a lot.

```python
pm.facts.commodity_prices(["industrial commodities", *six], form="log").plot()
```

![The index and its six commodities on a ratio scale: aluminum falls to 8, and coal is the only one that is above 100 in 2025.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig05-b-six-commodities-and-their-index.webp)

Static view: Real prices of industrial commodities, aluminum, coal, copper, lead, iron ore, and zinc in the world market. The world market, 1900 to 2025. Real price of industrial commodities: from 100 in 1900 to 58.9 in 2025. Real price of aluminum: from 100 in 1900 to 8 in 2025. Real price of coal: from 100 in 1900 to 226.8 in 2025. Real price of copper: from 100 in 1900 to 72.8 in 2025. Real price of lead: from 100 in 1900 to 53.2 in 2025. Real price of iron ore: from 100 in 1900 to 73.6 in 2025. The numbers are an index, with 1900 = 100. This index is the geometric mean of six metals and fuels: aluminum, coal, copper, lead, iron ore, and zinc. A real price is the price in dollars, divided by the consumer prices of the United States. Did commodities become scarce and expensive, or did new ideas make them cheaper? Horizontal axis: Year. Vertical axis: 1900 = 100, ratio scale. Lines: Real price of industrial commodities, Real price of aluminum, Real price of coal, Real price of copper, Real price of lead, Real price of iron ore, and Real price of zinc. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#inside-the-index-six-commodities) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: Jacks (2019), ["From Boom to Bust: A Typology of Real Commodity Prices in the Long Run"](https://doi.org/10.1007/s11698-018-0173-5), *Cliometrica* 13(2), data file "Real commodity prices, 1850–2020" ([archived copy of the author's data page](https://web.archive.org/web/20221007161341/http://www.sfu.ca/~djacks/data/boombust/)), for 1900–2020; extended to 2025 with the [World Bank, Commodity Price Data (The Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets), deflated by the [U.S. Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers (`CPIAUCSL`), via FRED](https://fred.stlouisfed.org/series/CPIAUCSL).
Prepared file: [`data/ch06/fig6-5.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/fig6-5.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/README.md)).
Chart: inspired by Fig. 6.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

The cell below lists the six real prices in 2022 and in 2025.

```python
prices.loc[[2022, 2025]].T.round(1)
```

**Saved notebook output**

| year | 2022 | 2025 |
| --- | --- | --- |
| Real price of aluminum | 9.0 | 8.0 |
| Real price of coal | 794.1 | 226.8 |
| Real price of copper | 71.0 | 72.8 |
| Real price of lead | 64.2 | 53.2 |
| Real price of iron ore | 98.0 | 73.6 |
| Real price of zinc | 108.5 | 81.2 |

**What to notice.**

- Aluminum is the big winner: in 2025 its real price was 8 percent of its 1900 level. Better ways of
  producing it, and cheaper electricity, turned it into an everyday material.
- Coal is the only one of the six that cost more in 2025 than in 1900. Its price jumped in 2022, during
  the energy crisis that followed Russia's invasion of Ukraine, and that single jump lifts the
  arithmetic mean far above the geometric one.

#### Beyond the six: 40 commodities

The textbook picks six industrial commodities. Our source, Jacks (2019), covers 40: metals, energy,
grains, "softs" such as coffee and cotton, animal products and minerals. The same function draws any of them. Write their names in the
list. When it does not know a name, such as `"bananas"`, its answer lists all 40.

```python
pm.facts.commodity_prices(["rubber", "aluminum", "copper", "tin", "petroleum", "gold"], form="log").plot()
```

![The real prices of six other commodities on a ratio scale: rubber and aluminum become much cheaper, and petroleum, gold, and tin more expensive.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig05-c-rubber-aluminum-copper-tin-petroleum-gold.webp)

Static view: Real prices of rubber, aluminum, copper, tin, petroleum, and gold in the world market. The world market, 1900 to 2025. Real price of rubber: from 100 in 1900 to 4.6 in 2025. Real price of aluminum: from 100 in 1900 to 8 in 2025. Real price of copper: from 100 in 1900 to 72.8 in 2025. Real price of tin: from 100 in 1900 to 145.3 in 2025. Real price of petroleum: from 100 in 1900 to 296.5 in 2025. Real price of gold: from 100 in 1900 to 421 in 2025. The numbers are an index, with 1900 = 100. A real price is the price in dollars, divided by the consumer prices of the United States. Did commodities become scarce and expensive, or did new ideas make them cheaper? Horizontal axis: Year. Vertical axis: 1900 = 100, ratio scale. Lines: Real price of rubber, Real price of aluminum, Real price of copper, Real price of tin, Real price of petroleum, and Real price of gold. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#beyond-the-six-40-commodities) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: Jacks (2019), ["From Boom to Bust: A Typology of Real Commodity Prices in the Long Run"](https://doi.org/10.1007/s11698-018-0173-5), *Cliometrica* 13(2), data file "Real commodity prices, 1850–2020" ([archived copy of the author's data page](https://web.archive.org/web/20221007161341/http://www.sfu.ca/~djacks/data/boombust/)), for 1900–2020; extended to 2025 with the [World Bank, Commodity Price Data (The Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets), deflated by the [U.S. Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers (`CPIAUCSL`), via FRED](https://fred.stlouisfed.org/series/CPIAUCSL); the World Bank extension covers 30 of the 40 commodities.
Prepared file: [`data/ch06/commodity_prices.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/commodity_prices.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/README.md)).
Chart: inspired by Fig. 6.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

For the numbers behind the notes below we need all 40 prices at once, so we read the file itself. It has one row per commodity and
year, and `group` is the group of the commodity. Ten commodities
(hides, pork, rye, chromium, manganese, steel, bauxite, sulfur, cottonseed and wool) have no matching World
Bank price, so they stop in 2020. **Always check where each series ends before you compare "latest" values.** The cell computes the
change of four metal prices from 1980 to 1990, and the commodities that cost more in their latest year than in 1900.

```python
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch06/"     # the data files of this chapter
commodities = pd.read_csv(DATA_URL + "commodity_prices.csv")
table = commodities.pivot(index="year", columns="commodity", values="real_price_1900_100")  # one column for each commodity
print((100 * (table.loc[1990] / table.loc[1980] - 1))[["Chromium", "Copper", "Nickel", "Tin"]].round(1))

latest = table.ffill().loc[2025]                        # the last price of each commodity
print("Cheaper than in 1900:", (latest < 100).sum(), "of", len(latest))
print(latest[latest > 100].sort_values().round(1))
```

**Saved notebook output**

```text
commodity
Chromium   -11.9
Copper     -23.2
Nickel     -14.3
Tin        -77.1
dtype: float64
Cheaper than in 1900: 28 of 40
commodity
Coffee         103.7
Manganese      115.1
Natural gas    115.6
Lamb           128.1
Chromium       143.3
Tin            145.3
Silver         155.7
Platinum       192.3
Coal           226.8
Beef           231.9
Petroleum      296.5
Gold           421.0
Name: 2025, dtype: float64
```

**What to notice.**

- 28 of the 40 commodities cost less in real terms in their latest year than in 1900. Rubber (5 percent of
  its 1900 price) and aluminum (8 percent) fell the most.
- The exceptions are mostly energy and precious metals: oil, coal and natural gas, and gold, silver and
  platinum, together with beef, lamb, tin, chromium, manganese and coffee. Gold is more than four times as
  expensive as in 1900.
- In 1980 the economist Julian Simon bet the biologist Paul Ehrlich that the real prices of five metals
  would fall over the next ten years. Four of them are in the file, and all four fell between 1980 and
  1990: chromium by 12 percent, copper by 23, nickel by 14 and tin by 77 percent. Simon won the bet.

**Your turn.** Find the year in which the real price of copper was lowest, and its value in that year.

**Hint**

`pm.facts.commodity_prices("copper").data["the world market"]` gives the price of copper with years as labels. Then use
`.idxmin()` for the year and `.min()` for the value, as in the key-numbers cell above.

### Fig. 6: A slowdown in U.S. economic growth?

**Goal.** Look at how fast U.S. GDP per person has grown, decade by decade, since 1960.

A single year's growth jumps around with booms and recessions. To see the trend, the textbook averages
growth over the *preceding* ten years. In year $t$, with $y$ the real GDP per person,

$$\text{average growth} = 100 \times \frac{\ln y_t - \ln y_{t-10}}{10}\ \text{percent a year}.$$

The function [`pm.facts.income_per_person`](https://quarcs-lab.github.io/pymacro102/facts/income_per_person.html) draws income per person. With `form="growth"` and
`average=10`, each point is the growth of the ten years that end there. The gray areas are the U.S. recessions. The library uses the
compound growth rate, $(y_t/y_{t-10})^{1/10} - 1$. For the United States it differs from the formula above by at most 0.06 points,
and the difference is larger for countries that grew very fast.

```python
slowdown = pm.facts.income_per_person("United States", start=1960, form="growth", average=10)
slowdown.plot()
```

![The growth rate of income per person in the United States over the last ten years of each date: above 3 percent around 1970, and between 0.7 and 2 percent since 2009.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig06-growth-slowdown-in-the-united-states.webp)

Static view: Growth of income per person in the United States. The United States: from 1.8 percent to 1.8 percent, 1960 to 2025. The largest number is 3.4 percent in 1968 and the smallest number is 0.7 percent in 2016. Each number is the yearly rate of growth of the 10 years that end there. Gray areas are recessions. Income is measured as GDP per person. When did income fall, and when did it grow fast? Horizontal axis: Year. Vertical axis: Growth (percent a year). On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#fig.-6-a-slowdown-in-u.s.-economic-growth) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: [U.S. Bureau of Economic Analysis, Real Gross Domestic Product (`GDPCA`), via FRED](https://fred.stlouisfed.org/series/GDPCA) and [U.S. Bureau of Economic Analysis, Population (`B230RC0A052NBEA`), via FRED](https://fred.stlouisfed.org/series/B230RC0A052NBEA); recessions from the [NBER based Recession Indicators (`USREC`), via FRED](https://fred.stlouisfed.org/series/USREC), which follow the [NBER Business Cycle Dating Committee](https://www.nber.org/research/business-cycle-dating).
Prepared files: [`data/ch06/us_gdp_pc.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/us_gdp_pc.csv), [`data/ch06/recessions.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/recessions.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/README.md)).
Chart: inspired by Fig. 6.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- From 1960 to 2006 the 10-year average moved between about 1.2 and 3.4 percent, around a fairly
  stable mean of 2.2 percent. After the Great Recession of 2007–2009 it fell below 1 percent.
- The textbook's data end in 2018. With seven more years, the 10-year average has recovered to about
  1.8 percent, still below the pre-2007 mean.
- Write `average=5` or `average=20` in the code. Shorter windows (5 years) show more ups and downs; longer windows (20 years)
  smooth them away.

#### Key numbers: the slowdown and growth accounting (Table 6.2)

```python
ten = slowdown.data["United States"]
print(f"Mean 1960-2006: {ten.loc[1960:2006].mean():.2f}%   (range {ten.loc[1960:2006].min():.2f} to {ten.loc[1960:2006].max():.2f})")
print(f"Mean 2009-2018: {ten.loc[2009:2018].mean():.2f}%   (lowest: {ten.min():.2f} in {ten.idxmin()})")
print(f"1983: {ten[1983]:.2f}%   1985: {ten[1985]:.2f}%   (the quick rebound after 1982)")
print("2019-2025:", ten.loc[2019:2025].round(2).tolist())
```

**Saved notebook output**

```text
Mean 1960-2006: 2.21%   (range 1.25 to 3.41)
Mean 2009-2018: 0.87%   (lowest: 0.70 in 2016)
1983: 1.25%   1985: 2.46%   (the quick rebound after 1982)
2019-2025: [1.65, 1.21, 1.73, 1.77, 1.84, 1.87, 1.84]
```

What is behind the slowdown? **Growth accounting** splits the growth of output per hour into three parts,
using the production function $Y_t = A_tK_t^{1/3}L_{yt}^{2/3}$ (equation 10, derived in "Model overview"):

$$\underbrace{g_{Y}-g_{L}}_{\text{output per hour}} = \underbrace{\tfrac{1}{3}(g_{K}-g_{L})}_{\text{capital per hour}} + \underbrace{\tfrac{2}{3}(g_{L_y}-g_{L})}_{\text{labor composition}} + \underbrace{g_{A}}_{\text{TFP}}$$

The Bureau of Labor Statistics publishes an index for each of the four terms. The average growth of an
index between years $a$ and $b$ is $100 \times \ln(X_b/X_a)/(b-a)$.

```python
accounts = pd.read_csv(DATA_URL + "growth_accounting.csv").set_index("year")
accounts.columns = ["Output per hour, Y/L", "Contribution of K/L", "Labor composition", "Contribution of TFP, A"]
periods = [(1948, 2021), (1948, 1973), (1973, 1995), (1995, 2003), (2003, 2021), (2003, 2025)]
table62 = pd.DataFrame({f"{a}–{b}": 100 * np.log(accounts.loc[b] / accounts.loc[a]) / (b - a) for a, b in periods})
table62.round(1)
```

**Saved notebook output**

| Index | 1948–2021 | 1948–1973 | 1973–1995 | 1995–2003 | 2003–2021 | 2003–2025 |
| --- | --- | --- | --- | --- | --- | --- |
| Output per hour, Y/L | 2.4 | 3.3 | 1.5 | 3.2 | 1.9 | 1.8 |
| Contribution of K/L | 0.9 | 1.0 | 0.8 | 1.4 | 0.8 | 0.7 |
| Labor composition | 0.2 | 0.2 | 0.2 | 0.3 | 0.3 | 0.3 |
| Contribution of TFP, A | 1.3 | 2.1 | 0.5 | 1.5 | 0.8 | 0.8 |

In every period the last three rows add up to the first one, as equation (10) says. The textbook's Table 6.2 for comparison (the
last column of ours is new):

| | 1948–2021 | 1948–1973 | 1973–1995 | 1995–2003 | 2003–2021 |
|---|---|---|---|---|---|
| Output per hour, Y/L | 2.4 | 3.3 | 1.5 | 3.2 | 1.8 |
| Contribution of K/L | 0.9 | 1.0 | 0.8 | 1.4 | 0.8 |
| Labor composition | 0.2 | 0.2 | 0.2 | 0.3 | 0.3 |
| Contribution of TFP, A | 1.2 | 2.1 | 0.5 | 1.5 | 0.7 |

Only three cells differ, by 0.1 point each, because the BLS has revised its data since the book was
written: TFP growth over 1948–2021, and output per hour and TFP over 2003–2021. The productivity slowdown after 1973 and the new slowdown after 2003 are both
mostly slowdowns in **TFP growth**, the part that the Romer model attributes to new ideas.

#### Beyond the United States

Was the slowdown an American story? The Penn World Table (PWT) measures real GDP per person for 185
countries since 1950, in 2021 U.S. dollars. With `measure="Penn World Table"`, the same function draws any of them. Write their names in
the list.

Many series start later than 1950: in 1960, 1970, or 1990 for the former Soviet and Yugoslav republics. So
a country's 10-year average appears only ten years after its data start. For the United States, the PWT
growth rates differ from the BEA numbers above by at most 0.2 points.

```python
pm.facts.income_per_person(["United States", "China", "India"], measure="Penn World Table",
                           start=1960, form="growth", average=10).plot()
```

![The same growth rates for the United States, China, and India: China reaches 10 percent around 2011, and India about 5 percent.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig06-b-growth-united-states-china-india.webp)

Static view: Growth of income per person. 3 countries, 1960 to 2023. The United States: from 1.8 percent to 1.7 percent. China: from 1.4 percent to 5.6 percent, 1962 to 2023. India: from 1.9 percent to 4.8 percent. Each number is the yearly rate of growth of the 10 years that end there. Income is measured as GDP per person. Growth comes from real GDP at national prices, which follow one country over the years. Levels have international prices, which compare countries, so their rise can differ from this growth. Which countries came closer to each other, and when? Horizontal axis: Year. Vertical axis: Growth (percent a year). Lines: United States, China, and India. On the [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#beyond-the-united-states) this graph is live: it shows the numbers when you point at a line.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), Groningen Growth and Development Centre ([DOI 10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), variables `rgdpna` (real GDP at constant national prices) and `pop` (population); cite as Feenstra, Inklaar and Timmer (2015), ["The Next Generation of the Penn World Table"](https://doi.org/10.1257/aer.20130954), *American Economic Review* 105(10). Regions: [World Bank country and lending groups](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups).
Prepared file: [`data/ch06/gdp_pc_countries.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/gdp_pc_countries.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/ch06/README.md)).
Chart: inspired by Fig. 6.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

The next cell compares the 10-year growth of six countries before and after the Great Recession.

```python
names = ["United States", "Japan", "Germany", "Italy", "China", "India"]
growth = pm.facts.income_per_person(names, measure="Penn World Table", start=1960, form="growth", average=10).data
pd.DataFrame({"mean 1960-2006": growth.loc[1960:2006].mean(), "mean 2009-2023": growth.loc[2009:2023].mean(),
              "1970": growth.loc[1970], "2000": growth.loc[2000]}).round(1)
```

**Saved notebook output**

| Index | mean 1960-2006 | mean 2009-2023 | 1970 | 2000 |
| --- | --- | --- | --- | --- |
| United States | 2.2 | 1.0 | 3.0 | 2.4 |
| Japan | 4.6 | 0.6 | 9.0 | 1.0 |
| Germany | 3.0 | 1.1 | 3.7 | 1.8 |
| Italy | 3.3 | -0.3 | 5.7 | 1.7 |
| China | 5.6 | 8.1 | 0.9 | 9.4 |
| India | 2.4 | 5.0 | 2.1 | 3.5 |

**What to notice.**

- Add **Japan**: its 10-year growth fell from 9.0 percent a year in 1970 to 1.0 percent in 2000. Japan's
  slowdown came decades before the American one and was much deeper.
- In every G7 country, average 10-year growth was lower in 2009–2023 than in 1960–2006. In Italy it was even
  slightly negative, because most of these 10-year windows include the fall in output between 2007 and 2013. From
  2009 to 2023 itself, GDP per person in Italy grew by about 0.5 percent a year.
- Look at **China** and **India**: they grew faster after 2009 than before. Countries far below the frontier can
  grow fast for decades by catching up, a theme of Chapters 5 and 6.

**Your turn.** Add a column for 2019–2025 to the growth-accounting table: write one more pair in the list `periods`. Did TFP grow
faster or slower than in 2003–2021?

**Hint**

The new pair is `(2019, 2025)`. Use `.round(2)`, and compare the last number of the new column with the TFP value in the
2003–2021 column of `table62`.

## Fixed costs in practice: software

A worked exercise applies the economics of ideas to a product with a huge development cost and almost no cost per copy.

### Fig. 7: The word processor production function

**Goal.** Apply the economics of ideas to software: a large fixed cost and a tiny marginal cost.

This figure comes from a worked exercise in the textbook. A word processor with perfect speech
recognition costs \$100 million to create, and each copy then costs \$1 to distribute. With $X$
million dollars spent, the number of copies (in millions) is

$$Y = X - 100 \quad \text{for } X > 100, \qquad Y = 0 \text{ otherwise.}$$

If the firm sells copies at a price $p$ above the marginal cost of \$1, it **breaks even** when revenue
covers the total cost: $pY = 100 + Y$, so $Y = 100/(p-1)$ million copies.

This is `pm.fixed_cost` again, with $\bar{F} = 100$, one copy for each dollar after the fixed cost, and a price of \$20. The first
graph is the production function.

```python
software = pm.fixed_cost(F=100, b=1, X=200, p=20)
software.plot()
```

![The word processor: no copies until the fixed cost of 100 is paid, and then one copy for each unit of input.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig07-word-processor-production-function.webp)

Static view: Output with a fixed cost. An input of 100 is not larger than the fixed cost of 100, so there is no output. Twice the input, 200, gives an output of 100. Move F to zero. How many times as large is output then, with twice the input? Horizontal axis: Input, X. Vertical axis: Output, Y. The slopes of the two dotted lines are the average products at X/2 and at X. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#fig.-7-the-word-processor-production-function) has live sliders for F (fixed cost, the input before the first unit of output), b (output for each unit of input above the fixed cost), and X (input, all the spending of the firm).

The graph named `"break even"` shows costs and revenue against the number of copies. The firm breaks even where the two lines cross.
The letter `Y_even` gives this number of copies.

```python
software.plot("break even")
```

![Revenue and costs of the word processor at a price of 20: the two lines cross at an output of 5.26.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig07-b-word-processor-break-even.webp)

Static view: Revenue and costs with a fixed cost. At a price of 20, each unit of output brings in 19 more than its marginal cost of 1. So the firm needs an output of 5.26 to pay for the fixed cost of 100. With a smaller output, it makes a loss. Move p down. What happens to the break-even output when the price comes close to the marginal cost? Horizontal axis: Output, Y. Vertical axis: Revenue and costs. The two lines are revenue and all costs. They cross at the break-even output. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#fig.-7-the-word-processor-production-function) has live sliders for F (fixed cost, the input before the first unit of output), b (output for each unit of input above the fixed cost), and p (price of one unit of output).

**Source.** Adapted from Fig. 6.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612), which illustrates a worked exercise.

**What to notice.**

- The production function is flat at zero up to \$100 million and then rises one for one. It "curves
  up" from the origin: spending \$200 million gives 100 million copies, but spending half as much gives
  none at all. That is increasing returns.
- At a price of \$20 the firm needs 5.26 million copies to break even; at \$100 it needs only 1.01 million.
- At a price of \$2 the break-even point is at 100 million copies: the firm can survive at a low price
  only if the market is huge. **Scale matters.**

#### Key numbers: profits at marginal cost

```python
print(f"Profit at a price of $1, with 1 million copies: {pm.fixed_cost(F=100, b=1, X=101, p=1)['profit']:.0f} million dollars")
for p in (20, 100):
    print(f"Break-even sales at p = ${p}: {pm.fixed_cost(F=100, b=1, X=200, p=p)['Y_even']:.2f} million copies")
```

**Saved notebook output**

```text
Profit at a price of $1, with 1 million copies: -100 million dollars
Break-even sales at p = $20: 5.26 million copies
Break-even sales at p = $100: 1.01 million copies
```

**Your turn.** The firm can sell 2 million copies. What is the lowest price at which it does not lose
money? Find it with the sliders, then compute it in the empty cell below.

**Hint**

Break even means $pY = F + Y$. With $Y = 2$ and $F = 100$, solve for $p$.

## Combining Solow and Romer

Finally, we put capital back into the model. Ideas still drive long-run growth, while the investment rate moves the level of the growth path.

### Fig. 8: Output after a rise in the investment rate

**Goal.** Combine the two models: a Solow economy with capital that sits on top of the Romer
growth in ideas. Then raise the investment rate.

The combined model (the textbook's appendix to this chapter) adds capital to the Romer model. Output is
$Y_t = A_t^{\gamma}K_t^{1/3}L_{yt}^{2/3}$, capital accumulates as in Chapter 5,
$\Delta K_{t+1} = \bar{s}Y_t - \bar{d}K_t$, and ideas, workers and population follow the Romer
equations. On the balanced growth path (equations 7 and 9),

$$g_y^* = \tfrac{3}{2}\gamma\bar{n} \qquad\qquad y_t^* = \left(\frac{\bar{s}}{g_Y^* + \bar{d}}\right)^{1/2} \left(A_t^*\right)^{3\gamma/2}(1-\bar{\ell})$$

where $g_Y^* = g_y^* + \bar{n}$ is the growth of total output. (The textbook prints the level for the case
$\gamma = 1$, where the exponent on $A_t^*$ is $3/2$.) Growth is *faster* than in the Romer
model: ideas raise output, the extra output is partly invested, and the extra capital raises
output again. A higher investment rate $\bar{s}$ raises the **level** of the BGP, not its growth rate.

In yearly steps, output per person on the BGP grows by the factor $(1+\bar{n})^{3\gamma/2}$, which is close to $1 + \tfrac{3}{2}\gamma\bar{n}$.

```python
pm.solow_romer().change(s=0.6).plot()
```

![The combined model after the investment rate rises from 0.05 to 0.6: fast growth at first, and then the old growth rate on a higher path.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-fig08-output-after-rise-in-the-investment-rate.webp)

Static view: Output per person in Islandia. From year 0 to year 1, output per person grows by 26.19 percent. On the balanced growth path, it grows by 3 percent a year. With s = 0.6 instead of 0.05, output per person after 75 years is 74.28, and not 21.65. Horizontal axis: Year. Vertical axis: Output per person, y (ratio scale). A dotted line shows the balanced growth path. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#fig.-8-output-after-a-rise-in-the-investment-rate) has live sliders for s (investment rate), d (depreciation rate), z (research productivity), l (research share), gamma (importance of ideas), n (population growth rate), A0 (stock of ideas in year 0), and K0 (capital in year 0) and a switch to a ratio scale.

**Source.** Adapted from Fig. 6.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- Without the change, output per person grows at 3 percent a year, which is $\tfrac{3}{2}\gamma\bar{n}$ with
  $\gamma = 2/3$ and $\bar{n} = 0.03$. In the Romer model with the same parameters it would be only 2 percent.
- In year 0 the investment rate jumps from 0.05 to 0.6. Output does not jump, because the capital stock
  needs time to grow, but growth rises at once to about 26 percent, then slows back toward 3 percent.
- In the long run, output per person is $\sqrt{0.6/0.05} \approx 3.46$ times higher: a level effect,
  just like in the Solow model. The long-run growth rate is still set by ideas.

**Your turn.** Start with an investment rate of 0.6 and cut it to 0.3: `pm.solow_romer(s=0.6).change(s=0.3).plot()`. Describe the
path of output per person after the cut. Is it ever *falling*?

**Hint**

The economy is now *above* its new BGP. The principle of transition dynamics says it grows *slower* than
3 percent for a while. Read the growth rate from year 0 to year 1 in the sentence above the graph.

## Concluding remarks

- Romer divides goods into **objects** and **ideas**. Ideas are **nonrival**: they can be used by any
  number of people at once, so there are constant returns to objects and **increasing returns** to objects
  and ideas together, equation (1).
- Increasing returns come with fixed research costs. If prices equaled marginal cost, nobody could pay
  for research, so innovation needs patents, secrecy, public funding or prizes.
- In the **Romer model**, income per person depends on the total stock of ideas, equation (2), and the stock
  of ideas is proportional to the number of researchers, equation (3). On the balanced growth path the level is
  equation (4) and long-run growth is $g_y^* = \gamma\bar{n}$, equation (5). Changes in research productivity
  or the research share have **level effects** and transition dynamics (equation 6), but leave long-run growth unchanged.
- The **combined Solow–Romer model** grows at $\tfrac{3}{2}\gamma\bar{n}$, equation (7): capital amplifies the growth of ideas.
  Investment rates and other Solow parameters set the capital-output ratio and the level of the BGP, equations (8)
  and (9), and the principle of transition dynamics explains why countries grow at different rates for decades.
- **Growth accounting**, equation (10), splits the growth of output per hour into capital, labor composition
  and TFP; in the U.S. data, the productivity slowdowns are mostly TFP slowdowns.
- The next chapter turns from long-run growth to the **labor market**: wages and unemployment.

## Practice problems

Here you apply the chapter in three ways: **conceptual problems** use the economics of ideas and the growth models on real cases, **data-based problems** send you back to the chapter's data, and **modeling problems** answer policy questions with the interactive models. Each problem is marked Basic, Intermediate or Challenge; try it on your own first, then open the Hint, and open the Solution last. The sliders of the modeling problems work on this page and in Colab (open the notebook with the badge at the top).

### Conceptual problems

**Problem 1 (Basic): Paying for an antibiotic that doctors keep in reserve.** Doctors are asked to save new antibiotics for the infections that older drugs no longer cure, so that bacteria do not become resistant to them as well. That is good for patients, but it keeps sales small. In a pilot, England's National Health Service started in July 2022 to pay companies a fixed yearly fee for two new antibiotics, based on their value to the health service rather than on the number of doses used, and it has since opened the scheme to more drugs ([NHS England](https://www.england.nhs.uk/long-read/antimicrobial-products-subscription-model-guidance-on-commercial-arrangements/)). Use the numbers of Fig. 1: a research cost $\bar{F}$ of 2.5 billion dollars and a marginal cost $c$ of 10 dollars a dose.

(a) A hypothetical reserve antibiotic sells 50 million doses over its patent life, and a hypothetical common antibiotic sells 1 billion doses. At what price per dose does each firm just break even?

(b) Under a subscription, the health service buys the doses at their marginal cost and adds a fixed fee every year for 10 years. How large must the yearly fee be for the maker of the reserve antibiotic to break even? (Ignore interest.)

(c) Why does a fixed fee suit a drug that should be used sparingly better than a high price per dose? In England, the highest fee band is £20 million a year per drug ([The Pharmaceutical Journal](https://pharmaceutical-journal.com/article/feature/everything-you-need-to-know-about-the-nhs-antimicrobial-resistance-subscription-model)). Compare it with your answer to (b): what does nonrivalry suggest about who should pay for the research?

**Hint**

Use the break-even price of the Model overview, $p = c + \bar{F}/Y$. With $\bar{F}$ in millions of dollars and $Y$ in millions of doses, the units match. In (b), doses sold at marginal cost just pay for their own production, so the fees must cover something else.

**Your answer:**

**Solution**

**(a)** The break-even price is marginal cost plus the research cost per dose sold:

$$p_{\text{reserve}} = 10 + \frac{2{,}500}{50} = 10 + 50 = 60 \text{ dollars}, \qquad p_{\text{common}} = 10 + \frac{2{,}500}{1{,}000} = 10 + 2.5 = 12.50 \text{ dollars}.$$

Both drugs cost the same to invent, but the reserve drug spreads that cost over 20 times fewer doses, so each dose must carry 50 dollars of research cost instead of 2.50. Scale matters: a small market makes a nonrival idea expensive per unit.

**(b)** At $p = c$ the revenue from doses equals their production cost, so profit is the fees minus the research cost. Breaking even over 10 years needs $10 \times \text{fee} = 2{,}500$ million dollars, a fee of **250 million dollars a year**.

**(c)**

- With a fixed fee, the firm's income no longer rises with the number of doses, so it gains nothing from pushing sales. That is exactly what doctors who keep the drug in reserve want.
- The doses are sold at marginal cost, so no hospital is priced out when a patient really needs the drug: the wedge between price and marginal cost, and its cost (see "What the model predicts" in the economics of ideas), disappears. The research is paid for by taxpayers instead of by sick patients.
- The formula of an antibiotic is nonrival: once it is discovered, it can cure patients in every country at once. A fee of £20 million a year is a small fraction of the 250 million dollars a year in (b), because England is only a small part of the world market. If each country pays only for its own patients and waits for others to pay for the research, too little research gets done. A nonrival idea is best paid for jointly, for example through similar fees in many countries.

**Problem 2 (Intermediate): Why did U.S. productivity growth slow down after 1973?** The BLS growth-accounting data of Fig. 6 give these averages, in percent a year (the table `table62` above, rounded):

| Period | Output per hour | Capital per hour | Labor composition | TFP |
|---|---|---|---|---|
| 1948–1973 | 3.3 | 1.0 | 0.2 | 2.1 |
| 1973–1995 | 1.5 | 0.8 | 0.2 | 0.5 |

(a) By how many points did the growth of output per hour fall from the first period to the second? How much of that fall does growth accounting, equation (10), assign to TFP, and how much to capital per hour?

(b) Now use the combined Solow–Romer model with $\gamma = 1$, so that $A_t$ is TFP, and leave labor composition aside. On a balanced growth path, how fast does output per hour grow when TFP grows by 2.1 percent a year, and when it grows by 0.5 percent? How much of each would growth accounting credit to capital per hour? Compare your first answer with the 1948–1973 row.

(c) In the model, how much of the long-run slowdown is caused by slower TFP growth? Why is this more than the share you found in (a)?

**Hint**

In (b), equation (7) with $\gamma = 1$ links the growth of output per hour to TFP growth. On a balanced growth path, capital per hour grows as fast as output per hour, and it enters equation (10) with the weight 1/3.

**Your answer:**

**Solution**

**(a)** Output per hour slowed by $3.3 - 1.5 = 1.8$ points. TFP growth fell by $2.1 - 0.5 = 1.6$ points and the contribution of capital per hour by $1.0 - 0.8 = 0.2$ points; labor composition did not change. Growth accounting therefore assigns $1.6/1.8 \approx 89$ percent of the slowdown to TFP.

**(b)** With $\gamma = 1$, equation (7) says $g_y^* = \tfrac{3}{2}g_A$, and on the balanced growth path capital per hour grows at the same rate as output per hour.

- TFP growth of 2.1 percent: $g_y^* = 1.5 \times 2.1 = 3.15$ percent a year. Growth accounting credits capital per hour with $\tfrac{1}{3}\times 3.15 = 1.05$ points and TFP with 2.1 points.
- TFP growth of 0.5 percent: $g_y^* = 1.5 \times 0.5 = 0.75$ percent a year, of which $\tfrac{1}{3}\times 0.75 = 0.25$ points are credited to capital.

In 1948–1973, output per hour grew by $3.3 - 0.2 = 3.1$ percent a year once labor composition is left aside, and capital contributed 1.0 point. Both are very close to the model's 3.15 and 1.05: the postwar U.S. economy looks like a balanced growth path driven by TFP.

**(c)** In the model, the long-run slowdown is $3.15 - 0.75 = 2.4$ points, and **all of it** is caused by slower TFP growth: 1.6 points directly, and $1.05 - 0.25 = 0.8$ points because capital per hour grows more slowly once TFP does. Growth accounting books those 0.8 points under capital. But in the model capital per hour keeps growing only because TFP growth keeps raising output and so the amount worth investing. This is the sense in which accounting is not causation. In the data for 1973–1995, capital per hour still contributed 0.8 points, far more than the 0.25 of the new balanced growth path: the capital stock adjusts slowly (transition dynamics), so output per hour fell by 1.8 points in that period rather than by the full 2.4.

**Problem 3 (Challenge): Are ideas getting harder to find?** Moore's law says that the number of transistors on a computer chip doubles about every two years, a steady growth rate of about 35 percent a year. Bloom, Jones, Van Reenen and Webb (2020), ["Are Ideas Getting Harder to Find?"](https://doi.org/10.1257/aer.20180338), *American Economic Review* 110(4), find that the research effort behind it rose by a factor of 18 from 1971 to 2014, while that growth rate stayed about the same. Call the growth rate of ideas per researcher, $g_{At}/L_{at}$, **research productivity**.

(a) In the Romer model, use the production of ideas to show that research productivity equals $\bar{z}/A_t$. How fast does it change on the balanced growth path?

(b) Chip density kept growing at a constant rate while research effort rose 18-fold over the 43 years from 1971 to 2014. By what factor did research productivity fall, and at what average rate per year? Use $100\times\ln(\text{factor})/43$.

(c) In Romer's original version, $\Delta A_{t+1}/A_t = \bar{z}L_{at}$ (see the Model overview). What growth rate of chip density would that version predict after an 18-fold rise in research effort? Which version fits the facts?

(d) Is the finding that ideas get harder to find bad news for the model of this chapter? What change in the world would make it bad news for long-run growth?

**Hint**

(a) Divide both sides of $\Delta A_{t+1} = \bar{z}L_{at}$ by $A_t$, and then by $L_{at}$. (b) Write research productivity in 1971 and in 2014 as the growth rate of chip density divided by research effort, and divide one by the other. (d) Look at $g_{At} = \bar{z}\bar{\ell}N_t/A_t$ from step 3 of the Romer model when $N_t$ stops growing.

**Your answer:**

**Solution**

**(a)** Divide the production of ideas by $A_t$, and then by $L_{at}$:

$$g_{At} = \frac{\Delta A_{t+1}}{A_t} = \frac{\bar{z}L_{at}}{A_t} \quad\Longrightarrow\quad \frac{g_{At}}{L_{at}} = \frac{\bar{z}}{A_t}.$$

$\bar{z}$ is constant and the stock of ideas only grows, so research productivity falls every year: from one year to the next it is multiplied by $A_t/A_{t+1} = 1/(1+g_{At})$. On the balanced growth path $g_A^* = \bar{n}$, so research productivity falls at about the rate $\bar{n}$, exactly as fast as the number of researchers grows. Each researcher still adds $\bar{z}$ ideas a year, but each new idea is a smaller percentage of an ever larger stock.

**(b)** The growth rate stayed the same while the number of researchers rose 18-fold, so the growth rate per researcher fell by a **factor of 18**. Per year, that is $100\times\ln 18/43 = 100 \times 2.890/43 \approx 6.7$ log points. (The authors report about 6.8 percent a year; their factor is a little more than 18.)

**(c)** In the original version, the growth rate of ideas is proportional to the number of researchers. With 18 times as many researchers, chip density would grow $18 \times 35 = 630$ percent a year instead of 35 percent. Instead, the growth rate stayed at about 35 percent. The chapter's version fits: $g_{At} = \bar{z}L_{at}/A_t$ stays constant when researchers and ideas grow at the same rate.

**(d)** It is not bad news for the model: it is what the model predicts. On the balanced growth path, research productivity $\bar{z}/A_t$ falls at the rate $\bar{n}$, and steady growth needs a research workforce that keeps growing. The same paper finds the pattern for the U.S. economy as a whole: since the 1930s, research effort has grown by 4.3 percent a year, while research productivity has fallen by 5.1 percent a year. It would be bad news if the number of researchers stopped growing. With $N_t$ constant, $g_{At} = \bar{z}\bar{\ell}N_t/A_t$ falls toward zero as $A_t$ keeps rising, and so does the growth of income per person, $g_{yt} = \gamma g_{At}$. In this model, slower growth of the world's population, and so of its researchers, is a threat to long-run growth.

### Data-based problems

**Problem 4 (Basic): Growth miracles and growth disasters.** The file `gdp_pc_countries.csv`, at the address `DATA_URL` of Fig. 5, holds real GDP per person for 185 countries from the [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015).

(a) Keep the countries with data in both 1960 and 2023, and compute each one's average growth rate of GDP per person, $100\times\ln(y_{2023}/y_{1960})/63$ percent a year. Which five countries grew fastest, and which five grew slowest?

(b) How many of these countries were poorer in 2023 than in 1960?

(c) Before you trust a ranking, look at the levels. Sort the countries by GDP per person in 2023: which number is not plausible?

**Hint**

Load the file with `pwt = pd.read_csv(DATA_URL + "gdp_pc_countries.csv")`. Then `pwt.pivot(index="country", columns="year", values="gdp_pc")` gives a table with one row per country and one column per year. Keep the columns 1960 and 2023 with `[[1960, 2023]]`, and drop the countries with a missing value with `.dropna()`. A negative growth rate means that the country became poorer.

**Solution**

Load the file, turn it into one row per country, keep the two years, compute the growth rates and sort them.

```python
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

- **(a)** Of the 111 countries, the fastest growers are China (6.12 percent a year), Taiwan (5.44 percent), South Korea (5.38 percent), Singapore (4.61 percent) and Malta (4.53 percent). The slowest are DR Congo (−1.47), Venezuela (−1.19), the Central African Republic (−0.92), Madagascar (−0.78) and Niger (−0.42).
- **(b)** Six countries were poorer in 2023 than in 1960: those five and Guinea-Bissau.
- **(c)** Venezuela's GDP per person in 2023 is 187.4 dollars, less than a fifth of the next lowest value among the countries of (a) (Burundi, 976.8 dollars). As in [Chapter 5](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html), the price data behind this level broke down during Venezuela's hyperinflation, so it should be dropped. Without it, the slowest five are DR Congo, the Central African Republic, Madagascar, Niger and Guinea-Bissau.

Growing at 6.1 percent a year for 63 years multiplied China's GDP per person by about 47 (from 463 to 21,825 dollars), while DR Congo's fell by about 60 percent. In the combined model, decades of growth this fast or this slow are transition dynamics: the fastest growers raised their balanced growth paths (for example by investing more, as Problem 7 shows for South Korea) and grew fast while they caught up, while the paths of the slowest economies fell.

**Problem 5 (Intermediate): Which raw materials became cheaper?** The file `commodity_prices.csv`, the table `commodities` of Fig. 5, holds the real prices of 40 commodities, with 1900 = 100, from Jacks (2019), ["From Boom to Bust"](https://doi.org/10.1007/s11698-018-0173-5), extended with the [World Bank's Pink Sheet](https://www.worldbank.org/en/research/commodity-markets). Ten of the series stop in 2020, so compare 1900 with 2020.

(a) For each commodity, compute the average yearly change in its real price, $100\times\ln(p_{2020}/p_{1900})/120$ percent a year. How many of the 40 became cheaper?

(b) Average these rates within each group (column `group`). Which groups became cheaper fastest, and which became more expensive?

(c) 2020 was the first year of the pandemic, an unusual year for prices. Redo the count with the average prices of 1900–1904 and of 2016–2020, which are 116 years apart. Does the main finding survive?

(d) The world economy grew many times over during these 120 years. What does the Romer model suggest about why most of these prices fell anyway?

**Hint**

Make a table with one column per commodity with `pivot`, as in the cell under Fig. 5 that reads the file. Then `table.loc[2020] / table.loc[1900]` divides two rows, one commodity at a time. For (b), put the rates and the groups side by side in a DataFrame and use `.groupby("group")`.

**Your answer:**

**Solution**

Build the table, compute one rate per commodity, then average the rates by group.

```python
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

- **(a)** 32 of the 40 commodities were cheaper in real terms in 2020 than in 1900. Rubber (−2.57 percent a year) and aluminum (−2.29) fell fastest. Wheat fell by 1.11 percent a year, so after 120 years it cost about a quarter of its 1900 price.
- **(b)** By group, softs (−1.16 percent a year), minerals (−1.06) and grains (−1.02) became cheaper fastest, followed by animal products (−0.61) and metals (−0.44). Energy (+0.30) and precious metals (+0.41) became more expensive. The eight commodities that rose are manganese, chromium, coal, platinum, lamb, beef, petroleum and gold (+0.83 percent a year); silver and iron ore barely changed.
- **(c)** With five-year averages, 30 of the 40 became cheaper, and the groups keep their signs: grains (−1.13), softs (−1.11), minerals (−0.93), animal products (−0.53) and metals (−0.36) fell, while precious metals (+0.33) and energy (+0.57) rose. The main finding does not depend on the pandemic year.
- **(d)** Demand for raw materials rose enormously, so with fixed technology their prices should have risen. In the Romer model, new ideas keep arriving: better ways to find, mine, grow and use resources, and substitutes for them. Each of these ideas is nonrival, so it raises the output of every mine and every farm at once, and supply grew faster than demand. Energy and precious metals are the exceptions in our data.

**Problem 6 (Challenge): Do poor countries catch up?** In the combined Solow–Romer model, every country grows at the rate of world ideas in the long run, but a country far below its own balanced growth path grows faster for a while. If poor countries were simply further below similar paths, they would grow faster than rich ones and catch up: **convergence**. Test this with the Penn World Table file of Problem 4, leaving out Venezuela.

(a) For the countries with data in 1960, compute the correlation between the log of GDP per person in 1960 and the average growth rate from 1960 to 1990.

(b) For the same countries, compute the correlation between the log of GDP per person in 2000 and the average growth rate from 2000 to 2023.

(c) Repeat (a) for the countries in the region Europe & Central Asia.

(d) What do the signs tell you? Use the principle of transition dynamics to explain the difference between (a) and (c), and suggest what may have changed after 2000.

**Hint**

A negative correlation means that the countries that started poorer grew faster. `np.corrcoef(x, y)[0, 1]` gives the correlation of two columns, and `.isin(names)` keeps the rows of the listed countries. In the model, each country converges to its *own* balanced growth path, which depends on its investment rate and its access to ideas.

**Your answer:**

**Solution**

Keep the countries that have all four years, compute the two growth rates, and correlate each one with the log of the starting level.

```python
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

- **(a)** For the 110 countries, the correlation is **+0.12**. The poorer countries of 1960 did not grow faster on average; if anything, they grew a little more slowly.
- **(b)** For the same 110 countries, the correlation from 2000 to 2023 is **−0.33**: this time, poorer countries grew faster.
- **(c)** For the 21 countries of Europe & Central Asia with data in 1960, the correlation is **−0.82**. Portugal, Greece and Spain, for example, grew much faster than Switzerland.
- **(d)** The principle of transition dynamics says that a country grows faster the further it is below **its own** balanced growth path. In 1960–1990, those paths differed a lot across the world, because investment rates, education, institutions and access to world ideas differed. Many poor countries were poor because their paths were low, so they had no reason to grow fast. The European countries had similar parameters, so the poorer ones were further below similar paths and caught up. After 2000, the negative correlation suggests that the parameters of many poorer countries improved, which raised their paths and opened gaps that brought fast growth (China and India are examples), while growth at the frontier slowed (Fig. 6). Kremer, Willis and You (2021), ["Converging to Convergence"](https://www.nber.org/papers/w29484), document the same trend toward convergence since 2000, and find that human capital, policies and institutions converged across countries over the same period, toward the levels found in richer countries.

### Modeling problems

**Problem 7 (Basic): Can investing more keep growth high for ever?** South Korea's investment rate rose from 10.6 percent of GDP in 1960 to 41.7 percent in 1991 ([World Bank, Gross capital formation (% of GDP)](https://data.worldbank.org/indicator/NE.GDI.TOTL.ZS?locations=KR)), and the country grew very fast for decades. Take a stylized version in the combined model of Fig. 8: an economy on its balanced growth path raises its investment rate from 0.10 to 0.40 in year 0. A minister claims that the new rate will keep growth high for ever.

(a) Set the new investment rate to 0.40. How fast does output per person grow in the first year, and how fast 50 years after the change? How much higher is the new BGP than the old one?

(b) Is the minister right? Explain with equations (7) and (9) and the principle of transition dynamics.

**Hint**

The sentence above the graph gives the growth in the first year. For the other years, hover over the line in `.plot("growth")`. The two BGPs are `["y*"]` before and after the change. Then look for $\bar{s}$ in equation (7) and in equation (9).

```python
pm.solow_romer(s=0.10).change(s=0.20).plot()
```

![The combined model after the investment rate rises from 0.1 to 0.2: after 75 years, output per person is 43.08 and not 30.62.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-problem07-higher-investment-rate-solow-romer.webp)

Static view: Output per person in Islandia. From year 0 to year 1, output per person grows by 5.55 percent. On the balanced growth path, it grows by 3 percent a year. With s = 0.2 instead of 0.1, output per person after 75 years is 43.08, and not 30.62. Horizontal axis: Year. Vertical axis: Output per person, y (ratio scale). A dotted line shows the balanced growth path. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#modeling-problems) has live sliders for s (investment rate), d (depreciation rate), z (research productivity), l (research share), gamma (importance of ideas), n (population growth rate), A0 (stock of ideas in year 0), and K0 (capital in year 0) and a switch to a ratio scale.

**Source.** The model of Fig. 8 above, adapted from Fig. 6.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

**(a)** With $\bar{s}' = 0.40$, output per person grows by 10.3 percent in the first year and by 3.2 percent 50 years after the change, and the new BGP is twice the old one. Equation (9) gives the same factor: $y_t^*$ is proportional to $\bar{s}^{1/2}$, and $(0.40/0.10)^{1/2} = \sqrt{4} = 2$. The code confirms the numbers:

```python
old, new = pm.solow_romer(s=0.10), pm.solow_romer(s=0.10).change(s=0.40)
path = new.simulate(years=50).data
print(f"Growth in the first year: {path.g_y[0]:.1%}, after 50 years: {path.g_y[50]:.1%}")
print(f"New BGP / old BGP: {new['y*'] / old['y*']:.2f}   (equation 9: {(0.40 / 0.10) ** 0.5:.2f})")
print(f"y after 50 years / new BGP: {path.y[50] / path['y*'][50]:.3f}")
```

**(b)** No. The investment rate does not appear in equation (7): long-run growth is $g_y^* = \tfrac{3}{2}\gamma\bar{n} = 3$ percent with any $\bar{s}$. A higher $\bar{s}$ raises the **level** of the path, equation (9). Growth jumps in the first year because the capital-output ratio, $0.10/0.0809 \approx 1.24$, is far below its new BGP value from equation (8), $0.40/0.0809 \approx 4.94$. As capital builds up, the gap shrinks and growth slows down: after 50 years output per person is still 2.9 percent below the new BGP (the ratio is 0.971), so it still grows a little faster than 3 percent. South Korea followed this pattern: in our Penn World Table data, its GDP per person grew by 8.21 percent a year in 1980–1990 and by 2.26 percent a year in 2013–2023.

**Problem 8 (Intermediate): Two research plans, one long-run payoff.** A hypothetical government wants to move more of its people into research. As in Fig. 4, the research share starts at $\bar{\ell} = 0.03$, with $\gamma = 0.6$. Adviser A proposes a new share $\bar{\ell}' = 0.15$, and adviser B proposes $\bar{\ell}' = 0.65$.

(a) Draw each plan with the slider. Then find its impact on output per person in year 0 and its long-run level effect.

(b) For each plan, find the first year in which output per person is back above the old BGP. Hover over the lines, then confirm with `simulate` in the answer cell.

(c) Which plan would you recommend? Why does the bigger push not pay more in the long run?

**Hint**

For (a), divide `["y"]` and `["y*"]` of the economy after the change by those of `pm.romer(l=0.03)`. For (b), `pm.romer(l=0.03).simulate(years=20).data.y` gives the old BGP, year by year, and `y[y >= y_old].index[0]` is the first year in which the new path `y` is at or above it. For (c), recall the hump in the Key numbers of Fig. 4.

```python
pm.romer(l=0.03).change(l=0.40).plot()
```

![The share of researchers rises from 0.03 to 0.4: after 75 years, output per person is 18.5 and not 6.41.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-problem08-higher-research-share.webp)

Static view: Output per person in Islandia. From year 0 to year 1, output per person grows by 35.87 percent. On the balanced growth path, it grows by 2.97 percent a year (γ n = 3 percent is the approximation for small rates). With l = 0.4 instead of 0.03, output per person after 75 years is 18.5, and not 6.41. Horizontal axis: Year. Vertical axis: Output per person, y (ratio scale). A dotted line shows the balanced growth path. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#modeling-problems) has live sliders for z (research productivity), l (research share), gamma (importance of ideas), n (population growth rate), and A0 (stock of ideas in year 0) and a switch to a ratio scale.

**Source.** The model of Fig. 4 above, adapted from Fig. 6.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

**(a)** Plan A ($\bar{\ell}' = 0.15$): output per person falls by 12.4 percent in year 0, and the new BGP is 2.30 times the old one. Plan B ($\bar{\ell}' = 0.65$): output per person falls by 63.9 percent, and the new BGP is 2.28 times the old one. The two plans have almost the same long-run payoff.

**(b)** The code finds the first year in which each path is back above the old BGP:

```python
old = pm.romer(l=0.03)
y_old = old.simulate(years=20).data.y                     # the old BGP
for l_new in (0.15, 0.65):
    new = old.change(l=l_new)
    y = new.simulate(years=20).data.y
    print(f"l' = {l_new}: impact {new['y'] / old['y'] - 1:+.1%}, long run x{new['y*'] / old['y*']:.2f}, "
          f"back above the old BGP in year {y[y >= y_old].index[0]}")
```

Plan A is back above the old path in year 2, plan B only in year 5, after a much deeper fall.

**(c)** Plan A: it delivers nearly the same long-run gain with a fifth of the fall in year 0, and it pays off sooner. The BGP level contains $(1-\bar{\ell})\,\bar{\ell}^{\gamma}$, which peaks at $\bar{\ell} = \gamma/(1+\gamma) = 0.375$. Plan B lies on the far side of the hump: there, the elasticity $\gamma - \bar{\ell}/(1-\bar{\ell}) = 0.6 - 0.65/0.35 \approx -1.26$ is negative, so the extra researchers lower the BGP, because too few people are left to make goods with the ideas. Plan A, at $0.6 - 0.15/0.85 \approx 0.42$, is still on the rising side. Moving many people out of production costs a lot of output today, and beyond the peak it buys no extra income tomorrow.

**Problem 9 (Challenge): Should China invest less?** China invested 40.5 percent of its GDP in 2024 ([World Bank, Gross capital formation (% of GDP)](https://data.worldbank.org/indicator/NE.GDI.TOTL.ZS?locations=CN)), and the IMF has urged it to rebalance demand toward consumption ([IMF, 2024 Article IV consultation](https://www.imf.org/en/News/Articles/2024/07/31/pr24295-china-imf-exec-board-concludes-2024-art-iv-consult)). Take a stylized version in the combined model of Fig. 8: an economy on its balanced growth path cuts its investment rate from 0.40 to a lower value in year 0. Consumption per person is what is not invested, $c_t = (1-\bar{s})\,y_t$.

(a) Set the new investment rate to 0.30. By how much is output per person lower on the new BGP, and how fast does it grow in the first year?

(b) Use equation (9) to show that on a BGP consumption per person is proportional to $(1-\bar{s})\,\bar{s}^{1/2}$. Is long-run consumption per person higher or lower after the cut to 0.30, and by how much?

(c) Find the investment rate that maximizes long-run consumption per person. Does it depend on $\gamma$, $\bar{n}$ or $\bar{d}$?

(d) What happens to consumption per person in year 0, the year of the cut, and in the years after it? Is the rebalancing a sacrifice for anyone?

**Hint**

In equation (9), ask which terms change when only $\bar{s}$ changes: everything else is a constant. For (c), it is easier to maximize the log of the expression in (b). For (d), `simulate` gives output per person on both paths, with the cut and without it; multiply each by its own $1-\bar{s}$.

```python
pm.solow_romer(s=0.40).change(s=0.35).plot()
```

![The investment rate falls from 0.4 to 0.35 (the title of the graph still says Islandia): output follows a path that is a little lower, 57.36 and not 61.23 after 75 years.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-problem09-lower-investment-rate-in-china.webp)

Static view: Output per person in Islandia. From year 0 to year 1, output per person grows by 2.67 percent. On the balanced growth path, it grows by 3 percent a year. With s = 0.35 instead of 0.4, output per person after 75 years is 57.36, and not 61.23. Horizontal axis: Year. Vertical axis: Output per person, y (ratio scale). A dotted line shows the balanced growth path. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#modeling-problems) has live sliders for s (investment rate), d (depreciation rate), z (research productivity), l (research share), gamma (importance of ideas), n (population growth rate), A0 (stock of ideas in year 0), and K0 (capital in year 0) and a switch to a ratio scale.

**Source.** The model of Fig. 8 above, adapted from Fig. 6.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

**(a)** On the new BGP, output per person is $(0.30/0.40)^{1/2} = 0.866$ times the old path, 13.4 percent lower, and it grows by only 2.3 percent in the first year, while the capital-output ratio falls toward its new, lower BGP value.

**(b)** In equation (9), $g_Y^* = g_y^* + \bar{n}$ depends only on $\gamma$ and $\bar{n}$ (equation 7), and $\bar{d}$, $A_t^*$ and $1-\bar{\ell}$ do not depend on $\bar{s}$ either. So $y_t^* = \text{constant}\times\bar{s}^{1/2}$, and

$$c_t^* = (1-\bar{s})\,y_t^* = \text{constant}\times(1-\bar{s})\,\bar{s}^{1/2}.$$

The cut from 0.40 to 0.30 changes long-run consumption by the factor

$$\frac{c^{*\prime}}{c^*} = \frac{0.70}{0.60}\times\left(\frac{0.30}{0.40}\right)^{1/2} = 1.1667\times0.8660 = 1.0104,$$

so consumption per person is **1.0 percent higher** in the long run, although output is 13.4 percent lower.

**(c)** Take logs: $\ln c^* = \text{constant} + \ln(1-\bar{s}) + \tfrac{1}{2}\ln\bar{s}$. Set the derivative with respect to $\bar{s}$ to zero:

$$-\frac{1}{1-\bar{s}} + \frac{1}{2\bar{s}} = 0 \quad\Longrightarrow\quad 2\bar{s} = 1-\bar{s} \quad\Longrightarrow\quad \bar{s} = \frac{1}{3}.$$

The investment rate that maximizes long-run consumption equals the exponent on capital, 1/3, whatever the values of $\gamma$, $\bar{n}$ and $\bar{d}$: they move the constant, not the shape of $(1-\bar{s})\,\bar{s}^{1/2}$. The value 0.33 on the slider is very close to it. Long-run consumption is then 1.43 percent above the old path, the same as at exactly 1/3 when we round to two decimals.

**(d)** In year 0 the capital stock is given, so output does not change, and consumption jumps by $0.70/0.60 - 1 = 16.7$ percent. After that, output grows more slowly than on the old path, but consumption stays above its old path in every year: the ratio falls from 1.167 in year 0 to 1.023 after 50 years and approaches 1.010 in the long run.

```python
old = pm.solow_romer(s=0.40)
y_old = old.simulate(years=350).data.y
y = old.change(s=0.30).simulate(years=350).data.y
ratio = (1 - 0.30) * y / ((1 - 0.40) * y_old)          # new consumption / old consumption
print(f"Consumption ratio in year 0: {ratio[0]:.3f}, year 50: {ratio[50]:.3f}, year 350: {ratio[350]:.3f}")
print(f"Lowest ratio: {ratio.min():.3f}")
```

The lowest ratio, 1.010, comes at the very end, so consumption never falls below its old path. The rebalancing is no sacrifice for anyone in the model: with an investment rate above 1/3, the economy invests more than is worth it for consumption. The caveat is that this stylized economy starts on its balanced growth path, while China is still catching up.

**Problem 10 (Challenge): How long until a research breakthrough pays off?** Suppose that AI tools make researchers twice as productive from year 0 on (a hypothetical scenario): in the Romer model of Fig. 3, $\bar{z}$ rises from 1 to 2, with $\gamma = 0.6$ and $\bar{n} = 0.05$.

(a) Set $\bar{z}' = 2$ with the slider. What is the long-run level effect, and how fast does output per person grow in the first year?

(b) Let $x_t \equiv A_t/A_t^*$ be the stock of ideas relative to its new BGP value. Use the production of ideas and equation (3) to show that $x_{t+1} = (x_t + \bar{n})/(1+\bar{n})$, so that the gap $1 - x_t$ shrinks by the factor $1/(1+\bar{n})$ every year.

(c) How many years does it take to close half of the gap in ideas? Does the answer depend on $\bar{z}'$ or $\gamma$?

(d) In which year is output per person within 10 percent of its new BGP when $\bar{z}' = 2$, and when $\bar{z}' = 8$? Use $y_t/y_t^* = x_t^{\gamma}$, then confirm with `simulate`.

(e) A politician promises that the gains from AI will arrive within a decade. Is that right?

**Hint**

For (b), write the production of ideas as $A_{t+1} = A_t + \bar{z}\bar{\ell}N_t$, note from equation (3) that $\bar{z}\bar{\ell}N_t = \bar{n}A_t^*$ and $A_{t+1}^* = (1+\bar{n})A_t^*$, and divide. In year 0 the stock of ideas has not moved yet, so $x_0 = \bar{z}/\bar{z}'$. For (d), solve $x_t^{0.6} \geq 0.9$ for the gap $1 - x_t$.

```python
pm.romer().change(z=4).plot()
```

![Research productivity rises from 1 to 4: after 75 years, output per person is 27.83 and not 12.26.](https://quarcs-lab.github.io/macro102-hub/ai/img/ch06/ch06-problem10-research-breakthrough.webp)

Static view: Output per person in Islandia. From year 0 to year 1, output per person grows by 11.56 percent. On the balanced growth path, it grows by 2.97 percent a year (γ n = 3 percent is the approximation for small rates). With z = 4 instead of 1, output per person after 75 years is 27.83, and not 12.26. Horizontal axis: Year. Vertical axis: Output per person, y (ratio scale). A dotted line shows the balanced growth path. Solid lines show the economy after the change, and dashed lines show it without the change. The [page on the web](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html#modeling-problems) has live sliders for z (research productivity), l (research share), gamma (importance of ideas), n (population growth rate), and A0 (stock of ideas in year 0) and a switch to a ratio scale.

**Source.** The model of Fig. 3 above, adapted from Fig. 6.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your answer:**

**Solution**

**(a)** The new BGP is $2^{0.6} \approx 1.52$ times the old one (equation 4), and output per person grows by 5.9 percent in the first year, as the sentence above the graph says: by equation (6), ideas grow by $0.05\times2 = 10$ percent in that first year, and $1.10^{0.6} - 1 \approx 5.9$ percent.

**(b)** From equation (3), $A_t^* = \bar{z}\bar{\ell}N_t/\bar{n}$, so the yearly flow of new ideas is $\bar{z}\bar{\ell}N_t = \bar{n}A_t^*$, and $A_t^*$ grows with $N_t$: $A_{t+1}^* = (1+\bar{n})A_t^*$. Then

$$x_{t+1} = \frac{A_{t+1}}{A_{t+1}^*} = \frac{A_t + \bar{n}A_t^*}{(1+\bar{n})A_t^*} = \frac{x_t + \bar{n}}{1+\bar{n}},$$

$$1 - x_{t+1} = \frac{1 + \bar{n} - x_t - \bar{n}}{1+\bar{n}} = \frac{1 - x_t}{1+\bar{n}}.$$

The gap between the stock of ideas and its BGP value shrinks by the same factor, $1/1.05 \approx 0.952$, every year.

**(c)** After $T$ years the gap is $(1-x_0)/(1+\bar{n})^T$. Half of it is closed when $(1+\bar{n})^T = 2$, that is after

$$T = \frac{\ln 2}{\ln(1+\bar{n})} = \frac{0.693}{0.0488} \approx 14.2 \text{ years},$$

so by year 15. Neither $\bar{z}'$ nor $\gamma$ appears: the speed at which the gap in ideas closes depends only on $\bar{n}$, the growth of the research workforce.

**(d)** Output per person is within 10 percent of its new BGP when $x_t^{0.6} \geq 0.9$, that is $x_t \geq 0.9^{1/0.6} = 0.839$, or a gap $1 - x_t \leq 0.161$. With $\bar{z}' = 2$, $x_0 = 1/2$ and the gap starts at 0.5, so we need $1.05^T \geq 0.5/0.161$, $T \geq 23.2$: **year 24**. With $\bar{z}' = 8$, the gap starts at $1 - 1/8 = 0.875$, so $T \geq 34.7$: **year 35**.

```python
for z_new in (2, 8):
    path = pm.romer().change(z=z_new).simulate(years=60).data
    close = path[path.y >= 0.9 * path["y*"]]                 # within 10% of the new BGP
    print(f"z' = {z_new}: within 10% of the new BGP from year {close.index[0]}")
print(f"Half-life of the gap in ideas: {np.log(2) / np.log(1.05):.1f} years")
```

**(e)** No. With $\bar{z}' = 2$, after ten years the gap in ideas is still $0.5/1.05^{10} = 0.307$, so output per person is $0.693^{0.6} \approx 0.80$ times its new BGP: about 42 percent of the long-run gain has arrived (output is 1.22 times the old path, out of an eventual 1.52). Because the gap closes by only $1 - 1/1.05$, less than 5 percent, each year whatever the size of the boost, the full gains of a better research technology take decades, not years.
