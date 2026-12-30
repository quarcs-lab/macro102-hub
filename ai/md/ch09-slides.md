# Lecture slides: 9. An Introduction to the Short Run

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch09/

## In April 2020, the United States lost 13.6% of its jobs in a single month

[−13.6%]
[Change in U.S. payroll employment, April 2020]

[From February to April, 21.9 million jobs disappeared. What pushes an economy so far from its normal level, and what follows for prices and jobs?]

Ask the room: where were you in April 2020, and what happened to people who worked in restaurants, hotels, and shops? Collect two or three answers, and leave the question "Was this a recession like the others?" on the board. The class comes back to it before the end.

The number comes from Fig. 4 of the book chapter: the monthly percent change of nonfarm payroll employment was −13.57 percent in April 2020. The count of jobs: 152.29 million at the peak in February 2020, 130.43 million at the low point in April, so 21.87 million jobs lost.

The contrast: the four recessions from 1980 to 2001 cost between 1.3 and 2.8 million jobs each, and the Great Recession 8.7 million.

The long-run model explains where the economy is heading on average: capital, ideas, the natural rate of unemployment, money growth and long-run inflation. Keynes's famous complaint was that a theory of the calm sea after the storm is no help during the storm. This chapter starts the short run: the storms.

Chapter 10 returns to the pandemic in more detail.

## Today: three questions

- **How far is the economy from its normal level?** Potential output, short-run output, and the cycle in U.S. data.
- **What do booms and slumps do to inflation?** The Phillips curve, a boom that lasts, and the price of lower inflation.
- **What do slumps do to jobs, and what can policy do?** The law of Okun, and a policy that steers by a number nobody can see.

These are the three acts of the deck and the three branches of the mind map on the title slide.

Do not give the results yet. Students find most of them in the notebook: how long a slump lasts, what inflation does after a slump, and what a boom costs.

This chapter is a framework, not yet a full model. It lets policymakers choose short-run output directly. Chapters 11 to 13 explain how monetary and fiscal policy actually move output.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch09/ch09-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch09-an-introduction-to-the-short-run.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch09/ch09-class-notebook.ipynb", "sections": {"trend": ["Potential output and short-run output", "trend-and-cycle-potential-output-and-short-run-output"], "working": ["Working with the definitions", "working-with-the-definitions"], "wave": ["Economic fluctuations and short-run output", "fig.-1-economic-fluctuations-and-short-run-output"], "gdp": ["Real GDP in the United States, actual and potential", "fig.-2-u.s.-real-gdp-actual-and-potential"], "gap": ["Economic fluctuations in the United States", "fig.-3-u.s.-economic-fluctuations"], "vintages": ["The troughs in two data vintages", "key-numbers-the-troughs-in-two-data-vintages"], "agencies": ["Two agencies, two estimates", "key-numbers-two-agencies-two-estimates"], "cost": ["What does a recession cost?", "key-numbers-what-does-a-recession-cost"], "jobs": ["Changes in employment in the United States", "fig.-4-changes-in-u.s.-employment"], "inflation": ["Inflation in the United States", "fig.-5-inflation-in-the-united-states"], "phillips": ["The Phillips curve", "the-phillips-curve"], "solving": ["Solving the model", "solving-the-model"], "volcker": ["The Volcker disinflation", "how-the-short-run-model-works-the-volcker-disinflation"], "measure": ["Measuring the Phillips curve", "fig.-7-measuring-the-phillips-curve"], "boom": ["The Phillips curve and the booming economy", "fig.-9-the-phillips-curve-and-the-booming-economy"], "okun": ["The law of Okun", "okuns-law"], "law": ["Working with the law", "working-with-the-law"], "okundata": ["The law of Okun in the United States", "fig.-8-okuns-law-for-the-u.s.-economy"], "preview": ["A preview of the full short-run model", "a-preview-of-the-full-short-run-model"], "end": ["Concluding remarks", "concluding-remarks"]}};

# Measuring the cycle

[Act I]

## The long-run model sets the trend; the short-run model explains the swings

- **Potential output** $\bar{Y}_t$: what the economy can produce year after year (Chapters 3 to 8).
- It is not a ceiling. With overtime, output is above it for a while.
- **Shocks** push output $Y_t$ away from it: oil prices, financial panics, a pandemic.
- **The short run** is the time until output is back.

[A bar means: given from outside. The short-run model explains the distance.]

The short run lasts typically about two years. The first question of the notebook looks at a much longer case.

Two models with two jobs. The long-run model (Chapters 3 to 8) gives potential output and long-run inflation. The short-run model (Chapters 9 to 15) gives actual output and inflation, year by year.

The bars are the book's notation for exogenous variables. The short-run model takes the long-run model's answers as given and explains the deviations from them. The endogenous variables of the short run are actual output and actual inflation.

Long-run inflation has no time subscript: in the end it is a stable target chosen by policymakers (Chapter 13).

Firms can produce more than potential for a while: overtime shifts, deferred maintenance, extra temporary workers. They cannot do it for ever. Act II asks what this does to prices.

Ask: name a shock from the last five years. (The pandemic; the energy price surge of 2021–22; supply-chain disruptions; interest-rate hikes.)

## Short-run output is the percent gap between actual and potential output

$$\widetilde{Y}\!_t \equiv \frac{Y_t - \bar{Y}_t}{\bar{Y}_t} \;\approx\; \ln Y_t - \ln\bar{Y}_t$$

- **Boom:** $\widetilde{Y} > 0$. **Slump:** $\widetilde{Y} < 0$. At potential: $\widetilde{Y} = 0$.
- An example: potential output is 104.04, and output is 106.12. Then $\widetilde{Y} = +2\%$.
- Newspapers say **output gap**. It is the same number.

[In percent, a gap means the same thing in a small economy and in a large one.]

First the definition. Solved for actual output it says Y = Ȳ(1 + Ỹ): the trend times a cycle factor slightly above or below one.

The second form: take logs of Y = Ȳ(1 + Ỹ) and use ln(1 + x) ≈ x for small x. The approximation is very good for usual gaps: the book chapter's Check 2 gives an error of 0.02 points at ±2 percent, 0.13 at −5 percent and 0.54 at −10 percent. Agencies often report gaps in logs.

The example is year 2 of the baseline of the book. The baseline of every model figure: potential output starts at 100 and grows 2 percent a year; the gap follows a wave between +2 and −2 percent that repeats every 8 years. In year 6, the bottom of the slump: potential 112.62, actual 110.36, gap −2 percent.

Other names: the output gap, detrended output. In the United States, a committee of the National Bureau of Economic Research (NBER) dates recessions from many indicators, not only GDP. In the book, a recession begins when short-run output turns negative, and it is dated as over at the lowest point, while output is still below potential. The first question of the notebook uses such a date.

## Experiment: potential output grows faster

[Potential output grows by 2% a year, and output swings 2% above and below it. Now raise potential growth to 4% a year. What happens to the slump in a chart of output? And to short-run output $\widetilde{Y}$?]

Collect guesses before moving the slider. A common answer: faster growth makes the slump smaller, or makes it go away. Ask students to say which panel they mean: the level of output, or the gap.

Hint if needed: write the gap for the baseline. Y − Ȳ is Ȳ times 0.02 sin(2πt/8), and we divide by Ȳ.

## Faster trend growth hides the slump, but the gap does not change

[Model figure: potential output $\bar{Y}_0 = 100$ growing at $\bar{g}$, short-run output $\widetilde{Y}\!_t = 2\sin(2\pi t/8)$ percent. Adapted from Fig. 9.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: panel (a) draws actual output Y around potential output Ȳ over one 8-year cycle; the gray bars are the gaps Y − Ȳ at the top of the boom and the bottom of the slump. Panel (b) draws short-run output Ỹ in percent.

Do live:

0. Before you touch the slider, ask: potential output will grow by 4 percent and not 2. What happens to the slump on the left, and to the gap on the right?
1. Start at the baseline, 2 percent. Panel (b) looks like panel (a) without the trend: detrended output.
2. Move the slider to 4 percent. In panel (a) the slump nearly disappears: even at the bottom of the cycle, output keeps growing by more than 2 percent a year. Panel (b) does not move.
3. Move it to 0. Potential output is a constant 100, so the two panels show the same wave.

The next slide writes the same idea as an equation. The message carries to Fig. 2: with real GDP growing about 3 percent a year, the U.S. cycle is hard to see in a chart of levels.

## The trend drops out of the gap

| Potential growth $\bar{g}$ | $\widetilde{Y}$ in year 6 |
|------------------------|:------:|
| 0% a year | −2.00% |
| 2% a year | −2.00% |
| 4% a year | −2.00% |

- Dividing by $\bar{Y}_t$ cancels the growth factor $(1+\bar{g})^t$.
- Faster growth changes what we *see* in levels, not the cycle.
- In a slump, output can keep growing, only more slowly than potential.

[A slump is a statement about the gap, not about whether output is falling.]

The numbers are the book chapter's Check 1: short-run output in year 6 is −2.00 percent whatever the growth rate of potential output.

Comparative statics of the framework, from the book chapter's table: faster potential growth steepens the trend and raises actual growth one for one, but leaves Ỹ unchanged; bigger swings of the cycle change Ỹ but not the trend; a larger economy scales everything up and changes no percentage.

Bridge: growth in the data mixes the trend and the change in the gap.

## Actual growth is trend growth plus the change in the gap

$$g_{Y,t} \approx \bar{g} + \Delta\widetilde{Y}\!_t$$

- $g_Y$: growth of output. $\bar{g}$: growth of potential output. $\Delta$: change from the year before.
- To close a gap, output must grow *faster* than potential output.

| Year of the wave | $\widetilde{Y}$ | Growth of $Y$ |
|:----------------:|:------:|:------:|
| 2 | +2.00% | 2.6% |
| 5 | −1.41% | [0.6%] |
| 6 | −2.00% | 1.4% |
| 7 | −1.41% | 2.6% |

[We observe $g_Y$. We observe neither $\bar{g}$ nor the change in the gap.]

The table is the wave of the figure, with potential growth of 2 percent a year. Year 5: the gap falls from 0 to −1.41, so output grows by about 2 − 1.41 = 0.59 percent (0.56 exactly). Year 7: the gap rises from −2 to −1.41, so output grows by about 2.59 percent (2.61 exactly).

Write the log equation for year t and year t − 1 and subtract. The change in a log is approximately a growth rate, so actual growth is potential growth plus the change in the gap. The book chapter's Check 3 compares the exact growth rates with the approximation: they agree within 0.05 points.

Quarterly data: GDP growth is reported at annualized rates. A quarter with 1 percent growth is reported as 1.01⁴ − 1 = 4.06 percent.

The takeaway is the problem of the policymaker. Growth of 5 percent fits fast potential growth with a steady gap, or slow potential growth with a gap that widens. Growth alone cannot tell them apart. Potential output must be estimated: with a smooth trend, an average of surrounding quarters, or, like the Congressional Budget Office, a production function with labor and capital at sustainable levels. We return to this in Act III.

## U.S. real GDP since 1929

[Real GDP and official potential output since 1929. Can you see the recessions?]

Let students guess what the chart will show before the reveal. Ask them to name the biggest swings of the last century: the Great Depression and World War II are the usual answers.

Ask also: on a ratio scale, what does a straight line mean? (Constant growth: Chapter 3.)

## Growth dwarfs the cycle, except in the Depression and the war

[Data: BEA real GDP (`GDPCA`) and CBO potential GDP (`GDPPOT`), via FRED, in 2022 dollars; 1929–1948 potential is our own smooth trend; other countries: OECD *Economic Outlook* No. 119. Inspired by Fig. 9.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

The numbers for potential output come from the Congressional Budget Office (CBO), the budget office of the U.S. parliament. Ask before you point: where on this chart are the recessions since 1950?

How to read it: actual and potential real GDP, trillions of 2022 dollars, ratio scale. The buttons switch between the ratio and the linear scale; the menu picks another country (OECD data, at PPP, starting later).

Do live:

1. On the ratio scale: since about 1950 the two lines are almost on top of each other. The illusion of scale that Fig. 3 removes.
2. Hover over 1933 (output far below potential) and 1944 (far above).
3. Click "linear scale": everything before 1960 is squeezed near the bottom.
4. Choose Greece: after 2008 output fell far below potential, to 10.6 percent below in 2012, and the OECD now estimates that potential itself shrank. Choose Japan: potential output has grown by less than 1 percent a year since 1995.

Data caveat: nobody published potential output for 1929–1948, so the early gaps are our own smooth trend. The 1929 value, 25 percent above potential, is an artefact of where the trend starts, not a real boom.

## The Depression and the war were swings of a third of output

| United States | Gap or growth |
|:--------------------------------|:------:|
| 1933, the Depression | [−23.3%] |
| average of the 1930s | −11.4% |
| 1944, World War II | [+35.1%] |
| largest gap since 1950 (1982) | −6.2% |
| potential growth 1990–2007 | 3.0% a year |
| potential growth 2007–2019 | 1.8% a year |

[Since 1950, no slump has come close to the 1930s. The trend is an estimate too, and it is least reliable at the end of the data.]

All numbers are from the book chapter's Fig. 2 key numbers.

The Depression: output 23 percent below potential in 1933, on average 11 percent below over the decade. The war: output 35 percent above potential in 1944, as the economy ran overtime to produce armaments.

Potential growth slowed after the Great Recession: weak investment meant less capital in the production function of the CBO. Real GDP in 2022 was 26.06 trillion dollars.

The slower potential growth after 2007 matters for Act III: if potential grows more slowly than policymakers think, they will see a slump that is not there.

Ask the policy students: why would a recession lower potential output itself? (Less investment, so less capital; workers out of work for years lose skills; fewer new firms and ideas.)

## After the Great Recession

[Notebook question 1 · 3 minutes]

[In the United States, the Great Recession ended in June 2009. After that, GDP grew every year until 2019.]

1. **Predict.** In which year was output back at potential: 2010, 2013, or 2018?
2. **Test.** Run the cell. Follow the line after 2009 to the place where it crosses zero.
3. **Explain.** Output grew in all these years. Why did the gap close when it did, and not earlier or later?

[**Finished early?** Write 1979 in the place of 2005. How long was output below potential in the 1980s?]

Say what the date means: a recession is dated as over at the lowest point. The gray areas of the graph are recessions. Zero on the graph is output at potential.

The next slides give the answer. Collect predictions first.

## Output was back at potential only in 2018, eight years after the recession

- In June 2009 output stopped falling. It was [5%] below potential.
- To close the gap, output must grow *faster* than potential output. It grew only a little faster.
- So the gap was still 3.3% in 2010 and 2.3% in 2013. It closed early in [2018].

[A recession is dated as over at the lowest point. A slump is over when output is back at potential.]

Start with the predictions of the room. Most people say 2010, because the news said that the recession was over.

The numbers are quarterly, from the graph of the notebook (BEA and CBO, the data of Fig. 3). Second quarter of 2009: −4.98 percent. The averages of the four quarters are −3.34 percent in 2010 and −2.33 percent in 2013. Fourth quarter of 2017: −0.002, almost zero. First quarter of 2018: +0.30.

Potential output grew by 1.8 percent a year from 2007 to 2019. Use the equation of the growth slide: 5 points of gap in eight and a half years is about 0.6 points of extra growth a year.

The fast student with 1979: the gap opens in 1980 and closes in the last quarter of 1987, almost eight years.

This is the answer of the data of today. The second question of the notebook shows that the data of 2023 gave another one.

## An economy can grow and still be in a slump

[A slump is over as soon as GDP grows again.]

[U.S. output grew every year from 2010, and it was below potential until 2018. In our wave, output never falls: its slowest growth is [0.6%] a year. Yet it is below potential half of the time. A slump is a statement about the gap.]

The wave repeats every eight years: four years above potential, and four years below.

The popular rule "two quarters of falling GDP" is a news shorthand, not the definition economists use. The NBER dating committee looks at employment, income, sales and industrial production, and the book's definition is about the gap.

Why it matters for policy: an economy can be in a slump while its GDP sets a record every quarter. Act III asks what slow growth does to jobs.

## The spring of 2020, seen twice

[Notebook question 2 · 3 minutes]

[In 2023, the official data said that U.S. output in the spring of 2020 was 10.4 percent below potential.]

1. **Predict.** What do the data of today say about the same three months: the same number, a deeper slump, or a milder one?
2. **Test.** Run the cell. Compare the two lines in the spring of 2020, and then in the summer of 2022.
3. **Explain.** The spring of 2020 is over. How can its number still change?

[**Finished early?** Read only the line of 2023. In which year was output back at potential after the Great Recession?]

Hint for a quiet room: the gap needs two numbers, output and potential output. Which of the two can we see?

The next slides give the answer. Collect predictions first.

## The spring of 2020 looks milder today, because the data were revised

| Lowest gap in the recession of | Data of 2023 | Data of 2026 |
|:--------------------|:------:|:------:|
| 1981–82 | −7.9% | −7.3% |
| 1990–91 | −3.6% | −2.2% |
| 2007–09 | −5.5% | −5.0% |
| 2020 | [−10.4%] | [−8.8%] |

- GDP is revised, and potential output is only an estimate.
- The summer of 2022 was a small slump in the data of 2023, [−0.7%]. Today it is a small boom, [+0.8%].

[A **vintage** is the data as published at one date. Name the vintage of your output gap.]

A vintage is the data as they were published at one date. Nothing about 2020 changed: we only know more now.

The summer of 2022 is the third quarter: −0.71 percent in the data of 2023, and +0.82 percent today. The fast student with the line of 2023: before the pandemic it never reaches zero. The closest quarter is the third one of 2019, −0.02 percent. So the answer to question 1, 2018, is itself an answer of the data of today.

Both columns are calculated in the book chapter: the lowest Ỹ from the start of each recession to one year after its end. The recessions that are not in the table: 1973, −4.75 in the data of 2023 and −4.72 today; 2001, −2.56 and −2.17. 92.9 percent of the quarters since 1970 lie between −4 and +4 percent.

Why the numbers move: the Bureau of Economic Analysis revises real GDP as more complete data arrive, and the CBO re-estimates potential output. Potential output is never observed, so every new estimate moves the gap.

This sets up the misconception and the policy slide of Act III.

## Short-run output falls sharply in every recession

[Data: BEA real GDP (`GDPC1`) and CBO potential GDP (`GDPPOT`), via FRED, today's data and the 2023 vintage from ALFRED; NBER recession dates; other countries: OECD output gap. Inspired by Fig. 9.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same two lines as in question 2, for all recessions since 1970, and with other countries.

How to read it: short-run output Ỹ in percent, quarterly since 1970, with the NBER recessions shaded. Two lines: today's data and the data as published in 2023, when the textbook was written.

Do live:

1. Every recession begins near a peak of Ỹ and ends close to its trough. Hover over the troughs of 1982, 2009 and the second quarter of 2020.
2. Compare the two vintages in 2020: −8.8 percent today, −10.4 percent in the 2023 data. Click a line in the legend to hide it.
3. Click Latvia and Estonia in the legend: 18 and 14 percent above potential in 2007, then 12 and 11 percent below in 2009–10. Click Greece: a slump that lasted a decade.

Data caveat: the other countries' points are annual OECD estimates drawn at mid-year; the shaded bands are U.S. recessions only.

## A long slump costs a fifth of the output of one year

| Slump | Years below potential | Lowest gap | Lost output, percent of one year |
|:----------|:---------------:|:----------:|:--------------------:|
| 1980–87 | 7.7 | −7.3% | [17.2] |
| 2001–04 | 3.2 | −2.2% | 4.1 |
| 2008–18 | 9.5 | −5.0% | [21.3] |
| 2020–21 | 1.2 | [−8.8%] | 3.4 |

Add up the missing output, quarter by quarter, until output is back at potential.

[A deep slump that ends soon costs little. A mild slump that lasts almost ten years costs a lot.]

Read the last two rows. The slump of 2020 was the deepest and the shortest.

The unit: 21.3 means that the United States lost, over ten years, about a fifth of what it can produce in one year. The slumps that are not in the table: 1974 to 1977 lost 7.8, and 1990 to 1994 lost 4.6.

How the book chapter counts: each time Ỹ turns negative it starts adding −Ỹ/4 percent of a year's GDP, until output is back at potential. The milder slumps around 1970, 1990–91, 2001 and 2020 cost between about 1.5 and 5 percent of a year's GDP; the 1974–75 slump about 8 percent.

In dollars: a slump that costs 6 percent of the GDP of 2022 is 1.56 trillion dollars, 4,738 per person (330 million people), or 18,953 for a family of four.

Note the 2020 row: the deepest gap of the period, but short, so a small total cost. The 2008 slump was less deep but lasted almost ten years.

## Ending the business cycle would not save the cost of a recession

[If policy could abolish booms and busts, we would gain the output lost in every recession.]

[In our wave, the slump years cost [4.83%] of the potential output of one year, but the boom years add 4.83%. Over a whole cycle the gaps sum to zero. Without the cycle, the booms are gone too.]

The numbers are the book chapter's Check 4: the gaps of years 5 to 7 add up to −4.83 percent; the whole cycle (years 1 to 8) sums to 0.00.

The real gain from stability is smaller than the cost of a recession, but not zero. In the data, booms and slumps are not symmetric: long slumps like 1980–87 and 2008–18 cost far more than the booms that preceded them. And the losses fall on the people who lose their jobs, while the gains of a boom are spread thinly.

For the policy students: the case for stabilization policy rests on that asymmetry and on who bears the losses, not on recovering the whole output lost in recessions.

## Changes in U.S. employment

[Each bar will be one month since 1980: the percent change in the number of U.S. jobs. How many jobs does a typical recession destroy, and how does 2020 compare?]

Give the textbook's reasoning as a hint if needed: a typical recession raises unemployment by 1 or 2 points; with a labor force of about 160 million, that is 1.6 to 3.2 million jobs.

## Most months add jobs; 2008–09 and April 2020 stand out

[Data: BLS nonfarm payroll employment (`PAYEMS`), via FRED, monthly percent change; other countries: OECD *Economic Outlook* No. 119, total employment, quarterly. Inspired by Fig. 9.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

This is the figure of the first slide. Ask: which recession is short and deep, and which one is long?

How to read it: the monthly percent change in U.S. payroll employment since 1980. The buttons switch between the full range and a zoom on normal months; the menu picks another country (quarterly household-survey data, so not directly comparable with the monthly U.S. bars).

Do live:

1. Full range: April 2020 dwarfs everything, −13.6 percent in one month. Then the rebound: +2.0 and +3.5 percent in May and June.
2. Click "zoom on normal months": now the small negative bars of the early 1980s, 1990–91 and 2001 appear, and the long run of negative months in 2008–09.
3. Leave the menu with the other countries closed: question 7 of the notebook uses it.

Jobs lost: 8.69 million after December 2007, over almost two years, and 21.87 million after February 2020, in two months. The four recessions from 1980 to 2001 cost 1.3 to 2.8 million each.

## Recessions cost millions of jobs, and 2020 cost more than any other

| Recession starts | Jobs lost (millions) |
|:--------------------|:------:|
| 1980-01 | 1.28 |
| 1981-07 | 2.83 |
| 1990-07 | 1.56 |
| 2001-03 | 2.60 |
| 2007-12 | [8.69] |
| 2020-02 | [21.87] |

A typical recession raises unemployment by 1 or 2 points. With 160 million workers, this is 1.6 to 3.2 million jobs.

[The last two recessions broke this rule: 2008 was long, and 2020 was sudden.]

The table is the book chapter's count from the peak month to the lowest employment up to two years later.

The Great Recession's losses built up month after month for almost two years; the Covid-19 losses came in two months and were half recovered within a year.

Since 2023 monthly job gains have been small, about 0.13 percent a month in 2023 and close to zero in 2025, with a few negative months in 2025–26. Ask: does that mean a recession? (Not by itself. Slower labor-force growth lowers the normal pace of job gains: the growth of potential matters, as on the growth slide.)

## Inflation after a deep slump

[Notebook question 3 · 3 minutes]

[In 1980, prices in the United States rose by 13.5 percent. In 1982, output was 6.2 percent below potential.]

1. **Predict.** What was inflation in 1983: 15, 9, or 3 percent?
2. **Test.** Run the cell. Read the numbers of 1980 and of 1983.
3. **Explain.** In 1982, many firms had empty factories and few customers. What does such a firm do with its prices?

[**Finished early?** Write 1988 and 1994 in the place of the two years. What did inflation do after the recession of 1990?]

Some students say that a bad time brings high prices, and others say that weak demand slows them. Let both sides speak before the test.

The next slides give the answer. Collect predictions first.

## Inflation peaks near the start of a recession and then falls

[Data: BLS CPI for All Urban Consumers (`CPIAUCSL`), via FRED, annual and 12-month inflation; NBER recession dates; other countries: World Bank WDI and Global Inflation Database. Inspired by Fig. 9.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Start with the answer to the question: 3.16 percent in 1983, down from 13.5 percent in 1980. Then ask: was this one case, or a pattern?

Finished early: inflation was 5.4 percent in 1990, and it fell to 3.0 percent in 1992 and to 2.6 percent in 1994.

How to read it: annual CPI inflation (points) and the monthly 12-month rate (thin line), with U.S. recessions shaded. The menu picks a group of countries; a click on a name in the legend adds it.

Do live:

1. The peaks of 1970, 1974, 1980 and 1990 sit at or just before a shaded band, and inflation falls during and after it.
2. Hover: the highest annual rate is 13.5 percent in 1980, the lowest −0.3 percent in 2009.
3. The 2020 recession lasted two months, so the annual points barely notice it, but the monthly line dips in spring 2020. Then the surge of 2021–22.
4. Add Japan, Germany and the United Kingdom: Japan peaked at 23.2 percent in 1974, the United Kingdom at 24.2 percent in 1975, Germany at only 7.0 percent in 1973.

Data caveat: October 2025 has no CPI, because prices could not be collected during the federal government shutdown, so the monthly line has a small gap there.

## Inflation falls in a recession: from 13.5% in 1980 to 3.2% in 1983

| Recession of | Highest inflation in it | Year after it ends |
|:--------------------|:------:|:------:|
| 1973–75 | 11.0% | 5.8% |
| 1981–82 | 10.4% | [3.2%] |
| 2007–09 | 3.8% | 1.6% |
| 2020 | 1.3% | [4.7%] |

- Firms with few customers raise their prices more slowly.
- 2020: from 2.3% in February to 0.3% in April. The rise came later.

[A slump slows inflation. This fact is the heart of the short-run model.]

The table has annual inflation of consumer prices, from Fig. 5 of the book chapter. The recessions that are not in it: 1960, 1.49 to 1.18; 1969, 5.88 to 4.23; 1980, 13.50 to 10.38; 1990, 5.42 to 3.04; 2001, 2.82 to 1.60. The numbers of February and April 2020 compare each month with the same month one year before.

In every recession before 2020, inflation in the year after the recession ended was lower than at its start. The Covid-19 recession lasted only two months, February to April 2020, and the monthly data show the same fall; the 2021–22 surge came after it.

The row of 1981 is the disinflation under Paul Volcker, the chair of the central bank of the United States (the Federal Reserve, or Fed): inflation of 11 to 13 percent in 1979–80 fell to about 3 percent by 1983. Act II explains it.

Bridge: why would a slump slow inflation? That is the Phillips curve.

# The Phillips curve

[Act II]

## The short-run model rests on three premises

1. **Shocks never stop.** Something always pushes output away from potential.
2. **Policy can move output for a while.** In this chapter, policymakers simply *choose* $\widetilde{Y}\!_t$.
3. **Output and inflation are linked.** A hot economy speeds up inflation, and a cold one slows it down.

[If policy can raise output, why not keep it high for ever?]

These are the three premises of the short-run model in our words.

Premise 2 is a shortcut for this chapter only. Chapter 11 shows how the real interest rate moves spending (the IS curve), and Chapter 12 how the central bank sets the real interest rate (the MP curve).

Premise 3 is the Phillips curve, the subject of this act. The question in the takeaway is the one the textbook poses: a government that can raise output would want to keep it as high as possible, unless doing so has a cost. Leave the question open: question 4 of the notebook answers it.

## The Phillips curve: a hot economy speeds up inflation

$$\Delta\pi_t \equiv \pi_t - \pi_{t-1} = \bar{\nu}\,\widetilde{Y}\!_t$$

- $\pi_t$ is inflation, and $\Delta\pi_t$ is its change from the year before.
- $\bar{\nu}$ (nu) is the slope: the points that one percent of extra output adds. In the United States, it is about [1/3].
- **Boom:** workers do overtime, and goods are scarce. Firms raise prices faster than usual.
- **Slump:** machines stand still. Firms hold back to win customers.

The textbook's image is the hot holiday toy: its maker runs overtime and the toy is scarce, so its price rises faster than usual. In a boom, it is as if every firm made the hot toy and every month were December.

Read the left side slowly: it is a change. Do not say yet what a boom of several years does. Question 4 of the notebook asks for it.

A full version in Chapter 12 adds a term for price shocks, such as oil. Ask: what would a jump in oil prices do to this line? (Shift it up: inflation rises even at potential.)

## A boom for five years

[Notebook question 4 · 4 minutes]

[Inflation in Islandia is 2 percent, and output is at potential. Then the government holds output 3 percent above potential for five years. The slope of the Phillips curve is 1/3.]

1. **Predict.** What is inflation in year 5: 3, 7, or 17 percent? And in year 10, long after the boom?
2. **Test.** Move the slider **Y_tilde** from 0 to 3.
3. **Explain.** The boom is over after year 5. What does inflation do then, and why?

[**Finished early?** Firms react more to the boom: move **nu** to 0.66. What is inflation in year 5 now?]

The most common wrong answer is 3 percent: students read the curve as a rule for the level of inflation. The sentence above the graph asks another question at the start. Tell the room to go straight to the slider.

The next slides give the answer. Collect predictions first.

## Each year of the boom adds one point: inflation goes from 2% to 7%, and stays there

| Year | 0 | 1 | 2 | 3 | 5 | 10 |
|:----------------------|:---:|:---:|:---:|:---:|:---:|:---:|
| Short-run output | 0 | +3% | +3% | +3% | +3% | 0 |
| Change of inflation | 0 | +1 | +1 | +1 | +1 | 0 |
| Inflation | 2% | 3% | 4% | 5% | [7%] | [7%] |

- The curve is about the *change* of inflation, not about its level.
- After the boom the change is zero. So inflation stays where it is.

[Inflation is the sum of all past booms and slumps.]

Start with the predictions of the room. Three percent is the answer of a rule for the level of inflation. Seven percent is the answer of this curve: 3 percent times 1/3 is one point, five times.

Seventeen percent is the answer with a slope of 1, the example of Fig. 9 of the book chapter: 2, 5, 8, 11, 14, 17. With the slope 0.33 of the chapter, the numbers are 2.99, 3.98, and 4.97 percent in the first three years.

A flatter curve slows the climb, and it does not stop it. The fast student with 0.66 gets 2 + 5 × 0.66 × 3 = 11.9 percent.

Only output at potential keeps inflation steady, at any level: 2 percent, 7 percent, or 10 percent.

## A boom held in place raises inflation every year, without end

[Model figure: $\pi_t = \pi_{t-1} + \bar{\nu}\widetilde{Y}$ with $\widetilde{Y} = +3\%$ and $\pi_0 = \bar{\pi} = 2\%$. Adapted from Fig. 9.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612), the worked answer to Exercise 3; the simulated path is our own addition.]

For home: the same boom with a slider for the slope. It begins at a slope of 1, three times the slope of question 4.

How to read it: panel (a) is the Phillips curve with the economy at potential and in the boom (two black dots). Panel (b) is the inflation path the boom produces, year by year, against long-run inflation π̄ (dashed).

Do live:

1. At ν̄ = 1: inflation goes 2 → 5 → 8 → 11 percent in three years. The title shows the path.
2. Move the slope to 0.33, the U.S. value: 2 → 2.99 → 3.98 → 4.97 percent. Slower, but the line in panel (b) still climbs without end.
3. Move to 1.5: 2 → 6.5 → 11 → 15.5 percent.

The dot in panel (a) does not move once the boom is in place: the same Δπ every year, so inflation climbs in a straight line.

## Running the economy hot cannot last

[If policymakers keep the economy a little above potential, they get more output and jobs for good, at the price of slightly higher inflation.]

[Output 3% above potential adds one point of inflation *every* year. The price is not a higher rate of inflation. It is a rate that [rises every year], and it does not come back by itself.]

The myth is the old reading of the Phillips curve as a menu of inflation levels and unemployment rates: choose a little more inflation and get a little less unemployment, for ever. The curve of this chapter is in the change of inflation, so there is no such menu.

Running hot for a while can make sense: after a deep slump, or when policymakers are unsure where potential output is. Running hot for ever cannot.

A slide for home asks why governments tried this in the 1970s.

## Above potential inflation rises; below it falls; only at potential is it steady

[Model figure: the Phillips curve $\Delta\pi = \bar{\nu}\widetilde{Y}$ with $\bar{\nu} = 0.33$. Adapted from Fig. 9.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: short-run output Ỹ across, the change in inflation Δπ up. The black dot is the economy at the short-run output on the slider. The title computes the change.

Do live:

1. At Ỹ = 0 the dot sits at the origin: inflation is steady.
2. Move to +2: Δπ = +0.66 points, inflation rises.
3. Move to −3: Δπ = −0.99 points, inflation falls.

The line always goes through the origin: only output at potential keeps inflation steady.

## The sign of the gap decides the direction of inflation

| Short-run output | Change in inflation | Inflation |
|:--------------------|:------:|:------:|
| boom, $\widetilde{Y} > 0$ | $\bar{\nu}\widetilde{Y} > 0$ | rising |
| at potential, $\widetilde{Y} = 0$ | 0 | steady, at any level |
| slump, $\widetilde{Y} < 0$ | $\bar{\nu}\widetilde{Y} < 0$ | falling |

- A **steeper curve** (higher $\bar{\nu}$) turns the line around the origin.
- A **price shock** shifts the whole line up.
- Long-run inflation $\bar{\pi}$ does **not** move the line.

The table is the book chapter's "What the model predicts". The slope is the effect of one more percent of short-run output on the change in inflation; both are in percent, so it plays the role of an elasticity.

Comparative statics are the habit of the book: which line moves, and in which direction. Here: the slope parameter rotates the line, a price shock shifts it, and long-run inflation leaves it in place because the curve is about changes.

## Solved forward, inflation is a running total of past gaps

$$\pi_t = \pi_0 + \bar{\nu}\sum_{s=1}^{t}\widetilde{Y}\!_s$$

- When a boom ends, inflation stays higher.
- It peaks where the gap crosses zero from above: at the **start of a recession**.

| Year of the wave | $\widetilde{Y}$ | Inflation |
|---------------|:------:|:------:|
| 1 | +1.41% | 2.47% |
| 2 | +2.00% | 3.13% |
| 3 | +1.41% | [3.59%] |
| 4 | 0.00% | [3.59%] |
| 5 | −1.41% | 3.13% |
| 7 | −1.41% | 2.00% |

[The chart of inflation has the same pattern: a peak at the start of each recession, and a fall during it.]

Add π_{t−1} to both sides of the Phillips curve: π_t = π_{t−1} + ν̄Ỹ_t, a difference equation. Apply it year after year from π_0 and the gaps pile up in a sum. The book chapter's Check 4 computes inflation both year by year and with the running-total formula: they agree to three decimals.

Inflation is steady when, and only when, Ỹ = 0. That is why the Phillips curve does not pin down the level of long-run inflation.

In the baseline cycle, inflation rises in years 1 to 3, stays at 3.59 percent in year 4 where the gap is zero, and falls back to 2 percent by year 7, because the gaps of a full cycle add up to zero.

## A fast plan and a slow plan

[Notebook question 5 · 4 minutes]

[Inflation in Islandia is 6 percent, and the central bank wants 4 percent. Plan A: output 6 percent below potential for one year. Plan B: only 2 percent, but longer.]

1. **Predict.** How many years does plan B need: 2, 3, or 5? Which plan loses more output?
2. **Test.** Move **Y_tilde** to −6. Then move it to −2, and **years** until inflation is 4 percent.
3. **Explain.** The sentence above the graph adds up the lost output. What decides its size?

[**Finished early?** Move **nu** to 0.66, and **years** to 1. Which slump is enough?]

Give the unit first: one percent of the potential output of one year. Two years at 3 percent below potential lose 6 percent of the output of one year. The sentence above the graph asks another question until the first slider moves.

The next slides give the answer. Collect predictions first.

## Two points less inflation cost 6 percent of the output of one year, in four steps

| Step | Reason |
|:----------------------------------------------|:------------------------------------------------------|
| $\pi_1 = \pi_0 + \bar{\nu}\,\widetilde{Y}\!_1$ | the Phillips curve for the first year |
| $\pi_T = \pi_0 + \bar{\nu}\,(\widetilde{Y}\!_1 + \dots + \widetilde{Y}\!_T)$ | the same for each year, up to year $T$ |
| $\widetilde{Y}\!_1 + \dots + \widetilde{Y}\!_T = \dfrac{\pi_T - \pi_0}{\bar{\nu}}$ | solved for the sum of the gaps |
| $\dfrac{4 - 6}{1/3} = -6$ | one year of $-6$, or three years of $-2$ |

[Policy chooses how to spread the pain over time, not how much pain there is.]

Compare with the predictions of the room. Many say that the slow plan is cheaper, because it hurts less each year. In this model both plans lose the same: 6 percent of the output of one year.

Write the first line on the board, and let students write the second year: put π_1 into the equation for π_2. The gaps pile up in a sum.

The word for the exam: the sacrifice ratio is 1/ν̄, the output that one point of inflation costs. Here it is 3.

The fast student: with a slope of 0.66 the bill is 2/0.66 = 3 percent, so one year at −3 is enough.

What the model leaves out is the next policy slide: if people believe the central bank, inflation may fall at a lower price.

## Lowering inflation takes a slump whose total size the slope fixes

$$\text{sacrifice ratio} = \frac{1}{\bar{\nu}}$$

| From 2% to 1%, with $\bar{\nu} = 0.33$ | Inflation ends at |
|:-----------------------------------------|:------:|
| one year at $\widetilde{Y} = -3.03\%$ | 1.00% |
| three years at $\widetilde{Y} = -1.01\%$ | 1.00% |

[In jobs: the same fall of inflation costs about 1.52 points of extra unemployment for one year.]

[A flat curve makes low inflation expensive. This is why its slope matters so much for a central bank.]

For home: the numbers of the book chapter, for one point of inflation. The sacrifice ratio is the last step of the slide with the four steps.

The book chapter's Check 5 runs both paths: one sharp year or three mild years both end at exactly 1.00 percent. A cold turkey disinflation and a gradual one cost the same total output in this model.

The Okun number previews Act III: half a point of unemployment per percent of output, so ½ × 3.03 ≈ 1.52 point-years.

A steeper curve makes disinflation cheaper; a flat curve makes it very expensive. That is why the slope matters so much for central banks, and why its measurement matters.

## Measuring the Phillips curve

[Each point will be one U.S. year since 1961: short-run output across, the change in inflation up. Guess the slope of the best line through the cloud. Will the points sit close to it?]

Ask students to write a number. The textbook's answer is "about 1/3". Ask also how tight they expect the cloud to be, and which years they expect far from the line. (Good guesses: the oil shocks of the 1970s and 2021–22.)

## U.S. years slope up, with a slope close to 1/3

[Data: BEA real GDP (`GDPC1`), CBO potential GDP (`GDPPOT`) and BLS CPI (`CPIAUCSL`), via FRED; other countries: OECD output gap and World Bank CPI inflation. Inspired by Fig. 9.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: each point is one year of the United States. Where should a year with a boom be? Will the points sit close to a line?

The squared misses in the title measure how badly the line fits.

How to read it: one point per year since 1961, annual average Ỹ across and the change in CPI inflation up. The line is the model Δπ = ν̄Ỹ with the slope on the slider; the title adds up the squared misses, the squared vertical distances from the points to the line. The 2023–2025 points have their own color.

Do live:

1. Move the slider from 0 to 1. The squared misses are smallest near 0.33 to 0.40; the OLS slope is 0.35.
2. Hover over the points far from the line: 1974 and 1979 (oil shocks), 2021–22 (the inflation surge). Shocks move inflation too.
3. Look at 2023–2025: inflation fell while output was above potential, the opposite of the curve.
4. Click countries in the legend: Germany 0.42, Japan 0.20, France 0.16; Mexico is negative (−0.90), because in 1995 a currency crisis pushed output 6 percent below potential and raised inflation by 28 points.

## The slope is about 0.35, and shocks scatter the points around it

| Slope of the model, $\bar{\nu}$ | 0 | 0.25 | 0.33 | 0.50 | 1.00 |
|:----------------|:---:|:---:|:---:|:---:|:---:|
| Squared misses | 199.7 | 166.4 | [163.6] | 170.4 | 290.7 |

- The best line is $\Delta\pi = 0.10 + 0.35\,\widetilde{Y}$ (1961–2025).
- Even this line misses a lot. Output is not the only thing that moves inflation.
- Revisions move points too: 2020 was at −4.78% in the data of 2023, and it is at −3.28% today.

[The Phillips curve gets the direction right. Price shocks push many years far off the line.]

The squared misses come from the slider of the live figure; the OLS fit from the book chapter's np.polyfit.

The drop in squared misses from ν̄ = 0 to the best slope is modest, from 199.7 to 163.6. Most of the variation in the change of inflation is not explained by the output gap alone. Chapter 12 adds price shocks to the curve, which is where most of the remaining variation lives.

With today's data, 2021–22 moved from slightly below potential (−0.86, −0.67 in the 2023 data) to about 1 percent above it (0.81, 0.92). Data revisions can move a point across the vertical axis.

Hold the 2023–25 puzzle for the Devil's advocate at the end.

## Should a central bank cause a recession to end high inflation?

[In 1979, U.S. inflation was 11.25%. The central bank, led by Paul Volcker, raised interest rates sharply. In 1983, inflation was 3.2%. Was the slump worth it?]

### What the model says
- Lower inflation *requires* a slump.
- The slump of 1980–87 cost 17.2% of the output of one year.

### What is debated
- **Trust:** if people believe the bank, is the slump smaller?
- **Speed:** fast or slow?
- **Who pays:** those who lose their jobs.

The model has the right direction in 1981 to 1983, and inflation fell even faster than it predicts. The numbers of the book chapter. Predicted changes in inflation with ν̄ = 0.33 against the data: 1981, Ỹ −1.82, predicted −0.60, actual −3.12; 1982, Ỹ −6.22, predicted −2.05, actual −4.22; 1983, Ỹ −4.80, predicted −1.58, actual −3.00. Inflation 11.25 percent in 1979, 13.50 in 1980, 3.16 in 1983. Lost output of the slump from 1980 to 1987: 17.2 percent of a year's GDP.

Left column: the model's prediction is a smaller fall than happened, a sign that something else was moving inflation down too, such as falling oil prices and expectations.

Right column, the research. Sargent (1982, in Hall, ed., Inflation: Causes and Effects) argues that the great hyperinflations ended quickly and cheaply because the policy change was credible. Ball (1994, in Mankiw, ed., Monetary Policy, University of Chicago Press) measures sacrifice ratios across disinflations in OECD countries and finds that fast disinflations had smaller ratios. Goodfriend and King (2005, Journal of Monetary Economics) call the Volcker episode an "incredible" disinflation: the Fed was not believed at first, which made the slump deep. These are contested findings; the simple Phillips curve of this chapter has no role for credibility, which Chapter 12 adds through expected inflation.

Ask the policy students: if you could promise a smaller slump by being believed, how would you make a central bank believable?

## Can policy buy lasting low unemployment with a little inflation?

[One reading of the 1970s: policy held output above potential year after year, because inflation looked cheap, or the trade-off looked permanent. What should a government that wants more jobs learn from that?]

### The lesson of the model
- A lasting boom raises inflation every year.
- It then takes a slump to undo it.
- The boom is borrowed, not bought.

### Why it was hard to see
- Estimates of potential output were too high.
- Oil shocks raised inflation too.
- Once people expect inflation, the trade-off is gone.

The model lesson is Fig. 9.

Right column, the research. Friedman (1968, American Economic Review) and Phelps (1967, Economica) argued, before the 1970s, that no permanent trade-off between inflation and unemployment exists once expectations adjust: the natural-rate hypothesis. Orphanides (2003, Journal of Monetary Economics) uses the Fed's real-time data and argues that 1970s policy looked reasonable given the output gaps believed at the time, which later turned out to be far too negative. Romer and Romer (2002, Federal Reserve Bank of Kansas City, Jackson Hole symposium) argue instead that policymakers' beliefs about the economy, including an optimistic view of the natural rate of unemployment, drove the policy. The weight of each explanation is debated.

The slide adds no numbers beyond the book's: the oil shocks show up in Figs. 5 and 7.

Ask: today's version of the question is "running the economy hot" after a deep slump to pull people back into work. When is that a good idea? (When output is clearly below potential; the risk is that potential is lower than thought.)

# The law of Okun and policy

[Act III]

## The law of Okun: each percent of lost output adds half a point of unemployment

$$u_t - \bar{u} = -\tfrac{1}{2}\,\widetilde{Y}\!_t$$

| Short-run output $\widetilde{Y}$ | +2% | 0 | −2% | −4% |
|:------------------------------------------|:------:|:------:|:------:|:------:|
| Unemployment above its natural rate, points | −1 | 0 | [+1] | +2 |

- $u$ is the unemployment rate. $\bar{u}$ is its **natural rate** (Chapter 7), the rate at potential output.
- Why only half? Firms also cut hours, and they keep some workers for later.

In the book and on the title slide this is called Okun's law: a rule of thumb fitted to U.S. data, named after Arthur Okun. It lets us work with output alone, and translate to unemployment whenever we need to.

Going backwards: multiply by −2. Output 2 percent below potential means unemployment 1 point above the natural rate; unemployment 1 point below the natural rate signals output 2 percent above potential.

Why less than one-for-one: labor hoarding (firms keep workers they will need later), shorter hours, and discouraged workers who leave the labor force and so are not counted as unemployed. Japan has a very small slope: a click on its name in the next figure of the law shows it.

## Output grows, but slowly

[Notebook question 6 · 3 minutes]

[In Islandia, potential output grows by 2 percent a year. This year, output grows by only 1 percent.]

1. **Predict.** Does unemployment fall, stay the same, or rise? By how many points?
2. **Test.** Move the slider **g** from 2 to 1.
3. **Explain.** Firms sell more than last year. What does this mean for the number of workers that they need?

[**Finished early?** In another country, potential output grows by only 0.5 percent: move **g_bar** to 0.5, and keep **g** at 1. What happens to unemployment there?]

Hint: potential output grows because workers become more productive and because there are more of them. The sentence above the graph asks for the growth rate that keeps unemployment constant. It is a good next question for the room.

The next slides give the answer. Collect predictions first.

## Unemployment rises whenever output grows more slowly than potential

$$\Delta u_t \approx -\tfrac{1}{2}\left(g_{Y,t} - \bar{g}\right)$$

| Growth of output, with $\bar{g} = 2\%$ | 3% | 2% | 1% | −1% |
|:------------------------------------------|:------:|:------:|:------:|:------:|
| Change of unemployment, points | −0.5 | 0 | [+0.5] | +1.5 |

- With 2% more output for each worker, 2% growth needs no new workers. With 1% growth, firms need fewer.

[Growth below potential growth, not negative growth, is what raises unemployment.]

Compare with the predictions of the room. Many say that growth always lowers unemployment.

Where the equation comes from: write the law of Okun for two years and subtract. The natural rate cancels. Then replace the change of the gap by g_Y − ḡ, from the growth slide of Act I.

The bullet is the simplest case, in which potential output grows only because workers become more productive. When the number of workers grows too, growth must also give work to the new ones. That is the same condition: g_Y = ḡ.

The book chapter checks it with its wave, from year 4 to year 5: output grows by 0.56 percent, and unemployment rises by 0.71 points from the levels and by 0.72 from the growth form.

The fast student: with potential growth of 0.5 percent and output growth of 1 percent, unemployment falls by a quarter of a point. The same growth is bad news in one country and good news in another.

## Each point of unemployment above the natural rate lowers inflation by 0.66 points a year

$$\Delta\pi_t = -2\bar{\nu}\,(u_t - \bar{u})$$

- This is the Phillips curve in terms of unemployment.
- With $\bar{\nu} = 0.33$, one point of unemployment above the natural rate for one year lowers inflation by [0.66 points].

For home. Put Ỹ = −2(u − ū) from the law of Okun into the Phillips curve. This is the form in which the trade-off was first found in the data, with unemployment on the horizontal axis: the history is in Chapter 12.

## The law of Okun in U.S. data

[Each point is one U.S. year since 1960: short-run output across, and unemployment minus its natural rate up. How tight is this cloud, compared with the Phillips curve? Which year is furthest from the line?]

Ask students to compare with the loose Phillips cloud they just saw, and to name a year that might break the rule. (2020 is the usual guess, rightly.)

## Output and unemployment move together tightly

[Data: BEA real GDP (`GDPC1`), CBO potential GDP (`GDPPOT`) and natural rate (`NROUST`), BLS unemployment rate (`UNRATE`), via FRED; other countries: OECD output gap and unemployment, our own trend. Inspired by Fig. 9.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: will this cloud be tighter or looser than the one of the Phillips curve?

How to read it: one point per year since 1960, short-run output across and cyclical unemployment (the unemployment rate minus the CBO's natural rate) up. The line is the model u − ū = slope × Ỹ, with the slope on the slider; the title adds up the squared misses.

Do live:

1. At the textbook's −0.5: squared misses 33.34. Move to −0.6: 28.59, the best value on the slider. The OLS slope is −0.62.
2. Hover over 2020: far above the line. Unemployment jumped much more than the fall in output alone predicts, as businesses closed and laid off workers.
3. Click Spain: slope −0.59, cyclical unemployment swinging by up to 6 points either way. Click Japan: only −0.13, Japanese firms keep their workers through slumps. Do not click Germany now: question 7 of the notebook is about it.
4. Say the two misses aloud, because the end of the class uses them. In 2009 the law predicts 2.3 points, and the data say 3.9. In 2020 it predicts 1.6 points, and the data say 3.6.

Data caveat: for the other countries the natural rate is a smooth trend through unemployment, which gives smaller slopes: for the United States, −0.38 with the trend against −0.62 with the CBO's natural rate.

## The Okun line fits far better than the Phillips line, but 2009 and 2020 break it

| Year | $\widetilde{Y}$ | Predicted $u - \bar{u}$ | Actual |
|:------|:------:|:------:|:------:|
| 2009 | −4.66% | +2.33 | [+3.94] |
| 2020 | −3.28% | +1.64 | [+3.60] |

- The best slope, −0.6, cuts the squared misses by four fifths. For the Phillips curve, it is less than a fifth.
- In both recent recessions, unemployment rose far more than the rule predicts.

[In most years output and unemployment tell the same story. So the next chapters can work with output alone.]

Squared misses for the slopes −1.0, −0.6, −0.5, and 0: 69.62, 28.59, 33.34, and 147.05.

Four fifths: from 147.05 with a zero slope to 28.59 at −0.6. For the Phillips curve: from 199.7 to 163.6, less than a fifth.

Part of the misses in 2009 and 2020 comes from the data revisions, which moved both years to the right. The textbook's own example, output about 6 percent below potential with unemployment just over 3 points above normal, fits the rule exactly.

Ask: why might unemployment rise more than usual in a recession that hits services, such as 2020? (Restaurants and shops cannot hoard labor when they are closed.)

## One shock, two countries

[Notebook question 7 · 4 minutes]

[In the spring of 2020, output was 9 percent lower than before the pandemic in the United States, and 11 percent lower in Germany. In the United States, 13 of every 100 jobs were gone.]

1. **Predict.** How many of every 100 jobs were gone in Germany: 2, 7, or 15?
2. **Test.** Run the cell. Read both lines in the second quarter of 2020.
3. **Explain.** What can a firm do with its workers when there is no work for some months?

[**Finished early?** Write **"Canada"** in the place of Germany. Which country does it look like?]

Before the pandemic means the last quarter of 2019. The graph counts people with a job in a survey of households, so it can be compared across countries. The first slide of the class counts jobs in the books of firms, for one month. If students from Germany or Japan are in the room, ask them first.

The next slides give the answer. Collect predictions first.

## Germany lost 2 jobs of every 100, because its firms kept their workers

| Spring of 2020 | United States | Germany |
|:-----------------------------------------|:------:|:------:|
| Output, since the end of 2019 | −9% | −11% |
| Jobs, since the end of 2019 | [−13%] | [−2%] |
| Unemployment rate in April 2020 | 14.8% | 3.5% |

- German firms cut hours, not jobs. The state paid a part of the wages (*Kurzarbeit*).
- U.S. firms laid workers off. Most of them expected to return.

[The law of Okun is a habit of firms and governments, not a law of nature.]

Compare with the predictions of the room. Kurzarbeit means short-time work.

The exact numbers, from the OECD, as an index with the fourth quarter of 2019 = 100. Output in the second quarter of 2020: 90.9 in the United States and 89.4 in Germany. Jobs: 86.7 and 97.8. From the first to the second quarter alone, jobs fell by 12.7 percent and by 1.2 percent, the numbers of the book chapter. The unemployment rates are harmonised rates of the OECD.

The fast student with Canada: 87.0, so Canada looks like the United States. In Japan jobs fell by 2 percent, as in Germany.

Many jobs in the United States were paused and not destroyed: in April 2020, 18.1 of the 23.1 million unemployed expected to return to their firm (the solution of practice problem 5).

Is it good to keep every worker? It helps when the shock is short. When a firm will not recover, it keeps workers in the wrong place. Practice problem 8 has the discussion.

## The full short-run model: from the interest rate to output, inflation and jobs

$$\underbrace{R_t}_{\text{real interest rate}} \;\xrightarrow{\ \text{IS curve}\ }\; \widetilde{Y}\!_t \;\xrightarrow{\ \text{Phillips curve}\ }\; \Delta\pi_t, \qquad \widetilde{Y}\!_t \;\xrightarrow{\ \text{law of Okun}\ }\; u_t - \bar{u}$$

- The central bank raises its interest rate (Chapter 12).
- People and firms borrow and invest less, so output falls (the **IS curve**, Chapter 11).
- Then inflation falls, and unemployment rises.

[In this chapter, policymakers picked $\widetilde{Y}\!_t$ directly. The next chapters add the first link.]

The road map of the next chapters. Chapter 10 applies the framework of this chapter to the Great Recession and the Covid-19 pandemic. Chapters 11 to 13 build the full model, one curve at a time: IS, MP, and the Phillips curve. Chapter 14 returns to the financial crisis, and Chapter 15 to modern DSGE models.

What the full model predicts, in four lines: policy can lean against shocks and keep the gap near zero, which keeps inflation steady; it cannot keep output above potential without inflation climbing; high inflation comes down only through a slump; and the job is harder than in the model because potential output is not observed.

## The output gap is an estimate, not a measurement

[The output gap is a statistic, like GDP or unemployment.]

[Nobody observes potential output. For the United States in 2025, one official estimate of the gap is [+1.4%] (the Congressional Budget Office), and another one is [−0.1%] (the OECD). They do not agree on the sign.]

The exact numbers for 2025: +1.40 percent (CBO) and −0.06 percent (OECD). The two estimates agree on every big swing. Their correlation is 0.80 for 1985 to 2025, and the largest difference is 2.0 points, in 1986. Remind the room of question 2: the low point of 2020 moved from −10.42 to −8.83 percent between two vintages of the data.

GDP is measured, with errors and revisions. Potential output is the output of a model: a smooth trend, an average of nearby quarters, or a production function. Different models give different gaps, and the same model gives a new gap every time the data are revised or a new year is added at the end of the sample.

For other countries every gap in the book is the OECD's estimate, from its own model.

## Should policy steer by an output gap it cannot see?

[Central banks look at the output gap when they set interest rates. But it is estimated, revised for years, and differs across agencies. How much weight should it get?]

### Lean on the gap
- Inflation responds to it.
- Every vintage shows the big swings.
- Unemployment is observed, and the law of Okun gives a check.

### Lean less on it
- Revisions can be as large as the gap itself.
- If potential is overestimated, policy adds too much demand, as in the 1970s.

The research. Orphanides and van Norden (2002, Review of Economics and Statistics) show that real-time estimates of the U.S. output gap are unreliable, and that most of the problem is not data revisions but the difficulty of knowing the trend at the end of the sample. Orphanides (2003, Journal of Monetary Economics) connects that to the 1970s. Staiger, Stock and Watson (1997, Journal of Economic Perspectives) show that the natural rate of unemployment is also measured with wide uncertainty, so the Okun cross-check is not free of the same problem.

The left column comes from the book chapter: the vintages agree on the direction (the table after question 2), and the law of Okun links the gap to unemployment. The right column comes from the research above. A third point for the discussion: respond more to observed inflation and unemployment.

Ask the policy students: if you had to set interest rates tomorrow, which three numbers would you look at? (Inflation, unemployment, and some estimate of the gap; and you would ask how often each has been revised.)

## "The Phillips curve is dead"

[A skeptic says: "Look at the cloud. 1974, 1979, and 2021–22 are far above the line. From 2023 to 2025 inflation fell while output was above potential. A curve that misses this often cannot guide policy."]

[Reply: over 65 years the cloud still slopes up, by about 0.35. The big misses are **price shocks**, such as dear oil, and the full model adds them. A flat and noisy curve means that lower inflation is expensive. It is not a reason to ignore the gap.]

Take the objection seriously. Even the best line explains less than a fifth of the variation. The simple curve of this chapter has no price shocks and no expected inflation, and a flat curve with large shocks is hard to see in a scatter plot.

The research. Blanchard (2016, American Economic Review Papers and Proceedings) finds that the U.S. Phillips curve has become flatter but is still there, with inflation now anchored by expectations. Hooper, Mishkin and Sufi (2020, Research in Economics) ask whether the curve is dead or "hibernating" and find a stronger relation in city- and state-level data and in periods of high labor-market pressure. Hazell, Herreño, Nakamura and Steinsson (2022, Quarterly Journal of Economics) estimate the slope from U.S. states and find it small but positive, and argue that the fall of inflation in the 1980s owed more to changing expectations than to the slope. These are contested readings of a hard identification problem.

The book's own numbers for the reply: OLS slope 0.35 for 1961–2025; squared misses fall from 199.7 to 163.6; the Volcker years all moved in the model's direction.

Ask: if the curve is flat, is that good or bad news for a central bank fighting inflation? (Bad: the sacrifice ratio 1/ν̄ is large. Good: a boom raises inflation only slowly.)

## Two minutes about one slump

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of the deepest slump of one country, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: in which year was output furthest below its trend, and did inflation fall in the years after it?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and what you do not know yet. A slump with rising inflation is a good story too.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The first graph compares real GDP with its own trend. Some countries also have an official estimate, and the graph shows both. The inflation graph begins in 1990. For an older slump, students change the year in the last cell. Taiwan has no inflation in these data.

This question has no answer in the slides. Every student brings a different one.

## Back to April 2020: each part of this lecture explains a piece

- **The gap:** output fell to [8.8%] below potential, and it was back after five quarters: a deep and short slump.
- **Inflation:** it fell from 2.3% in February to [0.3%] in April.
- **Jobs:** for the whole year, the law of Okun predicts 1.6 points of extra unemployment. The data say [3.6]. U.S. firms did not keep their workers.

[One piece is missing: the inflation of 2021 and 2022. Chapter 12 adds shocks to prices.]

Return to the number of the first slide, 13.6 percent of all jobs in one month, and to the question on the board: was this a recession like the others? Ask one student to answer with the three acts, in three sentences.

Act I: the lowest quarter is the second one of 2020, −8.83 percent. Output was below potential from the first quarter of 2020 until the second quarter of 2021 (the table of the cost says 1.2 years). The slump cost 3.4 percent of the output of one year. The slump after 2008 was less deep, and it cost six times as much.

Act II: inflation compares each month with the same month one year before, 2.34 and 0.31 percent. The direction is the one of the Phillips curve, within two months.

Act III: the average gap of 2020 was −3.28 percent, so the law of Okun predicts +1.64 points. Cyclical unemployment was +3.60. Germany shows that the jobs did not have to go: output fell more there, and jobs fell by 2 percent.

What the class cannot explain yet: inflation of 4.68 percent in 2021, with output only 0.8 percent above potential. Practice problem 3 discusses it.

## What to remember from this chapter

- **The gap:** $\widetilde{Y} = (Y - \bar{Y})/\bar{Y}$, in percent. Potential output is an estimate. A slump can last long after a recession.
- **The Phillips curve:** $\Delta\pi = \bar{\nu}\,\widetilde{Y}$, with a slope near 1/3. A lasting boom raises inflation every year. One point less inflation costs $1/\bar{\nu}$ percent of the output of one year.
- **The law of Okun:** $u - \bar{u} = -\tfrac{1}{2}\widetilde{Y}$. Unemployment rises when growth falls short of potential growth.

Ask each student to answer the three questions of the first slides in one sentence: how far is an economy from its normal level, and what do booms and slumps do to inflation and to jobs? A good answer: shocks push output away from potential; a boom pushes inflation up year after year and unemployment down; a slump does the opposite, and bringing inflation down requires one.

For the policy students, three habits: ask whether output is growing faster or slower than potential, not only whether it is growing; ask which vintage and which agency a gap comes from; and treat any promise of a lasting boom as a promise of rising inflation.

##

Walk the three branches of the mind map in about a minute each: measuring the cycle (cyan), the Phillips curve (lavender), Okun's law and policy (green). Click the image to zoom in.

## Output swings around potential, and inflation keeps the score

[Next: Chapter 10, The Great Recession and the Covid-19 Pandemic: A First Look]

This chapter set up the short-run frameworks: the gap, the Phillips curve and Okun's law. Chapter 10 uses them on the two biggest shocks of recent decades, the global financial crisis and the pandemic. Chapters 11 to 13 then explain how policy moves output.

## Sources: data and models

- **Figs. 2 and 3, output and the gap.** BEA, real GDP ([`GDPCA`](https://fred.stlouisfed.org/series/GDPCA), [`GDPC1`](https://fred.stlouisfed.org/series/GDPC1)) and GDP deflator ([`A191RD3A086NBEA`](https://fred.stlouisfed.org/series/A191RD3A086NBEA)); CBO, potential GDP ([`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT)), via FRED; 2023 vintage from [ALFRED](https://alfred.stlouisfed.org/series?seid=GDPC1); NBER business-cycle dates ([`USREC`](https://fred.stlouisfed.org/series/USREC); [NBER dating page](https://www.nber.org/research/business-cycle-dating)); OECD, *Economic Outlook* No. 119 (`GDPVD`, `GDPVTR`, `GAP`), [OECD Data Explorer](https://data-explorer.oecd.org/). Inspired by Figs. 9.2 and 9.3 in Jones (2024).
- **Fig. 4, employment.** BLS, nonfarm payroll employment ([`PAYEMS`](https://fred.stlouisfed.org/series/PAYEMS)), via FRED; OECD, *Economic Outlook* No. 119, total employment (`ET`). Inspired by Fig. 9.4 in Jones (2024).
- **Figs. 5 and 7, inflation and the Phillips curve.** BLS, CPI for All Urban Consumers ([`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL)), via FRED; [World Bank, World Development Indicators](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG) (`FP.CPI.TOTL.ZG`) and the [Global Inflation Database](https://www.worldbank.org/en/research/brief/inflation-database). Inspired by Figs. 9.5 and 9.7 in Jones (2024).
- **Fig. 8, the law of Okun.** BLS, unemployment rate ([`UNRATE`](https://fred.stlouisfed.org/series/UNRATE)); CBO, noncyclical rate of unemployment ([`NROUST`](https://fred.stlouisfed.org/series/NROUST)), via FRED; OECD unemployment rate (`UNR`), with our own Hodrick–Prescott trend. Inspired by Fig. 9.8 in Jones (2024).
- **Models, Figs. 1, 6 and 9.** Short-run output, the Phillips curve and the law of Okun follow Sections 9.2 to 9.4 of Jones (2024); the illustrative baseline, the running total, the cost of a disinflation and the simulated path of inflation come from the book chapter.
- **The United States and Germany in 2020.** OECD, *Economic Outlook* (jobs) and *Quarterly National Accounts* (output); OECD harmonised unemployment rates, through FRED.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 9](https://quarcs-lab.github.io/macro102-site/notebooks/ch09-an-introduction-to-the-short-run.html).

## Sources: research cited

- **Disinflation and credibility.** Sargent, T. (1982), "The Ends of Four Big Inflations", in R. Hall (ed.), *Inflation: Causes and Effects*, University of Chicago Press; Ball, L. (1994), "What Determines the Sacrifice Ratio?", in N. G. Mankiw (ed.), *Monetary Policy*, University of Chicago Press; Goodfriend, M. and R. King (2005), *Journal of Monetary Economics* 52(5).
- **The natural rate and the 1970s.** Phelps, E. (1967), *Economica* 34(135); Friedman, M. (1968), *American Economic Review* 58(1); Orphanides, A. (2003), *Journal of Monetary Economics* 50(3); Romer, C. and D. Romer (2002), "The Evolution of Economic Understanding and Postwar Stabilization Policy", Federal Reserve Bank of Kansas City, *Rethinking Stabilization Policy*.
- **Measuring the gap in real time.** Orphanides, A. and S. van Norden (2002), *Review of Economics and Statistics* 84(4); Staiger, D., J. Stock and M. Watson (1997), *Journal of Economic Perspectives* 11(1).
- **Is the Phillips curve dead?** Blanchard, O. (2016), *American Economic Review* 106(5); Hooper, P., F. Mishkin and A. Sufi (2020), *Research in Economics* 74(1); Hazell, J., J. Herreño, E. Nakamura and J. Steinsson (2022), *Quarterly Journal of Economics* 137(3).

## Three questions that the book answers

1. In 2022, the first data showed two quarters of falling GDP in the United States. Was it a recession? (Practice problem 2)
2. Can the unemployment rate give an early warning of a recession? (Practice problem 7)
3. A government lifts output before an election. How long is the slump that brings inflation back? (Practice problem 9)

[Read and run Chapter 9 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch09-an-introduction-to-the-short-run.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
