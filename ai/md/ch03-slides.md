# Lecture slides: 3. An Overview of Long-Run Economic Growth

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch03/

## An American today has almost 17 times the income of an American in 1870

[16.8×]
[GDP per person in the United States: \$4,634 in 1870 and \$77,942 in 2022 (both in dollars of 2022)]

[It took growth of less than 2 percent a year. How does so little growth add up to so much, and why did most of the world not do the same?]

Ask the room: how did your great-great-grandparents live in 1870? What did they own that you own today?

Then show the number and let it sink in. Collect two or three explanations and leave them on the board. The class comes back to 16.8 before the end, with one explanation from each act.

The two values are the book chapter's (cell for Fig. 2): the official BEA series since 1929, joined to the Maddison Project before 1929, in 2022 dollars.

Make it concrete: in 1870 most American households had no running water, electricity or car; most young people did not finish high school; life expectancy was far below today's. The goods themselves changed: antibiotics, air travel, phones did not exist. GDP per person understates the change, if anything.

Then pose the two puzzles of the lecture. First, the growth rate behind this rise is under 2 percent a year: compounding does the rest (Act II). Second, many countries that were as rich as the U.S. of 1870 are still about that poor today (Acts I and III).

## Today: three questions

- **The long-run facts.** How recent is economic growth, and how unevenly did it spread?
- **The mathematics of growth.** How do we read a growth rate, and what does it do over many years?
- **Across countries and people.** Who caught up, who fell behind, and what happened to poverty in the world?

These are the three acts and the three branches of the mind map on the title slide. Act I shows two thousand years of data and then the U.S. since 1870. Act II builds the toolkit every later chapter uses: the constant growth rule, the ratio scale, the Rule of 70, the average growth rate and the growth rules. Act III applies it across countries and people, and ends with two policy questions: can policy start growth, and what does growth cost?

There is no behavioral model in this chapter. It sets out the facts that Chapters 4 to 6 try to explain.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch03/ch03-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch03/ch03-class-notebook.ipynb", "sections": {"rule": ["Growth rates and the constant growth rule", "growth-rates-and-the-constant-growth-rule"], "logs": ["The ratio scale and the Rule of 70", "logarithms-the-ratio-scale-and-the-rule-of-70"], "average": ["The average annual growth rate", "the-average-annual-growth-rate"], "rules": ["Growth rates of products, ratios and powers", "growth-rates-of-products-ratios-and-powers"], "longrun": ["Growth over the very long run", "fig.-1-economic-growth-over-the-very-long-run"], "divergence": ["The Great Divergence", "key-numbers-the-great-divergence"], "usa": ["GDP per person in the United States", "fig.-2-per-capita-gdp-in-the-united-states"], "population": ["Population over time", "fig.-3-population-over-time"], "ratio": ["Population over time, revisited", "fig.-4-population-over-time-revisited"], "usaratio": ["The United States on a ratio scale", "fig.-5-u.s.-per-capita-gdp-on-a-ratio-scale"], "since1870": ["GDP per person since 1870", "fig.-6-per-capita-gdp-since-1870"], "spurts": ["Growth spurts and relative incomes", "key-numbers-growth-spurts-and-relative-incomes"], "levels": ["Levels and growth rates across countries", "fig.-7-levels-and-growth-rates-of-per-capita-gdp"], "people": ["The population of the world by income", "fig.-8-the-worlds-population-by-per-capita-gdp"], "poverty": ["Fewer people in poverty", "key-numbers-fewer-people-in-poverty"], "gdp": ["Population, GDP and GDP per person", "fig.-9-u.s.-population-gdp-and-per-capita-gdp"], "table": ["Examples of growth-rate calculations", "table-3.1-examples-of-growth-rate-calculations"], "end": ["Concluding remarks", "concluding-remarks"], "problems": ["Practice problems", "practice-problems"]}};

# The long-run facts

[Act I]

## The United Kingdom and China since the year 1

[Notebook question 1 · 4 minutes]

[In the year 1000, income per person was about the same in both countries: 1,500 dollars a year, in prices of 2022.]

1. **Predict.** How many times richer was the United Kingdom in 1700, and in 1870? Choose for each year: 1.6, 3, or 6 times.
2. **Test.** Run the cell. Point at 1700 and at 1870, and divide the two numbers.
3. **Explain.** Which country changed more between 1700 and 1870? What could be the reason?

[**Finished early?** Point at 2022. How large is the gap now, and what happened in China?]

Ask students to draw the two lines on paper before they run the cell. Most of them draw a slow and steady rise from the year 1. The numbers before 1800 are rough estimates for a few years far apart, so the shape matters more than each number.

The next slides give the answer. Collect predictions first.

## Two thousand years of income look like a hockey stick

[Data: [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023) (`gdppc`; Bolt and van Zanden 2024); earliest years: [Maddison Database 2010](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-database-2010). Chart inspired by Fig. 3.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Compare this figure with the sketches of the class: how many students drew a line that is flat for 1,700 years?

How to read it: GDP per person, as a multiple of subsistence (500 dollars a year), from the year 1 to 2022, for the textbook's six countries. The buttons switch between a linear and a ratio scale; the range slider under the chart picks the years; the menu adds a region, and clicking a country in the legend adds it.

Do live:

1. On the linear scale, point at the flat line before 1700 and the near-vertical rise at the end.
2. Narrow the range slider to start in 1820: the countries take off at different dates.
3. Switch to the ratio scale: the lines separate, and Ghana's smaller rise becomes visible.
4. Add Italy and Egypt from the menu: two of the few countries with an estimate for the year 1. Rome's Italy was richer than any of the six, and Egypt about as rich as China.

Data caveat: a line that starts late means no estimate, not no income. Estimates for the year 1 are rough; the broad shape is what matters.

## Growth began only two or three centuries ago, and at different times

- Until about 1700, income (GDP per person) was in most countries [1 to 3 times] subsistence, just enough to survive.
- The income of the U.K. was 1.6 times the one of China in 1700, and [6 times] in 1870.
- The take-off came first in the U.K. and the U.S., later in Japan and Argentina, and in China only recently.

[Sustained growth is recent, and it did not start everywhere at once.]

The numbers of question 1, in dollars of 2022: in 1700, 3,109 in the United Kingdom and 1,993 in China, a ratio of 1.6. In 1870, 7,522 and 1,219, a ratio of 6.2. Most of the change was in the United Kingdom, but the estimates also show a fall in China. In 2022, 49,550 and 24,823, a ratio of 2.0: China has grown faster in recent decades.

Subsistence is 500 dollars a year in prices of 2011. The GDP per person of the U.K. in 2022 was 33 times its level of the year 1 (the title of the figure in the book), and almost all of the rise came after 1800. The rise of Ghana is much smaller.

The 1 to 3 times subsistence is the "What to notice" of Fig. 1: only the United Kingdom had pulled a little higher by 1500 to 1700.

A way to make the timing vivid: if all of human history were squeezed into one calendar year, modern growth would start only on December 31.

Why growth was absent for so long, and why it started when it did, is still debated (more people versus more ideas per person, institutions, coal, trade). Chapter 6 returns to it with the economics of ideas.

## The Great Divergence: gaps of 2 to 3 times became gaps of 14 times

| GDP per person in 2022, U.S. = 1 | |
|---|:---:|
| United Kingdom | 0.66 |
| Japan | 0.65 |
| China | 0.33 |
| Argentina | 0.31 |
| Ghana | [0.07, about 1/14] |

[Before 1700, the incomes of countries probably differed by a factor of 2 or 3 at most. Growth started in different years, and small gaps became huge ones.]

The table is the book chapter's Key numbers for Fig. 1 (relative GDP per person in 2022). Italy, the richest country of the year 1 in these data, today has about 62 percent of U.S. GDP per person, and Egypt about 23 percent.

Economic historians call this widening "the Great Divergence". Ask: what would the table have looked like in 1700? (All entries between roughly 0.3 and 1.)

The textbook reports Japan and the U.K. at about 3/4 of the U.S. level; with the 2023 Maddison release it is about 2/3.

## More dollars each year in the United States

[Notebook question 2 · 3 minutes]

[From 1870 to 1970, income per person in the United States rose by 26,000 dollars. From 1970 to 2022, it rose by 47,000 dollars, in half the time.]

1. **Predict.** In percent a year, was growth faster in the second period, slower, or about the same? Write two numbers.
2. **Test.** Run the cell, and compare the two bars.
3. **Explain.** How can dollars and percentages tell different stories? What does a percentage compare?

[**Finished early?** Write 2000 in the place of 1970, two times. What changed after 2000?]

Each bar is the average growth rate of a period, in percent a year. The text above the graph ends with a general question about rich and poor countries. It does not belong to this graph, so tell students to go past it.

The next slides give the answer. Collect predictions first.

## U.S. income rises by a larger amount every year

[Data: BEA via FRED ([`GDPCA`](https://fred.stlouisfed.org/series/GDPCA), [`B230RC0A052NBEA`](https://fred.stlouisfed.org/series/B230RC0A052NBEA), [`A191RD3A086NBEA`](https://fred.stlouisfed.org/series/A191RD3A086NBEA)) from 1929; before 1929 and other countries: [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023). Chart inspired by Fig. 3.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

This figure is not in the class version, because question 2 has its numbers. It shows the shape: the curve gets steeper.

How to read it: U.S. GDP per person in 2022 dollars, 1870 to 2025, on an ordinary (linear) scale. The menu adds a region; click a country in the legend to add it. As soon as a country is added, every line, the U.S. one included, comes from the Maddison Project, so all countries are measured the same way.

Do live:

1. Point at the slope: it gets steeper over time.
2. Hover over 1970 and 2000: about 30,600 and 58,900 dollars, almost a doubling in 30 years.
3. Add Japan and South Korea from East Asia: Korea was below 2,000 dollars in 1960 and passed Japan in 2019.

Data lesson: when you add a country, the U.S. line switches to the Maddison estimate. In 1870 it is about 6,200 dollars, a third more than the official series' 4,634; by 2022 the two are within 3 percent. Compare growth within one source, and levels across countries only within one source.

## A steeper curve, but a steady percentage rise

| Period | Years | Rise in dollars | Growth a year |
|---|:---:|:---:|:---:|
| 1870 to 1970 | 100 | 25,961 | 1.9% |
| 1970 to 2022 | 52 | [47,347] | [1.8%] |

Each year, the rise is about proportional to $y_t$, the income of year $t$: $y_{t+1} - y_t \approx \bar{g}\,y_t$, with $\bar{g}$ about 2 percent.

[The curve becomes steeper because a steady percentage applies to a growing base.]

The answer to question 2: from 1870 to 1970, 4,634 to 30,595 dollars, which is 1.9 percent a year. From 1970 to 2022, 30,595 to 77,942 dollars, which is 1.8 percent a year. So the second period was a little slower in percent, with almost twice the dollars in half the time.

Over the whole time, 1870 to 2022, the factor is 16.8. The line of Fig. 2 goes on to 2025, about 18-fold. From 1970 to 2000 income almost doubled, from 30,595 to 58,913. Since 2000 growth has been slower: 1.3 percent a year until 2022.

These are the key numbers for Fig. 2 in the book. The textbook gives about 4,200 dollars for 1870; our value is about 10 percent higher because we use the newer Maddison estimates before 1929.

A parents-and-children comparison works well: a student born in 2000 grew up in an economy almost twice as rich, per person, as the one their parents were born into around 1970.

The equation on the slide is the key observation of the chapter: the change is proportional to the level. That is what a constant growth rate means, and it leads to Act II.

## A curve that bends upward does not mean that growth speeds up

[U.S. income rises by more dollars each decade, so growth in the U.S. must be getting faster.]

[A constant 2 percent adds more dollars every year, because it applies to a larger base. On an ordinary scale, constant growth always bends upward.]

This is the most common misreading of Fig. 2, and also of charts of stock prices, house prices and the price level.

Ask: what would a line with a constant slope on this chart mean? (The same dollar increase every year, so a falling growth rate: 1,000 dollars is 10 percent of 10,000 but only 2 percent of 50,000.)

Transition: Act II builds the tools to read growth correctly.

# The mathematics of growth

[Act II]

## A growth rate is a percentage change; constant growth multiplies

$$\bar{g} = \frac{y_{t+1} - y_t}{y_t} \qquad\Longrightarrow\qquad y_{t+1} = y_t\,(1+\bar{g})$$

The same step in every year: $y_1 = y_0(1+\bar{g})$, $y_2 = y_0(1+\bar{g})^2$, and so on.

$$y_t = y_0\,(1+\bar{g})^t$$

[The constant growth rule: $y_0$ is the start, $\bar{g}$ the growth rate, and $t$ the number of years.]

Derivation, compressed: multiply the definition by y_t and add y_t to both sides. Next year's value is this year's value times the growth factor 1 + ḡ: the 1 carries over what is there, the ḡ adds the new part, proportional to the level. For a population, everyone alive is still counted next year and n̄ L_t newcomers join.

Substituting year after year gives one more factor each year, and after t years there are t of them. The book chapter's Model overview also shows why the pattern holds for every t.

Two properties of a growth rate: it has no units (dollars or euros, people or billions give the same rate), and it is relative to the starting level.

## Two percent in the place of one

[Notebook question 3 · 4 minutes]

[Income per person in Islandia is 6 thousand dollars. With growth of 1 percent a year, it is 16.2 thousand after 100 years.]

1. **Predict.** Growth is 2 percent a year from the start. Is income after 100 years about 26, 32, or 43 thousand dollars?
2. **Test.** Move the slider **g** from 0.01 to 0.02.
3. **Explain.** The dotted line shows growth without compounding: the same dollars every year. Why does the solid line move away from it?

[**Finished early?** Turn on the ratio scale. Which shape does the solid line have now, and why?]

The three numbers have a meaning. 26 is twice the gain of 10.2 thousand, and 32 is twice the final income. Ask who chose which one, and why, before anybody moves the slider.

The next slides give the answer. Collect predictions first.

## Constant growth draws a curve that bends upward

[Model figure: $L_t = L_0(1+\bar{n})^t$ with $L_0 = 6$ billion. Adapted from Fig. 3.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

The figure shows the same rule for a population. It starts at 6 billion people, so the numbers are the ones of question 3: 6 thousand dollars or 6 billion people, the rule does not know the unit.

How to read it: the population, in billions, over 100 years, computed with the constant growth rule from 6 billion. The slider sets the growth rate n̄ from 0 to 2.5 percent; the vertical axis stays fixed so that paths can be compared. The title reports the population after 100 years.

Do live:

1. At 2 percent: 43.5 billion after a century.
2. Move to 1 percent: only 16.2 billion. Halving the growth rate cuts the final population by almost two thirds.
3. Move to 2.5 percent: 70.9 billion. Ask students to read off the year where the population passes 12 billion at 2 percent (about year 35).

6 billion was roughly the population of the world in 2000. The figure is only an illustration: demographers expect the growth of the population to fall toward zero in this century.

## From 6 to 43 in a century: growth also grows on earlier growth

| Start at 6, after … | 1% a year | 2% a year | 2% without compounding |
|---|:---:|:---:|:---:|
| 35 years | 8.5 | 12.0 | 10.2 |
| 70 years | 12.0 | 24.0 | 14.4 |
| 100 years | 16.2 | [43.5] | 18.0 |

$$(1+\bar{g})^2 = 1 + 2\bar{g} + \bar{g}^2$$

[The growth of each year becomes a part of the base for the next year. This is **compounding**.]

Go back to the predictions. 26 is twice the gain (6 plus 2 times 10.2), 32 is twice the final income (2 times 16.2), and the true number is 43.5. Twice the growth rate gives much more than twice the gain.

The last column is the dotted line of the notebook: growth that adds 2 percent of the starting value every year. Compounding adds 2 percent of the current value. The unit can be thousands of dollars for one person, as in question 3, or billions of people, as in Fig. 3.

The two columns with 2 percent are Check 1 of the book chapter. After 35 years compound growth has doubled the start, after 70 years quadrupled it; simple growth reaches only 1.7 and 2.4 times the start.

The squared factor shows where they part: 1 + 2ḡ is simple growth over two years, and ḡ² is growth in the second year on the growth of the first. Over many years these extra terms pile up.

## One percentage point of growth, over a century, is a factor of 2.7

| Growth per year | Income after 100 years |
|---|:---:|
| 1% | 2.7 × |
| 2% | 7.2 × |
| 3% | [19.2 ×] |

| A change in … | changes $y_t$ by … |
|---|---|
| the start $y_0$, up 1% | 1% in every year, forever |
| the growth rate $\bar{g}$, up one point | more and more, year after year |

[A higher start lifts the whole path once. A higher growth rate makes the gap wider every year.]

The factors are 1.01^100, 1.02^100 and 1.03^100 (the book chapter's Model overview). Two economies starting at the same level: after a century, one growing at 3 percent is 2.65 times richer than one growing at 2 percent (exactly 1.03^100 / 1.02^100).

Comparative statics in logs: ln y_t = ln y_0 + t ln(1 + ḡ). The starting level enters with coefficient 1, the growth factor with coefficient t, so the longer the horizon, the more the growth rate matters relative to the level.

For the policy students: a reform that raises the level of output by 1 percent once is worth much less than one that raises the growth rate by 0.1 points forever. This is why growth economists study growth rates so intensely.

## Twice the growth

[Notebook question 4 · 3 minutes]

[An economy that grows by 3.5 percent a year doubles its income in 20 years. Another one grows by 7 percent.]

1. **Predict.** How many years does the second economy need to double its income: 5, 10, or 14?
2. **Test.** Move the slider **g** from 0.035 to 0.07.
3. **Explain.** For both economies, multiply the growth rate in percent by the years. What do you find? Say it as a rule.

[**Finished early?** Move **g** to 0.02. How many times does income double in a century?]

The horizontal axis shows the growth rate, not time. Say this before students start. Let them find the rule themselves. The next slide derives it.

The next slides give the answer. Collect predictions first.

## Twice the growth, half the years: the Rule of 70 in five steps

| Step | Reason |
|:--------------------------------|:------------------------------------------------------|
| $2\,y_0 = y_0\,(1+\bar{g})^t$ | after $t$ years, income is twice the start |
| $2 = (1+\bar{g})^t$ | the start cancels, so rich and poor need the same time |
| $\ln 2 = t\,\ln(1+\bar{g})$ | a logarithm turns a power into a product |
| $t = \dfrac{\ln 2}{\ln(1+\bar{g})} \approx \dfrac{70}{g}$ | $\ln 2 \approx 0.69$ and $\ln(1+\bar{g}) \approx \bar{g}$, with $g$ in percent |
| $\dfrac{\ln 2}{\ln 1.07} = 10.2, \quad \dfrac{70}{7} = 10$ | with 3.5 percent: 20.1 years, and $70/3.5 = 20$ |

[The growth rate in percent times the years is about 70.]

Collect the products of the students first: 3.5 times 20.1 is 70.5, and 7 times 10.2 is 71.7. So the rule is a product that stays near 70.

Write the first line on the board, and let the students cancel the start. This is the line with the economics: the doubling time does not depend on how rich the country is.

Why 70 and not 69? With ln 2 = 0.693, the approximation gives 69.3/g. Rounding up to 70 corrects for ln(1 + ḡ), which is a little smaller than ḡ. And 70 is easy to divide by 1, 2, 5, 7, and 10.

For fast students: at 2 percent, income doubles every 35 years, so almost three times in a century. Three doublings would be a factor of 8, and the exact factor is 7.2.

## The Rule of 70 is close to the exact doubling time

| Growth rate $g$ | Exact doubling time | Rule of 70 |
|---|:---:|:---:|
| 1% | 69.7 years | 70.0 years |
| 2% | [35.0 years] | 35.0 years |
| 3% | 23.4 years | 23.3 years |
| 7% | 10.2 years | 10.0 years |

[The time to double depends only on the growth rate, and not on the start.]

The table is Check 3 of the book chapter (the exact values are 69.66, 35.00, 23.45 and 10.24). At 7 percent the rule is off by more than 2 percent, so for fast growth use the exact formula.

After k doublings, a variable is 2^k times its start: two doublings at 2 percent (70 years) make 6 into 24, as in the table of question 3.

## A ratio scale: each step up multiplies by two

[Keep the path with growth of 2 percent, but write 6, 12, 24, and 48 at equal distances on the vertical axis. This is a **ratio scale**. Which shape does the path have now?]

Draw the axis on the board: 6, 12, 24, 48 equally spaced, each tick double the one before. Ask the students to plot the four doubling points (years 0, 35, 70, 105). Most will see the answer on paper before the chart appears. Students who finished question 3 early have already pressed the button of the ratio scale: let one of them explain it.

## On a ratio scale, constant growth is a straight line

[Model figure: $L_t = L_0(1+\bar{n})^t$, standard and ratio scale. Adapted from Fig. 3.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the same population path twice. Panel (a), on the left, has an ordinary vertical axis; panel (b), on the right, a ratio scale. The dots mark each doubling. The slider sets the growth rate from 1 to 2.5 percent; the title reports the exact doubling time and the Rule of 70.

Do live:

1. At 2 percent: dots every 35 years. In panel (a) the jumps between dots get bigger; in panel (b) dots are equally spaced in both directions.
2. Move to 2.5 percent: the line in panel (b) gets steeper, and the dots come every 28 years.
3. Move to 1 percent: flatter line, 69.7 years per doubling.

## On a ratio scale, the slope is the growth rate

$$y_t = y_0\,(1+\bar{g})^t \qquad\Longrightarrow\qquad \ln y_t = \ln y_0 + t\,\ln(1+\bar{g})$$

[This is the equation of a straight line in $t$. Its slope is $\ln(1+\bar{g})$, which is very close to $\bar{g}$ when growth is slow.]

Logs turn multiplying into adding: taking logs of the constant growth rule gives a straight line in t with slope ln(1 + ḡ), which is very close to ḡ for small rates (ln 1.02 = 0.0198). A ratio scale plots the log, so it draws that line.

## How to read a chart with a ratio scale

| On a ratio scale you see … | it means … |
|-------------------------------------------|-------------------------------------------|
| a straight line | constant growth |
| a steeper straight line | faster growth |
| a line that bends up (or down) | growth that speeds up (or slows down) |
| two parallel lines | equal growth, a constant ratio of levels |
| equal vertical steps | equal *percentage* changes |

[Read the slope, not the height: the slope is the growth rate.]

Every row follows from ln y_t = ln y_0 + t ln(1 + ḡ). Parallel lines: the vertical gap is ln y^A − ln y^B = ln(y^A / y^B), so a constant gap means a constant ratio.

Practice: point at a ratio-scale chart from the news (a stock index, COVID cases in 2020) and ask which row applies.

## What does the U.S. look like on a ratio scale?

[On a ratio scale, is U.S. GDP per person since 1870 a curve or a straight line? If it is a line, what is its slope?]

Recall Fig. 2: a curve that bends upward on a linear scale. Now ask what we would see on a ratio scale if the growth rate had been roughly constant (a straight line), rising (a curve bending up) or falling (a curve flattening).

## U.S. income has grown about 2 percent a year for 150 years

[Data: BEA via FRED ([`GDPCA`](https://fred.stlouisfed.org/series/GDPCA), [`B230RC0A052NBEA`](https://fred.stlouisfed.org/series/B230RC0A052NBEA), [`A191RD3A086NBEA`](https://fred.stlouisfed.org/series/A191RD3A086NBEA)) from 1929; before 1929: [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023). Dashed line: our least-squares fit. Chart inspired by Fig. 3.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the data of Fig. 2, now on a ratio scale, with a dashed line that grows at a constant rate. The slider sets that rate (1 to 2.5 percent); its level is fitted to the data by least squares in logs. The title reports the rate and its doubling time.

Do live:

1. At 2 percent the dashed line follows the data closely for more than 150 years.
2. Move to 1 or 2.5 percent: the line can no longer follow the data at both ends.
3. Point at the Great Depression (early 1930s) and World War II (early 1940s), the two big wiggles.

The book's website also has a version for other countries, each with its own fitted line: South Korea's line is steep from the 1960s, Argentina's flattens after 1975, and the Democratic Republic of the Congo's falls for decades. Few countries follow a straight line as closely as the U.S.

## Close to a straight line, with a few small bends

| Period | Average growth per year |
|---|:---:|
| 1870–2025 | [1.88%] |
| 1870–1929 | 1.56% |
| 1950–2005 | 2.21% |
| 1870–2022, numbers of the textbook | 1.92% |

[Steady growth of about 2 percent a year is one of the most remarkable regularities in macroeconomics.]

The numbers are the book chapter's key numbers for Fig. 5, computed with the formula on the next slide. The textbook's 1.92 percent uses 4,200 dollars in 1870 and 76,000 dollars in 2022.

The slightly slower growth before 1929 and slightly faster growth in 1950–2005 are exactly the bends you see on the ratio scale; on the linear scale of Fig. 2 they are invisible.

Ask: why should growth be so steady in a country that went through a civil-war aftermath, two world wars, the Great Depression and huge technological change? Chapters 5 and 6 offer an answer: growth in the long run is driven by ideas, and the flow of new ideas changes slowly.

## The average growth rate is the one steady pace that links the end points

$$\frac{y_t}{y_0} = (1+\bar{g})^t \qquad\Longrightarrow\qquad \bar{g} = \left(\frac{y_t}{y_0}\right)^{1/t} - 1$$

- The United States, 1870 to 2022: $16.8^{1/152} - 1 =$ [1.87%] a year.
- Only the first and the last year count. The Great Depression and the wars in between do not enter.
- With different rates in each year: $(1+\bar{g})^t = (1+g_1)\cdots(1+g_t)$, a **geometric mean**.

Derivation: the constant growth rule turned around. Divide by y_0, raise both sides to the power 1/t, subtract 1. For t = 1 it gives back the ordinary percentage change. In logs, ln(1 + ḡ) is the slope of the straight line joining the first and the last point on a ratio scale.

Connect the first bullet with the first slide: 16.8 times in 152 years is 1.87 percent a year. The number 1.88 percent, on other slides, goes on to 2025.

Check 4 of the book chapter: 6 billion at 2 percent for 100 years gives 43.47 billion, and the formula gives back 0.0200. Only the end points matter: booms and slumps in between count only through where they leave the level at the end.

Robustness: over a century, a 1 percent measurement error in the final level changes the average growth rate by 0.0101 percentage points; over one year, by a full point. Long-run growth rates are more reliable than any single year's number.

## Up 10 percent, then down 10 percent, is not zero growth

[A variable rose by 10% in one year and fell by 10% in the next, so its average growth rate was zero.]

[It ends at $1.10 \times 0.90 = 0.99$ of its start. The average growth rate is $0.99^{1/2} - 1 \approx$ [−0.5%] a year. Take the average of the growth factors (a geometric mean), not of the rates.]

The number is the book chapter's Check 4 (−0.0050). The plain average of growth rates overstates the true average whenever rates vary, because a fall applies to a larger base than the rise that preceded it.

Where it matters: investment returns ("the fund averaged 5 percent a year"), inflation over several years, and growth averages across volatile periods. Ask the students: a stock falls 50 percent and then rises 50 percent. Where does it end? (At 75 percent of its start.)

## Niger: eight times as much output

[Notebook question 5 · 4 minutes]

[Niger, in West Africa, produced almost eight times as much in 2022 as in 1950.]

1. **Predict.** What happened to GDP per person in the same years: almost no change, three times as much, or eight times as much?
2. **Test.** Run the cell. All three lines start at 100. Point at 2022.
3. **Explain.** Where did the extra output go? Find a rule that connects the growth of the three lines.

[**Finished early?** Write **"Japan"**, and 2010 in the place of 1950. Which line grows faster now: GDP, or GDP per person?]

A hint for a quiet room: GDP is GDP per person times the number of people. If one of the two factors does not change, what must the other one do?

The next slides give the answer. Collect predictions first.

## Fast GDP growth can hide stagnant living standards

[GDP grows fast in Niger, so its people must be getting richer.]

[From 1950 to 2022, GDP grew by [2.9%] a year, and the population by [2.8%]. GDP per person was almost the same at the end: 102.5, with 100 at the start.]

[For living standards, look at GDP per person, and not at GDP.]

The extra output went to more people: with 100 at the start, GDP was 771 in 2022, the population 752, and GDP per person 102.5. In more digits, GDP grew by 2.88 percent a year and the population by 2.84 percent. Ask who found a rule. The next slide writes it: the growth of GDP per person is the growth of GDP minus the growth of the population.

The opposite case, for fast students: the population of Japan has been shrinking since about 2010. From 2010 to 2022, GDP rose by 6.6 percent in total, GDP per person by 9.3 percent, and the population fell by 2.5 percent.

A question that may come: Fig. 7 in Act III has Niger below zero since 1960, and this slide has almost no change since 1950, because in the Maddison data GDP per person rose by 2.1 percent a year in the 1950s and then fell by 0.3 percent a year until 2022, and the Penn World Table, which has data for Niger only since 1960, shows almost the same fall (0.2 percent a year until 2023).

Headlines usually report total GDP growth. For living standards, always subtract population growth.

## Growth rules: products add, ratios subtract, powers multiply

$$z = x \times y \Rightarrow g_z \approx g_x + g_y \qquad z = \frac{x}{y} \Rightarrow g_z \approx g_x - g_y \qquad z = x^a \Rightarrow g_z \approx a\,g_x$$

| | GDP | Population | GDP per person |
|---|:---:|:---:|:---:|
| Growth rates | $g_Y$ | $g_L$ | $g_y \approx g_Y - g_L$ |
| United States, 1870–2025 | 3.29% | 1.39% | 1.88% |
| Niger, 1950–2022 | 2.88% | 2.84% | [about 0] |

[GDP is GDP per person times people. So the growth rates add up.]

Derivation: the change in the log of a variable is approximately its growth rate. Taking logs of z = x × y gives ln z = ln x + ln y; subtracting this year from next year gives Δln z = Δln x + Δln y. The same steps give the ratio and power rules.

In the rules, x and y are any two variables. In the table, y is GDP per person, Y is GDP, and L is the population.

Read the last two rows of the table. For the United States, 3.29 minus 1.39 is 1.90, and the exact number is 1.88. The rules are approximate with yearly data: 1 + g_Y = (1 + g_y)(1 + g_L). They hold exactly in logs or in continuous time.

The power rule comes back in Chapter 4: when capital grows by 3 percent, K^(1/3) grows by about 1 percent.

## The rules are close to the exact growth of one year

| $g_x = 10\%$, $g_y = 3\%$ | $x\,y$ | $x/y$ | $y/x$ | $x^2$ | $y^{1/2}$ | $x^{1/2}y^{-1/4}$ |
|----------------------------|:---:|:---:|:---:|:---:|:---:|:-----:|
| Rule | 0.130 | 0.070 | −0.070 | 0.200 | 0.015 | 0.0425 |
| Exact, one year | 0.133 | 0.068 | −0.064 | 0.210 | 0.015 | 0.0411 |

[The smaller the growth rates, the better the rules.]

The table is the version of the book chapter of Table 3.1 in the textbook, with an extra row that checks each rule by computing the exact growth of one year. For the product, the exact answer has the extra term g_x g_y = 0.003.

With the U.S. rates (1.9 and 1.4 percent) the gaps are tiny: the rule gives 3.300 percent, and the exact number is 3.327 percent.

## Total GDP grew at about the sum of the other two rates

[Data: BEA via FRED ([`GDPCA`](https://fred.stlouisfed.org/series/GDPCA), [`B230RC0A052NBEA`](https://fred.stlouisfed.org/series/B230RC0A052NBEA), [`A191RD3A086NBEA`](https://fred.stlouisfed.org/series/A191RD3A086NBEA)) from 1929; before 1929: [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023). Chart inspired by Fig. 3.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: U.S. total GDP, GDP per person and population, each divided by its value in the first year, so all three start at 1; ratio scale. The slider picks the starting year (1870 to 2000); the title reports the three average growth rates.

Do live:

1. From 1870: GDP 3.29 percent ≈ per capita 1.88 + population 1.39.
2. Move to 1980: 2.69 ≈ 1.76 + 0.91. Population growth has slowed.
3. Move to 2000: 2.14 ≈ 1.36 + 0.77.

The book's website has a second version for other countries since 1950 (Niger, Japan and others), using the Maddison Project.

## Slower population growth means GDP per person carries more of GDP growth

| Period | Total GDP | ≈ | GDP per person | + | Population |
|---|:---:|:---:|:---:|:---:|:---:|
| 1870–2025 | 3.29% | ≈ | 1.88% | + | 1.39% |
| 1950–2025 | 3.08% | ≈ | 1.97% | + | 1.09% |
| 2000–2025 | 2.14% | ≈ | 1.36% | + | [0.77%] |

[The sum is not exact, because growth compounds within a year: $(1+g_Y) = (1+g_y)(1+g_L)$.]

The rows are the slider steps of the figure. The cross term g_y × g_L is tiny for small rates (0.019 × 0.014 ≈ 0.0003).

Since 1980, U.S. population growth has been below 1 percent a year, so growth in GDP per person is a larger part of GDP growth than in the nineteenth century. Note also that growth per person since 2000 (1.36 percent) is below the long-run average.

For the policy students: aging and slower population growth lower GDP growth even if each person's productivity grows as before. That matters for tax revenue and public pensions, which depend on total GDP, while living standards depend on GDP per person.

## The growth rules split output growth into its sources

$$Y = A\,K^{1/3}L^{2/3} \quad\Longrightarrow\quad g_Y = g_A + \tfrac{1}{3}g_K + \tfrac{2}{3}g_L \quad\Longrightarrow\quad g_y = g_A + \tfrac{1}{3}g_k$$

| One point faster growth of … | raises $g_Y$ by | raises $g_y$ by |
|---|:---:|:---:|
| productivity $A$ | 1 | [1] |
| capital $K$ | 1/3 | 1/3 |
| labor $L$ | 2/3 | −1/3 |
| capital and labor together | 1 | [0] |

[Per person, only productivity growth and capital per person remain, and capital counts one third.]

This is the textbook's case study with the production function of Chapter 4. The product rule used twice gives g_Y = g_A + g_(K^1/3) + g_(L^2/3); the power rule turns the last two into multiples. Dividing by L (the ratio rule) subtracts g_L, leaving g_y = g_A + (1/3)(g_K − g_L) = g_A + (1/3) g_k, where k = K/L.

Read the table: more workers with the same capital raise output but spread the capital thinner, so output per person falls by a third of a point. Scaling both inputs together raises output one for one but leaves output per person unchanged: constant returns to scale.

The book chapter's Your turn: with A growing at 1, K at 3 and L at 1 percent, the rules give 2.67 percent for Y. Chapters 4 to 6 build on this decomposition.

# Across countries and people

[Act III]

## Ghana and South Korea in 1960

[Notebook question 6 · 4 minutes]

[In 1960, income per person was 2,835 dollars in Ghana, and 1,997 dollars in South Korea.]

1. **Predict.** Which country was richer in 2022, and how many times richer: 3, 10, or 25 times?
2. **Test.** Run the cell, and compare the ends of the two lines.
3. **Explain.** Income also rose in Ghana. How often did it double in each country? Use this to explain the gap.

[**Finished early?** Write **"Botswana"** in the place of Ghana. It had 728 dollars in 1960. Did it fall behind too?]

Most students know that South Korea is rich today. Few know that Ghana was ahead in 1960. Let one student say what a visitor would have expected in that year.

The next slides give the answer. Collect predictions first.

## A difference of 4 points a year made South Korea ten times richer than Ghana

| Income per person | 1960 | 2022 | Growth a year | Doubles every |
|---|:---:|:---:|:---:|:---:|
| Ghana | \$2,835 | \$5,473 | 1.1% | 65 years |
| South Korea | \$1,997 | \$53,311 | [5.4%] | [13 years] |
| South Korea divided by Ghana | 0.7 | [9.7] | | |

[In 62 years, income almost doubled in Ghana. In South Korea, it doubled almost five times.]

Let a student compute the doublings with the Rule of 70: 70/5.4 is 13 years, so 62 years are between four and five doublings. 53,311 divided by 1,997 is 26.7, and 2 to the power of 5 is 32. For Ghana, 5,473 divided by 2,835 is 1.93: almost one doubling.

South Korea passed Ghana in 1967. In 1983, income in Ghana was only 1,918 dollars, below its level of 1960, and it has grown since then. So the average hides a long fall and a recovery.

For fast students: Botswana went from 728 to 21,097 dollars, 5.6 percent a year, a little faster than South Korea. Africa is not one story.

All numbers are from the Maddison Project Database 2023, in dollars of 2022.

## Some countries caught up, and others fell behind

[Data: [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023) (Bolt and van Zanden 2024), in 2022 dollars with the [BEA GDP deflator](https://fred.stlouisfed.org/series/A191RD3A086NBEA). Chart inspired by Fig. 3.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: GDP per person since 1870 on a ratio scale, one value per decade (the textbook's smoothing), for the U.S., the U.K., Japan, Argentina, South Africa, China and India. The menu adds a region; click a country in the legend to add or hide it, double-click to show it alone. The title compares Japan with the U.S.

Do live:

1. The U.K. and the U.S.: the U.K. was richest in 1870, fell behind between 1890 and 1900, and the two lines are roughly parallel since 1950.
2. Japan: a steep line after World War II, catching up with the U.K.
3. Argentina: good growth until about 1980, slow since.
4. Add South Korea from East Asia: a very steep line after 1960. Remind the room how to read the chart: on a ratio scale, parallel lines mean equal growth.

## Catching up takes decades of growth well above 2 percent

| Income per person, U.S. = 100% | 1950 | 2022 |
|---|:---:|:---:|
| South Korea | 7% | [71%] |
| Japan | 20% | [65%] |
| China | 5% | 33% |
| Argentina | 52% | [31%] |
| Ghana | 12% | 7% |

[Catching up is called **convergence**. It happens, but not by itself, and not everywhere.]

Read the table from the top: two countries came much closer to the U.S., China is on its way, and Argentina and Ghana fell behind. The U.S. itself grew by 1.9 percent a year from 1950 to 2022, so a country that grows by less falls behind.

How fast is fast? Japan grew by 5.9 percent a year from 1950 to 1990, China by 5.6 percent after 1978, and India by 4.4 percent after 1990. India had 13 percent of the U.S. level in 2019. Argentina has grown slowly since about 1980.

The levels are from the Maddison Project Database 2023, through the library of the book. The growth rates are the key numbers for Fig. 6. The title of the figure compares Japan with the U.S. since 1870: 33 percent then, and 65 percent in 2022.

The textbook reports faster growth for China and India; the Maddison Project has since revised both series down. Note the slowdown once a country gets close: Japan's growth fell sharply after 1990, near the frontier.

Ask: why would a poor country be able to grow faster than the leader? (It can adopt ideas and technologies that already exist; capital is scarce and so its return is high.) Chapter 5 turns this into a model.

## On a ratio scale, a gap that looks small can be large

[On a ratio scale, the line of China in 2019 is not far below the line of the U.S., so China must be close to the U.S. level.]

[China had about [30%] of U.S. GDP per person in 2019. On a ratio scale, equal distances are equal *ratios*: the gap is $1/0.30 \approx 3.3$ times, almost two doublings.]

The 30 percent is the book chapter's key number for Fig. 6 (2019). On a ratio scale the vertical distance between two lines is the log of their ratio: ln(3.3) ≈ 1.2, which is 1.74 doublings (2^1.74 ≈ 3.3).

Always read the tick labels. On a ratio scale, the distance from 10,000 to 20,000 is the same as from 40,000 to 80,000.

The same caution applies to Fig. 7 and Fig. 8, which put income on a ratio scale along the horizontal axis.

## Did poor countries grow faster than rich ones?

[Since 1960, did poor countries grow faster than rich ones, slower, or about the same?]

Ask for a show of hands. Then explain the chart to come: one dot per country; horizontal axis, GDP per person in 2023 relative to the U.S. (ratio scale); vertical axis, the average growth rate from a starting year to 2023.

Sample: the 111 countries of the Penn World Table with data since 1960 (the textbook's sample), minus Venezuela (see the notes of the next slide).

## Growth rates since 1960 range from −1 to +6 percent a year

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpe`, `pop`; Feenstra, Inklaar and Timmer 2015). Chart inspired by Fig. 3.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: each dot is a country. Horizontal: GDP per person in 2023, U.S. = 1, ratio scale. Vertical: average annual growth rate from the starting year to 2023, in percent. The play button and the slider step through starting years from 1960 to 2010; hover over a dot for the country.

Do live:

1. Start in 1960: South Korea, China, Singapore, Botswana and Taiwan at the top; the Democratic Republic of the Congo, the Central African Republic, Madagascar and Niger below zero.
2. Press play: by the starting years 2000 and 2010 the upward tilt disappears, and many poor countries grew as fast as rich ones or faster.

Data lesson: in the raw file Venezuela's GDP per person in 2023 appears to be about 0.1 percent of the U.S. level, which is impossible; its price data broke down during the hyperinflation. The book chapter drops it. Always look at your data before using it.

## Small differences in growth rates become enormous gaps

- Most countries grew by [1 to 3] percent a year from 1960 to 2023.
- Singapore grew by [5.9%] a year: income doubles every 12 years, and it rose [36-fold] in 63 years.
- Madagascar: −0.2% a year. Nicaragua: 0.5% a year.
- Be careful: the chart tilts upward, partly because fast growth made these countries rich *today*.

[Over a lifetime, a few points of growth a year decide between standing still and a new world.]

The Singapore, Madagascar and Nicaragua numbers are the book chapter's key numbers for Fig. 7. With the Rule of 70, 70 / 5.9 ≈ 12 years per doubling; 63 years are about five doublings, 2^5 = 32, close to the exact factor of 36.

Make it personal: in Singapore, young adults today are many times richer than their grandparents were at the same age; in Madagascar, slightly poorer.

The tilt caveat matters for policy discussion: you cannot conclude from the 1960 picture that being rich causes fast growth. The horizontal axis is the outcome of the growth on the vertical axis. With later starting years, there is no sign that poor countries are left behind on average.

## Count people, not countries

[Notebook question 7 · 4 minutes]

[In 1960, about 7 of 10 people lived in countries with an income per person below 5,000 dollars a year. In 2019, only 1 of 10.]

1. **Predict.** Where was this share in 1990: at 7, 4, or 2 of 10?
2. **Test.** Run the cell. Find 5,000 dollars on the horizontal axis, and compare the three lines.
3. **Explain.** The marked country is China. How does it explain when the share changed? What does the graph not tell us about poor people?

[**Finished early?** Write 2000 in the place of 1990. Where was China in that year?]

Explain the axes first. Countries stand in a row from the poorest to the richest, and each one adds its people. The height of the line at 5,000 dollars is the share of people in countries below that income. The dollars have the prices of 2021. The mind map of the title slide shows how low the share was in 2019, so the question is about the year between.

The next slides give the answer. Collect predictions first.

## The income distribution of the world moved far to the right

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpe`, `pop`; Feenstra, Inklaar and Timmer 2015). Chart inspired by Fig. 3.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

The graph of the notebook has the same axes, with dollars in the place of the U.S. level. The poverty line here is 5 percent of the U.S. level of 2019, about 3,400 dollars a year, so it is lower than the 5,000 dollars of question 7.

How to read it: countries are sorted from poorest to richest and their populations added up. Each curve shows the percentage of the world's population living in countries at or below each level of GDP per person (U.S. = 1 in 2019 for every year, ratio scale). The 1960 curve is always shown; the slider picks the second year. The dashed line is the poverty line, 5 percent of the 2019 U.S. level.

Do live:

1. Start at 2019: the curve sits far to the right of 1960.
2. Hover over the big vertical jumps: China and India, each with more than a billion people.
3. Step through the years: 64 percent below the line in 1970, 60 in 1990, 33 in 2000, 11 in 2010.

## The share of people in poor countries hardly moved until 1990, and then it fell to 1 of 10

| People in countries with an income … | 1960 | 1990 | 2019 |
|--------------------------------------------------|:------:|:------:|:------:|
| below 5,000 dollars a year (notebook) | 71% | [68%] | [10%] |
| below 5% of the U.S. level of 2019 (book) | 69% | 60% | 8.5% |

After 1990 came decades of fast growth in China and India. But an average hides the poor people inside a richer country.

[Count people: growth in two large countries changed the numbers of the whole world.]

Go back to the predictions. The first row is the notebook of the class: 70.8 percent in 1960, 68.3 in 1990, and 9.9 in 2019, so almost all of the fall came after 1990. The second row has the poverty line of the book, about 3,400 dollars a year: 68.7 percent in 1960, 59.7 in 1990, and 8.5 in 2019. In 2019, about 0.6 billion people were below it. With the distribution of 1960, it would have been 4.7 billion.

The marked country: China had 579 dollars per person in 1960, 1,935 in 1990, and 17,770 in 2019 (Penn World Table, prices of 2021).

The extra line: in 2000 the share was still 64 percent, because China was just below the line, with 4,714 dollars. With the lower line of the book, China had already crossed it, and the share was 33 percent. India crossed the 5,000 dollars after 2010.

The second row has the key numbers for Fig. 8 in the book, with our 110 countries; the textbook reports "2 out of 3" in 1960 and "less than 1 out of 12" in 2019.

Caveat: this measure uses each country's average income, so it ignores inequality within countries. Household-survey measures (such as the World Bank's poverty counts, Ch2) tell the same broad story of a large fall since 1990.

Ask: why does the curve jump? Because a whole country, all at the same average income, crosses the line at once. China crossing the line is hundreds of millions of people moving at once.

## Can policy start a growth take-off?

[What can a government do to turn slow growth into decades of catching up, like South Korea?]

### What the evidence suggests
- Take-offs are common. Few last for decades.
- Fast growers invested much, opened to trade, and stayed stable.
- In the long run, institutions that protect property matter.

### Why it is contested
- Most take-offs follow no clear reform: luck plays a role.
- Growth rates change far more than policies.
- What works in one country can fail in another.

The left column: Hausmann, Pritchett and Rodrik (2005, Journal of Economic Growth) find that growth accelerations of at least two points for eight years are frequent, but mostly not preceded by major reforms, and that many fade. The Commission on Growth and Development (2008, "The Growth Report", World Bank) studied the 13 economies that grew at 7 percent or more for 25 years and lists common features: openness to the world economy, macroeconomic stability, high saving and investment, markets to allocate resources, and committed governments. Acemoglu, Johnson and Robinson (2001, American Economic Review) argue that institutions explain much of the long-run income gaps.

The right column: Easterly, Kremer, Pritchett and Summers (1993, Journal of Monetary Economics) show that growth rates are much less persistent across decades than country characteristics, which points to shocks and luck.

Lucas (1988, Journal of Monetary Economics) framed the question the textbook closes with: is there something a government could do to make its economy grow like the fastest growers, and if so, what? Ask the students for their answer, and come back to it after Chapters 4 to 6.

## Growth has costs: pollution, depletion and climate

[Should countries grow more slowly to protect the environment, or grow first and clean up later?]

### Why growth can help
- Local pollution often rises early in development, and falls when incomes are higher.
- Richer countries can pay for cleaner technology.
- In the poorest countries, too little growth is the bigger threat to health.

### Why it is contested
- The improvement is not automatic. It needs laws that limit pollution.
- Carbon emissions do not fall with income in the same way, and their damage is global.
- GDP does not subtract the resources that we use up.

The left column is the "environmental Kuznets curve": Grossman and Krueger (1995, Quarterly Journal of Economics) find that several local pollutants first rise and then fall with income per person. The textbook's example is London, whose smog was deadly in the nineteenth and twentieth centuries and is far lower today.

The right column: Stern (2004, World Development) reviews the evidence and concludes that the inverse-U is weak or absent for many pollutants, and that declines reflect policy and technology rather than income itself. For greenhouse gases the costs fall on other countries and future generations, so markets alone do not correct them; Nordhaus (2019, American Economic Review, Nobel lecture) sets out the economics of climate policy.

Link to Ch2: GDP leaves out environmental damage, so "growth" as measured can overstate gains in welfare. Ask: which policy tools let a country grow while cutting emissions? (Carbon prices, standards, support for clean technology.)

## "Growth cannot go on forever"

[A skeptic says: "A planet with finite resources cannot keep 2 percent growth forever. Incomes would be 7 times higher in a century. Rich countries should aim for zero growth."]

[Reply: growth in GDP per person is mostly better ideas, not more materials. The damage to the environment is real, but it depends on what we produce and how, and policy can change that. And in poor countries, zero growth would stop the fall of poverty.]

Take the objection seriously. The factor of 7.2 is 1.02^100, from the slide on one percentage point in Act II. The objection goes back at least to "The Limits to Growth" (Meadows et al. 1972), and is renewed today in the "degrowth" literature.

The reply rests on what growth is. U.S. GDP per person has grown about 2 percent a year for 150 years. Much of what we buy today is services and information. Whether ideas can keep growth going is the subject of Chapter 6.

But the skeptic has a point: some resources, like a stable climate, are not priced, so growth can use them up. The answer is to price them (the slide on the costs of growth names the studies), not necessarily to stop growth. For the poorest countries, where the poverty count of Fig. 8 is concentrated, zero growth would mean no further escape from poverty.

Ask the policy students: what would you need to measure to know whether growth is sustainable?

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of the growth of one country, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: since 1990, did its income per person grow faster or slower than 2 percent a year?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Compute how many years its income needs to double. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The first and the second graph have dollars of different sources and years, so students compare growth, and not levels. A country whose income fell has no doubling time: this student can say how many years it takes to halve. Venezuela does not work in the second graph, because its prices are not reliable. The message in the notebook says so.

This question has no answer in the slides. Every student brings a different one.

## Back to the United States: what 16.8 times in 152 years means

- **The facts:** for most of history, income hardly changed. The U.S. was among the first to grow.
- **The mathematics:** with 1.87% a year, income doubles every 37 years: about four times, and $2^4 = 16$.
- **Across countries:** since 1960, Ghana grew by 1.1% a year, and South Korea by 5.4%.

[Still open: why 2 percent in the U.S., and why less or more in other countries? Chapters 4 to 6 look for an answer.]

Return to the 16.8 of the first slide and to the explanations on the board. Ask one student to explain the number now with the three acts, in three sentences.

Act I: the rise of question 2. In percent, growth was about the same before and after 1970.

Act II: 70 divided by 1.87 is 37 years for one doubling, and 152 divided by 37 is 4.1 doublings. Four doublings are a factor of 16, close to 16.8.

Act III: question 6. South Korea and Japan grew much faster than the U.S. for some decades. The growth of the U.S. is remarkable because it lasted for 150 years.

What the chapter does not explain is the growth rate itself. It gives the facts and the tools. The models start in the next chapter.

## What to remember from this chapter

- Sustained growth is recent and uneven: the Great Divergence.
- Constant growth multiplies: $y_t = y_0(1+\bar{g})^t$. Income doubles in about $70/g$ years.
- On a ratio scale, constant growth is a straight line, and its slope is the growth rate.
- Average growth is $(y_t/y_0)^{1/t} - 1$. For products add growth rates, for ratios subtract them.
- U.S. income grew by about 2% a year since 1870. Some countries caught up, and world poverty fell sharply.

Ask each student to write down one growth rate from today they will remember, and its doubling time. Good questions to seed for the next lectures: why did the U.K. take off first? Why did Korea catch up but not Argentina? Can 2 percent go on?

##

Walk the three branches of the mind map in about a minute each: the long-run facts (cyan), the mathematics of growth (lavender), across countries and people (green). Click the image to zoom in.

## Sustained growth is recent and uneven, and it compounds: a few points a year, kept up for decades, separate rich from poor

[Next: Chapter 4, A Model of Production]

Chapter 4 asks why some countries are so much richer than others at a point in time, with the production function Y = A K^(1/3) L^(2/3). The slide on the sources of output growth in Act II uses it already. It is not in the class version.

## Sources

- **Fig. 1, growth over the very long run.** [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023) (`gdppc`; Bolt, J. and J. L. van Zanden 2024, [doi:10.34894/INZBF2](https://doi.org/10.34894/INZBF2)); earliest years: [Maddison Database 2010](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-database-2010). Inspired by Fig. 3.1 in Jones (2024).
- **Figs. 2, 5 and 9, the United States.** BEA via FRED: [`GDPCA`](https://fred.stlouisfed.org/series/GDPCA), [`B230RC0A052NBEA`](https://fred.stlouisfed.org/series/B230RC0A052NBEA), [`A191RD3A086NBEA`](https://fred.stlouisfed.org/series/A191RD3A086NBEA), from 1929; Maddison Project Database 2023 before 1929 and for other countries. Fig. 5's dashed line is our least-squares fit. Inspired by Figs. 3.2, 3.5 and 3.9 in Jones (2024).
- **Figs. 3 and 4, constant growth.** Model figures adapted from Figs. 3.3 and 3.4 in Jones (2024).
- **Fig. 6, per capita GDP since 1870.** Maddison Project Database 2023, in 2022 dollars with the [BEA GDP deflator](https://fred.stlouisfed.org/series/A191RD3A086NBEA). Inspired by Fig. 3.6 in Jones (2024).
- **Figs. 7 and 8, growth and the world distribution.** [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpe`, `pop`; Feenstra, R., R. Inklaar and M. Timmer 2015, [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR)). Inspired by Figs. 3.7 and 3.8 in Jones (2024).
- **Growth take-offs.** Hausmann, R., L. Pritchett and D. Rodrik (2005), *Journal of Economic Growth* 10(4); Easterly, W., M. Kremer, L. Pritchett and L. Summers (1993), *Journal of Monetary Economics* 32(3); Acemoglu, D., S. Johnson and J. Robinson (2001), *American Economic Review* 91(5); Commission on Growth and Development (2008), *The Growth Report*, World Bank; Lucas, R. E. (1988), *Journal of Monetary Economics* 22(1).
- **The costs of growth.** Grossman, G. and A. Krueger (1995), *Quarterly Journal of Economics* 110(2); Stern, D. (2004), *World Development* 32(8); Nordhaus, W. (2019), *American Economic Review* 109(6); Meadows, D. et al. (1972), *The Limits to Growth*.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 3](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html).

## Three questions that the book answers

1. Income in Greece fell every year from 2008 to 2013. In which year could it be back at its old level? (Practice problem 2)
2. How many years does India need to reach half of the income of the United States? (Practice problem 3)
3. If families in Niger had as few children as families in Bangladesh, how much faster would income per person grow? (Practice problem 9)

[Read and run Chapter 3 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
