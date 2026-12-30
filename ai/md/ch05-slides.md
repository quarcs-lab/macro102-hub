# Lecture slides: 5. The Solow Growth Model

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch05/

## In 1960 South Korea was poorer than the Philippines; then it grew more than twice as fast

[6.0% vs 2.5%]
[Growth of GDP per person a year, 1960 to 2023: South Korea and the Philippines. In 1960 they had \$1,408 and \$2,183 per person (dollars of 2021)]

[Did South Korea grow because it saved more and built more machines? And can this go on forever?]

Ask the room first: imagine that it is 1960, and you must bet on one of these two countries. The Philippines is richer. Which one do you choose, and what would you look at?

Then show the number. The numbers are from Figs. 8 and 9 of the book chapter (Penn World Table 11.0): growth of GDP per person from 1960 to 2023, and the 1960 levels in 2021 dollars.

Make the gap concrete. Growing 6 percent a year doubles income about every 12 years; growing 2.5 percent a year doubles it about every 28 years (the rule of 70 from Chapter 3). Over six decades the first country multiplies its income about 40 times, the second about 5 times.

What changed in South Korea? Collect answers, and leave them on the board: more factories, education, exports, government policy, technology. Today's model takes the first answer seriously, investment in machines and buildings, and asks how far it can go. The class comes back to the two countries before the end.

## Today: three questions

- **The Solow model.** Where does capital come from, and can it grow forever?
- **Experiments.** What happens when a country saves more, when its population grows, or when an earthquake strikes?
- **The model meets the data.** Does it explain capital, the race between countries, and the gap between rich and poor?

These are the three acts and the three branches of the mind map on the title slide. Act I builds the model: the production function of Chapter 4 plus one new equation, for capital. Act II runs experiments on it. Act III takes its predictions to data on more than a hundred countries. Acts II and III have two policy questions each.

The headline result is a disappointment and a lesson at the same time: saving and investment can raise income for a while, but not forever.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch05/ch05-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch05/ch05-class-notebook.ipynb", "sections": {"model": ["The basic Solow model", "the-basic-solow-model"], "diagram": ["The Solow diagram", "fig.-1-the-solow-diagram"], "output": ["The Solow diagram with output", "fig.-2-the-solow-diagram-with-output"], "steady": ["Solving the model", "solving-the-model"], "predict": ["What the model predicts", "what-the-model-predicts"], "saving": ["Output after a rise in the investment rate", "fig.-5-output-after-an-increase-in-the-investment-rate"], "wear": ["Output after a rise in the depreciation rate", "fig.-7-output-after-an-increase-in-the-depreciation-rate"], "people": ["The Solow diagram with population growth", "fig.-11-the-solow-diagram-with-population-growth"], "quake": ["The Solow diagram after an earthquake", "fig.-12-the-solow-diagram-after-an-earthquake"], "recovery": ["Output after an earthquake", "fig.-13-output-per-person-after-an-earthquake"], "capital": ["Capital across countries", "fig.-3-explaining-capital-across-countries"], "gap": ["Rich and poor countries, and investment", "key-numbers-how-much-of-the-richpoor-gap-is-due-to-investment"], "oecd": ["Growth in the OECD", "fig.-8-growth-rates-in-the-oecd"], "world": ["Growth around the world", "fig.-9-growth-rates-around-the-world"], "korea": ["Investment in South Korea and the Philippines", "fig.-10-investment-in-south-korea-and-the-philippines"], "america": ["South Korea and the United States", "key-numbers-korea-relative-to-the-united-states"], "end": ["Concluding remarks", "concluding-remarks"]}};

# The Solow model

[Act I]

## Capital is a stock: investment fills it and depreciation drains it

| What the model assumes | Equation |
|:--------------------------------------------|:-----------------------------:|
| Production, as in Chapter 4 | $Y_t = \bar{A}K_t^{1/3}L_t^{2/3}$ |
| Output is consumed or invested | $C_t + I_t = Y_t$ |
| Capital next year (a share $\bar{d}$ wears out) | $K_{t+1} = K_t + I_t - \bar{d}K_t$ |
| A fixed workforce | $L_t = \bar{L}$ |
| A fixed share of output is invested | $I_t = \bar{s}Y_t$ |

[One new idea relative to Chapter 4: capital is no longer given. It is built from past investment.]

Five equations, five unknowns in every year: Y, K, L, C and I. Time runs in years. The parameters are productivity Ā, the depreciation rate d̄ (the share of machines and buildings that wear out each year), the investment rate s̄ and the workforce L̄, plus a starting capital stock K̄₀.

The bathtub picture: the capital stock is the water in the tub, investment is the tap and depreciation is the drain. A stock carries over from year to year; investment and depreciation are flows during a year.

The resource constraint also says that saving equals investment: Y − C = I. There is no government and no trade. The consumption rule C = (1 − s̄)Y is not a separate assumption; it follows from the second and the fifth rows.

The markets for labor and capital are in the background, as in Chapter 4: the wage is the marginal product of labor, and the rental price of capital is the marginal product of capital.

## Two equations hold the whole model

$$y_t = \bar{A}k_t^{1/3} \qquad\qquad \Delta k_{t+1} = \underbrace{\bar{s}y_t}_{\text{investment}} - \underbrace{\bar{d}k_t}_{\text{depreciation}}$$

- $y \equiv Y/L$ and $k \equiv K/L$: output and capital **per person**. Productivity is $\bar{A}$.
- The exponent $1/3$ means **diminishing returns**: each new machine adds less output than the one before.
- $\Delta k$ is the change of capital in a year, or **net investment**: investment minus depreciation.

[The whole model is a race between new machines and broken machines.]

How we get there: divide the production function by L. Because the exponents add to one, L^(2/3)/L = L^(−1/3), so Y/L = Ā (K/L)^(1/3). Then put I = s̄Y into the capital equation and divide by the constant L̄.

The Greek letter Δ means a change from this year to the next. Substituting the first equation into the second gives one equation that moves capital per person from one year to the next: Δk = s̄Ā k^(1/3) − d̄k. Everything else in the chapter is a way of reading that one line.

There is no formula for k year by year. Three tools replace it: the Solow diagram of the first question, the solution for the steady state at the end of this act, and simulations year by year in Act II.

## Islandia builds more tools

[Notebook question 1 · 4 minutes]

[Islandia invests 40 percent of its output, and 10 percent of its capital wears out each year. It starts with capital of 2.7 per person.]

1. **Predict.** Where is capital per person after many years: near 4, near 8, near 16, or does it grow forever?
2. **Test.** Run the cell, and press **Play**.
3. **Explain.** In the first year, investment is larger than depreciation. Does it stay larger when capital grows? Why?

[**Finished early?** Go back to the start, move **s** from 0.4 to 0.2, and press **Play** again. What does capital do now?]

This is the first question, so introduce Islandia: an imaginary island that makes one good, and turns a part of it into tools. Help with the first year: output is 2.7 to the power of 1/3, about 1.39. So investment is 0.56, and depreciation is 0.27. The graph has the Solow diagram and, beside it, output per person over 60 years.

The next slides give the answer. Collect predictions first.

## Wherever it starts, capital per person heads for the same steady state

| Year | It starts at 1 | It starts at 2.7 | It starts at 16 |
|:---|:---:|:---:|:---:|
| 0 | 1.00 | 2.70 | 16.00 |
| 10 | 3.88 | 5.09 | 11.77 |
| 60 | 7.85 | 7.90 | 8.11 |
| 100 | 7.99 | [7.99] | 8.01 |

[The **steady state** is the point where investment just replaces what wears out: here $k^* = 8$. Each new machine adds less output, and so less investment, than the one before. But it adds the same depreciation.]

Compare with the predictions of the room: near 8. The table applies Δk = s̄y − d̄k year after year, with s̄ = 0.4, d̄ = 0.1, and Ā = 1. The first column is Check 1 of the book chapter, and the second one is the economy of the question. The third one starts above the steady state: there depreciation is larger than investment, so capital falls. Capital moves fast at first, then more and more slowly, and settles at 8.000 after 300 years.

The steady state depends on the investment rate: k* is 2.83 with s̄ = 0.2, 8.00 with 0.4, and 14.70 with 0.6. In the extra line of the question, with s̄ = 0.2, capital starts at 2.7 and hardly moves, because its steady state is 2.83.

The takeaway is the key sentence of the chapter. Depreciation grows in proportion to k, a straight line. Investment grows with k^(1/3), which flattens. Sooner or later the line catches the curve. That is diminishing returns at work, the same property we met in Chapter 4.

Ask: what would happen if the exponent on capital were 1, so that investment were a straight line too? (If s̄Ā > d̄, capital would grow forever. That is one way to see where long-run growth would have to come from.)

## Capital grows until investment just replaces what wears out

[Model figure: the Solow diagram with $\bar{A} = 1$ and $\bar{d} = 0.1$. Adapted from Fig. 5.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: both curves are plotted against capital per person k. The curve is investment s̄y = s̄Āk^(1/3), bent because of diminishing returns. The straight line is depreciation d̄k. At k₀ the green bar is net investment, the vertical gap, and the green arrow on the axis shows the direction capital moves. The slider sets the investment rate s̄ from 0.2 to 0.6. The title reports k* and net investment at k₀.

Do live:

1. At s̄ = 0.4, read the title: k* = 8.00, and net investment at k₀ = 2.7 is +0.287. Investment is larger than depreciation, so capital rises.
2. Point at the gap shrinking as k moves right: capital keeps rising, but by less each year, and it stops where the curves cross.
3. Move the slider to 0.6: the investment curve rotates up and k* moves to 14.70. Move it to 0.2: k* = 2.83, almost exactly k₀, so net investment is close to zero (+0.008).
4. Ask: what happens if an economy starts to the right of k*? (Depreciation exceeds investment, so capital falls back.)

## A minister wants more investment

[Notebook question 2 · 3 minutes]

[Islandia invests 40 percent of its output, and people consume 1.2 per person. A minister wants to invest 60 percent, for good.]

1. **Predict.** In the long run, does consumption per person rise to 1.5, stay at 1.2, or fall to 1.0?
2. **Test.** Move the slider **s** from 0.4 to 0.6.
3. **Explain.** What happens to output per person? What is the extra output used for?

[**Finished early?** Which value of **s** gives the highest consumption per person?]

The graph shows the steady state only, so the question is about the long run. In the graph, consumption is the distance between the output curve and the investment curve at the steady state.

The next slides give the answer. Collect predictions first.

## Consumption peaks at a middle investment rate

| Investment rate $\bar{s}$ | 0.2 | 0.33 | 0.4 | 0.6 | 0.7 |
|:------------------------------------|:------:|:------:|:------:|:------:|:------:|
| Output $y^*$ | 1.41 | 1.82 | 2.00 | 2.45 | 2.65 |
| Consumption $c^* = (1-\bar{s})\,y^*$ | 1.13 | [1.22] | 1.20 | [0.98] | 0.79 |

With 60 percent, output is larger, but only 40 percent of it is left for people. The highest consumption needs $\bar{s} = \tfrac{1}{3}$: economists call it the **golden rule**.

[Past some point, more saving means more machines to repair, and less to consume.]

Compare with the predictions of the room: consumption falls from 1.20 to 0.98. The numbers are the slider titles of Fig. 2, and for 0.33 the graph of the class notebook.

The formula behind the table is c* = (1 − s̄) s̄^(1/2) (Ā³/d̄)^(1/2). It uses the solution for y* that comes at the end of this act.

The calculus, for those who want it: maximize (1 − s) s^(1/2). The derivative is s^(−1/2)[(1 − s)/2 − s] = 0, so s = 1/3. With Cobb-Douglas, the consumption-maximizing investment rate equals capital's exponent. Economists call it the golden rule.

Why consumption falls at high s̄: the capital stock grows, but so does the amount that must be replaced every year, d̄k*. Beyond s̄ = 1/3, the extra output from more capital is smaller than the extra investment needed to keep it.

Careful with policy conclusions: comparing steady states ignores the transition. Raising s̄ toward 1/3 lowers consumption today in exchange for more later.

## Consumption is the gap between output and investment

[Model figure: the Solow diagram with output, $\bar{A} = 1$ and $\bar{d} = 0.1$. Adapted from Fig. 5.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the top curve is output y = Āk^(1/3). Below it are the investment curve s̄y and the depreciation line d̄k, as in Fig. 1. At k*, the black bar between output and investment is steady-state consumption c*. The slider sets s̄ from 0.1 to 0.7; the title reports y*, investment and c*.

Do live:

1. At s̄ = 0.4: y* = 2.00, investment 0.80, consumption 1.20.
2. Move s̄ up step by step and read c* in the title: 0.90 at 0.1, 1.13 at 0.2, 1.21 at 0.3, 1.20 at 0.4, then 1.12, 0.98 and 0.79.
3. Point out that y* keeps rising all the way, while c* rises and then falls.

## More investment does not always mean more consumption

[A country that invests more can always consume more in the end.]

[Only up to a point. In the long run, consumption per person is highest at an investment rate of one third. Below this rate, more investment helps. Above it, output still rises, but people consume [less].]

The myth confuses output with consumption. From 0.4 to 0.6, output rises from 2.00 to 2.45, and consumption falls from 1.20 to 0.98. Output per person rises with every increase in s̄, but people consume (1 − s̄)y.

Ask: why might a government still want a high investment rate? (A country far below its steady state, or one that expects to need capital in the future, may accept lower consumption now; and the golden rule ignores how people value consumption today against consumption later.) The point here is narrower: more investment is not free.

## Two plans for Islandia

[Notebook question 3 · 3 minutes]

[Plan 1 doubles the investment rate, from 0.4 to 0.8. Plan 2 doubles productivity, from 1 to 2. Today, output per person is 2.]

1. **Predict.** In the long run, how many times as large is output: 1.4, 2, or 2.8? Answer for each plan.
2. **Test.** Move **s** to 0.8, and divide the new output by 2. Move **s** back to 0.4, move **A** to 2, and do the same.
3. **Explain.** Which plan is stronger? What does Islandia do with the extra output of Plan 2?

[**Finished early?** Set **A** back to 1, and **d** to 0.2. What happens?]

The graph gives the level of output, and the prediction is a factor. So 2.83 for Plan 1 is not the 2.8 of the prediction: students must divide by 2.

The next slides give the answer. Collect predictions first.

## Productivity counts three times as much as investment

| In the long run, $y^*$ changes when | it doubles | it rises by 1% |
|:------------------------------|:----------:|:----------:|
| the investment rate $\bar{s}$ | × 1.41 | +0.5% |
| productivity $\bar{A}$ | [× 2.83] | [+1.5%] |
| the depreciation rate $\bar{d}$ | × 0.71 | −0.5% |
| the number of workers $\bar{L}$ | × 1 | 0 |

[Productivity works twice. Each machine makes more, and a part of the extra output pays for more machines.]

Compare with the predictions of the room: 1.4 for Plan 1, and 2.8 for Plan 2. In the notebook, output goes from 2 to 2.83, and from 2 to 5.66. Do not mix up the two numbers: 2.83 is the level in Plan 1, and the factor in Plan 2.

The next slide shows where the numbers come from. Read the last column as elasticities: take logs of the steady-state formulas, ln y* = (1/2) ln s̄ + (3/2) ln Ā − (1/2) ln d̄. The chapter checks them with 1 percent changes: +0.499%, +1.504% and −0.496%.

Why 3/2 for productivity? Write y* = Ā × (k*)^(1/3). Productivity raises output directly (exponent 1), and the extra output means more investment, more capital and more output again (another 1/2). Investment works only through the second channel, and diminishing returns shrink it to 1/2.

In Chapter 4, with capital given, the exponent on Ā was 1. Once capital responds to productivity, productivity matters even more. That is the main lesson for Act III.

Which curve moves? With s̄, the investment curve. With Ā, the investment curve and the output curve. With d̄, the depreciation line. With L̄, none.

The row of the workers: a bigger economy has proportionally more capital and output, but per person nothing changes. That is constant returns to scale.

## The same steady state in five steps, for every country

| Step | Reason |
|:---------------------------------------------|:-----------------------------------------------|
| $\bar{s}\bar{A}(k^*)^{1/3} = \bar{d}k^*$ | investment just replaces depreciation |
| $(k^*)^{2/3} = \bar{s}\bar{A}/\bar{d}$ | divide by $\bar{d}$ and by $(k^*)^{1/3}$ |
| $k^* = \left(\bar{s}\bar{A}/\bar{d}\right)^{3/2}$ | raise both sides to the power $3/2$ |
| $y^* = \bar{A}(k^*)^{1/3} = \bar{A}^{3/2}\left(\bar{s}/\bar{d}\right)^{1/2}$ | put $k^*$ into the production function |
| $k^* = 4^{3/2} = 8, \quad y^* = 4^{1/2} = 2$ | $\bar{s} = 0.4$, $\bar{d} = 0.1$, $\bar{A} = 1$ |

[The exponents tell the story: $3/2$ for productivity, and only $1/2$ for investment.]

Write the first line on the board, and let students do the second one. The algebra in one breath: divide both sides by d̄ and by (k*)^(1/3), so (k*)^(2/3) = s̄Ā/d̄. Raise both sides to the power 3/2. For y*, put k* into the production function: the exponents multiply, (3/2)(1/3) = 1/2, and Ā × Ā^(1/2) = Ā^(3/2).

The numbers are the first key numbers of the book chapter: k* = 8.00, y* = 2.00, c* = 1.20, k*/y* = 4.00 = s̄/d̄, r* = 8.3%.

The real interest rate: a unit of output saved becomes a unit of capital, which earns its marginal product, (1/3) y/k. In the steady state y/k = d̄/s̄. So a country that invests more ends up with a lower return on its last unit of capital. Keep this in mind for the capital-flows question of Chapter 4.

The capital-output ratio s̄/d̄ does not depend on productivity at all. Act III tests it with data.

# Experiments

[Act II]

## Every experiment follows the same three steps

1. **Which curve moves?** Only the one with the number that changed.
2. **Follow the arrows.** Capital grows where investment is larger than depreciation, and falls where it is smaller.
3. **Check the algebra.** The formulas give the new steady state.

| What changes | What moves in the diagram |
|---|---|
| investment rate $\bar{s}$, productivity $\bar{A}$ | the investment curve |
| depreciation $\bar{d}$, population growth $\bar{n}$ | the depreciation line |
| an earthquake | no curve: the economy jumps to the left |

This is the recipe for every exercise in the chapter. Students who follow it rarely go wrong.

Population growth n̄ appears later in this act; it works like extra depreciation. The earthquake is the only experiment in which no curve moves: it changes where the economy is, not where it is going.

Ask a quick check: which curve moves if the government taxes investment so that s̄ falls? (The investment curve rotates down.)

## Islandia saves more, for good

[Notebook question 4 · 4 minutes]

[Islandia is in its steady state. This year it raises its investment rate from 40 to 50 percent, and keeps it there.]

1. **Predict.** How much higher is output per person after 60 years: 5, 12, or 25 percent? When is growth fastest: at the start, later, or never?
2. **Test.** Move the slider **s** from 0.4 to 0.5.
3. **Explain.** The investment rate stays at 50 percent. Does the growth rate also stay the same? Why?

[**Finished early?** Move **s** to 0.3, as after a tax on investment. When does output fall fastest?]

Ask for a sketch first, with 60 years on the horizontal axis. Common sketches are a straight line that rises for ever, and a jump in the first year.

The next slides give the answer. Collect predictions first.

## A higher investment rate raises the level of income, not its long-run growth

| New investment rate (before: 0.4) | 0.3 | 0.5 | 0.6 | 0.8 |
|:----------------------------------------|:-------:|:-------:|:-------:|:-------:|
| Growth in the first year | −0.8% | [+0.8%] | +1.6% | +3.2% |
| New steady state of output (before: 2) | 1.73 | [2.24] | 2.45 | 2.83 |
| Growth in the long run | 0 | [0] | 0 | 0 |

[From 0.4 to 0.5, output rises by 12 percent: $1.25^{1/2} \approx 1.12$. Growth is fastest at the start, and then it goes back to zero.]

The numbers are the slider titles of Fig. 5, where the change comes in 2030. In the class notebook, output is 2.23 after 60 years with an investment rate of 0.5, very near 2.24: a rise of 12 percent. With 0.6, as in Figs. 4 and 5 of the chapter, capital rises by a factor of 1.5^(3/2) ≈ 1.84, and output by 1.5^(1/2) ≈ 1.22.

Compare with the sketches of the room: growth is fastest immediately after the change, when the gap between investment and depreciation is widest, and it falls toward zero as capital approaches the new steady state. There is no jump in the first year: capital takes time to build.

Policy reading: a reform that permanently raises investment, through taxes or better financial markets, gives a period of faster growth and a permanently higher income level. Both are valuable; neither is permanent faster growth.

## Output rises to a higher level, and growth fades back to zero

[Model figure: simulation of $\Delta k = \bar{s}y - \bar{d}k$, with $\bar{A} = 1$, $\bar{d} = 0.1$ and $\bar{s} = 0.4$ until 2030. Adapted from Fig. 5.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: panel (a) is the Solow diagram with output; the old investment curve is dashed and the new one solid. Panel (b) is output per person, year by year, from 2015 to 2115. The slider sets the new investment rate s̄′ from 0.3 to 0.8; the buttons switch panel (b) between a ratio and a linear scale. The title reports the old and new steady states and the growth rate in 2031.

Do live:

1. At s̄′ = 0.6: y* = 2.00 → y** = 2.45, and growth in 2031 is +1.6 percent.
2. On the ratio scale, point at the slope: steepest right after 2030, flattening toward zero. By 2100 the line is almost flat.
3. Move s̄′ to 0.8: y** = 2.83 and growth in 2031 of +3.2 percent, but the path still flattens.
4. Move s̄′ to 0.3: output falls toward 1.73, with growth of −0.8 percent in 2031. That is the textbook's exercise on a tax that discourages investment.

## Saving more raises income, but not growth forever

[A country that saves more grows faster forever.]

[It grows faster only on the way to its new steady state. The **level** of income is higher for good. The **growth rate** is higher only for a while.]

This is the most common misreading of the Solow model, and a common claim in policy debates. The distinction between a level effect and a growth effect is the key idea to take away from Act II.

Ask: if growth eventually returns to zero, is the higher saving rate still worth it? (Output and capital are permanently higher; whether people are better off depends on the consumption sacrificed during the transition, as the answer to the question about the minister showed.)

## Capital accumulation cannot be the engine of long-run growth

- In the steady state, $k^*$, $y^*$, and $c^*$ do not change: growth per person is **zero**.
- More investment gives growth for a while. Then diminishing returns end it.
- But rich countries have grown for well over a century (Chapter 3). So something else must raise output per person.

[The Solow model rules out its own candidate for lasting growth. This is a result, too.]

This is the headline negative result. It surprises many students, because saving and investing look like the obvious recipe for getting rich.

The intuition in one sentence: every new machine needs the same maintenance, but adds less output than the last one, so eventually all new investment goes to replacing worn-out capital.

Where to look instead: productivity, Ā. If Ā keeps rising, the investment curve keeps rotating up, and capital and output keep growing. Chapter 6 models where rising productivity comes from: new ideas.

Ask: does this mean saving does not matter? (No. It matters for the level of income, and for growth during a transition, as the last question showed.)

## Experiment: capital wears out faster

[Suppose severe storms make machines and buildings wear out faster: the depreciation rate rises from 0.10 to 0.15 in 2030. Which curve moves? What happens to output per person, and is the change fastest at the start or at the end?]

Use the recipe of three steps from the start of the act. The depreciation line rotates up; the investment curve does not move. At the old k*, depreciation now exceeds investment.

## Faster depreciation lowers output, quickly at first

[Model figure: simulation of $\Delta k = \bar{s}y - \bar{d}k$, with $\bar{A} = 1$, $\bar{s} = 0.4$ and $\bar{d} = 0.1$ until 2030. Adapted from Fig. 5.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: panel (a) is the Solow diagram, with the old depreciation line dashed and the new one solid. Panel (b) is output per person over time. The slider sets the new depreciation rate d̄′ from 0.06 to 0.20; the buttons switch the scale.

Do live:

1. At d̄′ = 0.15: y* = 2.00 → y** = 1.63, and growth in 2031 is −1.7 percent.
2. Switch between the ratio and the linear scale. On the ratio scale, the steep slope right after 2030 shows the fastest decline.
3. Move d̄′ to 0.06: depreciation falls, and output rises to 2.58, the same experiment in reverse.

In panel (a), capital falls to about 54 percent of its old level, because (0.10/0.15)^(3/2) ≈ 0.54.

## The farther from the steady state, the faster an economy moves

$$g_{k} = \frac{\Delta k_{t+1}}{k_t} = \bar{d}\left[\left(\frac{k^*}{k_t}\right)^{2/3} - 1\right]$$

| Capital per person | 50% of $k^*$ | 95% of $k^*$ | 150% of $k^*$ |
|---|:---:|:---:|:---:|
| Growth of $k$ a year | [+5.87%] | +0.35% | −2.37% |

[**Transition dynamics:** below its steady state an economy grows, and above it an economy shrinks. The larger the distance in percent, the faster it moves.]

Derivation: divide Δk = s̄y − d̄k by k to get the growth rate, s̄Āk^(−2/3) − d̄. The steady-state condition says s̄Ā = d̄(k*)^(2/3). Substitute, and the growth rate depends only on k*/k.

The numbers are Check 3 of the chapter, which compares the formula with growth computed directly from the model: they agree to two decimals.

Output per person grows about a third as fast as capital, g_y ≈ (1/3) g_k, by the growth rule for powers.

This one formula explains the experiments with s̄ and with d̄ (for home): right after the change, the economy is farthest from its new steady state, so it moves fastest. It is also the tool Act III takes to cross-country data.

## Population growth works like extra depreciation

$$\Delta k_{t+1} = \bar{s}y_t - (\bar{n} + \bar{d})\,k_t \qquad\Longrightarrow\qquad y^* = \bar{A}^{3/2}\left(\frac{\bar{s}}{\bar{n}+\bar{d}}\right)^{1/2}$$

- Investment now has two jobs. It replaces worn-out capital, and it gives each new person as much capital as everyone else has.
- With $\bar{n} = 0.02$ and $\bar{d} = 0.08$, $\bar{n} + \bar{d} = 0.10$: the same steady state as before, $k^* = 8$ and $y^* = 2$.

Derivation: the growth rate of a ratio is the difference of the growth rates, g_k = g_K − g_L. Capital grows at s̄Y/K − d̄, the population at n̄. Use Y/K = y/k and multiply by k.

The production function per person does not change. Only the drain on capital per person gets bigger: d̄ is replaced by n̄ + d̄.

The starting values are the ones of Fig. 11 in the chapter, chosen so that the baseline matches Fig. 1.

## Population growth: richer or poorer?

[The population grows faster: 3% a year and not 2%. What happens to income per person in the steady state? And to total GDP?]

Let students vote. Some think more people means more output and more income. Ask them to separate the two questions: income per person and total income.

## Faster population growth lowers income per person

[Model figure: the Solow diagram with population growth, $\bar{A} = 1$, $\bar{s} = 0.4$ and $\bar{d} = 0.08$. Adapted from Fig. 5.11 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the solid straight line is (n̄ + d̄)k; the dashed gray line is d̄k alone, the case without population growth. The slider sets n̄ from 0 to 5 percent. The title reports k*, y* and the growth rate of total GDP.

Do live:

1. Start at n̄ = 0.02: k* = 8.00 and y* = 2.00; total GDP grows at 2.0 percent a year.
2. Move to 0.03: the line rotates up, k* falls to 6.93 and y* to 1.91.
3. Move to 0: the line falls back to d̄k, and y* = 2.24.
4. Read the end of the title as you move: total GDP grows at n̄, whatever its value.

## A faster-growing population makes an economy bigger, not richer per person

Each new person needs machines too. So population growth $\bar{n}$ works like extra depreciation: the line in the diagram is now $(\bar{n}+\bar{d})\,k$.

| Population growth, a year | 0% | 1% | 2% | 3% | 5% |
|:---|:---:|:---:|:---:|:---:|:---:|
| Income per person $y^*$ | 2.24 | 2.11 | 2.00 | [1.91] | 1.75 |
| Growth of total GDP | 0% | 1% | 2% | 3% | 5% |

[From 2% to 3%, income per person falls by about 5 percent. Total GDP grows with the number of people.]

The numbers are the slider titles of Fig. 11 and Check 4 of the book chapter (y* = 1.907, −4.7 percent), with d̄ = 0.08. With n̄ = 0.02, the sum is 0.10, so the steady state is the one of the first question. From 2 to 3 percent, y* falls because (0.10/0.11)^(1/2) ≈ 0.95. Total GDP is Y = yL, and y is constant in the steady state, so Y grows at n̄.

Two separate messages. Per person: faster population growth dilutes capital, so y* is lower. In total: output, capital and population all grow at n̄, so a growing population gives a growing economy, but still no growth per person.

Constant returns to scale are behind the second message: an economy with 100 times more people and 100 times more machines has the same output per person. Chapter 6 shows how ideas break this, because an idea can be used by everyone at once.

## Does slower population growth make countries richer?

[In the model, a lower $\bar{n}$ raises income per person. Should governments try to slow population growth?]

### What the evidence suggests
- Across countries, faster population growth goes with lower income.
- In East Asia, fewer births raised the share of adults of working age.
- This may explain a part of its fast growth.

### Why it is contested
- Income also lowers birth rates: causality runs both ways.
- Simulated effects of lower fertility are positive but modest.
- More people also means more inventors of new ideas.

Left column: Mankiw, Romer and Weil (1992, Quarterly Journal of Economics) estimate the Solow model across countries and find that population growth enters with the predicted negative sign. Bloom and Williamson (1998, World Bank Economic Review) argue that the "demographic dividend", a rising share of working-age people as birth rates fell, accounts for a sizeable part of East Asia's growth miracle.

Right column: as countries get richer, families have fewer children, so the correlation does not prove that population growth causes poverty. Ashraf, Weil and Wilde (2013, Population and Development Review) simulate a fall in fertility in a typical high-fertility country and find gains in income per person that are real but modest, and slow to arrive. Kremer (1993, Quarterly Journal of Economics) argues that over the very long run, more people meant faster technological progress, the subject of Chapter 6.

For the policy students: coercive population policies have large human costs. Most of the gains in the evidence come from voluntary falls in fertility, through education and health. Ask: which policy levers would you consider, and how would you measure their effects on income?

## An earthquake

[Notebook question 5 · 4 minutes]

[An earthquake destroys three quarters of the capital of Islandia. No person is hurt.]

1. **Predict.** By how much does output per person fall in that year: 10, 37, or 75 percent? Draw the path of the next 60 years.
2. **Test.** Move the slider **k**, the capital of year 0, from 8 to 2.
3. **Explain.** Compare the parts of capital and of output that are lost. Which one is larger, and why?

[**Finished early?** Move **k** to 1, so that seven eighths of the capital are lost. Which part of output is left?]

The most common guess is 75 percent. Use the recipe of three steps: which curve moves? While they work, ask also in which years growth is fastest. The text above the graph gives the level of output in year 0, so students compare it with 2.

The next slides give the answer. Collect predictions first.

## Losing 75 percent of the capital costs 37 percent of output

| Part of the capital that is destroyed | 10% | 25% | 50% | 75% | 90% |
|:-----------------------------------------|:------:|:------:|:------:|:------:|:------:|
| Output in that year, % of the old level | 97% | 91% | 79% | [63%] | 46% |

$$\frac{y_{\text{after}}}{y^*} = (1 - \text{part destroyed})^{1/3}: \qquad (1/4)^{1/3} \approx 0.63$$

[The last machines added the least output, so the first loss costs the least. No curve moves, and the steady state is the same as before.]

Compare with the predictions of the room: a fall of 37 percent, from 2 to 1.26. The numbers for 10, 50, and 90 percent are the slider titles of Fig. 12, and the other two come from the same formula. This is diminishing returns in reverse.

The same property that stops growth in the Solow model also cushions disasters: when capital is scarce, each remaining machine is worth more.

Ask: which share of capital must be destroyed to halve output? ((1 − share)^(1/3) = 1/2, so the share is 1 − 1/8 = 87.5 percent. This is the extra line of the question, where capital falls to 1.)

The model's earthquake hurts no one. Real disasters kill people and destroy human capital and institutions too; the policy slide after this experiment comes back to this.

## No curve moves: the economy jumps below its steady state

[Model figure: the Solow diagram with output, $\bar{A} = 1$, $\bar{s} = 0.4$ and $\bar{d} = 0.1$. Adapted from Fig. 5.12 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the Solow diagram with output, investment and depreciation. The slider sets the share of capital destroyed, from 10 to 90 percent. The economy starts at k* = 8 and jumps to the left; the title reports the new capital and output relative to y*.

Do live:

1. At a share of 0.5: k falls from 8.0 to 4.0, and output falls to 79 percent of y*. It is a fall of 21 percent, not 50.
2. Point at the gap between investment and depreciation at k = 4: it is positive, so capital grows back.
3. Move the share to 0.9: output falls to 46 percent of y*.

## After the disaster: how long to recover?

[After it loses half of its capital, the economy grows back to the same steady state. When is growth fastest? Does a disaster that is twice as large take twice as long?]

Use the principle of transition dynamics: the farther below the steady state, the faster the growth. Ask students to sketch the path of output on a ratio scale.

## Output drops at once, then grows back fastest right after the shock

[Model figure: simulation of $\Delta k = \bar{s}y - \bar{d}k$, with $\bar{A} = 1$, $\bar{s} = 0.4$, $\bar{d} = 0.1$ and capital destroyed in 2030. Adapted from Fig. 5.13 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: output per person from 2015 to 2115, with the disaster in 2030. The slider sets the share of capital destroyed; the buttons switch between a ratio and a linear scale. The title reports the fall in 2030 and the year output is back within 1 percent of y*.

Do live:

1. Share 0.5: output falls by 21 percent in 2030 and is back within 1 percent of y* in 2073.
2. On the ratio scale, point at the steepest slope right after the drop.
3. Compare 0.1, 0.5 and 0.9: recovery years 2048, 2073 and 2084.

## A disaster five times as large does not take five times as long

| Part of the capital that is destroyed | 10% | 25% | 50% | 75% | 90% |
|:-----------------------------------------|:------:|:------:|:------:|:------:|:------:|
| Fall of output in the first year | 3% | 9% | 21% | [37%] | 54% |
| Years until the loss is below 1% | [18] | 32 | [43] | 50 | 54 |

[A larger shock leaves the economy farther below its steady state, so it grows faster.]

The numbers are the slider titles of Fig. 13, where the disaster comes in 2030 and output is back in 2048, 2073, and 2084 after a loss of 10, 50, and 90 percent. The other two columns come from the same simulation. Question 5 is the column of 75 percent. Growth is fastest in the first year after the earthquake: 4.8 percent there. From a 10 percent loss, recovery to within 1 percent takes 18 years; from a 50 percent loss, 43 years; from a 90 percent loss, 54 years. Nine times the destruction adds only three times the recovery time.

This is the principle of transition dynamics in its cleanest form: no parameter changed, so the economy returns to exactly where it was. Only the starting point moved.

## Fast rebuilding is not a gain from the disaster

[After an earthquake, the economy grows unusually fast for years. So the disaster was, in the end, good for the economy.]

[The fast growth only makes up for the loss. Output returns to the *same* steady state. In every year of the recovery, the economy produces less than without the disaster.]

This is a version of the broken-window fallacy: rebuilding creates measured activity, but the resources used to rebuild could have produced something else.

On the ratio scale of Fig. 13, the recovery path lies below the no-disaster line every year after 2030. Add up the gap and you get the total loss.

Ask: is there any way a disaster could leave a country better off in the long run? (Only if it changes a parameter, for example if rebuilding brings better technology or better institutions. That would be a change in Ā or s̄, not the disaster itself.)

## Rebuilding after wars and disasters

[Cities that were destroyed by bombs often recovered within a generation. Does a government have to help after a disaster?]

### What the evidence suggests
- Within decades, Hiroshima and Nagasaki had their old place among the cities of Japan again.
- The most heavily bombed parts of Vietnam caught up with the rest.

### Why it is contested
- Severe cyclones leave losses of income that last.
- A disaster that brings a revolution has effects that last.
- Lives, skills, and institutions are not machines.

Left column: Davis and Weinstein (2002, American Economic Review) show that Japanese cities bombed in World War II, including Hiroshima and Nagasaki, returned to their prewar relative size within a few decades. Miguel and Roland (2011, Journal of Development Economics) find that by 2002, the most heavily bombed districts of Vietnam did not differ from the others in poverty, consumption or literacy.

Right column: Hsiang and Jina (2014, NBER Working Paper 20352) study 6,700 cyclones and find that national incomes do not recover to their pre-disaster trend for decades. Cavallo, Galiani, Noy and Pantano (2013, Review of Economics and Statistics) find that even very large natural disasters have no significant long-run effect on growth, unless they are followed by a radical political revolution.

In Solow terms: if a disaster only destroys capital, the economy rebuilds. If it also lowers Ā or s̄, through lost skills, broken institutions or lasting risk, the steady state itself falls.

For the policy students: reconstruction aid can speed up the transition, but the long-run outcome depends on whether the parameters, institutions and productivity, survive. Ask: what would you protect first after a disaster?

# The model meets the data

[Act III]

## A first test: who has the most capital?

$$\bar{s}y^* = \bar{d}k^* \quad\Longrightarrow\quad \frac{K^*}{Y^*} = \frac{\bar{s}}{\bar{d}}$$

[If capital wears out at a similar speed everywhere, which countries have the most capital for each dollar of output?]

In the steady state, capital is worth s̄/d̄ years of output. In Islandia this is 0.4/0.1, or 4 years. Productivity drops out.

Students should answer: the countries that invest the most. Ask them to name some candidates before the figure appears. Singapore, China and South Korea usually come up.

## Countries that invest more hold more capital per unit of output

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`csh_i`, `rgdpo`; Feenstra, Inklaar and Timmer 2015); investment rate averaged 1990–2023, capital-output ratio in 2023; capital is our perpetual-inventory estimate. Line: the model's $K/Y = s/d$. Chart inspired by Fig. 5.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: each dot is a country. The horizontal axis is its average investment rate since 1990, the vertical axis its capital-output ratio in 2023. The straight line is the model's prediction K/Y = s/d. The slider sets the depreciation rate d from 0.04 to 0.12; a lower d makes the line steeper (its slope is 1/d).

Do live:

1. Point at the upward slope of the cloud: the prediction holds.
2. Hover over the far right: Singapore, China and South Korea invest the most and hold the most capital per unit of output. The United States lies in the middle.
3. Move the slider: a depreciation rate of about 7 to 9 percent makes the line run through the middle of the cloud.
4. Hover over countries far from the line, and ask why (measurement, recent changes in investment, natural resources).

Data caveat: capital is not observed directly. The chapter builds it from past investment, with 5 percent depreciation, and that choice affects the vertical axis.

## The model explains capital well, and income gaps poorly

$$\frac{y^*_{rich}}{y^*_{poor}} = \left(\frac{\bar{A}_{rich}}{\bar{A}_{poor}}\right)^{3/2} \times \left(\frac{\bar{s}_{rich}}{\bar{s}_{poor}}\right)^{1/2}$$

$$115 \;\approx\; \underset{\text{productivity}}{70} \;\times\; \underset{\text{investment}}{1.6}$$

- In 2023, the five richest countries had 115 times the income of the five poorest.
- They invest only [2.7] times as much, and $2.7^{1/2} \approx 1.6$. The rest is productivity.

[Investment explains how much capital a country has. It does not explain why a country is rich.]

The numbers are the key numbers of the chapter. The five richest: Luxembourg, Norway, Singapore, Qatar and Ireland. The five poorest: South Sudan, Yemen, Burundi, the D.R. of the Congo and the Central African Republic. Venezuela is dropped, because its GDP data broke down during hyperinflation; always look at your data.

The textbook, with older data, finds 75 = 37.5 × 2. Our gap is bigger (115), but the lesson is the same: investment explains a small factor, productivity a large one. The two factors are rounded; 1.64 × 70 ≈ 115.

The formula is the last line of the five steps, written for two countries with the same depreciation rate and divided.

The part of productivity is larger here than in the production model of Chapter 4. Why? There, part of the capital gap counted as "capital". In the Solow model, capital is itself partly caused by productivity, so that part moves to the productivity side of the ledger.

Data caveat: a few tiny economies report investment rates far above 100 percent of GDP (Bermuda in 2000). None is among the ten countries here, but drop such rows before averaging over all countries.

## Do poor countries catch up?

[Notebook question 6 · 4 minutes]

[In 1960, Portugal was poorer than Switzerland, and Burundi was far poorer than both. Look at growth until 2023.]

1. **Predict.** Which of the three grew fastest, and which slowest? Draw the cloud of 110 countries: income in 1960, and growth.
2. **Test.** Run the cell, and choose each one under **Find a country**. Then look at the orange points: early members of the OECD, mostly rich countries.
3. **Explain.** In the model, a country far below its steady state grows fast. Do poor countries grow fast?

[**Finished early?** Press **Play** for later starting years. Does your answer change?]

Collect the order of the three countries first. Then ask for the slope of the cloud: falling, flat, or rising. The horizontal axis is income in the first year, on a ratio scale, and the vertical axis is growth.

The next slides give the answer. Collect predictions first.

## The rich world converged, and the whole world did not

| | GDP per person, 1960 | Growth a year to 2023 |
|:---|:---:|:---:|
| Switzerland | \$25,405 | [2.0%] |
| Ireland | \$7,504 | 4.7% |
| Portugal | \$5,075 | [3.2%] |
| **South Korea** | \$1,408 | 6.0% |
| **Burundi** | \$808 | [0.3%] |

- **The 24 early members of the OECD:** the poorer ones grew faster and came closer to the rich ones. They **converged**, and the line falls.
- **All 110 countries:** poor countries are at the top and at the bottom. The line is almost flat.

Compare with the predictions of the room. Portugal grew fastest of the three, and Burundi, the poorest, grew slowest. Then compare the clouds. South Korea joined the OECD later, in 1996, so it is not an orange point. Burundi is a gray point of the figure around the world.

The usual explanation for the first group: these countries have similar steady states, and the poorer ones were farther below theirs in 1960.

The numbers are the hover values of Fig. 8 (Penn World Table 11.0, 2021 dollars). The regression line for 1960 has a slope of −2.2 and an R² of 0.50.

Sample selection: the textbook's 24 were OECD members by the 1970s, already rich or catching up fast. Colombia, Chile, Costa Rica and Mexico, which joined later, were about as poor as Portugal or Greece in 1960, but grew only 1.5 to 2.4 percent a year. A sample chosen because its members became rich will tend to show catch-up. Here the slope barely changes when the later members are added, but the cloud is wider.

Data note: with Penn World Table 11.0, the 1960 incomes differ from the textbook's (which uses version 10.0 and 2019), but the pattern is the same.

## Within the OECD, the countries that started poorer grew faster

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpo` / `pop`, 2021 dollars; Feenstra, Inklaar and Timmer 2015); OECD members: [OECD, Members and partners](https://www.oecd.org/en/about/members-partners.html). Chart inspired by Fig. 5.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: each dot is an OECD country. The horizontal axis is GDP per person in the starting year, on a ratio scale; the vertical axis is average growth a year from then to 2023. The line is a regression line. Press play to move the starting year from 1960 to 2000, or drag the slider. The later members start hidden: click "Joined the OECD later" in the legend.

Do live:

1. 1960: Portugal, Türkiye, Greece, Japan, Spain and Ireland were the poorest and grew about 3 percent a year or more (Ireland 4.7 percent). The United States, Canada, New Zealand and Switzerland were the richest and grew about 2 percent or less.
2. Hover over the line: for 1960 it falls about 2.2 percentage points of growth for every tenfold difference in starting income.
3. Press play: the line slopes down for every starting year.
4. Click "Joined the OECD later". South Korea, the poorest in 1960, grew fastest (6.0 percent a year). Mexico grew only 1.5 percent from a similar start as Spain.

## Across the world, poorer countries did not grow faster on average

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpo` / `pop`, 2021 dollars; Feenstra, Inklaar and Timmer 2015). Chart inspired by Fig. 5.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the same chart for every country with data; OECD members in one color, the rest of the world in another. Click an entry in the legend to hide or show a group. Press play to change the starting year; the number of countries rises from 110 in 1960 to 181 from 1990.

Do live:

1. 1960: point at the cloud: poor countries are spread from fast growers to countries whose income fell. The line is nearly flat.
2. Hover over the top: South Korea 6.0 percent, China 5.9, Singapore 5.7, Botswana 5.5. Hover over the bottom: the D.R. of the Congo −1.8 percent, the Central African Republic −0.5.
3. Hide the OECD and ask which countries are the fast growers. South Korea is the subject of the next question.
4. Press play: the grey line (all countries) tilts down for later starting years, but it always stays flatter than the OECD line of the previous chart.

## Most poor countries seem close to a low steady state, not far below a high one

- With the *same* steady state for all, the poorest would grow the fastest. Most did not.
- The model has another answer: their own steady state is low, because investment and productivity are low.
- South Korea, China, Singapore, and Botswana grew very fast. Their steady state probably **moved up**.

[Convergence is **conditional**: each country moves to *its own* steady state.]

This is the main interpretation of Fig. 9. Economists distinguish unconditional convergence (poor countries catch up with rich ones, period), which the world data reject, from conditional convergence (countries grow faster the farther they are below their own steady states), which the Solow model predicts.

Policy reading: for most poor countries, catching up requires changing the steady state itself, through investment and above all productivity, rather than waiting for transition dynamics to do the work.

Mankiw, Romer and Weil (1992) show that, once differences in saving and population growth are held constant, poorer countries do tend to grow faster, at a slow rate.

## Being poor is not enough to grow fast

[Poor countries grow faster than rich ones, so the gaps close if we wait.]

[This is true only when a country is far below its *own* steady state. Burundi was very poor in 1960, and it grew by only [0.3 percent] a year. Waiting does not move a steady state. More investment and higher productivity do.]

Burundi: 808 dollars per person in 1960 and 991 in 2023 (dollars of 2021, Penn World Table 11.0), the data of the figure around the world.

The mistake comes from a correct sentence, that the economy grows fast far below its steady state. Students forget whose steady state it is.

Ask: what would you need to know about a poor country before you say that it will grow fast? (Its investment rate, its population growth, and its productivity. They tell where its own steady state is.)

## South Korea and the Philippines

[Notebook question 7 · 4 minutes]

[Both countries were poor in 1960. The model tells us to look at investment.]

1. **Predict.** Which of the two invested more in 1960? In which decade did South Korea invest the largest share of its GDP: the 1970s, the 1990s, or the 2010s?
2. **Test.** Run the two cells: first investment, and then growth in each decade.
3. **Explain.** Use the Solow diagram: when was growth fastest in South Korea, and what happened to growth after that? Why?

[**Finished early?** Write **"China"** in the place of the Philippines, and run both cells again. What is different?]

This is the case of the first slide. The recipe helps: which curve moves, and where is the country compared with its new steady state? The growth rates here come from national prices, so their average is lower than the 6.0 and 2.5 percent of the first slide.

The next slides give the answer. Collect predictions first.

## South Korea invested more, grew fast, and then slowed down

| Percent | 1960s | 1970s | 1980s | 1990s | 2000s | 2010s |
|:------------------------------------|:-------:|:-------:|:-------:|:-------:|:-------:|:-------:|
| Investment in South Korea | 19 | 29 | 34 | [42] | 36 | 34 |
| Investment in the Philippines | 17 | 17 | 15 | [17] | 17 | 21 |
| Growth in South Korea | 4.9 | 7.6 | [8.6] | 6.6 | 4.2 | [2.1] |
| Growth in the Philippines | 1.8 | 3.3 | −0.9 | 0.5 | 2.8 | 3.0 |

[Averages: investment as a share of GDP, growth per person a year.]

[The investment curve of South Korea moved up. Far below the new steady state, growth was fast. Then it slowed down.]

Compare with the predictions of the room. In the year 1960 the Philippines invested more: 15.0 percent of GDP, against 10.6 percent in South Korea. South Korea invested the most in the 1990s, 42 percent of GDP on average.

The numbers are the two tables of the class notebook (Penn World Table 11.0). Read the first and the third row only. The growth rates come from national prices, which follow one country over time. The 6.0 and 2.5 percent of the first slide come from international prices, which compare countries, so they differ: the average of the six decades is 5.7 percent in South Korea, and 1.8 in the Philippines.

Be honest about the timing: investment rose for 30 years, and not in one step, so the steady state moved up again and again. This is why growth was fast for so long. Productivity rose too, as the next slides show.

China in the extra line: investment was above 30 percent of GDP from the 1970s on, and 44 percent in the 2010s. Growth was fastest in the 2000s, with 9.9 percent a year, and it slowed down later than in South Korea.

## The investment rate rose steeply in South Korea, and stayed flatter in the Philippines

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`csh_i`, investment as a share of GDP; Feenstra, Inklaar and Timmer 2015); regions: [World Bank country groups](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups). Chart inspired by Fig. 5.10 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: investment as a percent of GDP, year by year, for South Korea, the Philippines and the United States. The menu picks a region; clicking a country in the legend adds it. The vertical axis is 0 to 60 percent; drag on the chart to zoom out for the few countries above it. The title reports average investment rates since 1990.

Do live:

1. Follow Korea: from about 13 percent in the 1950s to more than 40 percent in the 1990s. The United States and the Philippines stay much flatter.
2. Read the title: since 1990, South Korea 37 percent, the Philippines 18 percent, the United States 24 percent.
3. Pick East Asia & Pacific and add China and Singapore. Singapore invested about 40 percent around 1960 and peaked at 68 percent in 1982.
4. Pick Sub-Saharan Africa and add Botswana: its rate jumped from below 10 percent in 1965 to about 60 percent in the early 1970s, when its diamond mines were built.

## Investment explains only a part of the rise of South Korea

$$\frac{y_{Korea}}{y_{US}} = \left(\frac{\bar{A}_{Korea}}{\bar{A}_{US}}\right)^{3/2} \times \left(\frac{37.1\%}{23.8\%}\right)^{1/2}$$

$$\underset{\text{actual, 2023}}{0.77} \;\approx\; \underset{\text{productivity}}{0.73^{3/2}} \;\times\; \underset{\text{investment}}{1.25}$$

[South Korea invests much more than the United States, yet it is poorer, because its productivity is about [73%] of the U.S. level.]

The numbers are the key numbers of the chapter: average investment rates since 1990 of 37.1 percent (Korea) and 23.8 percent (United States), an investment factor of 1.25, an actual income ratio of 0.77 in 2023, and an implied productivity ratio of 0.73.

Read it as a Solow story in two parts. Korea's rising investment rate moved its steady state up and produced fast growth during the transition. But on investment alone Korea would be 25 percent richer than the United States; it is 23 percent poorer. The rest is productivity.

Ask: what might have raised Korea's productivity since 1960? (Schooling, technology adopted from abroad, exporting firms, better management.) The next slide is the debate about how much was capital and how much was productivity.

The graph "data" of the class notebook also counts population growth, which is slower in Korea. It gives an investment factor of 1.3 and a productivity ratio of 0.71.

## The East Asian miracle: capital or productivity?

[Did East Asia grow fast because of more capital, which must end, or because of higher productivity, which can last?]

### Mostly accumulation
- More capital, schooling, and workers explain most of the growth.
- Productivity grew no faster than elsewhere.
- If so, growth must slow down.

### Productivity mattered more
- Measured with wages and returns, it grew fast in Singapore.
- Firms that export learned foreign technology.
- Investment may follow productivity.

Left column: Young (1995, Quarterly Journal of Economics) carefully measures inputs in Hong Kong, Singapore, South Korea and Taiwan and finds that rising investment, labor force participation and schooling account for most of their growth, with productivity growth close to that of other countries. Krugman (1994, Foreign Affairs) popularized the conclusion: the "miracle" was perspiration rather than inspiration, and, like Soviet growth, it would slow.

Right column: Hsieh (2002, American Economic Review) measures productivity growth from factor prices (wages and returns to capital) instead of quantities and finds much faster productivity growth in Singapore than Young does. The World Bank's report "The East Asian Miracle" (1993) stresses exports, learning and technology adoption alongside high investment.

The Solow link: the elasticity of y* with respect to Ā is 3/2, so even part of the story being productivity matters a lot. And the calculation for Korea and the United States (the slide for home before this one) leaves productivity at 73 percent of the U.S. level, so there is still a gap to close.

Ask the policy students: if you advised a fast-growing country today, would you push investment higher, or something else?

## Can aid that finances investment lift growth?

[Aid was long planned to fill a "financing gap": the investment needed for a growth target. What does the Solow model say?]

### What the evidence suggests
- Aid did not raise investment one for one.
- Investment did not raise growth for long.
- In the model, investment gives a transition, not lasting growth.

### Why it is contested
- Aid may work where policies are good.
- That result is fragile in more data.
- Aid aimed at quick results shows modest gains.

The financing-gap approach (based on the Harrod-Domar model) assumed growth proportional to investment, with no diminishing returns. Easterly (1999, Journal of Development Economics) tests it and finds that aid did not lead to one-for-one increases in investment, and that investment and growth were not linked as the model assumed. Zambia is his famous example: had the model worked, its income would have been many times higher.

Contested: Burnside and Dollar (2000, American Economic Review) find that aid raises growth in countries with good fiscal, monetary and trade policies. Easterly, Levine and Roodman (2004, American Economic Review) show that the result disappears with more years and countries. Clemens, Radelet, Bhavnani and Bazzi (2012, Economic Journal) find modest positive effects of aid on growth once the timing of aid is accounted for. Rajan and Subramanian (2008, Review of Economics and Statistics) find little robust effect.

The Solow lesson for the policy students: financing investment can raise the level of income through the transition, but lasting growth needs rising productivity, and the steady state depends on productivity three times as much as on investment. Ask: what would you fund instead, or as well?

## "Why teach a growth model that has no growth?"

[A skeptic says: "The Solow model ends with zero growth per person, but rich countries have grown for two centuries. A growth model that cannot explain growth is a failure."]

[Reply: it explains how much capital countries have, and why growth is fast after a reform or a disaster. Its failure also teaches something: lasting growth must come from productivity. The next chapter looks there.]

Take the objection seriously: the skeptic is right that the model has no theory of long-run growth.

The reply has three parts. First, the model's successes are in the data: the capital-output ratio (Fig. 3), catch-up within the OECD (Fig. 8), the recoveries after bombing (the policy slide of Act II), and the transition after Korea's investment rose (question 7 and Fig. 10). Second, the model is a building block: its two equations, production and capital accumulation, are inside nearly every modern macroeconomic model, including those of later chapters. Third, the failure is sharp: because of diminishing returns, no saving rate can sustain growth, so the search must turn to productivity. Solow (1956, Quarterly Journal of Economics) made this point in the original paper.

Ask: what would have to be true for capital accumulation alone to sustain growth? (No diminishing returns: an exponent of 1 on capital. Chapter 6 shows that ideas, not machines, have this property.)

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[Is your country poor or rich because of its investment, or because of its productivity? Use one graph and one number.]

1. **Choose.** Take one country, and write what you expect: does it invest more or less than South Korea, and in which decade did it grow fastest?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. The last one compares the prediction of the model with the data. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The last graph counts population growth too, so its number for South Korea differs a little from the one in the slides. It does not work for Venezuela, Cuba, or Afghanistan, because the data are missing or broken.

This question has no answer in the slides. Every student brings a different one.

## Back to South Korea and the Philippines: what the model explains

- **More capital:** South Korea invested 19% of GDP in the 1960s and [42%] in the 1990s. The Philippines stayed near 17%.
- **Not forever:** growth in South Korea was [8.6%] a year in the 1980s, and [2.1%] in the 2010s.
- **Not enough:** investment alone makes South Korea [1.4 times] as rich as the Philippines. The true number for 2023 is [5.6].

[The model calls the rest productivity. It does not say where productivity comes from.]

Return to the first slide, 6.0 against 2.5 percent, and to the explanations on the board. Which of them is investment, and which is productivity? Ask one student to tell the story of the two countries in three sentences, one for each act.

The last line uses the formula for two countries: the ratio of the average investment rates since 1990 is 37.1/18.3, and its square root is 1.42. GDP per person in 2023 was 56,280 dollars in South Korea and 10,110 in the Philippines, a ratio of 5.57 (Penn World Table 11.0, the data of the book chapter). So productivity in South Korea is about 2.5 times as high, because 2.48^(3/2) × 1.42 ≈ 5.57. The formula assumes the same depreciation rate and no difference in population growth, and that both countries are at their steady states.

What the class still cannot explain: why productivity rose so much in one country and less in the other. That is the question of the next chapter.

## What to remember from this chapter

- Capital grows while investment is larger than depreciation. It stops at the **steady state**, because of diminishing returns.
- More investment raises the **level** of income, not its growth in the long run. Consumption is highest at a rate of one third.
- Growth is fastest **far below** the steady state. Each country has its own.
- Productivity counts three times as much as investment. It explains most of the gap between rich and poor.

The two formulas of the chapter are k* = (s̄Ā/d̄)^(3/2) and y* = Ā^(3/2) (s̄/d̄)^(1/2).

Ask each student to write one sentence that answers the opening question: could saving and investment alone have made South Korea grow forever? Then ask what the model still cannot explain: why productivity differs across countries and why it grows. That is Chapter 6.

##

Walk the three branches of the mind map in about a minute each: the Solow model (cyan), experiments (lavender), the model meets the data (green). Click the image to zoom in.

## Saving and investment explain capital and fast catch-up, but not lasting growth; productivity is the key

[Next: Chapter 6, Growth and Ideas]

The Solow model makes capital endogenous and shows its limits. Chapter 6 makes productivity endogenous: ideas can be used by everyone at once, so they escape diminishing returns, and that is how long-run growth becomes possible.

## Sources

- **Figs. 1, 2, 5, 7, 11, 12 and 13, the Solow model.** Model figures adapted from Figs. 5.1, 5.2, 5.5, 5.7, 5.11, 5.12 and 5.13 in Jones (2024).
- **Figs. 3, 8, 9 and 10, capital, growth and investment.** [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpo`, `pop`, `csh_i`; Feenstra, R., R. Inklaar and M. Timmer 2015, *American Economic Review* 105(10), [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR)); capital is our perpetual-inventory estimate. OECD members: [OECD, Members and partners](https://www.oecd.org/en/about/members-partners.html). Regions: [World Bank country groups](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups). Inspired by Figs. 5.3 and 5.8 to 5.10 in Jones (2024).
- **Population.** Mankiw, N. G., D. Romer and D. Weil (1992), *Quarterly Journal of Economics* 107(2); Bloom, D. and J. Williamson (1998), *World Bank Economic Review* 12(3); Ashraf, Q., D. Weil and J. Wilde (2013), *Population and Development Review* 39(1); Kremer, M. (1993), *Quarterly Journal of Economics* 108(3).
- **Disasters.** Davis, D. and D. Weinstein (2002), *American Economic Review* 92(5); Miguel, E. and G. Roland (2011), *Journal of Development Economics* 96(1); Hsiang, S. and A. Jina (2014), NBER Working Paper 20352; Cavallo, E., S. Galiani, I. Noy and J. Pantano (2013), *Review of Economics and Statistics* 95(5).
- **East Asia.** Young, A. (1995), *Quarterly Journal of Economics* 110(3); Krugman, P. (1994), *Foreign Affairs* 73(6); Hsieh, C.-T. (2002), *American Economic Review* 92(3); World Bank (1993), *The East Asian Miracle*, Oxford University Press.
- **Aid.** Easterly, W. (1999), *Journal of Development Economics* 60(2); Burnside, C. and D. Dollar (2000), *American Economic Review* 90(4); Easterly, W., R. Levine and D. Roodman (2004), *American Economic Review* 94(3); Clemens, M., S. Radelet, R. Bhavnani and S. Bazzi (2012), *Economic Journal* 122(561); Rajan, R. and A. Subramanian (2008), *Review of Economics and Statistics* 90(4).
- **The model.** Solow, R. (1956), *Quarterly Journal of Economics* 70(1).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 5](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html).

## Three questions that the book answers

1. Ethiopia invested 5 percent of its GDP in the 1990s, and 25 percent in the 2010s. How much growth does this explain? (Practice problem 2)
2. Capital is scarce in India. So why does it not flow there from the United States? (Practice problem 3)
3. China invests about 42 percent of its GDP. If it invested less, when would its people consume more? (Practice problem 10)

[Read and run Chapter 5 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
