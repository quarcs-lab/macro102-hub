# Lecture slides: 4. A Model of Production

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch04/

## The United States produces 74 times as much per person as Burundi

[74×]
[GDP per person in 2023: 72,900 dollars in the United States, and 991 dollars in Burundi]

[Do people in Burundi have too few machines? Or do they get less out of the machines and workers that they have?]

Ask the room: why is one country 74 times richer than another? Write the explanations on the board: machines, schools, technology, corruption, natural resources, geography. Leave them there.

The numbers are from the Penn World Table 11.0, in dollars of 2021 that buy the same in both countries: 72,887 in the United States and 991 in Burundi. The ratio is 73.6.

Make it concrete: the United States produces in about five days, for each person, what Burundi produces in a year.

The class comes back to this number before the end. Then we can split the 74 into two parts: one from machines, and one from everything else.

## Today: three questions

- **The production model.** How do machines and workers become output, and who gets paid what?
- **The model meets the data.** If countries differed only in their machines, how rich would each one be?
- **TFP and institutions.** TFP is total factor productivity. How much of the gap is it, and what could explain it?

These are the three acts and the three branches of the mind map on the title slide. TFP is short for total factor productivity: how much a country gets out of its machines and workers. Act I builds and solves the model: one good, a fixed number of machines and workers, competitive firms. Act II takes its per-person prediction to data on 110 countries. Act III measures productivity as what the model cannot explain, and ends with four policy questions: capital flows, institutions, misallocation and the speed of reform.

This is the first behavioral model of the course. The growth facts of Chapter 3 are what it, and the Solow model of Chapter 5, try to explain.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch04/ch04-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch04/ch04-class-notebook.ipynb", "sections": {"big": ["Model overview", "model-overview"], "model": ["The production model", "the-production-model"], "machines": ["The diminishing marginal product of capital", "fig.-1-the-diminishing-marginal-product-of-capital"], "solve": ["Solving the model", "solving-the-model"], "markets": ["Supply and demand for capital and labor", "fig.-2-supply-and-demand-for-capital-and-labor"], "shares": ["The factor shares add up to output", "key-numbers-the-factor-shares-add-up-to-output"], "stocks": ["Capital income and the stock market", "capital-income-and-the-stock-market"], "predicts": ["What the model predicts", "what-the-model-predicts"], "accounting": ["Development accounting", "development-accounting-capital-and-tfp-across-countries"], "capital": ["Predicted income of eight countries", "fig.-4-predicted-per-capita-gdp-in-the-production-model"], "test": ["Prediction and data in 110 countries", "fig.-5-the-models-prediction-for-per-capita-gdp"], "tfp": ["Total factor productivity", "total-factor-productivity"], "two": ["Two production functions", "fig.-6-the-u.s.-and-chinese-production-functions"], "world": ["TFP in 110 countries", "fig.-7-measuring-tfp-so-the-model-fits-exactly"], "gap": ["Capital or TFP?", "key-numbers-capital-or-tfp"], "return": ["What the accounting shows", "what-the-model-predicts-1"], "korea": ["Korea at night", "a-figure-we-cannot-draw-korea-at-night-textbook-fig.-4.8"], "reform": ["Reform and growth: China and Russia", "reform-and-growth-china-and-russia"], "end": ["Concluding remarks", "concluding-remarks"], "problems": ["Practice problems", "practice-problems"]}};

# The production model

[Act I]

## A model is a small economy we can solve

- **One good.** Its price is 1, so every price is in tons of this good.
- **Given inputs:** $\bar{L}$ workers and $\bar{K}$ machines. A bar marks a number that we take as given.
- **Technology:** a production function $Y = F(K, L)$.
- **Firms compete.** They take the wage $w$ and the rental price of a machine $r$ as given.
- **Markets clear:** every worker has a job, and every machine is rented.

[Five equations for five unknowns: $Y$, $K$, $L$, $r$, and $w$.]

In the book this economy is Islandia, a small island country. All its firms together are one company, Harbor Boatworks, which rents every machine and hires every worker. The questions of the notebook use these names.

The textbook's good is ice cream; any single good works. One good means no relative prices between goods: the good is the numéraire, so the wage and the rental price are measured in tons of the good.

Why so simple? A model is a laboratory: we decide what the toy economy contains, then switch it on and see what it does. If the toy world reproduces some facts, we have learned which ingredients matter for them. If it fails, the way it fails is informative too, which is exactly what happens in Act II.

Notation: letters with a bar are parameters (given), letters without a bar are endogenous (solved for), and an asterisk marks equilibrium values.

## Cobb-Douglas: double both inputs and output doubles

$$Y = F(K, L) = \bar{A}\,K^{1/3}L^{2/3}$$

$$F(2K, 2L) = \bar{A}\,(2K)^{1/3}(2L)^{2/3} = 2^{1/3+2/3}\,F(K, L) = 2\,F(K, L)$$

[This is the **Cobb-Douglas** production function. A higher productivity $\bar{A}$ means more output from the same machines and workers.]

[Constant returns to scale: the exponents add up to one. A firm can always build a copy of itself.]

Ā is productivity: with the same machines and workers, a larger Ā gives more output. It is the parameter Act III is about.

The same steps work for any factor λ: F(λK, λL) = λ F(K, L). The derivation uses two rules for exponents: (ab)^c = a^c b^c and a^c a^d = a^(c+d). With exponents that sum to more than one we would have increasing returns, below one decreasing returns.

The replication argument: a second plant with the same staff and equipment makes the same output again, so doubling everything doubles output. Ask: why might it fail in practice? (Land and natural resources cannot be copied; coordination in a very large firm.) We set those aside here.

Why 1/3 on capital? Act I ends with the answer: it is the share of income that capital earns.

## Twice the machines, the same crew

[Notebook question 1 · 4 minutes]

[Harbor Boatworks has 64 workers and 8 machines, and makes 32 tons a year. It rents 8 more machines and hires nobody.]

1. **Predict.** How many tons does it make with 16 machines: 64, 48, or 40?
2. **Test.** Move the slider **K** from 8 to 16.
3. **Explain.** What did the first eight machines make, and what did the next eight add? Every machine is equally good, so what is different?

[**Finished early?** Now move **L** to 128 too. How many tons, and why this number?]

Many students say 64, because twice the machines sounds like twice the output. Send them back to the slide before: which inputs did we double there?

The next slides give the answer. Collect predictions first.

## Twice the machines give only 26 percent more output

| Machines | Workers | Output | Compared with the start |
|:---:|:---:|:---:|:---:|
| 8 | 64 | 32 tons | |
| 16 | 64 | [40.3 tons] | $\times\,2^{1/3} \approx 1.26$ |
| 16 | 128 | 64 tons | $\times\,2$ |

[The first eight machines make 32 tons, and the next eight add only 8.3. Each new machine has fewer hands to run it.]

Go back to the predictions. 64 tons is the answer for twice the machines and twice the workers, the slide before the question. With the same crew only the machines are multiplied by two, so output is multiplied by 2^(1/3) = 1.26: 32 × 1.26 = 40.3 tons.

This is the most important property for Act II: large differences in capital per person will turn into much smaller differences in income.

In the full deck, the next slides show the curve and the numbers for one, two, and eight machines.

## Each extra machine adds less than the one before

[Model figure: $Y = \bar{A}K^{1/3}L^{2/3}$ with $\bar{A} = 1$. Adapted from Fig. 4.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: output in tons against the number of machines K, with the workforce fixed. The dots mark K = 1, 2, …, 10. The slider sets the number of workers L, from 8 to 112; it starts at 64. The title reports the output gained from the second machine and from the eighth.

Do live:

1. At L = 64, read the title: the second machine adds 4.16 tons, the eighth only 1.39 tons. Point at the dots getting closer together vertically.
2. Hover over K = 8: 32 tons, the starting point of question 1. The figure stops at 10 machines, so 16 machines are only in the notebook.
3. Move the slider to 112 workers: the whole curve shifts up, and the second machine now adds 6.04 tons. Machines are more useful when more people run them.
4. Move to 8 workers: the curve is almost flat beyond a few machines.

The chapter has a version with a slider for the exponent: at an exponent of 1 the curve becomes a straight line and the marginal product stops falling.

## Eight times the machines, only twice the output

| With 64 workers | Output | Added by the last machine |
|---|:---:|:---:|
| 1 machine | 16 tons | |
| 2 machines | 20.16 tons | 4.16 tons |
| 8 machines | [32 tons] | 1.39 tons |

[Diminishing returns: the second machine adds 4 tons, and the eighth adds only 1.4.]

8^(1/3) = 2, so eight machines make 2 × 16 = 32 tons, not 128. The gains are the title of Fig. 1.

## Doubling the machines does not double output

[If a firm doubles its machines, it doubles its output.]

[Only if it doubles its workers too. Capital alone multiplies output by $2^{1/3} \approx$ [1.26]: each new machine has fewer hands to run it. Constant returns apply to *all* inputs at once.]

The two properties sit side by side in the same function: constant returns to scale (all inputs) and diminishing returns to each input alone. Students often mix them up.

Ask: a company buys twice as many delivery vans but hires no new drivers. What happens to deliveries? (Little, once every driver has a van.)

This is the most important property for Act II: large differences in capital per person will turn into much smaller differences in income.

## The marginal product of capital falls when machines are added

$$MPK = \frac{\partial F}{\partial K} = \frac{1}{3}\,\bar{A}\left(\frac{L}{K}\right)^{2/3}$$

- The **marginal product** of capital, $MPK$: the extra output from one more machine, with the same crew.
- More machines make $L/K$ smaller, so the $MPK$ falls.
- The marginal product of labor, $MPL$: the extra output from one more worker.

[Constant returns when *all* inputs grow. Diminishing returns when only one of them grows.]

The marginal product of capital is the slope of the curve of question 1. Apply the power rule to K^(1/3): the derivative is (1/3) K^(−2/3). Then write K^(−2/3) L^(2/3) as (L/K)^(2/3). It can also be written as (1/3) Y/K: each marginal product is the exponent times the average product. We need this form later, for the shares of income, so do not write it yet.

By the same steps, MPL = (2/3) Ā (K/L)^(1/3) = (2/3) Y/L. Do not write it either: it answers the next question.

Check with numbers: 8 machines and 64 workers give an MPK of 4/3 of a ton.

## Firms hire each input until its marginal product equals its price

$$\max_{K,L}\; F(K, L) - rK - wL \quad\Longrightarrow\quad MPK = r, \qquad MPL = w$$

- One more machine adds more than its rent, $MPK > r$: rent it. The $MPK$ falls.
- It adds less than its rent, $MPK < r$: give it back.
- At $MPK = r$ there is nothing left to gain. Workers and the wage follow the same rule.

[So the $MPK$ curve is the demand for capital: at a lower rental price, firms want more machines.]

The first line is profit: output minus the rent for the machines and the wages of the workers. The three points are the solution without calculus.

The supplies are fixed at K̄ and L̄, so the supply curves are vertical lines. With the two hiring rules, the production function and the two market-clearing conditions, we have five equations for Y, K, L, r and w.

Because both markets clear at once, this is a general equilibrium, not a single supply-and-demand diagram.

## All of Islandia gets more machines

[Notebook question 2 · 4 minutes]

[Islandia now has twice as many machines and the same number of workers. All are employed.]

1. **Predict.** What happens to the rental price of a machine, and to the wage: up, down, or no change?
2. **Test.** Run both cells. In each graph, move the slider **K** from 1 to 2.
3. **Explain.** In one market supply moves, and in the other demand. Which one is which, and why?

[**Finished early?** Islandia gets older: put **K** back to 1, and move **L** to 0.75. Who gains?]

Most students know the direction of the rental price, and are divided about the wage. Some think that machines replace workers. Ask what one more machine does to the output of the person who works with it.

The next slides give the answer. Collect predictions first.

## Each input is worth more when the other one is plentiful

| | $\bar{K} = 1$ | $\bar{K} = 2$ | Change |
|---|:---:|:---:|:---:|
| Rental price $r^*$ | 0.333 | [0.210] | −37% |
| Wage $w^*$ | 0.667 | [0.840] | +26% |

- More machines: the supply line of capital moves right, so each machine is cheaper.
- Each worker now has more machines and makes more, so firms want workers at a higher wage.

[In this model machines do not replace workers. They make workers more valuable.]

Go back to the predictions. The rental price falls by about 37 percent: (1/2)^(2/3) ≈ 0.63. The wage rises by about 26 percent: 2^(1/3) ≈ 1.26. Both numbers are in the Model overview of the chapter.

For students who finished early: with a quarter fewer workers and the same machines, the wage rises by 10 percent to 0.734, and the rental price falls by 17 percent to 0.275. GDP falls by 17 percent.

The idea that machines replace workers fails here because there is only one good and every worker is employed. In this model, capital and labor are complements: more of one raises the marginal product of the other. Whether new kinds of machines (robots, AI) substitute for some workers is a question for a richer model with different kinds of labor.

A policy reading: in this model, investment raises wages. That is one reason capital per person matters for living standards.

## The solution: every input is employed, and each is paid its marginal product

$$K^* = \bar{K}, \quad L^* = \bar{L}, \quad Y^* = \bar{A}\bar{K}^{1/3}\bar{L}^{2/3}$$

$$r^* = \frac{1}{3}\,\bar{A}\left(\frac{\bar{L}}{\bar{K}}\right)^{2/3} \qquad w^* = \frac{2}{3}\,\bar{A}\left(\frac{\bar{K}}{\bar{L}}\right)^{1/3}$$

[Each unknown on the left, only parameters on the right: the model is solved.]

The steps: market clearing gives K* and L* directly. Substitute them into the production function for Y*. Substitute Y* into the hiring rules: divide by K̄ for r* (K̄^(1/3)/K̄ = K̄^(−2/3)), divide by L̄ for w* (L̄^(2/3)/L̄ = L̄^(−1/3)).

Read the prices: r* depends on L̄/K̄, the number of workers per machine; w* on K̄/L̄, machines per worker. Neither depends on the size of the economy, only on the ratio. We return to this in Act II.

The star marks the solution, when both markets are in balance. With the values of question 2, K̄ = L̄ = Ā = 1, the solution is Y* = 1, r* = 1/3 and w* = 2/3.

## Who gets the larger part?

[Notebook question 3 · 3 minutes]

[Workers earn wages, and the owners of machines earn rents. Together, this is all the income of Islandia.]

1. **Predict.** Which change raises the share of income that goes to workers: more machines, more workers, or better technology?
2. **Test.** Move **K**, then **L**, and then **A**. Put each one back to 1 before you move the next. At the end, move **alpha** to 0.5.
3. **Explain.** Which slider changes the two shares? Use the formula of the wage to say why.

[**Finished early?** Suppose that workers get only 45 percent of GDP. Which **alpha** gives this result?]

The last question showed that a new machine raises the wage. So most students expect that more machines raise the share of workers too. Let them say it before they test it.

The next slides give the answer. Collect predictions first.

## Labor gets two‑thirds, capital one‑third, and nothing is left over

$$w^* = \frac{2}{3}\cdot\frac{Y^*}{L^*} \;\Longrightarrow\; \frac{w^*L^*}{Y^*} = \frac{2}{3} \qquad\qquad \frac{r^*K^*}{Y^*} = \frac{1}{3}$$

- More machines raise the wage and output by the same percentage, so the share stays.
- More workers or better technology do not change it. Only the exponent does.
- The two shares add up to one: no profit is left over.

[We chose the exponent 1/3 because capital gets about one third of income in the United States.]

Go back to the predictions: none of the three changes the shares. The hiring rule says that the wage is two thirds of output per worker, so w* L*/Y* = (2/3)(Y*/L*)(L*/Y*) = 2/3, whatever Ā, K̄ and L̄ are. With K̄ = L̄ = Ā = 1, output is 1.000, capital income 0.333, labor income 0.667, and economic profit 0.000. The total wages do change: with more machines or better technology, workers get the same part of a larger output.

At an exponent of 0.5 each side gets half. A labor share of 45 percent needs an exponent of 0.55.

This is why the exponent on capital is 1/3: in U.S. data, capital receives roughly a third of GDP and labor roughly two-thirds, and the split has been fairly stable (Chapter 2 showed the labor share). The model is built to match that fact.

Together, w* L* + r* K* = Y*: income equals production, one of the national-accounts identities of Chapter 2. Profit is zero, which is what perfect competition leads us to expect.

## Both markets at once: the prices move, and the shares stay

[Model figure: the hiring rules and fixed supplies, with $\bar{A} = \bar{L} = 1$. Adapted from Fig. 4.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

The same two markets as in question 2, now side by side. The new thing is the end of the title: the shares of capital and labor.

How to read it: left panel, the market for capital (rental price r against K); right panel, the market for labor (real wage w against L). The downward curves are the demand curves (MPK and MPL); the vertical lines are the fixed supplies; the dots are the equilibria. The slider sets the supply of capital K̄ from 0.5 to 2, with L̄ = Ā = 1. The title reports r*, w* and the factor shares.

Do live:

1. Start at K̄ = 1: r* = 0.333 and w* = 0.667.
2. Move to K̄ = 2: the capital supply line shifts right and r* falls to 0.210. In the right panel the labor demand curve shifts up, and w* rises to 0.840.
3. Move down to K̄ = 0.5: r* = w* = 0.529.
4. Watch the end of the title as you move: capital always gets 33 percent of output and labor 67 percent.

## Zero profit does not mean that firms earn nothing

[Economic profit is zero, so the owners of firms get nothing.]

[Economic profit is what is left after *all* inputs are paid, also capital. The owners of the machines get $r^*K^*$, [one third] of output. Accountants call this payment profit, and shareholders own it.]

The two words "profit" mean different things. In the model, firms rent machines from their owners; in reality, corporations own their machines, and the owners of the corporations (shareholders) receive the capital income as accounting profit, dividends and retained earnings.

So the stock market puts a price on capital income: a firm's market value is the value of its current and future accounting profits. The slides for home show it for the United States.

Ask: if accounting profit is a third of output, why would economic profit be zero? (Because investors could have earned the same return elsewhere: r is the opportunity cost of capital.)

## Capital income in the data

[What does a stock price index measure, and how much has the real S&P 500 grown since 1920?]

Ask students to guess a factor: is the real S&P 500 today 2 times, 10 times or 50 times its 1920 value? Then ask which crashes they can name.

The S&P 500 covers 500 large U.S. companies. "Real" means divided by the consumer price index, so the index is in dollars of the same purchasing power (here, September 2026 dollars).

## The real S&P 500: about 50 times its 1920 value, with deep falls

[Data: Robert Shiller, [U.S. stock market data](http://www.econ.yale.edu/~shiller/data.htm) (S&P composite), extended with [S&P 500 (`SP500`) via FRED](https://fred.stlouisfed.org/series/SP500); deflated by the [BLS CPI (`CPIAUCNS`)](https://fred.stlouisfed.org/series/CPIAUCNS). Chart inspired by Fig. 4.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the real S&P 500 index, monthly, 1920 to September 2026, in September 2026 dollars. The buttons switch between a ratio scale (the default) and a linear scale; the range slider under the chart picks a period. The title reports the factor and the growth rate a year: a factor of 49.8, or 3.7 percent a year.

Do live:

1. On the ratio scale, point at the big swings: the 1929 peak and the 1932 crash, the long real fall from the late 1960s to 1982, the 2000 peak and the 2009 trough.
2. Switch to the linear scale: the early decades flatten near zero and only recent swings look large. For a series that grows this much, the ratio scale is the honest picture (Chapter 3).
3. The textbook's question: narrow the range slider to 1965–1995 and read the change. Then pick your own birth year to today.

Data caveat: the index is in 2026 dollars, so it is about 10 percent higher than the textbook's 2023 dollars. It is a price index; dividends are not included, so it understates the total return to shareholders.

## Share prices value future capital income, so they swing with expectations

- Over 1920–2026 the real index rose by a factor of [49.8]: about [3.7%] a year.
- The falls are large and can last a decade or more: 1929–32, the late 1960s to 1982, 2000–09.
- A share is a claim to the future profits of a firm, its part of $r^*K^*$. Its price moves with the profits that people expect, and with the interest rate.

[The stock market puts a value on capital income, the third of output that the model pays to capital.]

The factor and the growth rate are the title of Fig. 3. The swings are in "What to notice" in the chapter.

Why is the index so volatile when GDP is not? Because the price reflects expectations about the whole future stream of profits. A small change in expected growth, or in the interest rate used to discount the future, changes the value of the whole stream. The production model is static and says nothing about expectations; Chapter 17 (investment) returns to asset prices.

The chapter also compares real share prices in 40 countries: Japan's rose about 11-fold from 1959 to its 1989 bubble peak, then lost about three-quarters of their value by 2011. Not every stock market goes up.

# The model meets the data

[Act II]

## Per person, income depends on productivity and capital per person

$$y^* \equiv \frac{Y^*}{L^*} = \bar{A}\,\bar{k}^{1/3}, \qquad \bar{k} \equiv \frac{\bar{K}}{\bar{L}}$$

[$y$: output per person. $\bar{k}$: capital per person.]

- Productivity $\bar{A}$: 1% more gives 1% more income.
- Capital per person has diminishing returns: twice as much gives only 26% more income.
- The wage moves with income: $w^* = \frac{2}{3}\,y^*$.

Divide Y* by L̄ and use L̄^(2/3)/L̄ = L̄^(−1/3). Everyone works in this model, so "per person" and "per worker" are the same thing.

The second bullet is the key prediction to take to the data: large differences in capital per person should show up as much smaller differences in income.

The wage formula will matter in Act III: if schooling raises wages by some percentage, it raises income per person by the same percentage, which lets us size the role of human capital.

## Productivity is the only parameter that raises every outcome

| A 1% rise in … | $Y^*$ | $y^*$ | $w^*$ | $r^*$ |
|------------------------------|:---:|:---:|:---:|:---:|
| productivity $\bar{A}$ | +1% | +1% | +1% | +1% |
| capital $\bar{K}$ | +⅓% | +⅓% | +⅓% | −⅔% |
| labor $\bar{L}$ | +⅔% | −⅓% | −⅓% | +⅔% |
| both $\bar{K}$ and $\bar{L}$ | +1% | [0] | [0] | [0] |

[Each entry is an elasticity: the exponent of the parameter in the log of the solution.]

Take logs of the solution: ln Y* = ln Ā + (1/3) ln K̄ + (2/3) ln L̄, and so on. The coefficient on each parameter is the percent change in the outcome when the parameter rises 1 percent.

Read the rows:

- Productivity shifts both demand curves up, so every outcome rises 1 for 1.
- More capital lowers its own price (down the demand curve) and raises the wage (labor demand shifts up). More labor does the opposite.
- For y* the elasticity with respect to L̄ is 2/3 − 1 = −1/3: the same output shared by more people.
- The last row is the common mistake on the next slide.

The factor shares are 1/3 and 2/3 in every row.

## A bigger economy is not a richer one, per person

[Countries with more workers and more machines are richer per person.]

[Twice the workers and twice the machines give twice the output, for twice the people. Only the machines *per person*, and productivity, matter for income per person.]

Constant returns to scale is what makes size irrelevant per person. Small countries are among the richest: the five richest countries in our data for 2023 include Luxembourg, Singapore and Ireland.

Size can matter in richer models: through the number of ideas a large population produces (Chapter 6), or the size of the market for new products. In this model, it does not.

Ask: India and the United States have very different populations. Which number would you compare to say who is richer? (GDP per person, not total GDP.)

## Development accounting: first, assume equal productivity

$$y^* = \bar{k}^{1/3} \qquad \text{with } \bar{A} = 1 \text{ in every country}$$

- Every country has the same production function and, for now, the same productivity.
- $\bar{k}$ counts buildings, machinery, and equipment for each person.
- Every number is compared with the United States: 0.25 is one quarter of the American one.

[A test: put the capital of a country into the model, and compare the prediction with its true income.]

The assumptions: every country produces with the same Cobb-Douglas function, with exponent 1/3; y is real GDP per person and k̄ is the stock of buildings, machinery and equipment per person; both are measured relative to the United States, so the U.S. values are 1. And, for this first pass, the same productivity everywhere.

The data: Penn World Table 11.0. Capital per person is our own estimate, built up from each country's past investment (the perpetual-inventory method).

Do not work out an example here: the next slide asks students for one. In the full deck, the elasticities of all outcomes are on a slide a little before this one.

## India with the productivity of the United States

[Notebook question 4 · 4 minutes]

[In 2023, India had 9 percent of the capital per person of the United States. Suppose that this is the only difference.]

1. **Predict.** How much of American income would India then have: 9, 25, or 45 percent?
2. **Test.** The graph starts with the true productivity, 0.27. Move the slider **A** to 1, the American one.
3. **Explain.** Compare the gap in machines with the gap in income. Which one is larger, and why?

[**Finished early?** Leave **A** at 1, and move **K** to 0.25. Which rises more, capital or income?]

Every number is compared with the United States, so 1 is the American value. Islandia had the same lesson with 8 and 16 machines: remind a quiet room of question 1. If somebody asks where the 0.27 comes from: Act III measures it.

The next slides give the answer. Collect predictions first.

## With American productivity, India would have 45 percent of American income

| Capital per person (U.S. = 1) | Predicted income (U.S. = 1) |
|:---|:---:|
| 1/8 | 1/2 |
| 1/27 | 1/3 |
| India, 0.094 | [0.45] |
| China, 0.353 | 0.71 |

[Diminishing returns make the gap small: capital is 11 times lower, and income only 2.2 times.]

Go back to the predictions. The model takes the cube root of the capital gap: 0.094^(1/3) = 0.45. The first two rows have round numbers: 1/8 gives 1/2, because 2 × 2 × 2 = 8, and 1/27 gives 1/3.

In logs, the gap in income is one third of the gap in capital.

For students who finished early: K from 0.094 to 0.25 is 2.7 times the capital. Income goes from 0.45 to 0.63, only 1.4 times.

This is a prediction, and not the truth. The graph of the notebook started at the true income of India, 12 percent. The next question asks how the prediction does in 110 countries.

## Huge gaps in capital become modest gaps in predicted income

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpo`, `pop`, `csh_i`; Feenstra, Inklaar and Timmer 2015); capital per person is our perpetual-inventory estimate. The curve is $y^* = k^{1/3}$. Chart inspired by Fig. 4.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: capital per person on the horizontal axis, the model's predicted income on the vertical axis, both relative to the United States. Every dot sits on the curve by construction: these are predictions, not actual incomes. The slider picks the year (1980, 1990, 2000, 2010, 2019, 2023). Click "Other countries" in the legend to add the rest of the textbook's sample as gray dots.

Do live:

1. In 2023, Burundi has less than 1 percent of U.S. capital per person and Switzerland about 60 percent more. Hover over both.
2. Point at the United Kingdom and Switzerland: Switzerland has more than twice the capital per person, but is predicted to be only about 30 percent richer.
3. Move the slider back to 1980: China slides down the curve, from 35 percent of U.S. capital per person in 2023 to about 3 percent. Its predicted income goes from 71 percent to 30 percent (the title).

Data caveat: capital per person in the early years depends on a starting guess, which is why the figure begins in 1980.

## The curve is steep at the bottom and flat at the top

- China, 2023: [35%] of the capital per person of the U.S., and a predicted income of [71%].
- India, 2023: 9% of the capital, and a predicted income of 45%.
- Switzerland has more than twice the capital per person of the United Kingdom, and is predicted to be only [30%] richer.

[With equal productivity, poor countries should be much less poor than their capital suggests.]

The numbers are the title and the "What to notice" of Fig. 4.

The steep part of the curve at the bottom is also where the marginal product of capital is highest. Keep that in mind for the capital-flows question in Act III: with equal productivity, a machine in Burundi would add far more output than a machine in Switzerland.

Transition: these are predictions. Now we compare them with the incomes countries actually have.

## India and 109 other countries

[Notebook question 5 · 4 minutes]

[India has only 12 percent of American income. In the graph, a country on the dotted line has the income that the model predicts.]

1. **Predict.** Above the line, a country is poorer than predicted. How many of the 110 countries are there: 40, 70, or more than 100?
2. **Test.** Run the cell. Look at the poorest countries, and then at the richest ones.
3. **Explain.** Where is the model almost right, and where not? What does it leave out?

[**Finished early?** Move the slider **alpha** to 1. Which countries does the model miss now?]

The text above the graph gives the count, so collect the predictions first. Both axes are ratio scales. The United States is on the line, because every number is compared with it.

The next slides give the answer. Collect predictions first.

## The model predicts poor countries should be far richer than they are

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpo`, `pop`, `csh_i`; Feenstra, Inklaar and Timmer 2015), 110 countries in 2023; capital per person is our perpetual-inventory estimate. Chart inspired by Fig. 4.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: actual GDP per person in 2023 on the horizontal axis, the model's prediction k^α on the vertical axis, both relative to the United States and on ratio scales. The dashed line is the 45-degree line, where prediction equals data. The slider changes the exponent α on capital, from 1/4 to 1; it starts at 1/3. The title reports the share of countries above the line and the typical gap (the median of predicted over actual income).

Do live:

1. At α = 1/3: 95 percent of countries lie above the line, and the typical country is predicted to be 2.8 times richer than it is.
2. Hover over Burundi, at the far left: predicted about 1/6 of U.S. income, actual about 1/74.
3. Point at the top right: the richest countries lie close to the line. The miss shrinks as income rises.
4. Move α to 1: now most poor countries fall below the line, because the model predicts too little for them. Most rich countries stay above it.

Data lesson from the chapter: Venezuela appeared at 0.2 percent of U.S. income, about 160 dollars a year, because its price data broke down during hyperinflation. We dropped it, leaving 110 countries. Always look at your data first.

## Almost every country is poorer than its capital predicts

| 2023, U.S. = 1 | Capital per person | Predicted income | True income |
|------------|:----------:|:--------:|:-------:|
| Switzerland | 1.60 | 1.17 | 1.23 |
| Italy | 0.84 | 0.94 | 0.69 |
| China | 0.35 | 0.71 | 0.30 |
| India | 0.09 | 0.45 | 0.12 |
| Burundi | 0.005 | 0.17 | [0.014] |

[In 104 of 110 countries, true income is below the prediction. The typical prediction is 2.8 times the true income.]

Go back to the predictions: 104 of the 110 countries lie above the line. The poor ones are far above it. For the quarter of the countries with the lowest income, the typical prediction is 7 times the true income. For the richest quarter it is 1.2 times. So the ranking is right, and the gaps are far too small.

The numbers are for 2023, as in the notebook. The chapter has the same table for 2019, next to the numbers of the textbook. Italy has 84 percent of the capital per person of the United States, so the model predicts 94 percent of its income. It has 69 percent. Burundi is predicted at one sixth, and has 1.4 percent.

Do not mention Japan yet: question 6 is about it.

Switzerland is one of the few countries richer than predicted. Ask: what could make a country richer than its capital? (Higher productivity: better skills, technology or institutions.)

## A bigger exponent on capital is no fix

| Exponent $\alpha$ | Countries above the line | Typical prediction |
|---|:---:|:---:|
| [1/3] | [95%] | [2.8 times] the true income |
| 1/2 | 95% | 2.0 times |
| 2/3 | 94% | 1.4 times |
| 1 | 34% | 0.8 times |

[With $\alpha = 1$, most poor countries are predicted too poor, and most rich ones too rich. And capital gets one third of income, not all of it.]

This is also the answer for students who finished question 5 early. The table is the slider of Fig. 5: each row is the title at that exponent, and at 1/4 the two numbers are 95 percent and 3.3 times. The typical prediction is the median of predicted over actual income; below 1 means that the model now predicts too little income for the typical country.

At an exponent of 1 the model says that income is proportional to capital. Burundi has 1/221 of the capital per person of the United States, so its predicted income is 1/221, and the true one is 1/74.

The argument: the exponent is not free. The model says it equals capital's share of income (Act I), and that share is about one-third in the data. Raising the exponent to fit the income gaps would contradict the factor shares.

So we keep α = 1/3 and drop the other assumption: equal productivity. That is Act III.

# TFP and institutions

[Act III]

## TFP is the productivity that makes the model fit exactly

$$y^* = \bar{A}\,\bar{k}^{1/3} \quad\Longrightarrow\quad \bar{A} = \frac{y^*}{\bar{k}^{1/3}}$$

[**Example.** Islandia has 1/8 of the capital per person of Mainland, so the model predicts 1/2 of its income. The true income is 1/8. So its TFP is $\frac{1/8}{1/2} = \frac{1}{4}$.]

[Total factor productivity (TFP) is a residual, the part that is left: everything except capital that raises income.]

We observe y and k̄ for every country, but there is no direct way to count Ā: no census of efficiency. So we assume the model is right and solve it for the one term we cannot observe.

Because it is chosen to make the model fit, TFP measures how much the model leaves unexplained. That is both its strength (it is a precise number) and its weakness (it is a name for what we do not explain), the subject of the Devil's advocate at the end.

The example is the one of the chapter: with income 1/8 and capital 1/8, capital explains a factor of 2 and TFP a factor of 4. The names are the ones of the notebook. Keep this example on the board, because question 7 needs it.

## Japan catches up in machines

[Notebook question 6 · 4 minutes]

[In 1990, Japan had 80 percent of the capital per person of the United States, and 78 percent of its income. By 2023 its capital was at 95 percent.]

1. **Predict.** Where was the income of Japan in 2023: at 95, 82, or 61 percent of the American one?
2. **Test.** Run the cell for 2023. Then move the slider of the years back to 1990.
3. **Explain.** There are two curves, and two points for Japan. What does the distance between the two points show?

[**Finished early?** Write **"China"** in the place of Japan. What is different there?]

The numbers compare Japan with the United States. A lower number does not mean that Japan became poorer: its income per person rose from about 33,800 to 44,300 dollars, and the American one rose faster.

The next slides give the answer. Collect predictions first.

## Japan has 95 percent of American capital per person, and 61 percent of the income

| Japan, U.S. = 1 | Capital per person | Income with U.S. TFP | True income | TFP |
|:-----------------|:----------------:|:------------------:|:-----------:|:------:|
| 1990 | 0.80 | 0.93 | 0.78 | 0.84 |
| 2023 | 0.95 | 0.98 | [0.61] | [0.62] |

- More machines alone would have moved Japan up, from 78 to 82 percent.
- Its productivity fell behind the American one, and this was stronger.

[Along the curve: capital. From one curve to the other: productivity.]

Go back to the predictions. Most students expect a number near 95. With the TFP of 1990, 0.84, and the capital of 2023, Japan would have 0.84 × 0.98 = 82 percent of American income. It has 61 percent.

Be careful with the words. These are positions compared with the United States. Income per person in Japan rose from about 33,800 to 44,300 dollars. The American one rose more.

What is in this number? Everything except capital. These are numbers per person, so even the share of people who work is a part of it. Ask for ideas, and write them on the board for the slide on what TFP contains. The chapter does not say which of them matters most in Japan.

For students who finished early: China moved up in both, in machines and in productivity.

## Lower TFP shifts the whole production function down

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpo`, `pop`, `csh_i`; Feenstra, Inklaar and Timmer 2015), 2023; capital per person is our perpetual-inventory estimate, and TFP is computed from it. Chart adapted from Fig. 4.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: output per person against capital per person, both relative to the U.S. The upper curve is the U.S. production function (A = 1); the lower curve is the compared country's, with its own implied TFP. Each country has two points: where it would be with U.S. TFP (on the upper curve) and where it actually is (on the lower one). The slider picks the country: China, India, Brazil, Mexico, Nigeria, Japan.

Do live:

1. China: 71 percent of U.S. income with U.S. TFP, 30 percent with its own; implied TFP 0.42.
2. India: 45 percent versus 12 percent, TFP 0.27. The vertical distance between the two points is the effect of lower TFP.
3. Nigeria: 37 percent versus 6 percent, TFP 0.18.
4. Japan: almost as much capital per person as the United States (98 percent of U.S. income with U.S. TFP) but 61 percent of U.S. income, TFP 0.62.

Data caveat: the textbook, with 2019 data from an older Penn World Table release, finds a TFP of 0.35 for China. The newer release revises China's income up, and China has kept growing since 2019.

## Low productivity costs each of these countries more than half of the income it could have

| 2023, U.S. = 1 | Income with U.S. TFP | True income | TFP |
|---|:---:|:---:|:---:|
| China | 0.71 | 0.30 | [0.42] |
| Brazil | 0.59 | 0.26 | 0.44 |
| India | 0.45 | 0.12 | 0.27 |
| Nigeria | 0.37 | 0.06 | [0.18] |

[The same machines and the same number of workers produce less: the whole curve is lower.]

The numbers are the slider titles of Fig. 6. The first column is k̄^(1/3), the second y, and their ratio is TFP.

Point out Brazil and China, and Mexico in the figure for home: very similar TFP (0.44, 0.42, and 0.44) and similar incomes, a quarter to a third of the U.S. level. In each, lower TFP costs more than half of the income the country would have with U.S. productivity.

Ask: what kinds of things would make the same machine and the same worker produce less in one country than in another? Collect answers for the slides on what TFP contains and on policy: skills, technology, management, corruption, roads and power cuts, regulations.

## Is low TFP the exception or the rule?

[Is low productivity a feature of a few poor countries, or a pattern across the whole world? And has it changed since 1980?]

Ask students to sketch what a plot of TFP against income should look like if TFP explained most of the income gaps: a tight upward cloud. If capital explained most of them: a flat cloud near TFP = 1.

## Rich countries have high TFP; the poorest have less than a tenth of U.S. TFP

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpo`, `pop`, `csh_i`; Feenstra, Inklaar and Timmer 2015), 110 countries, 1980–2023; capital per person is our perpetual-inventory estimate, and TFP is computed from it. Chart inspired by Fig. 4.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: implied TFP against GDP per person, both relative to the U.S. and on ratio scales. Each dot is a country. Press the play button to move through 1980, 1990, 2000, 2010, 2019 and 2023, or drag the year slider. The axes stay fixed, so the dots move.

Do live:

1. Point at the tight upward cloud: rich countries have high TFP, poor countries low TFP.
2. Hover over the bottom left: in the poorest countries TFP is below 1/10 of the U.S. level.
3. Hover over the top right: Ireland, Norway, Singapore and Switzerland have higher TFP than the United States.
4. A few countries, such as Egypt and Syria, have high TFP for their income level. Ask why (natural resources and measurement problems are candidates).
5. Press play and follow China: it moves up and to the right.

## The five richest countries produce 82 times as much per person as the five poorest

[82×]
[GDP per person in 2023: Switzerland, Luxembourg, Norway, Singapore and Ireland against Burundi, the D.R. of the Congo, the Central African Republic, Mozambique and Madagascar]

[Burundi is not an exception. How much of this gap is machines, and how much is productivity?]

The opening slide compared two countries. This one compares two groups. It is the key number for Fig. 7 in the chapter (Penn World Table 11.0, 2023): the average income of the five richest countries divided by the average of the five poorest. The textbook finds 75 for 2019.

Make it concrete: the richest group produces in about four and a half days, for each person, what the poorest group produces in a year. The next slide splits the 82 into two parts.

## Most of the gap between rich and poor is TFP, in four steps

| Step | Reason |
|:----------------------------------------------|:------------------------------------------------------|
| $y = \bar{A}\,\bar{k}^{1/3}$ | the model, for a rich and for a poor country |
| $\dfrac{y_{rich}}{y_{poor}} = \dfrac{\bar{A}_{rich}}{\bar{A}_{poor}} \times \left(\dfrac{\bar{k}_{rich}}{\bar{k}_{poor}}\right)^{1/3}$ | divide one by the other |
| $82 = 15.9 \times 5.2$ | five richest and five poorest countries, 2023 |
| $\ln 82 = \ln 15.9 + \ln 5.2, \quad 4.4 \approx 2.8 + 1.6$ | logs turn a product into a sum |

[TFP is 63 percent of the gap in logs, and capital 37 percent.]

The poorest are Burundi, the D.R. of the Congo, the Central African Republic, Mozambique, and Madagascar. The richest are Switzerland, Luxembourg, Norway, Singapore, and Ireland. The numbers are the key numbers "Capital or TFP?" of the chapter. The textbook, for 2019, finds 75 = 5 × 15; our 2023 split is very close.

Why logs? The decomposition is a product, so the parts add up only in logs: ln 82 = ln 15.9 + ln 5.2, or 4.41 = 2.77 + 1.64. The share of TFP is 2.77/4.41 = 63 percent, about two thirds, and the share of capital is 37 percent.

Write the first line on the board and let students do the second one.

Policy reading: even if a poor country matched rich-country capital per person, it would close only a third or so of the log gap. Raising productivity is where most of the gain lies, which is why the rest of the lecture asks what TFP is. The case of the first slide, Burundi and the United States, gets the same split at the end.

## TFP is more than technology

[TFP is technology: poor countries are poor because they use old machines and old methods.]

[TFP is everything except capital: skills, technology, management, institutions, how machines and workers are spread across firms, natural resources, the share of people who work, and errors in the data.]

Technology is one candidate, and Chapter 6 develops it. But the residual does not label itself.

Human capital can be sized with w* = (2/3) y*: if extra schooling raises wages by some percentage, it raises income per person by the same percentage. The textbook's rough calculation: if U.S. adults have about 9 more years of school than adults in the poorest countries, at about 10 percent more wages a year of school, education alone would make U.S. income about 1.9 times as high. That is a large effect, but far from the factor of 15.9 that TFP accounts for in the rich-poor comparison.

Measurement: our capital stock is built from past investment, with a guess for the starting value. Errors in that guess, or in the price data, end up in TFP. Venezuela in Act II is an extreme example.

## Where does a machine earn more?

[Notebook question 7 · 4 minutes]

[Islandia has one eighth of the machines per worker of Mainland, where the rental price of a machine is 0.33.]

1. **Predict.** Islandia also has only one quarter of the productivity of Mainland. Does a machine earn more, less, or the same there?
2. **Test.** The graph starts with equal productivity. Read the rental price. Then move the slider **A** from 1 to 0.25.
3. **Explain.** You own a machine. To which country do you send it, and why?

[**Finished early?** A reform lifts **A** to 0.5. Where do investors send their machines now?]

Two forces work against each other: few machines raise the return, and low productivity lowers it. Ask which one wins before anybody moves the slider.

The next slides give the answer. Collect predictions first.

## A machine earns the same in both countries, so it stays where it is

$$r^* = \frac{1}{3}\,\bar{A}\,\bar{k}^{-2/3}$$

| Rental price of a machine | Mainland | Islandia |
|---|:---:|:---:|
| Equal productivity | 0.33 | 1.33, or $8^{2/3} = 4$ times |
| Islandia with one quarter of the productivity | 0.33 | [0.33] |

[Few machines raise the return four times, and low productivity takes all of it back.]

Go back to the predictions. With 1/8 of the machines per worker, a machine in Islandia earns 8^(2/3) = 4 times as much, if productivity is equal. With a TFP of 1/4 the two forces cancel exactly: 4 × 1/4 = 1.

This is the example of the TFP slide: 1/8 of the capital, and 1/8 of the income.

For students who finished early: with a productivity of 0.5, a machine in Islandia earns 0.67, twice as much as in Mainland. So a reform that raises productivity also brings machines into the country.

## Why does capital not flow from rich to poor countries?

[With equal productivity, investors would send their machines to poor countries. Little capital goes there. Why?]

### What the evidence suggests
- Low productivity takes away most of the higher return.
- Measured with care, returns to capital differ little across countries.
- Weak institutions raise the risk of losing an investment.

### Why it is contested
- Capital often flows *out* of poor countries that grow fast.
- Default risk and small financial markets also matter.
- Measured returns depend on the price of capital goods.

The question is the title of Lucas (1990, American Economic Review): with the production model and equal productivity, the return to capital in India should be many times that in the United States, and capital should rush there. It does not.

Left column: per person, MPK = (1/3) Ā k̄^(−2/3). Question 7 has the example: with 1/8 of the capital and 1/4 of the TFP, the return is the same. Caselli and Feyrer (2007, Quarterly Journal of Economics) measure marginal products directly and find them similar across rich and poor countries, once differences in natural resources and in the price of capital goods are accounted for. Alfaro, Kalemli-Ozcan and Volosovych (2008, Review of Economics and Statistics) find that institutional quality is the main explanation for the paradox.

Right column: Gourinchas and Jeanne (2013, Review of Economic Studies) document an "allocation puzzle": among developing countries, those with faster productivity growth attract less foreign capital, not more. China, a fast grower, exports capital to the United States (Chapter 2's trade balances).

Ask the policy students: what would make you invest your own savings in a factory abroad?

## Institutions: what natural experiments suggest

[**Institutions** are the rules of a country. In a natural experiment, history gives two parts of a country different rules. What happens to income?]

### What the evidence suggests
- Korea and Germany: one culture, two sets of rules, very different incomes.
- At night, South Korea is full of light, and the North is dark.
- Safe property makes investment pay.

### Why it is contested
- Which institutions matter most is hard to say.
- Schooling and income may improve institutions.
- Good rules in one country often fail in another.

Institutions are the rules of a country: who owns what, how a contract is enforced, how a government can be stopped. In the picture of Korea at night, the North is dark except its capital.

Olson (1996, Journal of Economic Perspectives, "Big Bills Left on the Sidewalk") uses the divided countries as natural experiments: the pairs shared geography, culture and history until the split, so the large income gaps that opened afterwards point to institutions and policies. The textbook's Fig. 4.8 is a night-time satellite photo of the Korean peninsula; there are no reliable income data for North Korea, so we cannot rebuild it from data. NASA's "The Koreas at Night" shows a similar image (link in the book chapter).

Acemoglu, Johnson and Robinson (2001, American Economic Review) use the mortality of European settlers to isolate the effect of institutions on income, and find it large. Hall and Jones (1999, Quarterly Journal of Economics) link output per worker, and TFP, to "social infrastructure".

Contested: Glaeser, La Porta, Lopez-de-Silanes and Shleifer (2004, Journal of Economic Growth) argue that human capital is the more basic cause, and that poor countries often grow first and improve institutions later.

Ask: name one institution you would change first in a poor country, and how you would know it worked.

## Misallocation: the same inputs, used in the wrong firms

[Can a country raise its TFP only by moving machines and workers to other firms?]

### What the evidence suggests
- At its best, a machine adds the same in every firm.
- In China and India it does not: some firms get cheap credit.
- Moving inputs to better firms would raise TFP a lot.

### Why it is contested
- A part of the gaps is error in the data.
- Some gaps come from risk, not from bad policy.
- Reform has losers.

The idea follows from the hiring rule MPK = r: in an efficient economy, every firm faces the same prices, so marginal products are equalized. Taxes, subsidies, cheap credit for state firms, or favors for a politically connected firm break that rule. A connected but unproductive firm keeps workers and machines that a more productive rival would use better, and aggregate TFP falls.

Evidence: Hsieh and Klenow (2009, Quarterly Journal of Economics) measure marginal products across manufacturing plants in China and India and estimate large TFP gains from equalizing them. Restuccia and Rogerson (2008, Review of Economic Dynamics) show in a model that policies favoring some firms over others can lower TFP considerably.

Contested: Bils, Klenow and Ruane (2021, Journal of Monetary Economics) argue that measurement error inflates the measured dispersion. Asker, Collard-Wexler and De Loecker (2014, Journal of Political Economy) show that adjustment costs alone can create large measured gaps.

For the policy students: misallocation is attractive because it does not need more saving; it needs reforms of credit, competition and regulation.

## Reform after 1990: two paths

[After 1990, Russia replaced its institutions at once, in a "big bang", and China reformed step by step. Which path raised income per person more in the next thirty years?]

Ask students to sketch both paths, Russia and China, from 1990 to today. Many expect the fast reformer to do better, as many economists did at the time.

## Income halved in Russia in the 1990s, and grew steadily in China

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpo` / `pop`, 2021 dollars; Feenstra, Inklaar and Timmer 2015); regions: [World Bank country groups](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups). Chart inspired by Fig. 4.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: GDP per person in 2021 dollars since 1990, for China and Russia. The buttons switch between a linear and a ratio scale; the menu picks a region, and clicking a country in the legend adds it. The title reports average growth a year since 1990: China +7.6 percent, Russia +2.3 percent.

Do live:

1. On the linear scale, follow Russia: it falls for most of the 1990s and passes its 1990 level only in 2006.
2. Switch to the ratio scale: China's line is close to straight, a similar growth rate for three decades.
3. An exercise of the chapter: choose Europe & Central Asia and add Poland and Ukraine. Both left communism around 1990. Which looks more like Russia, and which more like China?

## Russia lost half its income in a decade; China grew about 8% a year

- Russia: \$18,735 per person in 1990, and \$9,617 in 1999, a fall of [49%]. It was back at the level of 1990 only in [2006].
- China: \$1,923 in 1990 and \$17,973 in 2019, a growth of [8.0%] a year.
- From 1990 to 2023, average growth a year was 7.6% in China and 2.3% in Russia.

[The way in which institutions change can matter as much as the institutions at the end.]

The numbers are the key numbers of the chapter for Fig. 8; the growth rates since 1990 are the figure's title.

Data note: the textbook says Russia's income fell by 40 percent, but its own data show about 48 percent from 1990 to 1999, and ours about 49 percent. For China the textbook reports about 6 percent a year; the newer Penn World Table revises China's 1990 income down and its 2019 income up, which raises the growth rate to about 8 percent.

In the production model, a fall in income with the same machines and workers is a fall in TFP: the old way of organizing production broke down before a new one worked. That is one way to read the Russian 1990s.

## Big bang or gradualism?

[Should a country that leaves central planning reform everything at once, or step by step?]

### The case for gradual reform
- China kept its planned sector and let a market sector grow beside it. Few people lost at first.
- Reforms in sequence give new institutions time to form before the old ones disappear.

### Why it is contested
- China was poor and rural, and Russia was industrial. They began from different places.
- A part of the measured fall in Russia was output that nobody wanted.
- Some fast reformers, such as Poland, did much better than Russia.

The case for gradualism: Lau, Qian and Roland (2000, Journal of Political Economy) explain China's "dual-track" reform: firms delivered planned quotas at plan prices and sold anything extra at market prices, so reform created winners without immediate losers. Roland (2000, "Transition and Economics", MIT Press) argues that reform sequencing matters when institutions take time to build.

Contested: Sachs and Woo (1994, Economic Policy) argue that China's success came from its starting point (a mostly rural labor force moving into industry), not from gradualism. Shleifer and Treisman (2005, Journal of Economic Perspectives) argue that Russia's fall is overstated, because much Soviet output had little value, and that Russia became a fairly normal middle-income country. Stiglitz (2002, "Globalization and Its Discontents") criticizes the speed of Russia's privatization.

Ask the policy students: with Fig. 8 open, add Poland and Ukraine. What would you conclude about the speed of reform, and what else differs between the countries?

## "TFP is just a measure of our ignorance"

[A skeptic says: "You explained one third of the gap with capital, and called the rest TFP. That is a name for what you cannot explain."]

[Reply: the size of the rest is the finding. Poor countries need more than machines. It also tells us where to look: skills, technology, institutions, and misallocation. Each of these can be measured and tested.]

Take the objection seriously. Abramovitz (1956, American Economic Review) called the growth residual "a measure of our ignorance", and the label stuck.

The reply has three parts. First, a negative result is valuable: before this kind of accounting, many development policies were built on raising investment. The model says that equal capital would close only about a third of the log gap. Second, the residual can be broken down: human capital through wages (w* = (2/3) y*), misallocation through firm data, institutions through natural experiments. Third, the residual is a target for theory: Chapter 6 models technology as ideas.

But the skeptic has a point: TFP also absorbs measurement errors, and the model does not say why TFP differs. Ask: what would convince you that a particular cause, say institutions, explains a large part of TFP?

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[Explain the income of one country, with one graph and one number. Is it about machines, or about productivity?]

1. **Choose.** Take a country that you know. Is it far from the United States because of its capital, or because of its productivity?
2. **Look.** Write its name in the first line, and run the two cells. In the first graph, press **Play**.
3. **Prepare.** Keep one graph. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The first graph has the 110 countries with data since 1960. Vietnam, Poland, and Russia are not among them, and the cell then says so: choose a neighbor. The United States is the other country of every graph, so it does not work. Productivity is what the model leaves open, so a reason for it is an idea and not a result.

This question has no answer in the slides. Every student brings a different one.

## Back to Burundi: a factor of 6 from machines, and 12 from productivity

| United States and Burundi, 2023 | How many times more | Effect on income |
|:---------------------------------|:-------------------:|:------------------------:|
| Capital per person | 221 | $221^{1/3} \approx$ [6.0] |
| Productivity (TFP) | 12.2 | [12.2] |
| Income per person | | $6.0 \times 12.2 \approx 74$ |

- **Machines:** each new one adds less, so 221 becomes only 6.
- With this gap alone, Burundi would have 1/6 of American income. It has 1/74.

[Productivity is the larger part: 58 percent of the gap in logs. The model does not say why.]

Return to the number of the first slide and to the explanations on the board. Ask one student to explain the 74 with the three acts, in three sentences. Then go through the list on the board: which explanations are about machines, and which ones are inside TFP?

The numbers: capital per person in Burundi is 0.0045 of the American one, so the ratio is 221. TFP is 0.082, so the ratio is 12.2. The product is 73.6. In logs: ln 6.05 = 1.80 is 42 percent of ln 73.6 = 4.30, and TFP is 58 percent.

What the class still cannot explain: why TFP is so low. Institutions, skills, technology, and misallocation are candidates, and the evidence for each one is contested. A caution: the capital of a poor country is an estimate from its past investment, and errors in it land in TFP too.

## What to remember from this chapter

- $Y = \bar{A}K^{1/3}L^{2/3}$: twice of everything gives twice the output. Twice the machines alone give 26% more.
- Firms hire until $MPK = r$ and $MPL = w$. Capital gets one third of income, and labor two thirds.
- With equal productivity, the model predicts gaps far smaller than the true ones.
- TFP is what is left. It explains about [two thirds] of the gap between rich and poor, in logs.
- Institutions, skills, technology, and misallocation are candidates. How to change them is contested.

Ask each student to write one sentence: are poor countries poor because of fewer machines or because of lower productivity? Then ask what the model cannot tell us: where capital per person comes from. That is the next chapter.

##

Walk the three branches of the mind map in about a minute each: the production model (cyan), the model meets the data (lavender), TFP and institutions (green). Click the image to zoom in.

## Capital per person explains the smaller part of the gap between rich and poor; the larger part is how well countries use what they have

[Next: Chapter 5, The Solow Growth Model]

The production model takes capital as given. The Solow model of Chapter 5 explains where capital per person comes from (saving and depreciation), and asks whether capital accumulation can sustain growth. The answer, by diminishing returns again, is no: it is the beginning of the case for ideas in Chapter 6.

## Sources

- **Figs. 1 and 2, the production model.** Model figures adapted from Figs. 4.1 and 4.2 in Jones (2024).
- **Fig. 3, the S&P 500.** Robert Shiller, [U.S. stock market data](http://www.econ.yale.edu/~shiller/data.htm) (S&P composite index), extended with [S&P Dow Jones Indices, `SP500`, via FRED](https://fred.stlouisfed.org/series/SP500); deflated by the [BLS CPI, `CPIAUCNS`, via FRED](https://fred.stlouisfed.org/series/CPIAUCNS). Inspired by Fig. 4.3 in Jones (2024).
- **Figs. 4 to 8, capital, TFP and income.** [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpo`, `pop`, `csh_i`; Feenstra, R., R. Inklaar and M. Timmer 2015, *American Economic Review* 105(10), [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR)); capital per person is our perpetual-inventory estimate, and TFP is computed from it. Regions: [World Bank country groups](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups). Inspired by Figs. 4.4 to 4.7 and 4.9 in Jones (2024).
- **Capital flows.** Lucas, R. E. (1990), *American Economic Review* 80(2); Caselli, F. and J. Feyrer (2007), *Quarterly Journal of Economics* 122(2); Alfaro, L., S. Kalemli-Ozcan and V. Volosovych (2008), *Review of Economics and Statistics* 90(2); Gourinchas, P.-O. and O. Jeanne (2013), *Review of Economic Studies* 80(4).
- **Institutions.** Olson, M. (1996), *Journal of Economic Perspectives* 10(2); Acemoglu, D., S. Johnson and J. Robinson (2001), *American Economic Review* 91(5); Hall, R. and C. Jones (1999), *Quarterly Journal of Economics* 114(1); Glaeser, E., R. La Porta, F. Lopez-de-Silanes and A. Shleifer (2004), *Journal of Economic Growth* 9(3).
- **Misallocation.** Hsieh, C.-T. and P. Klenow (2009), *Quarterly Journal of Economics* 124(4); Restuccia, D. and R. Rogerson (2008), *Review of Economic Dynamics* 11(4); Bils, M., P. Klenow and C. Ruane (2021), *Journal of Monetary Economics* 124; Asker, J., A. Collard-Wexler and J. De Loecker (2014), *Journal of Political Economy* 122(5).
- **Reform.** Lau, L., Y. Qian and G. Roland (2000), *Journal of Political Economy* 108(1); Roland, G. (2000), *Transition and Economics*, MIT Press; Sachs, J. and W. T. Woo (1994), *Economic Policy* 9(18); Shleifer, A. and D. Treisman (2005), *Journal of Economic Perspectives* 19(1); Stiglitz, J. (2002), *Globalization and Its Discontents*, Norton.
- **The residual.** Abramovitz, M. (1956), *American Economic Review* 46(2).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 4](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html).

## Three questions that the book answers

1. A well-connected firm has seven machines, and a new firm has one. How much output does the country lose? (Practice problem 2)
2. Ireland has the highest productivity in our data. Should we believe this number? (Practice problem 3)
3. How can India double its income compared with the United States: with machines, or with productivity? (Practice problem 9)

[Read and run Chapter 4 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
