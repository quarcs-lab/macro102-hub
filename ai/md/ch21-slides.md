# Lecture slides: 21. Parting Thoughts

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch21/

## Japan fell from 85 to 65 percent of the income of the United States

[85% → 65%]
[Income per person in Japan compared with the United States, 1991 and 2022]

[Too few machines? A long recession? Too little money? In this last class, you choose the model.]

Ask the room before you say anything else: what happened to Japan after 1991? Collect three or four reasons and write them on the board, each with a short name: machines, recession, money, an older population. Do not judge them yet. The class comes back to this list before the end.

The number comes from Fig. 1 of the book chapter (Maddison Project Database 2023): 0.846 of the income of the United States in 1991, the highest value since 1950, and 0.654 in 2022. Japan did not become poorer. It grew more slowly than the United States.

Frame the lecture: this chapter builds no new model. It puts twenty chapters side by side as five lessons: two about growth, one about money, and two about the short run. Then it turns to what is still unknown. Each task asks for the same skill: read the question, choose the model, and then compute.

## Today: three questions

- **The long run.** What makes a country rich, and what makes its prices rise?
- **The short run.** What can a central bank do in one year, and what can it never do?
- **The frontier.** Which big questions are still open, and which model helps us to ask them?

These are the three branches of the mind map on the title slide. Act I covers the book's Lessons 1 to 3 (Chapters 3 to 8), Act II Lessons 4 and 5 (Chapters 9 to 14), Act III the open questions, with Chapters 16 to 20 behind the policy slides.

The deck has two live charts, both from the book chapter: the catch-up of Japan with a menu of country groups, and the U.S. Phillips curve. The models are in the class notebook. The other numbers come from the book chapter or from the class notebook.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch21/ch21-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 7 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch21-parting-thoughts.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch21/ch21-class-notebook.ipynb", "sections": {"overview": ["Model overview", "model-overview"], "ideas": ["Ideas, the Romer model, and the combined model", "long-run-ideas-the-romer-model-and-the-combined-model"], "asad": ["Stabilization and AS/AD", "short-run-stabilization-and-the-asad-framework"], "budget": ["The government and the open economy", "the-government-and-the-open-economy"], "levels": ["Lesson 1: living standards", "lesson-1-capital-skills-hours-and-ideas-set-living-standards"], "growth": ["Lesson 2: transition dynamics", "lesson-2-transition-dynamics-explain-differences-in-growth-rates"], "catchup": ["Income relative to the United States", "fig.-1-income-relative-to-the-united-states-since-1950"], "money": ["Lesson 3: money and inflation", "lesson-3-in-the-long-run-money-drives-inflation-and-real-forces-drive-output"], "phillips": ["The U.S. Phillips curve", "fig.-2-the-u.s.-phillips-curve"], "trust": ["Lesson 5: credibility", "lesson-5-a-credible-central-bank-stabilizes-output-as-well-as-inflation"], "open": ["Open questions at the frontier", "open-questions-at-the-frontier"], "end": ["Concluding remarks", "concluding-remarks"]}};

## First the question, then the model

| The question | The model | Chapters |
|:----------------------------------------------|:------------------------------------|:--------:|
| Why is a country rich or poor? | production, Solow | 4, 5 |
| Why does income keep growing? | Romer: new ideas | 6 |
| Why do prices rise year after year? | the quantity theory | 8 |
| Why is there a boom or a recession? | IS, MP, and AS/AD | 11 to 14 |
| Can a government carry its debt? | the debt equation | 18 |

[This chapter has no new model. You choose among the ones that you know.]

This is the map of the class. Leave it on the screen for a minute, and let students name one result of each row from memory.

Go back to the list on the board: which row belongs to each of the reasons for Japan? Machines belong to row 1, a recession to row 4, and money to row 3. An older population does not have a row of its own: it enters the first, the second, and the last one.

Students use the first row in question 1, the first and the second one in question 2, the fourth one in questions 3 to 5, and the last one in question 6.

# The long run

[Act I]

## The income of a country has parts that multiply

$$\frac{y}{y_{US}} = \underset{\text{capital}}{\left(\frac{k}{k_{US}}\right)^{1/3}} \times \underset{\text{productivity}}{\frac{\bar{A}}{\bar{A}_{US}}}$$

- **Capital**: machines and buildings for each person.
- **Productivity**: all that capital does not explain. We cannot see it, so we compute it.
- In the notebook, **schooling** is a part of its own.

[Each part is compared with the United States: 1 means equal, and 0.5 means half.]

This is development accounting from Chapter 4 and Appendix D. Its first use was a level: how poor is a country? Now we use it twice, for two years, and ask what changed.

The graph of the notebook has three parts and not two. It counts output per worker, takes the schooling of workers out of productivity, and measures capital for each unit of output. This is the version of Appendix D. The idea is the same: the parts multiply to the income of the country, compared with the United States.

The bar over A says that productivity is a number from outside the model.

## What fell behind in Japan?

[Notebook question 1 · 4 minutes]

[In 1991, income per person in Japan was 85 percent of the one in the United States. In 2022, it was 65 percent. The model of production has three parts: capital, schooling, and productivity.]

1. **Predict.** Which part fell behind the United States after 1991? Choose one, and write your reason.
2. **Test.** Run the cell. Then write 2022 in the place of 1991, and run it again.
3. **Explain.** Which part moved the most, and in which direction? What could be behind it?

[**Finished early?** Write 1970. Which part helped Japan the most to catch up until 1991?]

The graph counts output per worker, and not per person, so its numbers are a little lower: 76 percent and not 85. Each part compares Japan with the United States: 1 means equal. The three parts multiply to output per worker.

The next slides give the answer. Collect predictions first.

## Productivity fell behind, while capital became more plentiful

| Japan, United States = 1 | 1991 | 2022 |
|:----------------------------------------|:------:|:------:|
| Part of capital | 1.04 | [1.30] |
| Part of schooling | 0.93 | 0.95 |
| Part of productivity | 0.79 | [0.44] |
| Output per worker, the product | 0.76 | [0.54] |

[Japan has more capital for each unit of output than the United States. More machines cannot replace productivity.]

Start with the predictions of the room, and with the word "machines" on the board. Many students say capital.

Read the columns: 1.04 times 0.93 times 0.79 is 0.76, and 1.30 times 0.95 times 0.44 is 0.54. The first number of 1991 is output per worker, 76 percent, and not income per person, 85 percent. More of the people of Japan had a job: 53 percent of the population in 1991, against 48 percent in the United States.

Productivity here is a comparison. The productivity of Japan did not fall by half. It grew much more slowly than the one of the United States. One part of it is hours: people in Japan work fewer hours than before. If we count output for each hour, productivity goes from 0.72 to 0.48. So hours explain a part, and not most of it.

The fast student with 1970: the parts were 0.88, 0.92, and 0.49. Until 1991 capital rose too, but productivity rose the most, from 0.49 to 0.79. So productivity brought Japan up, and it brought Japan down.

This answers "what", and not "why". Keep the "why" for Act III.

## Lesson 1: living standards

[How much of the income gap between the poorest countries and the U.S. can their lack of capital explain?]

For home, or for a class with more time. Ask the room for a share before you show the table. The tool is the one of question 1: the part that capital predicts, k^(1/3), and productivity, which is the rest. TFP, total factor productivity, is the full name of productivity.

## Capital alone would give the poorest countries a quarter of U.S. income, and not 2%

| U.S. = 1, in 2023 | Actual income | From capital alone | TFP |
|----------------------------------------|:-------------:|:-------------:|:-------------:|
| Ten poorest countries (average) | [0.023] | 0.244 | [0.094] |
| China | 0.298 | 0.707 | 0.422 |

- **TFP**, total factor productivity, is the full name of productivity.
- With the productivity of the U.S., China would have 71% of U.S. income, and not 30%.

[The puzzle is less "why so little capital?" than "why so little productivity?"]

The book chapter's Lesson 1, Penn World Table data for 110 countries (Venezuela is dropped: hyperinflation broke its 2023 price data). Actual income is the product of the two factors: for China, 0.298 = 0.422 × 0.707. Productivity is the common answer of question 1 and of this table. This version has two parts, as in Chapter 4, so skills are inside productivity.

For the ten poorest, capital alone predicts about a quarter of U.S. income; actual income is about 2 percent. The other factor of ten is TFP.

Caveat: TFP is measured as a residual, the part of income that capital does not explain. Lesson 1 of the textbook also names skills and hours worked; with human capital in the accounting, the residual shrinks but stays large. A residual is a measure of our ignorance, which is why Act III starts here.

Your turn from the book chapter: look up India and decide whether its gap is mostly a capital gap or a TFP gap.

## Two ministers who want growth

[Notebook question 2 · 4 minutes]

[Output per person in Islandia grows by 3 percent a year. One minister wants to invest 10 percent of output, not 5. Another one wants population growth of 4 percent, not 3.]

1. **Predict.** Which plan still makes growth clearly faster after 60 years: the first, the second, or both?
2. **Test.** Move **s** from 0.05 to 0.1, and look at year 60. Move it back. Then move **n** to 0.04.
3. **Explain.** Which plan belongs to the Solow model, and which one to the Romer model? Why?

[**Finished early?** More researchers: move **l** to 0.2. Like which plan?]

The graph shows growth, and not income. Say this before students start. In this model a country uses only its own ideas.

The next slides give the answer. Collect predictions first.

## Investment gives fast years, and ideas give growth for ever

| Growth per person, % a year | first year | year 20 | year 60 |
|:----------------------------------|:---------:|:---------:|:---------:|
| Investment: 10%, not 5% | [5.6] | 3.6 | 3.1 |
| Population growth: 4%, not 3% | 2.7 | 3.3 | [3.8] |

- **Solow:** each new machine adds less, and machines wear out.
- **Romer:** more people find more ideas, and everybody can use an idea.

[Ask of every plan: a higher level of income, or faster growth for ever?]

Start with the predictions of the room. Many students choose the first plan, because it wins for a long time: its growth is higher for about 25 years.

The model is the one of Chapter 6 with ideas and capital together. Its growth in the long run is (3/2) times gamma times n. The library sets gamma to 2/3, so growth in the long run is equal to population growth: 3 percent before, and 4 percent after.

Why is growth lower at first in the second plan? New people share the same machines, and their ideas need time.

The fast student: the plan with more researchers is like the first one. Growth jumps to 4.8 percent, and it is 3.4 percent after 60 years. More researchers lift the level of the path, and not its slope.

A warning: in this model a country uses only its own ideas. A real country uses the ideas of the whole world, so do not read it as a rule for one country.

Keep one thing for the end: if more people give more ideas, what do fewer people give? The population of Japan is becoming smaller.

## The long-run models of the book fit in one table

| Model (chapter) | Key result (* = long run) | What it says |
|------------------------------------|:-------------------------------------:|------------------------------------------|
| Production (4) | $y^* = \bar{A}\bar{k}^{1/3}$ | capital has strongly diminishing returns |
| Solow (5) | $y^* = \left(\bar{s}/\bar{d}\right)^{1/2}\bar{A}^{3/2}$ | investment sets the level, not the growth rate |
| Romer, and with capital (6) | $g_y^* = \gamma\bar{n}$, $\;\tfrac{3}{2}\gamma\bar{n}$ | new ideas set the long-run growth rate |
| Labor market (7) | $u^* = \bar{s}/(\bar{s}+\bar{f})$ | job flows set unemployment |
| Quantity theory (8) | $\pi^* = \bar{g}_M - \bar{g}_Y$ | money growth sets inflation |

[Real forces set output and unemployment; money sets prices.]

The first three rows are the models of questions 1 and 2, and the last one comes back at the end of this act. A star marks the long run. Do not read all the formulas: let students choose the row that they remember least.

Each row is one chapter's headline result, collected in the book chapter's Model overview, where each is derived step by step (equations 1, 3, 6, 7, 10 and 11 there).

- Production: an exponent of 1/3 on capital means that to be ten times richer through capital alone, a country would need a thousand times more capital per person.
- Solow: in logs, a 1 percent rise in the investment rate raises y* by 0.5 percent, a 1 percent rise in TFP by 1.5 percent. Capital accumulation alone cannot sustain growth.
- Romer: ideas are nonrival, so income per person depends on the total stock of knowledge; with capital, growth is 3/2 times faster because part of the extra output is invested.
- Labor market: s̄ here is the job-separation rate (the same letter as the investment rate in Solow, as in the book). Institutions such as hiring and firing costs and unemployment insurance work through s̄ and f̄.
- Quantity theory: with constant velocity, one more point of money growth means one more point of inflation.

The book chapter's "model in code" checks every row by simulation, e.g. a Solow economy simulated for 300 years lands on y* = 2.236, the formula's value.

## Japan closed most of the gap by 1991, then slipped back

[Data: Groningen Growth and Development Centre, [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023) (`gdppc`, 2022 dollars; Bolt and van Zanden 2024). Chart inspired by the discussion in Chapter 21 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

The first slide in a longer view. Ask first: the fall since 1991 is one part of the story. What was the other part?

How to read it: each line is one economy's GDP per person divided by U.S. GDP per person in the same year, so the U.S. is the line at 1 (not drawn). The menu shows one group at a time: the textbook's case (Japan), two groups from the discussion ("Catching up", "Falling behind"), then one per Maddison region. The dashed line at 0.75 is the textbook's guess for Japan's steady state. Hover to read a value; click a name in the legend to hide it.

Do live:

1. "Textbook: Japan": point at 1950 (0.20), the steep climb, the peak of 0.85 in 1991 and the drift down to 0.65 in 2022.
2. "Catching up": South Korea from 0.07 to 0.71, Taiwan from 0.10 to 0.91, and China's late but steep rise.
3. "Falling behind": Argentina from 0.52 to 0.31, Venezuela from 0.56 to 0.09. Keep this for the common mistake, two slides later.
4. Pick a region, e.g. East Asia or Latin America, and ask which economies look like Japan.

In Colab the book chapter has a picker for any of the 168 economies.

## Fast growth far below the steady state, slower growth as the gap closes

- Japan: from [20%] of U.S. income in 1950 to [85%] in 1991.
- From 1950 to 2000, Japan grew 4.8% a year, and the U.S. 2.2%.
- By 2022, South Korea went from 7% to 71%, and Taiwan from 10% to 91%.

$$\underset{\text{growth of capital}}{g_{k,t}} = \underset{\text{wears out}}{\bar{d}}\left[\left(\frac{k^*}{k_t}\right)^{2/3} - 1\right]$$

[In the **steady state** $k^*$, capital stops growing. The further below its **own** steady state, the faster an economy grows: **transition dynamics**.]

The first minister of question 2 is a part of this story: capital brings fast growth, and then the growth fades. The other part is the steady state itself. It moves with productivity, and the fast students of question 1 found that the productivity of Japan came much closer to the United States from 1970 to 1991. After 1991 it fell behind, and the steady state with it. The ratio of Japan is now a little below 0.75, the guess of the textbook.

The equation is the Solow version of transition dynamics (equation 4 of the Model overview). On the left is the growth of capital per person, and d is the share of capital that wears out each year. Only the distance to the steady state counts. Output per person grows about a third as fast. The combined Solow–Romer model gives the same message around a balanced growth path (equation 9).

Data lesson: over 1870–2022 the Maddison data give 1.6 percent a year for the U.S. and 1.2 for the U.K.; the textbook quotes 2.0 and 1.5, and Chapter 3's U.S. series gives 1.9. Data sets disagree about the 19th century; the gap between the two countries survives. For Japan and the U.S. after 1950 the data reproduce the textbook's 4.8 and 2.2 exactly.

The same logic predicts that China's fast growth will slow as it nears its own steady state.

## Each country moves to its own steady state, and not to the income of the U.S.

[Poor countries grow faster, so all of them catch up with the rich.]

[Only economies below their **own** steady state grow fast, and this steady state can fall. Argentina went from [52%] of U.S. income in 1950 to 31% in 2022, and Venezuela from 56% to [9%].]

Numbers: the book chapter's Fig. 1 "What to notice" (Maddison data). Show the "Falling behind" group on the previous chart if you have not yet.

The point is the word "own". In the Solow model the steady state depends on the investment rate, depreciation and TFP; in the combined model also on the research share. Countries with high investment and improving institutions (South Korea, Taiwan) had a steady state far above where they started, so they grew fast. Argentina and Venezuela started rich, but their steady states fell, so they grew more slowly than the U.S. for decades: transition dynamics in reverse.

This is conditional convergence: among countries with similar steady states (the OECD of Chapter 5), the poor grow faster; across the whole world, there is little sign that the poor grow faster.

## Lesson 3: the classical dichotomy

[Suppose the money supply of a country grows ten points a year faster, for decades. What happens to its inflation? To its real GDP?]

For home, or for a class with more time. Let students answer both halves. The trap: many think more money must mean more output, at least a little. The long-run answer of Chapter 8 is that money growth shows up in prices, one for one, and real GDP is set by the real forces of Lessons 1 and 2.

## Where money grows fast, prices rise fast: a correlation of 0.85 across 165 economies

| 1990–2025, % a year | Japan | Switzerland | U.S. | Türkiye | Argentina | Brazil |
|-------------------------------------------|:-----:|:-----:|:-----:|:-----:|:-----:|:-----:|
| Money growth | 2.1 | 4.8 | 5.8 | 47.3 | 68.0 | [216.0] |
| Inflation | 0.7 | 1.1 | 2.7 | 37.5 | 96.8 | [238.7] |

$$\underset{\text{inflation}}{\pi^*} = \underset{\text{money growth}}{\bar{g}_M} - \underset{\text{growth of real GDP}}{\bar{g}_Y}$$

[In the long run, money sets prices, and it does not set output. This is the **classical dichotomy**.]

Point at Japan first: money grew slowly, and prices almost did not rise. So the word "money" on the board explains the prices of Japan. Does it explain the fall from 85 to 65 percent? In the long run, no: output has its own causes, the ones of questions 1 and 2.

The equation: inflation is money growth minus the growth of real GDP. Money here is broad money: cash and most bank deposits.

A careful student sees that in Argentina and in Brazil prices grew faster than money. The equation has a constant velocity. When money loses its value fast, people spend it faster, so velocity rises (Chapter 8).

The book chapter's Lesson 3, World Bank data (Chapter 8's file): average annual growth of broad money and average CPI inflation, 1990–2025. Inflation runs from under 1 to over 200 percent, so the book chapter measures the fit with the correlation of the logarithms: 0.85.

A gap to explain: in the median economy, money grew 13.9 percent a year and prices 6.8 percent, about 7 points apart. With constant velocity the gap would be real GDP growth; it is larger because velocity fell in many economies as their financial systems deepened (Chapter 8).

Where does fast money growth come from? The government's budget: ΔM = G − T − ΔB. A government with a large deficit that cannot borrow prints money. And long-run unemployment is a separate problem with separate causes: the job-losing and job-finding rates of u* = s̄/(s̄ + f̄), set by labor-market institutions, not by money.

# The short run

[Act II]

## In the short run, the central bank moves output through a chain of curves

$$\text{MP: } R_t = i_t - \pi_t \qquad\qquad \text{IS: } \widetilde{Y}\!_t = \bar{a} - \bar{b}\,(R_t - \bar{r})$$

$$\text{Phillips: } \Delta\pi_t = \bar{\nu}\,\widetilde{Y}\!_t + \bar{o} \qquad\qquad \text{Okun: } u_t - \bar{u} = -\tfrac{1}{2}\widetilde{Y}\!_t$$

- $\widetilde{Y}$ is **short-run output**: the distance from potential output, in percent.
- A higher rate $i$ raises the real rate $R$ above its normal level $\bar{r}$. Firms invest less, and output falls.
- Lower output slows inflation $\pi$ ($\bar{\nu}$ says how much), and raises unemployment $u$.

[All of this works only because inflation is **sticky**: it moves slowly.]

The Model overview of the book chapter, equations (12) to (14), and the law of Okun, Chapters 9, 11, and 12. In the equations, a is a change of demand, and o is a shock to prices, such as expensive oil. The Greek letter ν is the slope of the Phillips curve.

Read the chain left to right: the central bank raises the nominal rate i; inflation is sticky, so the real rate R rises (MP, from the Fisher equation); investment, and in an open economy net exports, fall, so short-run output Ỹ falls (IS); a slump slows inflation (Phillips); and unemployment rises by half a point per point of lost output (Okun).

A toy number from the book chapter's IS check: with b̄ = 2 and r̄ = 2 percent, a real rate of 1 percent puts output 2 percent above potential and a rate of 5 percent 6 percent below.

## Was it one long recession?

[Notebook question 3 · 3 minutes]

[A student says: "Japan fell behind because it was in a recession for thirty years." Its income fell by 20 points compared with the United States.]

1. **Predict.** From 1992 to 2022, how far below potential was output on average: 0.3, 5, or 20 percent?
2. **Test.** Run the cell. Count the years below zero, and guess the average.
3. **Explain.** How much of the 20 points can a short-run model explain? Which model explains the rest?

[**Finished early?** Write **"Italy"** in the place of **"Japan"**. It fell from 73 to 62 percent. Does the short run explain more there?]

Short-run output is the distance from potential output, in percent. A boom is above zero. The library prints the highest and the lowest year, but not the average.

The next slides give the answer. Collect predictions first.

## Output was only 0.3 percent below potential on average

- Output was below potential in 16 of 31 years, and at potential or above in the other 15.
- The deepest year was 2009, with [−5.2%]. The average is [−0.3%].
- But Japan fell by [20 points] compared with the U.S.

[First ask how long a change lasts. A few years: open a short-run model. Decades: open a long-run model.]

Start with the predictions of the room, and with the word "recession" on the board. It is a common answer, and it is almost wrong.

The exact average is −0.35 percent. From 1993 to 2004 it was −1.3 percent: a long weak time, but not 20 points. In 2022, the last year, output was 0.5 percent below potential.

The short-run model explains the distance from potential output. The growth of potential output itself is a question for Act I. This is the most useful rule of the course.

A careful student asks: is potential output a fact? No, it is an estimate, here the one of the OECD, and it is computed from past output. So a very long slump can hide in the estimate. We come back to this in Act III.

The fast student with Italy: the average is −2.1 percent, and 24 of 31 years were below zero. The income of Italy fell from 73 to 62 percent of the U.S. So the short run explains a little more there, but not most of it.

## Lesson 4: the short-run trade-off

[When U.S. output runs above potential for a year, how much does inflation pick up?]

[Predict the slope: does inflation rise by about 0, about 1/3 or about 1 point per percent of output above potential? How closely will the U.S. years since 1961 follow that rule?]

For home, or for a class with more time. Students met this estimate in Chapter 9. Ask who remembers the number. Then ask if they expect a tight line or a cloud.

## U.S. inflation speeds up in booms and slows in slumps

[Data: BEA, real GDP ([`GDPC1`](https://fred.stlouisfed.org/series/GDPC1)); CBO, real potential GDP ([`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT)); BLS, CPI for all urban consumers ([`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL)), via FRED. Chart inspired by the discussion in Chapter 21 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: each dot is one U.S. year from 1961 to 2025. Across: short-run output Ỹ, the percent gap between real GDP and the CBO's potential. Up: the change in CPI inflation from the year before, in percentage points. The line is the least-squares fit; its slope is in the title. Hover over a dot to see its year.

Do live:

1. Point at the fitted line: it rises.
2. Hover over the outliers far above the line: the oil-shock years of the 1970s and 2021–2022. Those are price shocks ō, not booms.
3. Hover over a deep slump on the left, e.g. 2009 or 2020: inflation fell.

The chart is U.S.-only: the output gap needs an estimate of potential output, and this book's data files have the CBO's for the U.S. only (the OECD and the IMF publish gaps for other countries).

## The slope is about a third, as in Chapter 9, but shocks scatter the points

- In a year with output 1% above potential, inflation rises by about a third of a point: the slope is [0.35], from 65 years.
- With output at potential, inflation barely changes: the intercept is 0.10.
- Many years are far from the line, because of shocks to prices: $\bar{o}$ in the equation.

[A boom gives more output today, and faster inflation tomorrow.]

Numbers: the book chapter's Lesson 4, np.polyfit of Δπ on Ỹ. The numbers of the slide before in words.

What the slope means: keeping output 1 percent above potential for one year raises inflation by about a third of a point, and the next year by another third, because the curve is in the change of inflation. A boom that lasts keeps pushing inflation up.

Why the cloud: the Phillips curve has a price-shock term ō, and the expected inflation behind it may not equal last year's inflation. Both move points off the line.

Your turn from the book chapter: has the curve become flatter? Fit 1961–1999 and 2000–2025 separately. A flatter curve since the 1990s is one of the debates of Chapter 12.

## A rule for the central bank turns the chain into two curves

$$\text{AD: } \widetilde{Y}\!_t = \bar{a} - \bar{b}\bar{m}\,(\pi_t - \bar{\pi}) \qquad\qquad \text{AS: } \pi_t = \pi_{t-1} + \bar{\nu}\,\widetilde{Y}\!_t + \bar{o}$$

- The rule: $R_t - \bar{r} = \bar{m}(\pi_t - \bar{\pi})$. Inflation above the target $\bar{\pi}$ means a higher real rate, and $\bar{m}$ says how much higher.
- **AD** puts this rule into the IS curve.
- **AS** is the Phillips curve. People expect the inflation of last year, $\pi_{t-1}$.

[Two shocks can move this economy: demand $\bar{a}$ and prices $\bar{o}$. The next two questions use it.]

The AS/AD model of Chapter 13, equation (15) of the Model overview, with the Phillips curve as the supply side. The AD curve replaces the choice of the central bank in each case with a rule: when inflation is above the target, raise the real rate. It slopes down, because high inflation brings a high rate, and a high rate brings low output.

In the notebook, m is 0.5, b is 2, and ν is 1. The target is 2 percent. With these numbers, half of the distance between inflation and the target is left after one year.

On the page of the notebook, the target has the name pi_bar.

## One inflation, two stories

[Notebook question 4 · 4 minutes]

[Inflation in Islandia rises from 2 to 3 percent. One newspaper says: people spend too much. Another one says: oil became expensive.]

1. **Predict.** Inflation is the same in both stories. Is output also the same in year 1? Draw both paths.
2. **Test.** Move **a** from 0 to 2: people spend more. Move it back. Then move **o** from 0 to 2: oil.
3. **Explain.** The central bank sees only inflation. Which other number does it need, and why?

[**Finished early?** Compare year 2 in the two stories. Does the cause still matter?]

Let two neighbors work together: one moves a, the other one moves o, and then they compare the two graphs. Both shocks last one year.

The next slides give the answer. Collect predictions first.

## The same inflation, but output goes up in one story and down in the other

| Islandia | Inflation, year 1 | Output, year 1 | Output, year 2 |
|:----------------------------|:------:|:------:|:------:|
| People spend more | 3% | [+1%] | −0.5% |
| Oil is expensive | 3% | [−1%] | −0.5% |

- In the U.S., inflation rose in 1966 and in 1974.
- Output was 5.3% above potential in 1966, and 0.7% below in 1974.

[Inflation alone does not tell what happened. Look at output or unemployment too.]

Start with the two stories, and let the pairs report. The paths of inflation are exactly the same in all years: 3, 2.5, and 2.25 percent.

With the law of Okun, unemployment is half a point lower in the first story, and half a point higher in the second one.

The numbers for the United States are the data of Fig. 2: inflation rose by 1.4 points in 1966, and by 4.8 points in 1974, in the first oil shock of the 1970s. Find the two dots on the live figure: 1966 is far to the right, and 1974 is far above the line.

The fast student: in year 2 both shocks are over, and both economies have inflation of 2.5 percent and output of −0.5 percent. From then on, only inflation counts, and the central bank gives the same answer. The cause matters in the first year, and for the question if the shock comes back.

Over all years, the boom and the recession of the first story add up to zero. The oil story costs 2 percent of the output of one year.

## The president wants a boom

[Notebook question 5 · 4 minutes]

[Elections are near in Islandia. The president asks the central bank for a higher target of inflation: 4 percent, and not 2.]

1. **Predict.** How long does output stay above potential: one year, a few years, or for ever? And how long is inflation higher?
2. **Test.** Move the slider **pi_bar** from 2 to 4.
3. **Explain.** The graph holds two results of this course. Which part is the short run, and which part is the long run?

[**Finished early?** Move **pi_bar** to 6. Does the president get a longer boom, or only a larger one?]

Take a vote on the first half of the prediction before students touch the slider. In this model people expect the inflation of last year.

The next slides give the answer. Collect predictions first.

## The boom fades in a few years, and the inflation stays

| Islandia, target of 4% | Year 1 | Year 2 | Year 3 | Year 10 |
|:------------------------------------|:------:|:------:|:------:|:------:|
| Output above potential | [1%] | 0.5% | 0.25% | [0%] |
| Inflation | 3% | 3.5% | 3.75% | [4%] |

- All years together, the gain is 2% of the output of one year.
- The way back to 2% costs the same 2%.

[Two lessons in one graph: in the short run output moves, and in the long run only inflation is different.]

Start with the vote. The short run is the AS/AD model, and the long run is the quantity theory: at the end, output is at potential, and only inflation is different.

Why does the boom fade? People expect the inflation of last year. Each year they expect more, and the central bank gives less help, because inflation comes closer to the new target.

The gain: 1 plus 0.5 plus 0.25 and so on is 2 percent. This is the change of the target, 2 points, divided by ν, which is 1 here.

The fast student: with a target of 6 percent, output is 2 percent above potential in year 1, then 1, then 0.5. The boom is larger, and it fades at the same speed.

And if people know the plan of the president? Then they expect the higher inflation at once, and there is no boom at all. This is the idea of Kydland and Prescott, on the slide about targets.

## A central bank can move output, but not for ever

[Money sets only prices in the long run. So the central bank can never change output.]

[Inflation is sticky, so a higher rate $i$ is also a higher real rate $R$. Investment and net exports fall, and so does output. When inflation has adjusted, the effect is over.]

Question 5 showed both halves. This mistake mixes Lessons 3 and 4. Lesson 3 is about decades: money growth shows up in prices, and output is set by real forces. Lesson 4 is about the next year or two: with inflation stuck near last year's rate, the central bank's nominal rate is in effect a real rate.

In an open economy, the higher real rate also attracts foreign funds, the currency appreciates and net exports fall (Chapter 20, Fig. 4), a second channel to lower output.

Ask: what would have to be true for a change in the nominal rate to have no real effect even in the short run? (Inflation would have to jump at once by the same amount, so the real rate would not change. That is what perfectly flexible prices and expectations would do.)

## Lesson 5: credibility

[In 1980 U.S. inflation was 13.5%. By 1985 it was 3.5%. How much output did the U.S. give up to get there?]

For home, or for a class with more time. Paul Volcker became Fed chair in August 1979 and raised interest rates sharply. Ask for a guess in percent of a year's GDP: 2? 5? 15? Then introduce the measure: the sacrifice ratio, the output lost in total (the sum of the negative output gaps) per point of lower inflation.

## From 1980 to 1985, lower inflation cost 1.6% of GDP for each point

| U.S., 1980–1985 | |
|------------------------------------------------------|:------------------------------:|
| Fall of CPI inflation | 13.5% → 3.5%, [10.0 points] |
| Output lost: the sum of all years below potential | [16.4%] of the potential GDP of one year |
| **Sacrifice ratio**: output lost for each point | [1.6%] |

[The Fed, the central bank of the U.S., paid with a deep recession for the trust that it had lost in the 1970s.]

The way back of question 5, in real life. In August 1979 Paul Volcker became the head of the Fed, and he raised interest rates sharply.

The book chapter's Lesson 5, from the same U.S. file as Fig. 2: over the six years 1980–1985 the output gaps below zero add up to 16.4 percent of a year's potential GDP, for a fall in inflation of 10.0 points.

The ratio is sensitive to the years. The exercise of Lesson 5 in the book chapter compares 1980 to 1983 with 1981 to 1986.

## Why lower inflation costs output, in five steps

| Step | Reason |
|:----------------------------------|:------------------------------------------|
| $\pi_t - \pi_{t-1} = \bar{\nu}\,\widetilde{Y}\!_t$ | the Phillips curve, without shocks |
| $\pi_{\text{end}} - \pi_{\text{start}} = \bar{\nu}\,\sum \widetilde{Y}\!_t$ | add up all the years |
| $-\sum \widetilde{Y}\!_t = \left(\pi_{\text{start}} - \pi_{\text{end}}\right) / \bar{\nu}$ | output lost is on the left |
| sacrifice ratio $= 1/\bar{\nu}$ | divide by the fall of inflation |
| $1/0.35 = 2.9$, but the data say $1.6$ | with the slope of the U.S. data |

[The rule says 2.9, and the U.S. paid 1.6. Perhaps people began to believe the central bank.]

Write the steps on the board, one after another. In the second line, the inflation of each year appears once with a plus and once with a minus, so only the first and the last year stay.

The result does not depend on the central bank: with expectations from the past, a fast and a slow disinflation cost the same in all. Check 7 of the book chapter simulates a fall from 6 to 2 percent with ν = 0.5, and finds 2.0 = 1/ν, for each reaction m of the central bank.

The last line is our own arithmetic: 1/0.35 is 2.9 percent of output for each point, more than the measured 1.6. One reading: expectations fell faster than the inflation of last year, a sign that people began to believe the Fed. A second reading: the ratio depends on the years that we choose. Both can be true.

The next slide shows the case in which everybody believes.

## A central bank that people believe can lower inflation with a smaller slump

$$\text{From the past: } \pi_t^e = \pi_{t-1} \quad\Longrightarrow\quad \text{inflation falls only through a slump}$$

$$\text{With trust: } \pi_t^e = \bar{\pi} \quad\Longrightarrow\quad \pi_t = \bar{\pi} \text{ with } \widetilde{Y}\!_t = 0$$

- $\pi_t^e$ is the inflation that people expect.
- U.S. inflation was 6.3% on average in 1970–1989, and [2.3%] in 1993–2019.

[**Credibility** is a tool of policy: expectations move, so output does not have to move.]

The Phillips curve is π_t = π_t^e + ν̄Ỹ_t + ō. If price setters expect last year's inflation, the only way to bring inflation down is Ỹ < 0. If they believe the new target and set π_t^e = π̄, inflation can fall to the target with output at potential: the costless disinflation of Chapter 13, Fig. 20.

The paradox in the textbook's fifth lesson: a central bank known to be tough on inflation needs fewer recessions, so credibility stabilizes output too.

The averages are the book chapter's Lesson 5 numbers. Caveat: low inflation after 1993 also reflects good luck (fewer oil shocks) and globalization; credibility is one of several explanations.

## Should central banks announce explicit inflation targets?

[Many central banks have announced a target for inflation, from New Zealand in 1990 to the Fed in 2012. Does a number build trust?]

### What the model says
- A target that people believe lowers $\pi^e$.
- A smaller slump is needed.
- A rule stops the president of question 5.

### What is debated
- Targets, or just good luck?
- Too rigid when oil is expensive?
- Does it work when the interest rate is zero?

The model: the credibility slide. Kydland and Prescott (1977, Journal of Political Economy) showed why discretion leads to inflation: once expectations are set, a central bank is tempted to inflate to raise output, people anticipate it, and the economy gets the inflation without the output. A public commitment, a rule, removes the temptation.

The evidence is contested. Bernanke, Laubach, Mishkin and Posen (1999, Inflation Targeting: Lessons from the International Experience, Princeton University Press) argue that targets anchor expectations and make policy transparent. Ball and Sheridan (2005, in Bernanke and Woodford, eds., The Inflation-Targeting Debate, University of Chicago Press) compare OECD countries that adopted targets with those that did not, and find that the adopters' gains mostly reflect regression to the mean: inflation fell everywhere. Ball (1994, in Mankiw, ed., Monetary Policy, University of Chicago Press) finds that fast disinflations had smaller sacrifice ratios.

Ask the policy students: after the inflation of 2021–2022 (Chapter 10), should central banks keep a target of 2 percent, raise it, or switch to a target for the price level?

# The frontier

[Act III]

## The widest income gap is still the one that we explain least

[2%]
[Income per person of the ten poorest of 110 countries, compared with the U.S., 2023]

[Their capital alone would give them 24%. We know where the gap is, in productivity. We do not know why.]

The table of Act I in one number. Across 110 countries of the Penn World Table, the ten poorest earn on average 0.023 of U.S. GDP per person in 2023. With their own capital and U.S. productivity, the production model predicts 0.244.

So we know where the gap is: in total factor productivity, which is 0.094 on average for these ten countries, less than a tenth of the U.S. level. We do not know why it is so low. It is the same question as in question 1: why did the productivity of Japan fall behind? A rich and a poor country meet at the same point where our knowledge ends.

## Five big questions are still open

- **Productivity.** Why is it so low in poor countries?
- **Institutions.** Which rules work best for ideas, for trade, and for money?
- **Potential output.** Is slow growth a recession, or a new trend?
- **Bubbles.** Why do they form, and what should policy do?
- **Aging.** Who will pay for pensions and health care?

[Which of the five belongs to Japan?]

The question at the end has more than one good answer: productivity, potential output, and aging. Take two or three answers.

The five questions of the textbook's last section, in our words, each with a chapter behind it:

1. Low TFP: Lesson 1. Weak property rights and rule of law lower the return to investing, but why are they weak? (a policy slide follows)
2. Institutions: patents, prizes and research funding for ideas (Chapter 6); sharing the gains from trade, which create winners and losers (Chapter 19); currency boards, a single currency and capital controls, and the policy trilemma (Chapter 20, Figs. 7 and 8).
3. Potential output: it cannot be measured directly. Mistaking a slowdown in potential for a recession leads to too much stimulus (Chapter 12, Fig. 13). The next slides show it.
4. Bubbles: the standard model explains the slump after spreads rose in 2008, but not why the housing bubble formed or why banks became so leveraged (Chapters 10 and 14).
5. Aging: long-run budget projections and rising health spending (Chapter 18, Figs. 6 and 8). Question 6 and a policy slide for home follow.

## Potential output in real time

[Since 2003, has U.S. productivity growth sped up, held steady or slowed down?]

For home, or for a class with more time. Ask the room: smartphones, cloud computing, AI. Most students expect faster productivity growth. The answer is on the next slide.

## U.S. productivity growth fell by almost half after 2003

| U.S. private business, % a year | 1995–2003 | 2003–2025 |
|------------------------------------------|:---------:|:---------:|
| Output per hour | 3.2 | [1.8] |
| Total factor productivity | 1.5 | [0.8] |

- With 1.4 points more each year for 22 years, output per hour would be about [a third] higher today.
- Total factor productivity slowed too, so the reason is not only a lack of machines.

[A pause, or a new normal? If potential output grows more slowly, slow growth is not a recession.]

The book chapter's open-questions section, from the BLS growth-accounting indexes of Chapter 6 (private business sector, release of March 2026), with the growth_rate function of Lesson 2.

Why it matters for policy: if potential output slows and the central bank reads the slower growth as a negative output gap, it stimulates too much and inflation rises. That is the textbook's reading of the 1970s productivity slowdown. Orphanides (2003, Journal of Monetary Economics) shows that the Fed's real-time estimates of the output gap in the 1970s were far too negative. The reverse happened in the late 1990s: the Fed under Greenspan judged that faster growth was a rise in potential, and did not raise rates as much.

The research on the slowdown is unsettled. Gordon (2016, The Rise and Fall of American Growth, Princeton University Press) argues that today's inventions matter less than electricity or the engine. Byrne, Fernald and Reinsdorf (2016, Brookings Papers on Economic Activity) and Syverson (2017, Journal of Economic Perspectives) find that mismeasurement of digital goods explains little of it.

Your turn from the book chapter: compute the same rates for 1948–1973 and 1973–1995. Which earlier period does 2003–2025 resemble?

## Two ways to a smaller debt in Japan

[Notebook question 6 · 4 minutes]

[From 2000 to 2024, government debt in Japan rose from 119 to 214 percent of GDP. GDP in yen grew 0.7 percent a year, and the deficit before interest was 4.5 percent.]

1. **Predict.** What keeps the debt smaller: growth of 2 percent, a deficit of 2.6 percent, or both the same?
2. **Test.** Move **g** to 0.02, and note the debt in 2024. Move it back to 0.0066. Then move **d** to 2.6.
3. **Explain.** GDP in yen grows with output and with prices. Which model explains each?

[**Finished early?** Change both. Where is the debt?]

The slider g is the growth of nominal GDP: 0.02 is 2 percent. The black line uses averages of all years, so it ends at 221 percent and not at 214. Compare the black lines with each other.

The next slides give the answer. Collect predictions first.

## Growth of 2 percent or a smaller deficit: the debt would be the same

| Japan: debt in 2024, in the model | % of GDP |
|:------------------------------------------------|:------:|
| Growth of 0.7%, deficit of 4.5% | 221 |
| Growth of [2%], deficit of 4.5% | [175] |
| Growth of 0.7%, deficit of [2.6%] | [176] |

- **More output** comes from productivity and ideas. **Higher prices** come from money.
- If only prices rise faster, lenders ask for a higher rate (Fisher). Then the debt is 221% again.

[The debt needs three models at once: growth, money, and the budget.]

Start with the predictions of the room. Both changes give almost the same debt: 175.1 and 175.9 percent.

Growth of 1.3 points more is worth as much as a deficit that is smaller by almost 2 percent of GDP, every year for 24 years. The reason is the size of the debt: when the debt is larger than GDP, one point of growth makes the ratio smaller by more than one point.

In the data, the debt was 214 percent in 2024. The model with averages gives 221, and with the numbers of each year 210. Compare the black lines, and not the black line with the blue one.

The two parts of the 0.7 percent, from 2001 to 2024: output grew by 0.7 percent a year, and the prices of GDP by 0.0. In the United States it was 2.1 and 2.3 percent.

The last bullet: with g at 0.02 and the interest rate also 1.3 points higher, i at 0.0186, the debt in 2024 is 220.9 percent, as without any change. The slider i has the value 0.018, which gives 218.5. The Fisher equation, i = R + π, says that this happens in the long run, when lenders expect the inflation. So growth of output helps, and inflation helps only if it is a surprise.

The fast student: both changes together give 136 percent.

## A deficit every year does not always make the debt explode

[A government with a deficit every year has a debt ratio that rises for ever.]

[If GDP grows faster than the interest rate, the ratio can come to rest. With a deficit of 2% of GDP, growth of 5%, and interest of 3%, it stops at [100%] of GDP. With interest above growth, it has no limit.]

The formula, for home on the slide about aging: the deficit in percent of GDP divided by the growth of nominal GDP minus the interest rate, so 2 / (5 − 3) = 1, one year of GDP. The deficit here is the one before interest.

In Japan the two rates are almost equal, 0.7 and 0.5 percent on average. So the debt would come to rest only at a very high level, far above the ones that we know.

The other direction is the danger: growth can fall and interest can rise. An older population makes this more likely, because fewer people work, and the government pays for more pensions.

## Can policy raise productivity in poor countries?

[Productivity explains most of the gap between rich and poor countries. Which reforms would raise it, and how sure are we?]

### What the models say
- Who cannot keep the returns invests little.
- Everybody can use an idea that exists.
- So look at the rules of a country.

### What is debated
- Institutions, geography, or skills first?
- Do good institutions make a country rich, or the reverse?
- Which reform comes first?

The left column: Lesson 1 and Chapter 4. TFP of 0.094 for the ten poorest countries; since ideas are nonrival and mostly available worldwide, low TFP must come from how inputs are used, which the textbook links to property rights and the rule of law.

The evidence. Hall and Jones (1999, Quarterly Journal of Economics) do development accounting across countries and find that output per worker is closely related to "social infrastructure", the institutions and government policies that shape incentives. Acemoglu, Johnson and Robinson (2001, American Economic Review) use the mortality of early European settlers as a source of variation in institutions and find large effects of institutions on income today.

Contested. Glaeser, La Porta, Lopez-de-Silanes and Shleifer (2004, Journal of Economic Growth) argue that human capital comes first, and that institution measures partly reflect income. Albouy (2012, American Economic Review) questions the settler-mortality data. Nobody has a recipe; the textbook's question is still the right one: why are property rights weak where they are weak?

Ask the policy students: if you advised a development bank, would you fund schools, courts or roads first?

## Can growth keep the debt of aging societies in check?

[Pensions and health care will cost more as populations age. Can governments grow their way through, or must taxes rise or spending fall?]

$$b^* = \frac{(G-T)/Y}{g_Y - i}\qquad \text{if } g_Y > i$$

### What the model says
- Deficit 2% of GDP, $g_Y = 5\%$, $i = 3\%$: $b^* =$ [100%].
- If $i > g_Y$, no limit.

### What is debated
- How long will $i < g_Y$ last?
- Aging: larger deficits, slower growth.

For home: the formula behind the common mistake of this act. The equation: the debt-GDP ratio of the book chapter's Model overview (Chapter 18). Divide the debt equation B_(t+1) = (1 + i)B_t + G_t − T_t by nominal GDP; when nominal growth g_Y exceeds the interest rate i and the deficit is a constant share of GDP, the ratio settles at b*. The book chapter's Check 9 simulates 400 years with the slide's illustrative numbers and lands on b* = 1.000, 100 percent of GDP.

The research. Blanchard (2019, American Economic Review, "Public Debt and Low Interest Rates") argues that with interest rates below growth for most of U.S. history, debt has lower fiscal costs than often thought. Mauro and Zhou (2021, IMF Economic Review) find that r − g < 0 is common across countries and centuries, but can turn positive suddenly, just before debt crises. The Congressional Budget Office's long-term budget outlooks project rising U.S. debt, driven by health care, Social Security and interest costs.

The textbook's frame: either taxes rise substantially, or spending on retirement and especially health falls relative to trends. As people get richer, they want to spend more on health, so the health share of GDP will likely keep rising (Chapter 18, Fig. 8).

Ask the policy students: which would you choose, and who would bear the cost?

## "Macroeconomics failed: it missed 2008 and cannot say why poor countries are poor"

[A skeptic says: "Twenty chapters of models. But they missed the crisis of 2008, and they cannot explain why productivity is slow or why poor countries are poor."]

[Reply: the models say where we do not know, and what to measure. They show that the poor lack productivity more than capital. They link money to prices, and they say what lower inflation costs. To name what we do not know is how a science moves on.]

For Japan, the models did the same: they took three wrong or small reasons away, and left one good question.

Take the objection seriously: it is partly right. The textbook itself says the standard model explains the fall in activity once spreads rose in 2008, but not why the housing bubble formed or why banks became so leveraged. And TFP is, by construction, the part of income our inputs do not explain.

The reply: a model is a tool for organizing the data. Every number in the reply was recomputed in this book chapter from data the models told us to collect. Without development accounting we would not know that the poor-country gap is mostly TFP; without transition dynamics Japan's slowdown would look like failure, not arithmetic; without the Phillips curve we could not price a disinflation.

The textbook's closing thought, in our words: research and learning both live in confusion before understanding. The open questions of this act are the invitation.

Ask: which open question would you most like to see answered, and what data would you collect first?

## Two minutes about your country

[Notebook question 7 · to present after class · 5 minutes]

[Choose one country and one question about it. Answer the question with one model, one graph, and one number.]

1. **Choose.** Write the question first, for example: why is it poorer than the United States? Then write which model you will open, and why.
2. **Look.** Write the name in the first line, and run the cell. Then run only **one** of the three other cells: the one of your model.
3. **Prepare.** Write what the model explains, with its number, and what it leaves open.

Start it in class and let students finish at home. If there is time, three students present, two minutes each. The United States does not work in the second cell, because it is the other country of the comparison. The third cell has no money growth for Argentina, Canada, Taiwan, and countries of the euro such as Germany. The fourth cell does not work for Argentina and Taiwan.

This question has no answer in the slides. Every student brings a different one.

## Back to Japan: which model explains the fall from 85 to 65 percent?

- **Capital?** No. Its part rose from 1.04 to 1.30.
- **A recession?** No. Output was 0.3% below potential on average.
- **Money?** It explains the prices: inflation was only 0.7% a year.
- **Productivity?** Yes. Its part fell from 0.79 to [0.44]. We do not know why.
- **Aging?** Perhaps. With fewer people, the model of ideas gives slower growth.

[A model tells you where to look. The next answer is yours to find.]

Return to the number of the first slide and to the list on the board. Cross out one reason after another, and let students say which question of the notebook gives the evidence.

Capital and productivity: question 1. Each part compares Japan with the United States. A recession: question 3. Money: the table of Act I, with money growth of 2.1 percent and inflation of 0.7 percent from 1990 to 2025.

Aging: the population of Japan was 128.2 million in 2008, and 124.4 million in 2023 (Penn World Table). In the model of question 2, a plan with more people raises growth in the long run, so fewer people lower it. But a country also uses the ideas of the world, so this is a hypothesis and not a result. Aging also makes the debt of question 6 harder to carry.

What the class cannot explain yet: why the productivity of Japan grew so slowly. Fewer hours of work are a part of it. The rest is open, as for the poorest countries. A student who wants to continue starts here: which data would show if it is about ideas, about firms, or about age?

## What to remember from this book

- **Levels:** productivity explains most of the gap between rich and poor.
- **Growth:** ideas keep it going. A country far below its own steady state grows fast, and then slows down.
- **Money:** it sets inflation in the long run, and not output.
- **Short run:** inflation is sticky, so policy can move output for a few years.
- **Trust:** a central bank that people believe can lower inflation with a smaller slump.

Ask each student to write one sentence: what has macroeconomics learned, and what does it still not know? A good answer names one lesson and one open question, e.g. "Inflation is a monetary phenomenon in the long run, but we still don't know why TFP is so low in poor countries."

The book chapter's Model overview collects the twenty key results in one place, with links back to the chapter where each model was built.

##

Walk the three branches of the mind map in about a minute each: the long run (cyan), the short run (lavender), the frontier (green). Click the image to zoom in.

## Choose the question first, and then the model. The deepest questions are still open

[The end of the book]

This is the last chapter. Open any chapter again, change a parameter, and ask your own question. Every chapter of the book has live figures and parameters you can change; the data files are public and the code reads them from GitHub. The best way to keep learning macroeconomics is to pick a question from Act III and start measuring.

## Sources: data and figures

- **Fig. 1, income relative to the U.S.** Groningen Growth and Development Centre, [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023) ([doi:10.34894/INZBF2](https://doi.org/10.34894/INZBF2); Bolt and van Zanden 2024), `gdppc` in 2022 dollars. Inspired by the discussion in Chapter 21 of Jones (2024).
- **Fig. 2, the U.S. Phillips curve, and the 1980–85 disinflation.** BEA [`GDPC1`](https://fred.stlouisfed.org/series/GDPC1); CBO [`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT); BLS [`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL), via FRED. Inspired by the discussion in Chapter 21 of Jones (2024).
- **Development accounting.** [Penn World Table 11.0](https://doi.org/10.34894/FABVLR), with capital per person by perpetual inventory (the Chapter 4 files of the book). **Japan since 1991**, through the library pymacro102: Penn World Table 11.0; OECD, Economic Outlook (short-run output); IMF, World Economic Outlook, October 2026, and World Bank WDI (government debt).
- **Money and inflation.** World Bank WDI [`FM.LBL.BMNY.ZG`](https://data.worldbank.org/indicator/FM.LBL.BMNY.ZG) and [`FP.CPI.TOTL.ZG`](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG), gaps filled from the Global Inflation Database of the World Bank (Ha, Kose and Ohnsorge) (the Chapter 8 file of the book).
- **Productivity.** BLS, [Total factor productivity and related measures for major industries](https://www.bls.gov/productivity/tables/total-factor-productivity-major-sectors-historical.xlsx), release of March 19, 2026 (the Chapter 6 file of the book).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton. **Book chapter**, with the data, code, every figure and the twenty key results: [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 21](https://quarcs-lab.github.io/macro102-site/notebooks/ch21-parting-thoughts.html).

## Sources: research cited

- **Credibility and inflation targets.** Kydland, F. and E. Prescott (1977), "Rules Rather than Discretion: The Inconsistency of Optimal Plans", *Journal of Political Economy* 85(3); Bernanke, B., T. Laubach, F. Mishkin and A. Posen (1999), *Inflation Targeting: Lessons from the International Experience*, Princeton University Press; Ball, L. (1994), "What Determines the Sacrifice Ratio?", in N. G. Mankiw (ed.), *Monetary Policy*, University of Chicago Press; Ball, L. and N. Sheridan (2005), "Does Inflation Targeting Matter?", in B. Bernanke and M. Woodford (eds.), *The Inflation-Targeting Debate*, University of Chicago Press.
- **Potential output and the slowdown.** Orphanides, A. (2003), *Journal of Monetary Economics* 50(3); Gordon, R. J. (2016), *The Rise and Fall of American Growth*, Princeton University Press; Byrne, D., J. Fernald and M. Reinsdorf (2016), *Brookings Papers on Economic Activity*, Spring; Syverson, C. (2017), *Journal of Economic Perspectives* 31(2).
- **Institutions and TFP.** Hall, R. E. and C. I. Jones (1999), *Quarterly Journal of Economics* 114(1); Acemoglu, D., S. Johnson and J. Robinson (2001), *American Economic Review* 91(5); Glaeser, E., R. La Porta, F. Lopez-de-Silanes and A. Shleifer (2004), "Do Institutions Cause Growth?", *Journal of Economic Growth* 9(3); Albouy, D. (2012), *American Economic Review* 102(6).
- **Debt and aging.** Blanchard, O. (2019), "Public Debt and Low Interest Rates", *American Economic Review* 109(4); Mauro, P. and J. Zhou (2021), *IMF Economic Review* 69(1); Congressional Budget Office, [*The Long-Term Budget Outlook*](https://www.cbo.gov/topics/budget/long-term-budget-projections) (annual).

## Three questions that the book answers

1. China and India had about the same income in 1970. How many times the income of India did China have in 2022? (Your turn, Lesson 2)
2. Did the Phillips curve of the United States become flatter after 2000? (Your turn, Lesson 4)
3. U.S. productivity has grown slowly since 2003. Which earlier period was similar? (Your turn, Open questions)

[Read and run Chapter 21 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch21-parting-thoughts.html). Each exercise has a hint, and the data are ready.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions. This chapter has no numbered practice problems: each lesson has an exercise with the name "Your turn".
