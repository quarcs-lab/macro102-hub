# Lecture slides: 15. DSGE Models: The Frontier of Business Cycle Research

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch15/

## In 2009, the worst year of the Great Recession, U.S. productivity grew 3.5%

[+3.5%]
[Growth of total factor productivity (TFP) in the United States in 2009: more output from the same machines and hours of work. In the same year, business output fell by 3.75%.]

[The first modern models of the business cycle said that recessions are years of bad productivity. So what happened in 2009?]

Ask the room: when you hear "productivity fell", what do you picture? Lost knowledge? Idle machines? Collect two or three answers and leave them on the board. The class comes back to them in Act I, and to the number of 2009 before the end.

The number is John Fernald's utilization-adjusted TFP growth for the U.S. business sector in 2009: +3.53 percent, while business output fell 3.75 percent. It comes from "Key numbers: TFP in recessions" of the book chapter. "Adjusted" means: the measure takes out that firms use machines and workers less in a recession. Act I explains it. Total factor productivity is the output that more machines and more hours of work do not explain.

The puzzle: the real business cycle (RBC) models of the 1980s, the first DSGE models, explained booms and recessions as good and bad years for productivity. 2009 should then have been a terrible productivity year. In the cleaned-up data it was one of the best.

The chapter is about how macroeconomists model the business cycle today: dynamic, stochastic, general equilibrium (DSGE) models. We will measure the shocks, solve the most important block of these models by hand (the labor market), and see how sticky wages and prices change what each shock does.

## Today: three questions

- **Do productivity shocks cause recessions?** The first models of the cycle, and 76 years of U.S. data.
- **How does a labor market respond to a shock?** Bad productivity, a sales tax, and government purchases.
- **What do sticky wages and prices change?** Money, good news, and how long a shock lasts.

These are the three acts of the deck and the three branches of the mind map on the title slide.

Do not give the results yet: students find most of them in the notebook. The mind map shows the direction of the answers to questions 4 and 5, so do not leave it on the screen while people arrive.

A shock is something unexpected that hits the economy. DSGE is short for dynamic, stochastic, general equilibrium: the next slides explain the words.

Where this sits in the book: Chapters 9 to 14 built the short-run model (IS, MP, Phillips curve, AS/AD). DSGE models are the research version of the same story, built from households and firms that optimize. Chapter 16 then studies the consumption decision that this chapter takes as given.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch15/ch15-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch15/ch15-class-notebook.ipynb", "sections": {"15.1.1": ["The building blocks of a DSGE model", "the-building-blocks-of-a-dsge-model"], "15.1.2": ["Real business cycles", "real-business-cycles-the-solow-model-with-tfp-shocks"], "15.1.3": ["The labor market of a DSGE model", "the-labor-market-of-a-dsge-model"], "15.1.4": ["Sticky wages and sticky prices", "new-keynesian-additions-sticky-wages-and-sticky-prices"], "tfp": ["Productivity growth in the United States", "fig.-1-u.s.-total-factor-productivity-growth"], "adjusted": ["Two measures of productivity", "which-tfp-the-raw-solow-residual-and-the-utilization-adjusted-series"], "world": ["Productivity growth in 120 countries", "beyond-the-united-states-tfp-growth-in-120-countries"], "recessions": ["Productivity in recessions", "key-numbers-tfp-in-recessions"], "market": ["The labor market in the DSGE model", "fig.-2-the-labor-market-in-the-dsge-model"], "shock": ["A fall in productivity", "fig.-3-a-negative-tfp-shock-in-the-dsge-model"], "tax": ["A sales tax", "fig.-4-the-imposition-of-a-sales-tax-in-the-dsge-model"], "purchases": ["A rise in government purchases", "fig.-5-a-rise-in-government-purchases"], "stuck": ["Sticky wages", "fig.-6-sticky-wages-in-the-dsge-model"], "money": ["A monetary expansion with sticky wages", "fig.-7-a-monetary-expansion-with-sticky-wages"], "prices": ["A monetary expansion with sticky prices", "fig.-8-a-monetary-expansion-with-sticky-prices"], "estimated": ["Shocks in an estimated model", "textbook-figs.-15.9-15.10-and-15.13-monetary-and-financial-shocks-in-the-smetswouters-model"], "news": ["Good news with flexible prices", "fig.-9-good-news-in-the-dsge-model-flexible-prices"], "flip": ["Good news with sticky prices", "fig.-10-good-news-in-the-dsge-model-sticky-prices"], "15.8": ["Concluding remarks", "concluding-remarks"]}};

# Real business cycles

[Act I]

## A DSGE model follows people through time while shocks keep arriving

| Letter | What it means | In the model |
|:------------------------------|:------------------------------------|:------------------------------------------|
| **D**ynamic | period after period | saving today is capital in the next quarter |
| **S**tochastic | random shocks hit | productivity, money, taxes, news |
| **G**eneral **E**quilibrium | all markets clear at once | the model finds all wages and prices |

- **Frictions** are obstacles, such as prices that change slowly. They shape how a shock spreads.

[A household makes 400 linked choices in 50 years, so a computer solves the model.]

The three building blocks of the Model overview: agents with objectives, shocks, and features of the economy (frictions).

Why the arithmetic: 50 years × 4 quarters = 200 periods, and in each one a household chooses consumption and hours, so 400 decisions, all linked, because saving becomes capital, capital changes tomorrow's wage, and the wage changes tomorrow's choices.

Shocks have three dimensions: size and persistence (temporary or permanent, fading fast or slowly); timing (today, or news today about the future); and uncertainty itself, which can delay hiring and investment because waiting has value.

The chapter's two shortcuts: solve one block (the labor market) by hand, and read the numerical results of a large estimated model.

## The first DSGE models were the Solow model with productivity shocks

$$Y_t = A_t K_t^{1/3} L_t^{2/3} \qquad\qquad \Delta K_{t+1} = \bar{s}\,Y_t - \bar{d}\,K_t$$

- $Y$ is output, $K$ capital, $L$ labor. A share $\bar{s}$ is saved, a share $\bar{d}$ wears out.
- Productivity $A_t$ (TFP) moves up and down with **shocks**.
- The shocks are **real**, not monetary: hence *real business cycle* (RBC) models.
- A good year means more output, saving, and capital. So the effect lasts for years.

[If productivity drives the cycle, it should fall in recessions. That is a test.]

The RBC models of Finn Kydland and Edward Prescott (1982) and of John Long and Charles Plosser (1983). Kydland and Prescott shared the 2004 Nobel Prize partly for this work.

K is capital, L is labor, s̄ is the saving rate, and d̄ is the depreciation rate, as in Chapter 5. With fixed labor, a TFP shock of 1 percent raises output by 1 percent. What happens when people also choose their hours is question 3 of the notebook, so do not say it yet. The lasting effect is the transition of the Solow model: capital is a stock, built up by investment. At its peak, GDP can rise by more than the shock.

A negative TFP shock need not mean forgotten knowledge. TFP measures how well inputs are used, so a new tax, a bad regulation or a disruption of trade can lower it. Act II makes this exact.

What survived from RBC models is the method: a growth model with optimizing agents, shocks and numerical answers. Adding other shocks and frictions turned them into today's DSGE models, of which RBC models are a special case.

## Four other recession years

[Notebook question 1 · 3 minutes]

[The first slide was about 2009. The United States also had recessions in 1974, 2001, 2008, and 2020.]

1. **Predict.** In how many of these four years did productivity fall: in all four, in two, or in none?
2. **Test.** Run the cell. Point at each of the four years.
3. **Explain.** If bad productivity caused every recession, what would this graph look like?

[**Finished early?** Find the year with the deepest fall. Was it a recession year?]

Gray areas are recessions. A point below zero means that productivity fell in that year. Ask for a show of hands for four, two, and none before anybody runs the cell.

The next slides give the answer. Collect predictions first.

## U.S. TFP growth swings widely, but not in step with recessions

[Data: John Fernald, Federal Reserve Bank of San Francisco, [utilization-adjusted TFP growth](https://www.frbsf.org/research-and-insights/data-and-indicators/total-factor-productivity-tfp/) of the U.S. business sector (`dtfp_util`, 2026 vintage); NBER recession dates ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED. Chart inspired by Fig. 15.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same data as in question 1 of the notebook.

How to read it: annual TFP growth of the U.S. business sector, in percent per year, from Fernald's series, which removes changes in utilization (a slide after question 2 explains why). Shaded bands are NBER recessions; the dashed line is zero. Hover to read a year.

Do live:

1. Point at the range in the title: from −2.4 percent (1993) to +4.0 percent (1953).
2. Hover over 2009: +3.5 percent, inside the Great Recession band.
3. Hover over 2001 and 2020: +2.3 and +1.8 percent, both recession years.
4. Hover over 1974 and 2008: two recession years in which adjusted TFP did fall.

Data caveat: Fernald revises the series as the BEA and BLS revise theirs, so recent years differ from the textbook's vintage (2021 is 1.26 percent here, about 0.45 in the textbook's figure).

## Productivity fell in two of the four years, and it rose in the others

| Recession year | 1974 | 2001 | 2008 | 2009 | 2020 |
|:------------------------|:------:|:------:|:------:|:------:|:------:|
| Growth of adjusted TFP | [−1.1%] | +2.3% | [−0.7%] | +3.5% | +1.8% |

- **Adjusted**: without the change in how much firms use machines and workers.
- The shocks are real and large: from −2.4% to +4.0% a year.
- But business output fell in 11 years since 1950, and adjusted TFP fell in only [2] of them.

[Bad productivity cannot be the whole story. Models of the cycle need other shocks and frictions.]

Start with the show of hands. Two of the four years is the answer: 1974 and 2008.

If bad productivity caused every recession, every gray area of the graph would have a point below zero. The fast student: the deepest fall is 1993, −2.4 percent, and 1993 was not a recession year.

Numbers: the book chapter's Fig. 1 "What to notice" and "Key numbers: TFP in recessions". Negative years 1950–2022: 1959, 1969, 1974, 1979, 1983, 1987, 1993, 1994, 2006, 2007, 2008, 2010, 2011, 2013, 2016, 2022. Of the 11 years in which business output fell, the raw Solow residual fell in 9, the utilization-adjusted series in 2.

The textbook makes the same point with its vintage: no negative TFP shock in 2001 or 2020, and a big positive one in 2009. Ask: what was the big positive shock of 2009? One answer: firms shed their least productive workers and activities, so measured productivity per hour rose. Another: the adjustment itself, which the slides after question 2 take apart.

The other shocks the models added: monetary policy, government purchases, taxes, energy prices, financial frictions, markups, and news about the future.

## Germany in 2009

[Notebook question 2 · 4 minutes]

[In 2009, output in Germany fell by 5.5 percent. Growth of output has three sources: machines and buildings (capital), workers (labor), and productivity, the part that is left.]

1. **Predict.** Which of the three explains most of the fall in Germany?
2. **Test.** Run the cell. Point at 2009, and read the three parts.
3. **Explain.** The factories and the knowledge of the workers were still there in 2009. So what can such a number for productivity mean?

[**Finished early?** Write **"United States"** in the place of Germany. What is different there in 2009?]

The graph counts workers, not hours. Do not explain the number before students have tried: the last step is the main idea of the act.

The next slides give the answer. Collect predictions first.

## Germany kept its workers in 2009, but productivity fell by 6 points

| 2009, points of growth | Germany | United States |
|:-----------------------------------|:------:|:------:|
| Output | −5.5 | −2.6 |
| from capital | +0.3 | +0.3 |
| from workers | [+0.2] | [−2.2] |
| from productivity | [−6.0] | −0.7 |

- German firms kept their workers, but hours of work fell.
- Idle workers and machines still count as inputs. So measured productivity falls.

[Productivity is what is left. It also holds the machines that stand still.]

Compare with the predictions of the room. Most students say workers.

The numbers come from the graph of the notebook (Penn World Table 11.0). Each part is in percentage points, and the three parts add up to the growth of output: 0.27 + 0.17 − 5.99 = −5.55 in Germany, and 0.33 − 2.25 − 0.65 = −2.57 in the United States. Workers count with a weight of two thirds.

With measure="hours" the same function counts hours of work: then labor takes away 1.7 points in Germany, and productivity 4.1. In the United States labor takes away 3.8 points, and productivity adds 0.9. So the number for productivity depends on how well we measure the work that was done.

The book chapter gives a fall of productivity of 4.5 percent in Germany in 2009. Its series also counts hours and schooling.

Go back to the board: which of the first answers fits Germany, lost knowledge or idle machines?

## A productivity shock does not mean forgotten technology

[If productivity falls in a recession, people must have forgotten how to produce things.]

[Productivity measures how well inputs are *used*, not what people know. In 2009, Germany still had its factories, its workers, and its knowledge. But people worked fewer hours.]

The textbook raises the same doubt: do we really believe recessions happen because people forget key ideas? Certainly not. Two answers from this chapter:

1. Measured TFP is what is left over, and idle machines and workers hide inside it. The next slides show it for the United States.
2. Taxes, regulations and other distortions work like bad productivity. Act II shows it.

Why did firms use them less? One reason can be fewer customers. The numbers of the slide on Germany cannot prove it: they only say that less came out of the same workers and machines.

Real technology shocks do happen (the textbook's example is the World Wide Web, a positive one), but most of the year-to-year swings in measured TFP have more mundane causes.

## Measured TFP is what is left, and idle machines hide inside it

$$\underset{\text{raw TFP}}{g_Y - \tfrac{1}{3}g_K - \tfrac{2}{3}g_L} \;=\; \underset{\text{true TFP}}{g_A} \;+\; \underset{\text{utilization}}{g_u}$$

- $g$ means growth. **Utilization** is how much firms use the machines and workers that they have.

| U.S. business, 2009 | Output | Raw TFP | Utilization | Adjusted TFP |
|:--------------------------|:------:|:------:|:------:|:------:|
| Growth, % | −3.75 | −0.15 | [−3.68] | [+3.53] |

[Raw TFP fell a little. Without the idle machines and workers, it rose.]

Growth accounting (Chapter 6), applied year by year: take logs of the production function and difference. TFP growth is what is left of output growth after capital (weight 1/3) and labor (weight 2/3). Worked example from the book chapter: output +3%, capital +3%, hours +1.5% → g_A = 3 − 1 − 1 = 1 percent.

Step 5 of the RBC block: in a recession firms keep some workers and machines but use them less (shorter shifts, slower lines). With a utilization index u_t, the production function becomes A·u·K^(1/3)·L^(2/3), so the raw residual equals true TFP growth plus utilization growth. When utilization falls, the raw residual falls even if technology did not change.

2009: −0.15 − (−3.68) = +3.53 percent. The book chapter checks that the two sides of the equation agree to within 0.033 percentage points over 1950–2025.

Fernald estimates utilization from hours per worker and other indicators. The textbook says its line comes from the Solow accounting formula; it is in fact the adjusted series.

## Raw versus adjusted TFP

[Compare raw TFP with adjusted TFP. Which one rises and falls with GDP growth? Both?]

[Predict the sign and rough size of the correlation of each measure with GDP growth, 1950–2025.]

For home, or as a quick vote before the figure. Ask students to write two numbers between −1 and 1. Many will predict that both measures move with GDP. Push them: if utilization is what moves with GDP, what is left once it is removed?

## Raw TFP rises and falls with GDP; adjusted TFP does not

[Data: John Fernald, Federal Reserve Bank of San Francisco, [TFP data](https://www.frbsf.org/research-and-insights/data-and-indicators/total-factor-productivity-tfp/), U.S. business sector, annual: output growth (`dY`), raw Solow residual (`dtfp`), utilization (`dutil`), adjusted TFP (`dtfp_util`), 2026 vintage. Chart inspired by Fig. 15.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: utilization moves with GDP. What is left when it is removed? Then show the two panels.

How to read it: each point is one year since 1950. Horizontal axis: growth of business output; vertical axis: TFP growth. Left panel, the raw Solow residual; right panel, the utilization-adjusted series. Green points are years in which output fell. The grey line is a least-squares fit in each panel; the title reports the two correlations.

Do live:

1. Hover over the green points in the left panel: almost all have negative TFP growth.
2. Hover over 2009 in both panels: −0.15 on the left, +3.53 on the right.
3. Click "GDP grew" in the legend to hide those years and look only at the falls.

Each panel's grey line is a least-squares fit to that panel's own points: slope 0.52 on the left, −0.01 on the right (correlations 0.82 and −0.03, as in the title).

## TFP moves with output mostly because utilization does

- Raw TFP moves with output: the correlation is [0.82]. For adjusted TFP, it is [−0.03].
- In the 11 years of falling output, raw TFP fell in 9, and adjusted TFP in 2.
- The arrow may run backwards: demand falls, firms use their inputs less, and *measured* TFP falls.

[Much of the first evidence for RBC models may come from how productivity was measured.]

Numbers: the Fig. 1b title and the book chapter's key numbers.

This does not prove that TFP shocks never matter: Fernald's adjustment rests on its own assumptions about how utilization relates to hours per worker. But the strong correlation that made RBC models look so good in the 1980s weakens a lot once it is taken into account.

The debate it opened: Galí (1999, American Economic Review) found that hours worked fall after a technology improvement, the opposite of the RBC prediction, and Basu, Fernald and Kimball (2006, American Economic Review) found the same with utilization-adjusted data. Sticky prices explain it (Act III). Others dispute the finding; it is still debated.

## Around the world

[Germany was one case. Does measured TFP fall in other countries too when GDP falls?]

For home, after question 2 of the notebook. Ask: if the U.S. pattern is mostly utilization, what should we see in countries where TFP is measured without any adjustment? Collect guesses: almost always, sometimes, rarely?

## In most countries the raw residual falls almost every time GDP falls

[Data: Groningen Growth and Development Centre, [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) ([doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), TFP (`rtfpna`) and real GDP (`rgdpna`) at constant national prices; Feenstra, Inklaar and Timmer (2015). Chart inspired by Fig. 15.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: TFP growth in percent per year, for one country at a time, from the Penn World Table, which measures TFP with plain growth accounting (a raw Solow residual). Green diamonds mark the years in which real GDP fell. The menu at the top right picks one of 120 countries; the title counts in how many of the GDP-fall years TFP fell too. The axis widens only when a country needs it.

Do live:

1. Start on the United States: TFP fell in 4 of its 8 years of falling GDP, and grew in 2009.
2. Choose Japan, Italy or Mexico: TFP fell in every year in which GDP fell.
3. Choose Germany or the United Kingdom: falls of 3.8 to 4.5 percent in 2009.
4. Choose Iraq or Kuwait: −105 and −51 percent in 1991, the Gulf War (log changes can go below −100). These are collapses of output, not TFP shocks in the RBC sense.

## Without a utilization adjustment, almost every slump looks like a TFP shock

- In the whole table TFP fell in [930 of 990] country-years with falling GDP: in Japan, Italy and Mexico every time.
- The United States is an exception (4 of 8). Its series in this table moves with raw TFP (correlation 0.93), not with adjusted TFP (0.29).
- Idle machines and workers would produce the same pattern.

[Look at how a series is built before you read causes into it.]

Numbers: the book chapter's "Beyond the United States" section. The PWT TFP is a raw Solow residual, like Fernald's dtfp; only the United States has a utilization-adjusted series, because it needs detailed data on hours per worker and industry inputs that few countries publish.

Germany, Japan, Italy and the U.K. had TFP falls of 3.8 to 4.5 percent in 2009, with GDP falls of 4.7 to 5.9 percent: in plain growth accounting, almost all of the fall in output shows up as TFP.

Data lesson for the policy students: Iraq and Kuwait in 1991 (−105, −51) and Macao in 2020 (−80, casinos closed) are why the axis widens. A residual absorbs everything the inputs do not explain, including wars and shutdowns.

# The labor market

[Act II]

## Firms hire until one more worker produces exactly the wage

$$\text{labor demand: } \quad w = \frac{2}{3}\cdot\frac{\bar{A}K^{1/3}}{L^{1/3}}$$

- $w$ is the real wage: what one hour of work can buy.
- The right side is the **marginal product of labor**: the output of one more worker.
- Demand slopes **down**: with the same machines, each extra worker adds less.
- Productivity $\bar{A}$ and capital $K$ are in this curve.

Equation (5) of the book chapter, without a tax. The marginal product of labor is the derivative of Y = Ā K^(1/3) L^(2/3) with respect to L: (2/3) Ā K^(1/3) L^(−1/3). It is the labor demand of Chapter 4.

A bar over a letter means that the number is given from outside.

How strongly firms react to the wage is a number that question 6 of the notebook needs. Do not give it here.

## Households compare the wage with their consumption

$$\text{labor supply: } \quad L^s = \bar{\ell}\cdot\frac{w}{c}$$

- A higher wage makes work worth more, so supply slopes **up**.
- $c$ is consumption. $\bar{\ell}$ is the willingness to work.
- $c$ is **given** here. A short shock hardly changes it, because households look at the income of many years.

[Consumption is the door through which the future reaches the labor market of today.]

Equation (6) of the book chapter. A full DSGE model chooses the whole path of consumption by looking ahead. Here c is a given number. Shocks that change the income of a lifetime (lasting government purchases, news) act through c. Chapter 16 studies the consumption decision itself.

Where the supply curve comes from (the textbook's appendix): a household maximizes ln c − (1/2)(1/ℓ̄) L² subject to c + S̄ = wL, with saving S̄ given. The first-order condition is w/c = L/ℓ̄: the gain from one more hour is the wage valued at the marginal utility of consumption, 1/c; the cost is the lost leisure.

In the long run the wage and consumption grow together, so w/c does not change, and hours stay about the same.

Do not say yet which way the curve moves when c changes: question 5 of the notebook asks for it.

## Labor demand and supply cross at employment 1 and a real wage of 0.67

[Model figure: $w = \tfrac{2}{3}\bar{A}K^{1/3}/L^{1/3}$ and $L^s = \bar{\ell}w/c$ with $\bar{A} = K = 1$ and $\bar{\ell} = 0.9$; the slider sets consumption $c$. Adapted from Fig. 15.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: employment L across, the real wage w up. The blue curve falling from the left is labor demand; the teal rising curve is labor supply; the dot is the equilibrium, with its values in the title. The slider sets consumption c.

Do live: leave the slider at c = 0.6. Read the title: L₀ = 1.00, w₀ = 0.67, Y = 1.00. This is the starting point of questions 3, 4, and 5. At a wage of 0.75, who wants more than the other, firms or workers? Do not move the slider now, because question 5 asks what it does.

The values Ā = K = 1, ℓ̄ = 0.9, and c = 0.6 are illustrations of the mechanism, not estimates. Consumption is 60 percent of output, and labor earns two thirds of it.

Point at the shape of labor demand: curved and quite flat at the right.

## A bad year for productivity

[Notebook question 3 · 3 minutes]

[In Islandia, employment and output are 1. After a bad season, productivity is 10 percent lower for a while. Consumption does not change.]

1. **Predict.** Does output fall by less than 10 percent, by 10 percent, or by more?
2. **Test.** Move the slider **A** from 1 to 0.90.
3. **Explain.** Which curve moved? What happened to employment and to the real wage, and why does it matter for output?

[**Finished early?** Move **A** to 1.10. Do people work more or less in a good year?]

A is productivity. The blue line of the notebook is labor demand, as on the slide before. Many students say 10 percent, because output is proportional to A when employment is fixed.

The next slides give the answer. Collect predictions first.

## A fall in TFP shifts labor demand down along the same supply curve

[Model figure: the baseline labor market; TFP after the shock $\bar{A}'$ set by the slider, consumption unchanged. Adapted from Fig. 15.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home, or for a second look after question 3: the slider starts at a deeper fall than the one of the notebook, 20 percent.

How to read it: the dashed grey curve is labor demand before the shock; the blue curve is demand after it. A is the old equilibrium, B the new one. The small arrows on the axes show how the real wage and employment move; the title gives the numbers.

Do live:

1. Start at Ā′ = 0.8: employment 1.00 → 0.85, real wage 0.67 → 0.56.
2. Move to 0.7: a bigger recession.
3. Move above 1, to 1.1 and 1.2: both rise, a boom.

## Output falls by more than productivity, because people also work less

| Productivity | Employment | Real wage | Output |
|:---------------------|:------:|:------:|:------:|
| 1.00 (normal) | 1.00 | 0.67 | 1.00 |
| 0.90 (question 3) | [0.92] | 0.62 | [0.85] |
| 0.80 | 0.85 | 0.56 | 0.72 |

- Only labor demand moves: each worker produces less, so firms pay less.
- At a lower wage, people work less. Output falls for both reasons, by [15%] in all.

[Jobs and wages fall together, just as in a recession.]

Compare with the predictions of the room. Ten percent is the answer when employment is fixed. Here employment falls by 7.6 percent, and output counts it with two thirds: 10 + (2/3) × 7.6 is about 15.

The rule for small shocks: output moves by 3/2 of the change in productivity, 1 + (2/3) × (3/4). The fast student with A at 1.10 finds a boom: employment 1.07, real wage 0.72, output 1.15.

Numbers: the Fig. 3 title and the book chapter's "What to notice". The elasticity table later collects these: a 1 percent rise in Ā raises L* and w* by 0.75 percent (the book chapter's check: +0.749 percent) and Y* by 1.5 percent (+1.504).

Why this made RBC models attractive: over actual business cycles employment and real wages tend to rise together in booms. A model in which the cycle is driven by TFP gets that right without any friction.

The textbook's Exercise 2 asks for a temporary positive TFP shock, such as unusually good weather for farming: both rise.

## A tax or a bad year?

[Notebook question 4 · 4 minutes]

[Productivity in Islandia is normal again. Now the government takes 10 percent of the sales of every firm for one year.]

1. **Predict.** Compare with the last question. Is the fall of employment smaller, the same, or larger? And the fall of output?
2. **Test.** Move the slider **tau** from 0 to 0.10. Leave **A** at 1.
3. **Explain.** What do a tax and a bad year have in common for a firm that hires? What is different for the country?

[**Finished early?** Which value of **A** brings employment back to 1 when **tau** stays at 0.10?]

Students need their numbers from question 3: write employment and output of the bad year on the board. The sentence above the graph asks about A, the experiment of question 3: here students move tau.

The next slides give the answer. Collect predictions first.

## A sales tax shifts labor demand down exactly as lower TFP does

[Model figure: the baseline labor market with a sales tax $\tau$ on firms, set by the slider; demand becomes $w = (1-\tau)\tfrac{2}{3}\bar{A}K^{1/3}/L^{1/3}$. Adapted from Fig. 15.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same picture with a tax of 20 percent at the start.

How to read it: as in Fig. 3, the dashed grey curve is the old labor demand, the blue curve the new one, A the old and B the new equilibrium. The slider sets the sales tax τ.

Do live:

1. Start at τ = 0.2: employment 0.85, real wage 0.56. These are the numbers of the table after question 3, for productivity at 0.8.
2. Move to 0.4: a deeper fall. Move to 0: back to A.

## A tax costs as many jobs as a bad year, but less output

| Islandia | Employment | Real wage | Output |
|:----------------------------|:------:|:------:|:------:|
| Productivity falls by 10% | [0.92] | 0.62 | 0.85 |
| Sales tax of 10% | [0.92] | 0.62 | [0.95] |

- For a firm it is the same: 10% less money from each worker.
- For the country it is not. With the tax, each hour still produces as much as before.

[A shock that looks like "bad productivity" for jobs can be a tax, a rule, or expensive credit.]

Compare with the predictions of the room. Employment and the real wage are exactly the same: 0.9240 and 0.6160. Output falls by 5 percent with the tax and by 15 percent with bad productivity.

The fast student: A must rise to 1.11, because 0.9 × 1.11 is 1. Then a firm keeps as much from each worker as before.

Expensive credit works like a tax when firms must borrow to pay wages before they sell. Practice problem 10 of the book uses it for 2009.

The book chapter shows the same with 20 percent, to four decimals: a tax of 20 percent and TFP at 0.8 both give employment 0.8459 and a wage of 0.5639.

Exercise 5 of the textbook reverses the experiment: a temporary cut in a value-added tax from τ to zero shifts labor demand up and raises both employment and the wage. Act III's first policy slide comes back to real VAT cuts.

Ask: which real-world events act like a fall in (1 − τ)Ā? Candidates: a new tax, a sudden regulation, a trade embargo, an oil price shock (energy is an input), a breakdown of supply chains.

## A tax and productivity enter as one product: employment in four steps

| Step | Reason |
|:----------------------------------------------------------|:-----------------------------------------------|
| $w = (1-\tau)\,\dfrac{2}{3}\,\dfrac{\bar{A}K^{1/3}}{L^{1/3}}$ | a firm keeps the share $1-\tau$ of its sales |
| $\dfrac{c\,L}{\bar{\ell}} = (1-\tau)\,\dfrac{2}{3}\,\dfrac{\bar{A}K^{1/3}}{L^{1/3}}$ | the wage of labor supply is $w = cL/\bar{\ell}$ |
| $L^* = \left[(1-\tau)\,\bar{A}\cdot\dfrac{2}{3}\,\dfrac{K^{1/3}\bar{\ell}}{c}\right]^{3/4}$ | bring all $L$ to the left: $L^{4/3}$ |
| $L^* = 0.9^{3/4} = 0.92$ | $(1-\tau)\bar{A} = 0.9$ in both cases, the rest is 1 |

Write the first line on the board and let students say what the tax does to it. Then ask them for the second line.

Equation (7) of the book chapter. L^(1/3) times L is L^(4/3), so take the power 3/4 on both sides. The baseline: (2/3) × 1 × 0.9/0.6 = 1.

Only the product of 1 − τ and Ā is in the result. So nobody can tell the two shocks apart from jobs and wages alone. Output can tell them apart.

The small power 3/4 is the elasticity of employment: 10 percent less gives 7.6 percent fewer jobs. The wage follows from w = cL/ℓ̄, so it falls by the same percent.

## The government spends more

[Notebook question 5 · 3 minutes]

[The government of Islandia buys more for many years, and future taxes will pay for it. Households expect the taxes, and cut consumption from 0.60 to 0.55.]

1. **Predict.** Which curve moves: labor demand or labor supply? Do people work more or less, and does the real wage rise or fall?
2. **Test.** Move the slider **c** from 0.60 to 0.55.
3. **Explain.** Is this a boom that households like? Look at employment, the real wage, and consumption.

[**Finished early?** The opposite case: good news about the future raises consumption to 0.70. Do people work more today?]

Hint for a quiet room: government purchases are in neither curve. What did households change? The sentence above the graph speaks of A: here students move c.

The next slides give the answer. Collect predictions first.

## Lower consumption shifts labor supply down and to the right

[Model figure: the baseline labor market; consumption after the rise in purchases $c'$ set by the slider. Adapted from Fig. 15.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same picture with a larger cut of consumption at the start, from 0.60 to 0.50.

How to read it: now the dashed grey curve is the old labor supply and the teal curve the new one; labor demand does not move. A is the old equilibrium, B the new one.

Do live:

1. Start at c′ = 0.5 (a permanent rise in purchases of 0.1, 10 percent of output): employment 1.00 → 1.15, real wage 0.67 → 0.64.
2. Move to 0.55, the value of the notebook: a smaller program, or one that ends sooner, cuts consumption by less, so the effect is smaller.
3. Move to 0.4: a very large rise in purchases.

## People work more, because they feel poorer, and the wage falls

| Consumption | Employment | Real wage | Output |
|:---------------------|:------:|:------:|:------:|
| 0.60 (normal) | 1.00 | 0.67 | 1.00 |
| 0.55 (question 5) | [1.07] | [0.65] | 1.04 |
| 0.50 | 1.15 | 0.64 | 1.10 |

- Labor **supply** moves right. With the same machines, extra workers add less, so the wage falls.
- More work, a lower wage, less consumption: households do not like this boom.

[In a typical boom, wages and consumption rise. So purchases alone do not explain the cycle.]

Compare with the predictions of the room. Many say that more spending means more jobs and higher wages. Ask them to check the wage.

The fast student with c at 0.70: employment falls to 0.89, and the real wage rises to 0.69. Good news makes people work less today. Act III comes back to it.

The last row of the table is Fig. 5 of the book chapter. With c′ = 0.5, equation (7) gives L = (0.6/0.5)^(3/4) ≈ 1.15 and w = 0.5 × 1.15/0.9 ≈ 0.64.

Why consumption falls: the extra purchases must be paid with taxes at some point, so lifetime after-tax income falls by the present value of the purchases. A permanent rise of 0.1 cuts consumption by the full 0.1; a temporary one by much less (the book chapter's exercise compares c′ = 0.5 with c′ = 0.58).

The model of Smets and Wouters (in Act III) finds the same pattern: GDP and hours rise, consumption falls, inflation barely moves.

The textbook's Exercise 4 runs it in reverse: a temporary fall in purchases raises consumption, lowers labor supply, and so lowers employment and raises the wage.

## Higher consumption lowers labor supply: employment falls, the wage rises

- $c$ appears only in labor supply. At $c = 0.7$, employment falls to [0.89], and the wage rises to 0.69.
- Households that feel richer "buy" more free time: they work less at every wage.
- $\bar{A}$ and $K$ appear only in labor demand.

[Ask of every shock: which curve does it enter?]

For home: the "Finished early?" line of question 5. The number for the reaction of firms to the wage, 3 percent, comes after question 6.

The c = 0.7 point is the same equilibrium as Fig. 9 later (good news): equation (7) with c' = 0.7 gives L = (0.6/0.7)^(3/4) ≈ 0.89 and w = 0.7 × 0.89/0.9 ≈ 0.69.

The demand elasticity: solve equation (5) for L, L^d = [(2/3)ĀK^(1/3)/w]³, so the elasticity is −3. The book chapter's check: a 1 percent lower wage raises labor demanded by 3.061 percent. This flat demand curve is why the wage moves little when labor supply shifts.

Also try ℓ̄ (in the book's widget): it enters supply like 1/c, so a higher ℓ̄ has the same effect as lower consumption.

## More jobs do not always mean a boom

[Employment is rising, so the economy must be booming.]

[In question 5, employment rises by 7%, but the real wage and consumption fall. People work more because they are poorer. To know which it is, look at the wage.]

Fig. 5 of the book chapter has the larger case: employment rises by 15 percent.

A distinction worth practicing: the same movement in hours can come from a shift in labor demand (jobs and wages move together) or a shift in labor supply (they move in opposite directions). To tell them apart, look at the wage.

A historical example to discuss: wartime mobilization, when hours rose strongly while private consumption was squeezed. The textbook mentions a military buildup as its example of higher purchases.

## Demand shifts move jobs and wages together; supply shifts split them

| A 1% rise in | Employment | Real wage | Which curve moves |
|:------------------------------------|:------:|:------:|:----------------------|
| productivity $\bar{A}$ | [+0.75%] | [+0.75%] | demand up |
| the share $1-\tau$ (a tax cut) | +0.75% | +0.75% | demand up |
| consumption $c$ | [−0.75%] | [+0.25%] | supply to the left |
| the willingness to work $\bar{\ell}$ | +0.75% | −0.25% | supply to the right |

[Jobs and wages move together: labor demand moved. They move apart: labor supply moved.]

Read the first and the third row. Capital K is not in the table: 1 percent more raises employment and the wage by 0.25 percent, and capital is fixed in the short run.

The table is the book chapter's "What the model predicts": take logs of equation (7) and read the coefficients as elasticities. The book chapter's numerical checks: +0.749 percent for Ā, −0.743 and +0.249 for c, +0.749 and −0.248 for ℓ̄ (the small differences from 3/4 and 1/4 are because a 1 percent change is not infinitesimal).

A question for fast students (the textbook's Exercise 3): what does a permanent rise in productivity do to hours? A permanent TFP rise also raises permanent income and consumption. Ā and c enter equation (7) as the ratio Ā/c, so if both rise 10 percent, employment is unchanged and the wage w = cL/ℓ̄ rises the full 10 percent. That is the long run: wages grow, hours do not.

# Frictions, money and numbers

[Act III]

## Money can move jobs only if wages or prices are sticky

$$w = \frac{W}{P} \qquad\qquad W = \bar{W}$$

- $W$ is the wage in dollars, $P$ is the price level, and $w$ is the real wage.
- If wages and prices are flexible, more money changes only $W$ and $P$. No job changes.
- **Sticky wage**: the wage in dollars is stuck at $\bar{W}$.
- Nobody must hire or work: the **smaller** of demand and supply is employment.

[New Keynesian models add sticky wages or sticky prices. We take one at a time.]

Now we need nominal variables: W, the nominal wage in dollars per hour, and P, the price level; the real wage is W/P. Equation (8) of the book chapter: when the wage does not clear the market, the quantity traded is the smaller of demand and supply, L = min{L^d, L^s}. That money changes only nominal variables is the classical dichotomy of Chapter 8.

Why wages might be sticky: contracts, norms against nominal pay cuts, the cost of renegotiating. The idea goes back at least to Keynes. Downward stickiness is the most common.

Sticky wages come first, then sticky prices. Do not say yet that they give different answers for the real wage.

## Sticky wages

[What happens in the labor market when the nominal wage cannot fall?]

[The nominal wage is stuck at 0.75 with prices at 1, above the market-clearing wage of 0.67. Who decides employment: firms or workers? Is anyone unemployed?]

For home, or as a quick vote before the figure. Ask: at a wage above the market-clearing level, do firms want more or fewer workers than at 0.67? Do people want to work more or less? Which side gets its way?

## A wage stuck too high leaves willing workers without jobs

[Model figure: the baseline labor market with the nominal wage stuck at $\bar{W}$ (set by the slider) and $P_0 = 1$; employment is the short side, $\min\{L^d, L^s\}$. Adapted from Fig. 15.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask before you show the numbers: the wage is stuck at 0.75, and the market would clear at 0.67. Who decides employment, firms or workers?

How to read it: the vertical axis is now the real wage W/P. The green horizontal line is the sticky real wage W̄/P₀. Point A is where firms hire, on the demand curve. The bracket marks unemployment: the gap between what people want to supply and what firms demand at that wage. The unlabelled dot is where the market would clear.

Do live:

1. Start at W̄ = 0.75: employment 0.70, unemployment 0.42.
2. Move to 0.9: a much larger gap.
3. Move to 0.7: a small gap. (Below 0.67, in the book's widget, labor supply becomes the short side and there is no unemployment.)

## A sticky wage creates involuntary unemployment

| Wage | Firms want | People offer | Unemployment |
|:------------------------------|:------:|:------:|:------:|
| 0.67, the market clears | 1.00 | 1.00 | 0 |
| 0.75, the wage is stuck | [0.70] | 1.13 | [0.42] |

- Firms are the short side, so employment is 0.70.
- The others want to work at this wage and find no job: **involuntary** unemployment.

[This is the starting point of the next question.]

Numbers: the book chapter's sticky-wage check. Labor demand at the real wage 0.75 is ((2/3)/0.75)³ = (8/9)³ ≈ 0.702; supply 0.9 × 0.75/0.6 = 1.125; unemployment 0.423.

Do not say yet why firms cut so many jobs. The wage is 12.5 percent too high, and 30 percent of the jobs are gone: the reason is the answer to question 6.

Other ways DSGE models produce unemployment: search and matching frictions in the labor market (Chapter 7's bathtub), efficiency wages. The textbook mentions search as one of the features added to modern models.

## Prices rise, and wages do not

[Notebook question 6 · 4 minutes]

[In Islandia, the wage is stuck at 0.75 dollars, too high for full employment. The central bank lowers its interest rate, people spend more, and prices rise by 10 percent.]

1. **Predict.** The real wage falls by about 9 percent. Does employment rise by about 3, 10, or 30 percent?
2. **Test.** Move the slider **P** from 1 to 1.10. Divide the new employment by the old one.
3. **Explain.** Who gains from the higher prices, and who pays for them?

[**Finished early?** Go on with **P**, step by step. At which price level is nobody unemployed?]

The real wage is the wage divided by the price level: 0.75 divided by 1.10 is 0.68. The starting point is the picture of the slide before.

The next slides give the answer. Collect predictions first.

## Higher prices lower the real wage, so firms hire more

[Model figure: the sticky-wage labor market with $\bar{W} = 0.75$; period 0: $P_0 = 1$; period 1: $P' = 1.05$; period 2: the nominal wage has adjusted. Adapted from Fig. 15.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: prices rise by 5 percent here, and by 10 percent in the notebook. The third period shows what happens when the wage catches up.

How to read it: the slider steps through three periods of one event. The dashed grey line is the old real wage W̄/P₀ with point A; the green line is the current real wage with the current point.

Do live:

1. Period 0: the situation of Fig. 6, unemployment 0.42.
2. Period 1: prices rise 5 percent, the real wage falls to 0.71, employment rises to 0.81 at B, unemployment shrinks to 0.26.
3. Period 2: the nominal wage catches up, W′ = w*P′, the real wage is back at 0.67 and the market clears at C.

## With sticky wages, money raises jobs only by cutting the real wage

| Price level | Real wage | Employment | Unemployment |
|:---------------------|:------:|:------:|:------:|
| 1.00 | 0.75 | 0.70 | 0.42 |
| 1.05 | 0.71 | 0.81 | 0.26 |
| 1.10 (question 6) | [0.68] | [0.93] | 0.09 |

- Employment rises by [33%]. When the wage falls by 1%, firms want about 3% more labor.
- The new workers gain. Those who had a job pay with a lower real wage.

[But in actual booms, jobs and real wages tend to rise together. So one piece is missing.]

Compare with the predictions of the room: about 30 percent is right. 0.935 divided by 0.702 is 1.33, and 1.10³ is 1.33. The 3 comes from the power 1/3 in labor demand: solve it for L, and the wage has the power −3.

Where the shock comes from: a lower interest rate raises spending, and spending raises prices, while the wage in dollars does not move.

The fast student: at P = 1.13 nobody is unemployed. The real wage is then 0.66, just below the level that clears the market, and labor supply becomes the short side.

Numbers: the book chapter's check. P = 1.05: real wage 0.714, employment 0.813, unemployment 0.258; the ratio of employment, 1.1576, equals 1.05³.

Period 2 is not in the textbook's figures: once the nominal wage adjusts, the real wage is back at w* and the market clears. In the long run money is neutral again (the classical dichotomy).

The countercyclical real wage was a classic objection to Keynes's sticky-wage story, raised in the 1930s by Dunlop and Tarshis: in the data, real wages did not fall in recoveries. It is one reason modern models give a big role to sticky prices.

## With sticky prices, spending decides how many workers firms need

$$L = \left(\frac{Y}{\bar{A}K^{1/3}}\right)^{3/2} \qquad\qquad \frac{W}{P} = \frac{c\,L}{\bar{\ell}}$$

- Now prices are stuck, and wages are free. Each firm sells what its customers want, so **spending decides output** $Y$.
- Output decides the labor that firms need. The wage does not matter: labor demand is a **vertical line**.
- The real wage is on the supply curve.

The first equation is the production function of Act I, solved for L. The second is labor supply, solved for the wage.

Equation (9) of the Model overview: invert the production function, L^(2/3) = Y/(ĀK^(1/3)), and raise both sides to the power 3/2.

Elasticities: employment rises 3/2 percent for each 1 percent of extra output demanded, and so does the real wage (with c fixed). A rise in TFP with the output demanded unchanged lowers employment, with elasticity −3/2: firms need fewer workers to make the same goods.

Chapter 12 introduced sticky prices in the short-run model; this is the labor-market view of the same assumption.

## Monetary policy with sticky prices

[If prices, not wages, are sticky, does a monetary expansion still lower the real wage?]

[Prices are sticky, wages are flexible. A monetary expansion raises the output demanded by 15%, from 1 to 1.15. What happens to employment and to the real wage?]

For home, or as a quick vote before the figure. Compare with question 6: will the real wage move the same way as there?

The library of the notebook has no graph for sticky prices yet, so this case stays a prediction in class.

## Higher demand shifts the vertical labor demand curve to the right

[Model figure: the baseline labor market with sticky prices; labor demand is vertical at $L = (Y/\bar{A}K^{1/3})^{3/2}$, and the slider sets the output demanded $Y'$. Adapted from Fig. 15.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask for a vote before you show the figure: prices are sticky, wages are free, and spending rises by 15 percent. In question 6 the real wage fell. Does it fall here too?

How to read it: the vertical blue line is labor demand at the new output; the dashed grey vertical line is the old one. The teal curve is labor supply. A is the start (the flexible-price baseline, Y₀ = 1), B the new point.

Do live:

1. Start at Y′ = 1.15: employment 1.00 → 1.23, real wage 0.67 → 0.82.
2. Move to 1.3: a bigger boom, and a bigger rise in the real wage.
3. Move to 0.9: a monetary contraction, with employment and the wage both falling.

## With sticky prices, money moves jobs and real wages in the same direction

- Spending rises by 15%. Employment rises from 1.00 to [1.23], and the real wage from 0.67 to [0.82].
- Jobs and wages rise together, as in actual booms. This is the **new Keynesian** result.
- The other side: if productivity rises by 10% and spending stays at 1, firms need only [0.87] of labor. Hours fall.

[Modern DSGE models have both: productivity shocks, and sticky prices with monetary shocks.]

Numbers: the book chapter's sticky-price checks: Y′ = 1.15 gives employment 1.233 (= 1.15^1.5) and a real wage of 0.822; TFP +10 percent with Y = 1 gives employment 0.867.

Employment rises more than output (by the power 3/2) because each extra worker adds less output than the last.

The flip side is the textbook's Exercise 2(b): with sticky prices, a TFP rise can lower hours at first, because demand rises only slowly. That is exactly what the estimated Smets–Wouters model reports, and what Galí (1999) and Basu, Fernald and Kimball (2006) found in the data. Real business cycle models, with flexible prices, predict the opposite.

## Which shocks look like a business cycle?

In a typical cycle, output, jobs, and real wages rise together and fall together.

| Shock | Wages and prices | Output | Employment | Real wage | Like a cycle? |
|:--------------------------------|:----------------|:------:|:----------:|:--------:|:----------:|
| productivity falls, a tax rises | flexible | ↓ | ↓ | ↓ | [yes] |
| purchases rise | flexible | ↑ | ↑ | ↓ | no |
| money expands | sticky wages | ↑ | ↑ | ↓ | no |
| money expands | sticky prices | ↑ | ↑ | ↑ | [yes] |
| productivity rises, spending fixed | sticky prices | same | ↓ | ↓ | no |

[How sticky are prices? The answer decides which shocks can drive the cycle.]

The table is the book chapter's summary of the four blocks. "Like a cycle" means that output, jobs, and real wages rise and fall together, as they tend to do over U.S. business cycles. The column of output is computed with the same model.

Two flavors of DSGE models: TFP shocks with flexible prices (the RBC flavor) and monetary shocks with sticky prices (the new Keynesian flavor). Today's models include both, plus shocks to government purchases, news, financial frictions and markups. The conventional view: fluctuations come from many shocks.

Look at the last row. Jobs and wages fall together, but output stays the same, because spending is fixed. In a recession, output falls. So the answer is no.

Ask: which row would you use to describe 2009? Leave the question open: the slide before the takeaways answers it.

## Good news with flexible prices

[Can good news about the future make fewer people work today?]

[People learn that a discovery will raise productivity in five years. Expecting to be richer, they raise consumption today from 0.6 to 0.7. With flexible prices, what happens to employment and the real wage *today*?]

This is the textbook's Exercise 1. Ask first: does labor demand change today? (No: the technology is not usable yet, and capital is unchanged.) Then: what does higher consumption do to labor supply? Students who did the "Finished early?" line of question 5 know it.

## Good news raises consumption and shifts labor supply up

[Model figure: the baseline labor market with flexible prices; consumption after the news $c'$ set by the slider. Adapted from Fig. 15.14 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612), the worked solution to its Exercise 1.]

How to read it: the dashed grey curve is the old labor supply, the teal curve the new one after the news; labor demand does not move. A is the old point, B the new one.

Do live:

1. Start at c′ = 0.7: employment 1.00 → 0.89, real wage 0.67 → 0.69.
2. Move to 0.8: bigger news, a bigger fall in hours.
3. Move to 0.5: bad news about the future raises hours today.

## With flexible prices, good news lowers employment today

- Employment falls from 1.00 to [0.89], and the real wage rises a little, to 0.69.
- Nothing about production has changed yet: the whole effect comes through expectations and consumption.
- People work less because they feel richer, so they buy more leisure.

[In a DSGE model, the future moves the present through consumption.]

Numbers: the Fig. 9 title. Equation (7) with c′ = 0.7: L = (0.6/0.7)^(3/4) ≈ 0.89, w = 0.7 × 0.89/0.9 ≈ 0.69.

A famous puzzle sits here: in the data, good news (for example, booming stock markets on expected technology) tends to come with *more* hiring, not less. Getting news shocks to produce booms needs extra frictions; the next slides show the simplest one.

## Good news with sticky prices

[Do sticky prices change the effect of the same good news?]

[Same news, same rise in consumption to 0.7, but prices are sticky: firms must produce the extra consumption, so the output demanded rises from 1 to 1.1. Does employment still fall?]

Ask: with sticky prices, what decides labor demand? (The output demanded.) Then: what happens to labor supply? (Still up and to the left.) Which effect wins for employment? For the wage?

## With sticky prices, the same good news raises employment

[Model figure: good news raises consumption to $c' = 0.7$; the slider switches between flexible prices (Fig. 9) and sticky prices, where output demanded rises to $Y' = 1.1$. Adapted from Fig. 15.15 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612), the worked solution to its Exercise 1(d).]

How to read it: on "sticky", labor demand is the vertical blue line, shifted right from the dashed grey one; labor supply has moved up and to the left (dashed grey is the old supply). On "flexible", it is Fig. 9 again.

Do live:

1. Start on "sticky": employment 1.00 → 1.15, real wage 0.67 → 0.90.
2. Switch to "flexible": employment 0.89, real wage 0.69.
3. Switch back and forth: the same news, opposite effects on jobs.

## Good news costs jobs or creates jobs: sticky prices decide

People learn that they will be richer in five years. They consume more today: 0.70, not 0.60.

| The same good news | Employment | Real wage |
|:------------------------------|:------:|:------:|
| Flexible prices | [0.89] | 0.69 |
| Sticky prices | [1.15] | 0.90 |

- **Flexible:** people feel richer and want to work less.
- **Sticky:** firms must produce what people buy. They need more workers and pay them more.

[The same shock, and the opposite effect on jobs.]

The first row is the "Finished early?" line of question 5. Start with it, and then ask: does employment still fall when firms cannot change their prices?

The second row is Fig. 10 of the book chapter: the output demanded rises from 1 to 1.1. Employment 1.1^(3/2) ≈ 1.15; real wage 0.7 × 1.15/0.9 ≈ 0.90.

The textbook's lesson from comparing its Figs. 15.14 and 15.15: the presence of sticky prices can change the effect of a shock on employment completely.

How sticky are prices in the data? Bils and Klenow (2004, Journal of Political Economy) found that half of U.S. consumer prices change within a few months; Nakamura and Steinsson (2008, Quarterly Journal of Economics) showed that, leaving out temporary sales, prices change much less often. The answer matters for the whole table of shocks that look like a cycle.

## A shock fades: each quarter keeps a share of it

$$x_{t+h} = \rho^h\,x_t$$

- $x_t$ is the shock today, in percent. $\rho$ (rho) is the share that is left after one quarter, and $h$ counts quarters.
- In an estimated model of the United States, $\rho$ is about 0.958 for productivity. After 16 quarters, half of the shock is left.
- The path after one shock is the **impulse response**.

[Not only which way a variable moves, but how much, and for how long.]

The estimated model is the one of Smets and Wouters (2007). Do not show the formula for the half-life yet: question 7 asks students to guess what a smaller rho does.

Equation (1) of the Model overview: if a shock keeps the fraction ρ of its size each quarter, after h quarters it is ρ^h of its original size. The checks of the book chapter: after 1 year 84 percent is left, after 4 years 50 percent, and after 8 years 25 percent.

"Estimated": parameters such as ρ, the weight on leisure or the Taylor-rule coefficients are chosen so that the model matches U.S. data as closely as possible (Smets and Wouters use Bayesian methods).

## How long does a shock last?

[Notebook question 7 · 3 minutes]

[Productivity in Islandia falls by 3 percent. In each quarter, 96 percent of the loss is still there in the next one. After 16 quarters, half of the loss is gone.]

1. **Predict.** Now only 80 percent is still there in the next quarter. Is half of the loss gone after 13, 8, or 3 quarters?
2. **Test.** Move the slider **rho** from 0.958 to 0.80.
3. **Explain.** The number changed only a little. Why does the shock become so much shorter?

[**Finished early?** Move **rho** to 0.99. How many years does the first half take now?]

The share that is left after one quarter is called rho. The slider starts at 0.958, which the text rounds to 96 percent.

The next slides give the answer. Collect predictions first.

## With 80 percent instead of 96, the shock lasts a fifth as long

$$\rho^h = \frac{1}{2} \quad\Longrightarrow\quad h = \frac{\ln 2}{-\ln\rho}$$

| Share left after one quarter, $\rho$ | 0.50 | 0.80 | 0.90 | 0.958 |
|:-----------------------------------------|:------:|:------:|:------:|:------:|
| Half of the shock is gone after (quarters) | 1.0 | [3.1] | 6.6 | [16.2] |

[Look at what is *lost* in each quarter: 4 percent before, and 20 percent now. That is five times as much.]

Compare with the predictions of the room. Many say 13, because 0.80 is only a sixth below 0.96. The right way to think is the loss in each quarter: 20 percent is about five times 4 percent, so the shock lasts about a fifth as long.

The formula: take logs of ρ^h = 1/2. Then h ln ρ = −ln 2. With ρ = 0.80: 0.693 / 0.223 = 3.1.

The fast student: with rho at 0.99, the first half takes 69 quarters, about 17 years.

This is why estimates of persistence matter so much. Practice problem 1 of the book gives five shocks of an estimated model. Some of them are gone after one quarter, and others last for years.

## Changes are costly, so the largest effect comes late

- The shock is largest in the first quarter. GDP is not.
- A firm cannot build a new factory in one quarter. It closes only a part of the gap in each quarter.
- An example: with 30% of the gap closed in each quarter, the largest effect comes [3 quarters] after the shock.

[These are the long and variable lags of monetary policy.]

For home. Adjustment costs: the simple illustration y_t = y_{t−1} + λ(x_t − y_{t−1}) with ρ = 0.8. With λ = 1 the response peaks at once, in quarter 0; with λ = 0.3 it peaks in quarter 3, at 0.509. This is a toy, not the Smets–Wouters model, but it shows how Friedman's "long and variable lags" arise.

## In an estimated model, a higher interest rate hurts most after about a year

| Shock | GDP | Hours | Inflation |
|:----------------------------|:--------------------------------|:----------------|:----------------------|
| interest rate +1 point | [−0.33%] after 3 to 4 quarters | fall | just under −0.2 points |
| productivity +1% | above [+1%] at the peak | fall at first | falls |
| purchases +1% of GDP | about [+1%] | rise | hardly moves |

[Our small labor market gives the signs. The estimated model adds the size and the time.]

Read the first row. The model is the one of Smets and Wouters (2007), estimated with quarterly data of the United States. It has sticky prices, sticky wages, and many shocks. The largest effect comes late because firms and households change their plans only step by step.

What is not in the table: after a higher interest rate, GDP falls by 0.2 percent at once, and consumption falls nearly as much as GDP. The effect on inflation lasts about two years. A financial friction of 1 point works like a higher interest rate.

These are the responses the textbook reports from its Figs. 15.9 to 15.13, as summarized in the book chapter. The book chapter does not redraw them: they are the output of a large estimated model with sticky prices and wages, investment adjustment costs and many shocks, not data, and reading numbers off printed curves would invent precision.

Read with the deck:

- Monetary shock: the sticky-price case in reverse. Most of the effect is gone after 5 years (20 quarters). Consumption falls by more than the permanent-income hypothesis suggests because of investment adjustment costs.
- TFP shock: GDP rises above the shock because capital accumulates (Solow); hours fall at first because prices are sticky (the 0.867 of Fig. 8); inflation falls because potential output rises faster than actual output.
- Government purchases: the Fig. 5 pattern: hours and GDP up, consumption down.
- Financial friction: a wedge between the rate households pay and the fed funds rate. The model was built before the 2008 crisis, so it has no bank balance sheets.

Smets and Wouters (2007, American Economic Review) build on Christiano, Eichenbaum and Evans (2005, Journal of Political Economy). Versions are used by the ECB, the Fed and other central banks.

## Averages hide who loses: models with many kinds of people

- In a simple model, one **representative agent** stands for everyone. But some people lose their job in a recession, and others lose nothing.
- Many people have little savings and no insurance for their job. Their consumption follows their income.
- **HANK** models (heterogeneous agent, new Keynesian) keep these differences.

[In HANK models, monetary policy works mainly by changing jobs and incomes, not the reward to saving.]

The textbook's case study on heterogeneous agents. The Great Recession made heterogeneity obvious: falling house prices hurt households differently depending on their balance sheets.

Kaplan, Moll and Violante (2018, American Economic Review, "Monetary Policy According to HANK") show that in a model with many hand-to-mouth households, the direct effect of a rate cut (people save less because saving pays less) is small; most of the effect comes indirectly, through higher labor income as demand rises. In representative-agent models it is the other way round.

Policy relevance: who bears the cost of a recession, and whether central banks should care about inequality, are now questions that DSGE models can address. Also heterogeneity in reservation wages: even if each person works 40 hours or not at all, the aggregate labor supply elasticity depends on the spread of reservation wages.

## DSGE models have room for money and for unemployment

[DSGE models assume that money does not matter and that everyone who wants a job has one.]

[That was the first generation, the RBC models. With a sticky wage, there is involuntary unemployment. With sticky prices, a monetary expansion creates jobs. The models of central banks have both.]

RBC models are now a special case of DSGE models. Prescott's 1986 essay already called for adding public finance, a foreign sector and monetary factors, and the profession did.

Unemployment in modern DSGE models comes from sticky wages, from search and matching frictions, or from efficiency wages. Smets–Wouters has both sticky prices and sticky wages.

The numbers of the class: unemployment of 0.42 with the wage stuck at 0.75, and 23 percent more jobs when spending rises by 15 percent.

## Temporary VAT cuts: a short-run boost from the tax side

[A value-added tax (VAT) is a tax on sales. The United Kingdom cut it from 17.5% to 15% in 2008, and Germany from 19% to 16% in 2020, both for a short time. Can this fight a recession?]

### What the model predicts
- Question 4 in reverse: labor demand rises.
- Jobs and wages rise together.
- People buy before the cut ends.

### What it leaves out
- Do shops lower their prices?
- Demand may fall when the cut ends.
- Interest rates may be at zero.

The left column: Exercise 5 of the textbook. Our sales tax is equivalent to a value-added tax when there are no intermediate inputs. Cutting τ to zero raises (1 − τ)Ā by 25 percent if τ was 20 percent, and employment and the wage rise by about 18 percent each (1.25 to the power 3/4).

The pull-forward effect is outside the one-period block: a cut that people know will end makes goods cheap now relative to later, so they buy now (intertemporal substitution), much as a lower interest rate would.

The research. Crossley, Low and Wakefield (2009, Fiscal Studies) analyze the U.K. cut and argue its main effect works by bringing spending forward. Bachmann, Born, Goldfayn-Frank, Kocharkov, Luetticke and Weber (2021, NBER Working Paper 29442) find that the German cut raised household spending, above all on durable goods. Correia, Farhi, Nicolini and Teles (2013, American Economic Review) show that a path of consumption-tax changes can do what monetary policy cannot at the zero lower bound. How much of each cut reached consumer prices, and how much spending was only moved in time, is debated.

Ask the policy students: if you had to choose between a temporary VAT cut and a cheque to every household, which would you pick, and for which households?

## How much does a dollar of government purchases raise GDP?

[A government buys more in a slump. Will GDP rise by more than the spending, or by less?]

### What the models say
- The **multiplier** is the rise in GDP for one dollar of purchases.
- In the estimated model, it is near 1.
- Consumption falls.

### What is debated
- Estimates differ with data and method.
- It may be larger when interest rates are at zero.
- Who pays, and when, matters.

The left column is question 5 and the slide on the estimated model: a temporary rise in purchases of 1 percent of GDP raises GDP by about 1 percent in the short run (Appendix I of the book explains the unit); consumption falls because future taxes make households poorer.

The research. Ramey (2011, Journal of Economic Literature, "Can Government Purchases Stimulate the Economy?") surveys the evidence and finds that most estimates of the aggregate multiplier lie around one, with a wide range. Ramey and Zubairy (2018, Journal of Political Economy) find multipliers below or near one with a century of U.S. data, even in slack times. Nakamura and Steinsson (2014, American Economic Review) use regional military spending and find larger local multipliers, which are not the same as national ones. Christiano, Eichenbaum and Rebelo (2011, Journal of Political Economy) show that in a new Keynesian model the multiplier can be much larger when the central bank's rate is at the zero lower bound. Present this as contested: the size of the multiplier is one of the most debated numbers in macroeconomics.

Ask: why would the multiplier be larger when the central bank does not raise rates in response?

## Central banks forecast with estimated DSGE models, and 2008 tested them

[The central banks of Europe and the United States use versions of the model of Smets and Wouters. How much should a decision rest on it?]

### What the models offer
- A clear story behind each forecast.
- An answer to "what if we raise the rate by 1 point?"
- A separate role for each shock.

### What 2008 exposed
- No banks in most models before the crisis.
- Strong assumptions about expectations.
- Most work fitted to calm times.

The left column is the chapter's quantitative theory: an estimated model gives impulse responses for every shock, so a central bank can compare policy paths in numbers, and decompose a recession into shocks.

The research. Smets and Wouters (2007, American Economic Review) and Christiano, Eichenbaum and Evans (2005, Journal of Political Economy) are the workhorse models. Del Negro, Giannoni and Schorfheide (2015, American Economic Journal: Macroeconomics) show that a version with financial frictions, run at the New York Fed, would have forecast the depth of the Great Recession and the small fall in inflation that puzzled many. Blanchard (2018, Oxford Review of Economic Policy, "On the Future of Macroeconomic Models") argues that DSGE models should be one of several classes of models in a policy toolkit, not the only one; Lindé (2018, same journal) defends their use for policy analysis while listing their gaps.

Ask the policy students: when a staff model and your own judgment disagree, what would make you trust the model?

## "DSGE models failed in 2008, so they are useless"

[A skeptic says: "The best models of 2007 had no banks and did not see the financial crisis coming. Why should we trust them now?"]

[Reply: the criticism is fair. But the test of a model is whether it answers "what if" questions well, not whether it names the date of a crisis. After 2008, the models added banks and unequal households. And without a stated model, people still use one. They just do not say which.]

Take the objection seriously. Before 2008 most estimated DSGE models had no financial sector; Smets–Wouters has only a wedge between the rate households pay and the fed funds rate. The textbook's conclusion admits that the precise quantitative predictions often clash with the real world and that the past decade was humbling.

The reply. After the crisis, models added financial intermediaries and their balance sheets (for example Gertler and Kiyotaki, 2010, Handbook of Monetary Economics), and the version of Del Negro, Giannoni and Schorfheide (2015) with financial frictions fits the Great Recession much better. HANK models (Kaplan, Moll and Violante, 2018) add who loses.

The deeper point from the deck: a DSGE model is a disciplined way of asking how a shock spreads, with stated assumptions that can be argued about (how sticky are prices? how elastic is labor supply?). Every forecast uses some model; the virtue of a DSGE model is that its assumptions are on the table.

Ask: what would you need to see to be convinced that a model is useful for policy, even if it cannot predict crises?

## Two minutes about one recession

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of one recession in a country that you choose, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: in which year since 1990 did output fall most, and why?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** In your year, which part fell most: capital, labor, or productivity? Is this a cause, or do machines stand still? Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. Mexico is an example: its output fell in 1995, in 2009, and in 2020. Ask each student for one reason that is not a loss of knowledge. The last cell stops with a message for a few countries, such as Vietnam or Haiti, because the data have no productivity there: the first two graphs are enough.

This question has no answer in the slides. Every student brings a different one.

## Back to 2009: productivity cannot explain the recession

| United States, 2009 | Data | Flexible prices, productivity +3.5% |
|:------------------------|:------:|:------:|
| Output | [−3.75%] | [+5.3%] |
| Hours of work | [−7.7%] | +2.6% |

- **Productivity:** firms used machines and workers less. Without this effect, it rose.
- **The labor market:** good productivity alone gives a boom, not a slump.
- **Frictions:** with sticky prices, less spending means fewer jobs. Higher productivity then costs even more hours.

[Something else moved 2009. Two candidates are a fall in spending, and credit that was hard to get.]

Return to the number of the first slide and to the words on the board. Ask one student to explain +3.5 percent with the three acts, in three sentences.

The column of the model: pm.dsge(A=1.0353). Employment is 1.0353^(3/4) = 1.026, and output is 1.0353^(3/2) = 1.053. The data are the ones of Fernald for U.S. business, as changes in logs times 100.

The third line is the last row of the table of shocks, together with a fall in spending. From L = (Y/A)^(3/2): lower Y and higher A both reduce L.

Credit that is hard to get works like a tax for a firm that borrows to pay wages. Jobs fall, and productivity does not. Practice problem 10 of the book compares the two stories with the data of 2009.

What the class cannot explain: how much of the fall came from spending and how much from credit. That needs an estimated model with banks. Del Negro, Giannoni and Schorfheide (2015) have one.

## What to remember from this chapter

- **Productivity** in the United States rose in most recent recessions, once idle machines and workers are taken out.
- **The labor market:** shocks to labor demand (productivity, taxes) move jobs and wages together. Shocks to labor supply (through $c$) move them apart.
- **Sticky wages:** money creates jobs, but the real wage falls. **Sticky prices:** jobs and wages rise together.
- **Persistence** $\rho$ decides how long a shock lasts.

Ask each student to write one sentence answering the opening question: do productivity shocks cause recessions, and how do sticky wages and prices change the answer? A good answer: measured TFP falls in recessions partly because inputs sit idle, so productivity shocks are at most part of the story; with sticky prices, demand shocks such as monetary policy move jobs and wages together like a real cycle, and a TFP rise can even lower hours.

For the policy students, three habits: ask which curve a policy enters; check the wage, not only employment, to tell supply from demand; and ask how sticky prices are before trusting a model's sign.

##

Walk the three branches of the mind map in about a minute each: real business cycles (cyan), the labor market block (lavender), frictions, money and numbers (green). Click the image to zoom in.

## Many shocks drive the cycle; sticky prices decide which ones move jobs and wages together

[Next: Chapter 16, Consumption]

This chapter took consumption as given and let it carry the future into today's labor market. Chapter 16 opens that box: the permanent-income and life-cycle hypotheses, and why consumption reacts so little to temporary shocks.

## Sources: data and figures

- **Fig. 1, U.S. TFP growth, raw and adjusted.** John Fernald, Federal Reserve Bank of San Francisco, [A Quarterly, Utilization-Adjusted Series on Total Factor Productivity](https://www.frbsf.org/research-and-insights/data-and-indicators/total-factor-productivity-tfp/), U.S. business sector, annual (`dY`, `dtfp`, `dutil`, `dtfp_util`, 2026 vintage); NBER recession dates ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED. Inspired by Fig. 15.1 in Jones (2024).
- **Germany and the United States in 2009.** Penn World Table 11.0, growth accounting with the number of workers, computed with the library of the book.
- **Fig. 1, 120 countries.** Groningen Growth and Development Centre, [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) ([doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR)), `rtfpna` and `rgdpna`; Feenstra, R., R. Inklaar and M. Timmer (2015), *American Economic Review* 105(10); World Bank country classifications. Inspired by Fig. 15.1 in Jones (2024).
- **Figs. 2 to 8, the labor market with shocks, sticky wages and sticky prices.** Our own model figures with illustrative values; adapted from Figs. 15.2 to 15.8 in Jones (2024).
- **Figs. 9 and 10, good news.** Adapted from Figs. 15.14 and 15.15 in Jones (2024), the worked solution to its Exercise 1.
- **Impulse responses.** Smets, F. and R. Wouters (2007), a Bayesian estimated DSGE model of the U.S. economy, *American Economic Review* 97(3), as reported in Figs. 15.9 to 15.13 of Jones (2024).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton. **Book chapter**, with the data, code and every figure: [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 15](https://quarcs-lab.github.io/macro102-site/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.html).

## Sources: research cited

- **Real business cycles and TFP.** Kydland, F. and E. Prescott (1982), *Econometrica* 50(6); Long, J. and C. Plosser (1983), *Journal of Political Economy* 91(1); Prescott, E. (1986), Federal Reserve Bank of Minneapolis *Quarterly Review* 10(4); Galí, J. (1999), *American Economic Review* 89(1); Basu, S., J. Fernald and M. Kimball (2006), *American Economic Review* 96(5); Dunlop, J. (1938), *Economic Journal* 48(191); Tarshis, L. (1939), *Economic Journal* 49(193).
- **New Keynesian and estimated models.** Christiano, L., M. Eichenbaum and C. Evans (2005), *Journal of Political Economy* 113(1); Smets, F. and R. Wouters (2007), *American Economic Review* 97(3); Bils, M. and P. Klenow (2004), *Journal of Political Economy* 112(5); Nakamura, E. and J. Steinsson (2008), *Quarterly Journal of Economics* 123(4).
- **Heterogeneity and finance.** Kaplan, G., B. Moll and G. Violante (2018), "Monetary Policy According to HANK", *American Economic Review* 108(3); Gertler, M. and N. Kiyotaki (2010), *Handbook of Monetary Economics* 3; Del Negro, M., M. Giannoni and F. Schorfheide (2015), *American Economic Journal: Macroeconomics* 7(1); Blanchard, O. (2018) and Lindé, J. (2018), *Oxford Review of Economic Policy* 34(1–2).
- **Tax cuts and multipliers.** Crossley, T., H. Low and M. Wakefield (2009), *Fiscal Studies* 30(1); Bachmann, R. et al. (2021), NBER Working Paper 29442; Correia, I., E. Farhi, J. P. Nicolini and P. Teles (2013), *American Economic Review* 103(4); Ramey, V. (2011), *Journal of Economic Literature* 49(3); Ramey, V. and S. Zubairy (2018), *Journal of Political Economy* 126(2); Nakamura, E. and J. Steinsson (2014), *American Economic Review* 104(3); Christiano, L., M. Eichenbaum and S. Rebelo (2011), *Journal of Political Economy* 119(1).

## Three questions that the book answers

1. The United States had a recession in 1974 and another one in 1982. Did they have the same cause? (Practice problem 2)
2. How willing must people be to change their hours, if productivity shocks alone explain the cycle? (Practice problem 3)
3. All prices are flexible, and a spending program ends soon. Can it raise GDP by as much as it costs? (Practice problem 8)

[Read and run Chapter 15 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
