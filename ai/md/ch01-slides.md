# Lecture slides: 1. Introduction to Macroeconomics

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch01/

## In the United States, income per person is 25 times the income in Ethiopia

[25×]
[Income per person in the United States, compared with Ethiopia, in 2022]

[How can two countries be so far apart? And can the gap become smaller? These are questions of **macroeconomics**: the study of the economy as a whole.]

Ask the room first: who has lived in a country that is much richer or much poorer than this one? What was different in daily life? Collect two or three explanations for the gap and leave them on the board. The class comes back to this number before the end.

Give the number before the definition.

The 25.5 comes from the Maddison Project data in the book chapter (GDP per person in 2022 dollars). Then name the field: microeconomics studies single households, firms or markets; macroeconomics studies how their interactions add up to income, jobs and prices for a whole country. Macroeconomists still build on individual behavior ("microfoundations"), so the two fields are closer than separate courses suggest.

Tell the public-policy students why this matters to them: almost every big policy debate (minimum wages, stimulus, interest rates, deficits) is a macroeconomic question underneath.

## Today: three questions

- **The facts.** What do income, jobs, and prices look like in real countries?
- **The model.** How does an economic model turn a few assumptions into answers?
- **Long run, short run, policy.** How do growth and recessions differ, and what can a model say about policy?

These are the three acts of the lecture and the three branches of the chapter mind map on the title slide. Act I documents four stylized facts with live data. Act II builds the smallest possible model, a labor market, and runs experiments on it. Act III uses the long history of U.S. income to separate the long run from the short run, and closes with what models can and cannot do for policy.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch01/ch01-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 7 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch01-introduction-to-macroeconomics.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch01/ch01-class-notebook.ipynb", "sections": {"1.1.1": ["Measuring the facts: rates, ratios and the output gap", "measuring-the-facts-rates-ratios-and-the-output-gap"], "1.1.2": ["Growth rates and compound growth", "growth-rates-and-compound-growth"], "1.1.3": ["How a model works: the labor market", "how-a-model-works-the-labor-market"], "1.1.4": ["Extension: a minimum wage", "extension-a-minimum-wage"], "income": ["GDP per person in six countries", "fig.-1-gdp-per-person-in-six-countries"], "ratios": ["How much richer?", "key-numbers-how-much-richer"], "jobs": ["The employment-population ratio of the United States", "fig.-2-the-u.s.-employment-population-ratio"], "world": ["Employment around the world", "beyond-the-united-states-employment-around-the-world"], "inflation": ["Inflation in rich countries", "fig.-3-inflation-rates-in-certain-rich-countries"], "unemployment": ["Unemployment in the United States, Europe and Japan", "fig.-4-the-unemployment-rate-in-the-u.s.-europe-and-japan"], "1.6": ["What a model does", "what-a-model-does"], "1.7": ["The long run and the short run", "the-long-run-and-the-short-run"], "gap": ["The short run: the output gap", "the-short-run-the-output-gap"], "1.8": ["Solving a model: the labor market", "solving-a-model-the-labor-market"], "1.9": ["Concluding remarks", "concluding-remarks"]}};

# The questions and the facts

[Act I]

## Fact 1: income per person differs a lot across countries

**Income per person** is GDP divided by the number of people. **GDP** is the value of all goods and services that a country produces in a year.

| In dollars of 2022 | United States | Ethiopia |
|:------------------------------|:---:|:---:|
| Income per person, 2022 | 75,459 | 2,954 |

[Dollars of the same year make the years comparable: a higher number means more goods, and not higher prices.]

Let students do the division: 75,459 / 2,954 = 25.5. This is the number of the first slide.

Chapter 2 explains how GDP is measured. For today, one sentence is enough: what a country produces is also what its people earn, all together. So GDP per person is the income of an average person, and not of a typical one, because it says nothing about who gets the income.

The numbers come from the Maddison Project Database, a collection of estimates for many countries and many years.

The first question of the notebook looks at the same two countries over time. Do not say yet whether the gap was larger or smaller in the past.

## The gap of 25 times, then and now

[Notebook question 1 · 4 minutes]

[In 2022, income per person in the United States was 25 times the income per person in Ethiopia.]

1. **Predict.** Was the gap in the year 2000 smaller than in 2022, about the same, or larger?
2. **Test.** Run the cell. Point at the line of Ethiopia in 1950, in 2000, and in 2022.
3. **Explain.** Income in the United States grew before 2000 and after 2000. So what must be different about Ethiopia in the two periods?

[**Finished early?** Write **"South Korea"** in the place of Ethiopia. How far did it get by 2022?]

This is the first question of the course, so show the three steps once: write the prediction, run the cell, say why. The graph gives the United States the number 100. A country at 4 has 4 percent of its income, so the gap is 100 divided by 4, or 25 times.

The next slides give the answer. Collect predictions first.

## The gap was 59 times in 2000, and it has become smaller since then

| Income per person | 1950 | 2000 | 2022 |
|:------------------------------|:---:|:---:|:---:|
| United States | 19,662 | 59,201 | 75,459 |
| Ethiopia | 802 | 996 | 2,954 |
| Ratio | 24.5× | [59.4×] | 25.5× |

- **Before 2000:** income tripled in the United States. In Ethiopia it rose by only 24 percent.
- **After 2000:** income tripled in Ethiopia. In the United States it rose by 27 percent.

[A gap between countries is not fixed. It moves with the difference between two growth rates.]

Compare with the predictions of the room. The source is the Maddison Project Database 2023, in dollars of 2022. The first slide says 25, a round number for 25.5. The gap was largest in 2004, with 63 times.

The notebook shows the same facts in percent of the United States: Ethiopia had 4.1 percent in 1950, 1.7 percent in 2000, and 3.9 percent in 2022.

Growth from 1950 to 2000: 2.2 percent a year in the United States and 0.4 percent in Ethiopia. From 2000 to 2022: 1.1 and 5.1 percent. Act III explains how such numbers add up.

The extra line: South Korea had 6.6 percent of the income of the United States in 1950 and 71 percent in 2022.

## Six economies, 150 years: the gaps are huge and they change

[Data: [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023) (Bolt and van Zanden 2024), in 2022 dollars with the BEA GDP deflator (FRED). Chart inspired by Fig. 1.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Explain the scale first, because it comes back in Act III and in the notebook. On a ratio scale, equal distances are equal percentage changes: from 1,000 to 2,000 dollars is as far as from 10,000 to 20,000. So steady growth is a straight line, and a steeper line is faster growth.

How to read it: GDP per person in 2022 dollars, on a ratio scale, for the textbook's six economies. Hover to read a value.

Do live:

1. Point at the spread in any year: the richest has several times the income of the poorest.
2. Point at Japan: a fall during World War II, then very fast growth. China: nearly flat until 1950, then fast growth.
3. Click "linear scale": poor countries are squashed near zero and early growth disappears. Click back. This is why we use ratio scales for growth.
4. Use the menu to add a group (e.g. East Asia), or South Korea: about 1,288 dollars per person in 1950, poorer than Japan in 1870, yet it passed Japan by 2020.

## The data confirm one textbook claim and correct another

- The United States and Ethiopia: [25.5×] in 2022, as the textbook says. But it was [59×] in 2000.
- The United States today and a century ago: [5.8×] in the Maddison data, and not "more than 10 times". A gap of ten times takes us back to 1879.
- Steady growth is a straight line on a ratio scale. A steeper line means faster growth.

[Always check a claim with data, and say which data and which year you used.]

This slide belongs to the figure before it. The ratios come from the book chapter's "Key numbers" check of Fig. 1 (U.S./Ethiopia: 24.5 in 1950, 28.7 in 1980, 59.4 in 2000, 44.5 in 2010, 25.5 in 2022).

The "ten times richer than a century ago" claim fails in the Maddison data (5.8). With the BEA series used for Fig. 7 later, the same ratio is 8.1: different sources disagree, because estimating income a century ago is hard and sources measure prices differently. When sources disagree, report the range. This habit matters as much for policy analysts as for academics.

## Fact 2: a recession takes away jobs

| Three shares | What it counts | Feb. 2020 |
|:-------------------------|:----------------------------------------------|:-------------:|
| **Employment rate** $e$ | adults with a job, in % of all adults | 61.1% |
| **Participation rate** $p$ | adults who work or look for work, in % of all adults | 63.3% |
| **Unemployment rate** $u$ | adults who look for work, in % of those who work or look | 3.5% |

[A **recession** is a period in which the economy shrinks. How many jobs does it take away?]

Read the three rows slowly, because the words come back in many chapters. The numbers are for the United States, just before the pandemic. The employment rate is also called the employment-population ratio, and the figure has this name. The people who work or look for work are the labor force.

A student, a retired person, or a parent who stays at home and does not look for work is not unemployed: this person is outside the labor force.

Adults are people of 16 years and older in the U.S. data. Ask: is a fall of the employment rate by 2 points large or small? And by 10 points? Two points are 2 of 100 adults.

## Every recession lowers the employment rate; 2020 lowered it by 10 points

[Data: [BLS Employment-Population Ratio (`EMRATIO`)](https://fred.stlouisfed.org/series/EMRATIO) and [NBER recession dates](https://www.nber.org/research/business-cycle-dating), via FRED. Chart inspired by Fig. 1.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: monthly data since 1960; shaded bands are recessions. Hover over a recession's first month and over its lowest point.

Point at: the long rise from about 56 percent in the early 1960s to a peak of 64.7 percent in April 2000 (more women joining the labor force); the dip in every recession; the slow recovery after 2009; the Covid-19 collapse and quick bounce, which still has not returned to the February 2020 level of 61.1 percent.

Data note to share: October 2025 is missing, because the BLS did not run its survey during the federal government shutdown. The chart joins September and November.

## Covid-19 cut employment four times as much as any recession before 2007

- **Before 2007:** no recession lowered the employment rate by more than [2.4 points].
- **2007 to 2009:** [−4.5 points], and a slow recovery.
- **Covid-19:** [−9.9 points], from 61.1 to 51.2 percent in two months.

[The last two recessions had the sharpest job losses in more than 50 years.]

Each fall compares the ratio in the peak month with its lowest value up to two years after the trough, because employment often keeps falling after a recession ends.

These are numbers of the United States. The next question of the notebook asks whether other rich countries lost as many jobs.

## One pandemic, three countries

[Notebook question 2 · 4 minutes]

[In 2020, a pandemic kept customers at home. In the United States, the employment rate was 4 points lower than in 2019.]

1. **Predict.** And in Germany and Japan? Did the rate fall by about 4 points too, by 2 to 3, or by less than 2?
2. **Test.** Run the cell. Compare 2019 with 2020 for each country.
3. **Explain.** Customers stayed at home in all three countries. What can a firm or a government do so that people keep their jobs?

[**Finished early?** Write **"Spain"** in the list too. To which country is it similar?]

The graph shows one number for each year. The monthly fall of the last slide, 9.9 points, lasted only a short time, so the average of the year fell by less. Say this before students start.

The next slides give the answer. Collect predictions first.

## In Germany and Japan, far fewer people lost their job in 2020

| From 2019 to 2020, in points | United States | Germany | Japan |
|:------------------------------------------|:---:|:---:|:---:|
| Change of the employment rate | [−3.9] | −1.2 | [−0.3] |

- The pandemic was the same. The answer of the countries was not.
- Germany and Japan paid firms to keep their workers for fewer hours.
- In the United States, many more workers were sent home without a job.

[A shock does not decide alone how many people lose their job. Policy matters too.]

Compare with the predictions of the room. The numbers are yearly averages of the International Labour Organization, for people of 15 years and older: 60.5 to 56.6 percent in the United States, 59.4 to 58.1 in Germany, and 60.5 to 60.2 in Japan.

Three countries are not a proof, because they also differ in other ways. But the comparison shows which question to ask.

For policy students: what are the costs and the benefits of paying firms to keep workers? Benefits: people keep their job, their skills, and their income. Costs: public money, and workers may stay in firms that have no future.

The extra line: in Spain the rate fell by 1.9 points, more than in Germany and half as much as in the United States.

## A falling employment rate does not always mean rising unemployment

[The employment rate falls only when unemployment rises.]

[It also falls when people stop looking for work: $e = p\,(1-u)$. In April 2020, about 70% of the fall came from higher unemployment, and 30% from people who left the labor force.]

Definitions: employed E, unemployed U (no job but looking), labor force LF = E + U, adult population Pop. Unemployment rate u = U/LF, participation rate p = LF/Pop, employment-population ratio e = E/Pop. Dividing E = LF − U by Pop gives e = p(1 − u).

February 2020: p = 63.3 percent and u = 3.5 percent give e = 63.3 × 0.965 ≈ 61.1 percent. Taking logs, ln e = ln p + ln(1 − u), so the fall in e splits exactly into an unemployment part and a participation part: 71 percent and 29 percent in the book chapter's check.

Why it matters for policy: a falling unemployment rate can hide discouraged workers leaving the labor force. Watch both ratios.

## Fact 3: inflation comes in waves

$$\text{inflation} = 100 \times \frac{P_t - P_{t-1}}{P_{t-1}}$$

$P_t$ is the **price level** of year $t$: the price of a large basket of goods.

[In 2022, inflation in the United States was 8.0%. A basket that cost 100 dollars the year before cost 108 dollars.]

Inflation is the growth rate of the price level. It is about all prices together, and not about the price of one good.

Ask: who remembers a price that rose a lot in 2021 or 2022? Then ask which decade had the highest inflation in rich countries, and take a few guesses. Do not give the answer. The next question of the notebook compares three countries.

Inflation compounds: two years of 10 percent raise prices by 21 percent, and not by 20.

## The country with the fastest prices

[Notebook question 3 · 4 minutes]

[Germany, Japan, and the United States are rich countries. All three had years of high inflation after 1970.]

1. **Predict.** Which one had the highest inflation in a single year? Which one had the lowest inflation after 1990?
2. **Test.** Run the cell. Find the highest point of each line. Then look at the years after 1990.
3. **Explain.** Some people say that a country has high inflation because of its culture. Does the graph agree?

[**Finished early?** Write **"Argentina"** in the list too. What happens to the other three lines, and why?]

Ask for a show of hands for each country before students run the cell. Inflation of 8 percent means that a basket for 100 dollars costs 108 dollars one year later.

The next slides give the answer. Collect predictions first.

## Inflation peaked in the 1970s, stayed low for 30 years, then jumped

[Data: [World Bank WDI consumer-price inflation (`FP.CPI.TOTL.ZG`)](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG); U.S.: [BLS CPI (`CPIAUCNS`)](https://fred.stlouisfed.org/series/CPIAUCNS), via FRED; gaps from the [World Bank Global Inflation Database](https://www.worldbank.org/en/research/brief/inflation-database). Chart inspired by Fig. 1.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: annual inflation for the U.S., the U.K., the euro area and Japan; the dashed line is zero (below it, prices fall: deflation). Hover over 2022 to compare the four.

Do live: add Germany (peak of only 7.0 percent in 1973) and then Argentina; the axis widens to thousands of percent because prices rose 3,080 percent in 1989 (hyperinflation).

## Japan had the highest inflation of the three, and later the lowest

| | Germany | Japan | United States |
|:------------------------------|:---:|:---:|:---:|
| Highest year since 1970 | 7.0% (1973) | [23.2%] (1974) | 13.5% (1980) |
| Average, 1990 to 2019 | 1.8% | [0.5%] | 2.5% |

- The people of Japan did not become different people in twenty years.
- So the cause of inflation must be something that can change.

[High inflation is not the character of a country. Chapter 8 looks for the cause.]

Compare with the show of hands. Few students may vote for Japan, because the Japan that they know has stable prices.

The numbers come from the notebook (World Bank, consumer prices): Germany 7.03 in 1973, Japan 23.22 in 1974, the United States 13.5 in 1980. After 1990, Japan often had deflation: prices fell a little.

The extra line: Argentina had 3,080 percent in 1989, so the axis goes up to more than 3,000, and the other three lines become flat at the bottom. That is a lesson about graphs: always read the axis first. A rate of 3,080 percent multiplies prices by about 32 in one year.

## Three eras of inflation, and one runaway case

- **Peaks, 1974 to 1980:** Japan [23%] (1974), the U.K. [24%] (1975), and the U.S. [13.5%] (1980).
- **1990 to 2019:** about [2.5%] a year in the U.S., the U.K., and the euro area, and [0.5%] in Japan.
- **2021 to 2022:** a jump in all four. U.S. inflation was [8.0%] in 2022.
- **Argentina, 1989:** [3,080%]. Prices were multiplied by about 32 in one year.

[Why inflation rises, why it falls, and what a central bank can do about it: these are questions of the short run.]

The era averages are the book chapter's "Key numbers" for Fig. 3. The 8.0 percent for 2022 is higher than the value printed in the textbook, probably because the full-year figure was not yet available when the book was written.

Inflation compounds: a year of π percent multiplies prices by 1 + π/100. So 3,080 percent multiplies prices by 31.8, and two years of 10 percent raise prices by 21 percent, not 20.

## Is unemployment much higher in Europe, and was it always?

[How many times the U.S. rate is the unemployment rate in Europe? Was it once lower?]

The unemployment rate is the share of the labor force that is looking for work but has no job. "Europe" in the chart is the euro area of 12 countries (European Commission AMECO data). Ask for a guess: how many times the U.S. rate is the European rate over the last 20 years?

## Fact 4: since the 1980s, unemployment in Europe has been above the U.S. rate

[Data: [BLS `UNRATE`](https://fred.stlouisfed.org/series/UNRATE); Japan: [OECD `LRHUTTTTJPA156S`](https://fred.stlouisfed.org/series/LRHUTTTTJPA156S), via FRED; Europe: [European Commission AMECO (`ZUTN`)](https://economy-finance.ec.europa.eu/economic-research-and-databases/economic-databases/ameco-database_en); others: ILO via the World Bank. Chart inspired by Fig. 1.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Before you read the figure, ask: is unemployment higher in Europe or in the United States? Was it always so?

How to read it: yearly unemployment rates; the slider picks a period, which the chart shades, and the title reports Europe's average rate relative to the U.S. rate over that period.

Do live: start at 2006–2025 (about 1.6 times). Move the period to 1960–1979: Europe's rate was below the U.S. rate, on average just over half of it. Then use the menu to add Spain and Greece (above 26 percent in 2013, after the euro-area debt crisis) and Germany (from 10.5 percent in 2005 to 3.8 percent in 2025).

## Unemployment was once lower in Europe, and the gap opened around 1980

- **2006 to 2025:** the rate in Europe was [1.6×] the rate in the United States, on average.
- **Before 1979:** Europe had less unemployment. Since 1984 it has had more in every year, except 2020.
- **Inside Europe:** Spain and Greece passed 26% in 2013. Germany is now below the United States.

[The facts do not say why. For that, we need a model.]

In Japan the rate was never above 5.4 percent in these yearly data. Chapter 7 is about the labor market. Ask the policy students for hypotheses now: labor-market institutions (firing costs, unemployment benefits, wage bargaining), taxes on labor, the euro-area debt crisis. Note that the facts alone cannot tell these stories apart. That is the job of a model, which is where Act II begins.

Other big facts the chapter mentions but this lecture leaves for later: budget and trade deficits (the U.S. federal deficit reached 13.8 percent of GDP in 2020), currency crises and asset-price bubbles.

# How a model works

[Act II]

## Macroeconomics answers questions in four steps

1. **Document the facts** with data. We have just done this.
2. **Build a model:** a simple economy, written as a few equations.
3. **Compare** the model with the facts. Are the numbers right, and not only the signs?
4. **Run experiments:** change one input, and read the new outcome.

[A model leaves things out. It keeps only the forces that matter for the question.]

Step 3 is quantitative: a good model of rich and poor countries must predict not just that the U.S. is richer than Ethiopia, but roughly by how much.

Step 4 is what makes models valuable for policy. In the lab, a scientist can run a controlled experiment. A macroeconomist cannot rerun 2009 with a different policy; the model is where we run the experiment instead. We come back to this at the end.

## Meet Islandia, the imaginary country of this book

- Islandia is a small island country. **Harbor Boatworks** is its firm.
- People offer hours of work. A higher wage brings more hours.
- The firm hires hours. A higher wage makes it hire fewer.
- The wage settles where both sides want the same number of hours. This point is the **equilibrium**.

[In a real country everything changes at once. In Islandia we change one thing, and keep the rest fixed.]

Islandia comes back in every chapter, so introduce it well. It is invented, but its problems are real. Mainland is its neighbor: students meet it in Act III.

Draw supply and demand on the board: hours on the horizontal axis, the wage on the vertical axis. Supply slopes up, and demand slopes down. Ask a student to mark the equilibrium.

Ask: what happens if the wage is above this point? More hours are offered than hired. Leave the answer in words. The class comes back to it with a minimum wage.

## Every model turns inputs into outcomes

| | What it is | In Islandia |
|:------------------------------|:--------------------------------------------|:--------------------------------------------|
| **Parameter** | a number that we choose, and that stays fixed | how strongly people react to the wage |
| **Exogenous variable** | an input that follows a path that we set | the population, if it grows by 1% a year |
| **Endogenous variable** | an outcome that the model computes | the wage, and the hours of work |

[We choose the inputs. We never choose the outcomes.]

Introduce the three words slowly. They come back in every chapter.

- Parameters: inputs that stay fixed, unless we change them in an experiment. A minimum wage set by law is one of them.
- Exogenous variables: inputs that may change over time, along a path set in advance.
- Endogenous variables: the outcomes that the model solves for.

A way to remember: exogenous comes from outside of the model, and endogenous from inside.

Ask for each of these: is it an input or an outcome in our market? The wage (an outcome), a law on the minimum wage (an input), employment (an outcome).

## The labor market of Islandia is three equations

$$L^s = \bar{a}\,w + \bar{\ell} \qquad\quad L^d = \bar{f} - w \qquad\quad L^s = L^d$$

- **Supply** $L^s$: people offer $\bar{\ell} = 30$ hours at a wage of zero, and $\bar{a} = 2$ more for each dollar of the wage $w$.
- **Demand** $L^d$: the firm wants $\bar{f} = 60$ hours at a wage of zero, and 1 hour less for each dollar.
- **Equilibrium:** supply equals demand.

[Three equations, and three unknowns: $L^s$, $L^d$, and $w$. A bar marks a parameter.]

Read each equation as a sentence. The parameters are the letters with a bar: a-bar is how many extra hours people offer when the wage rises by one dollar, l-bar is what they offer at a wage of zero, and f-bar is what the firm would hire at a wage of zero.

Test it with one number: at a wage of 5, people offer 2 × 5 + 30 = 40 hours, and the firm wants 60 − 5 = 55. So the wage is too low, and it rises.

Do not solve the model yet. The next question of the notebook runs an experiment first, in a village of Islandia with fewer people. The slide after it has the solution in steps.

## Firms want more workers

[Notebook question 4 · 4 minutes]

[In a village of Islandia, the wage is 10 dollars, and 20 people work. Then a large order arrives. At every wage, firms want 6 more workers.]

1. **Predict.** How many people work now: 20, 24, or 26? And the wage?
2. **Test.** Move the slider **a_d**, the demand for workers, from 30 to 36.
3. **Explain.** Why does the wage move at all? What does it do to the plans of the people, and of the firms?

[**Finished early?** Go back to 30. Move **a_s** to 6: people ask for more pay. What rises, and what falls?]

This is the first model with sliders. Employment is on the horizontal axis and the wage on the vertical one. A dashed line shows the market before the change. In the equations of the last slide, the village has a = 2, l = 0, and f = 30. The library writes demand and supply with the wage on the left side, so a_d is f.

The next slides give the answer. Collect predictions first.

## Firms want 6 more workers, and 4 of them come

| The village | Before | After the order |
|:------------------------------|:---:|:---:|
| Wage | 10 | [12] |
| People who work | 20 | [24] |

- At a wage of 10, firms now want 26 workers, but only 20 people offer work. So the wage rises.
- A higher wage brings 4 more people. It also makes firms give up 2 of the 6 jobs.

[A rise in demand is shared between pay and jobs. We changed one input, and the model computed both.]

Compare with the predictions. 26 is the common wrong answer: it forgets that the wage moves. 20 forgets that people react to the wage.

In the letters of the last slide, the village has a = 2, l = 0, and f = 30, and the order raises f to 36. Supply is 2w and demand is 36 − w, so w = 12 and employment is 24. The wage takes one third of the shift, and employment two thirds.

The extra line: with a_s at 6, the wage is 14 and 16 people work. People ask for a higher wage, so the supply curve moves, and the wage and employment move in opposite directions. A table in a few slides shows both cases.

## The wage of Islandia is 10, in five lines

| Step | Reason |
|:----------------------------------------------|:------------------------------------------------------|
| $\bar{a}\,w + \bar{\ell} = \bar{f} - w$ | supply equals demand |
| $(1+\bar{a})\,w = \bar{f} - \bar{\ell}$ | the wage on the left side, the rest on the right side |
| $w^* = (\bar{f} - \bar{\ell})\,/\,(1+\bar{a})$ | divide by $1+\bar{a}$; a star marks the equilibrium |
| $L^* = \bar{f} - w^*$ | the firm hires what it wants at this wage |
| $w^* = 30/3 = 10$ and $L^* = 60 - 10 = 50$ | with $\bar{a} = 2$, $\bar{\ell} = 30$, and $\bar{f} = 60$ |

[The wage is high when the firm wants many hours, compared with the hours that people offer anyway.]

Write the first line on the board, and let students do the second one. The third line is a key result of the chapter, equation (6).

Put the wage into the fourth line to get employment with the parameters only, equation (7): L* = (a f + l) / (1 + a) = 150 / 3 = 50. The supply curve gives the same number: 2 × 10 + 30 = 50.

In words: employment is a weighted average of f-bar and l-bar, with the weight a / (1 + a) on f-bar. The more people react to the wage, the closer employment gets to what the firm would like to hire.

This is the pattern of all models in this book: write the equations, solve them for the endogenous variables, and then change one input. The full derivation is in the book chapter, in the Model overview.

## A demand shift moves the wage and employment together

[Supply-and-demand model of the labor market. Adapted from Fig. 1.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: employment L on the horizontal axis, the wage w on the vertical axis; supply slopes up, demand slopes down; the dot is the equilibrium, and the title reports w* and L*. The slider sets f̄, labor demand at a zero wage.

Do live: move f̄ from 60 to 65 and read the title: the wage is 11.67 and employment 53.33. Then to 70: both rise again. Move it down: both fall.

## Supply and demand shifts have opposite effects on the wage

| A rise of 3 in … | Wage $w^*$ | Hours $L^*$ | The curve that moves |
|:-------------------------------------|:------------:|:------------:|:--------------------------|
| $\bar{f}$: the firm wants more hours | [10 → 11] | 50 → 52 | demand, to the right |
| $\bar{\ell}$: people offer more hours | [10 → 9] | 50 → 51 | supply, to the right |

[More demand raises pay and jobs. More supply raises jobs and lowers pay.]

These are the numbers of Islandia, so 50 hours are the start. Ask before you show the second row: more people come to live in Islandia. What happens to the wage?

Read the comparative statics off the solution: ∂w*/∂f̄ = 1/(1 + ā) = 1/3 and ∂w*/∂ℓ̄ = −1/(1 + ā) = −1/3. w* and L* are straight lines in f̄ and ℓ̄, so the coefficients are the effects. A rise in f̄ raises w* by 1/(1 + ā) and L* by ā/(1 + ā): with ā = 2, one third goes to pay and two thirds to jobs. A rise in ℓ̄ (for example population growth) raises employment but lowers the wage.

Ask: how would you test this? You would need to know whether a change in wages and jobs came from demand or from supply. That identification problem runs through all of empirical macroeconomics.

## A minimum wage in the village

[Notebook question 5 · 4 minutes]

[Firms want as many workers as at the start, so the wage is again 10 dollars, and 20 people work. Then a new law says that nobody may pay less than 14 dollars.]

1. **Predict.** How many people look for a job and find none: 4, 8, or 12?
2. **Test.** Move the slider **w_bar**, the lowest wage that the law allows, from 10 to 14.
3. **Explain.** Who are the people without a job? Did all of them work before the law?

[**Finished early?** Move **w_bar** to 8. What does the law change now, and why?]

The page calls w_bar the rigid wage: the wage cannot fall below it. The text above the graph asks about a_d. Tell students to leave a_d alone. The last line under the graph counts: N people want to work, L people work, and U is the difference.

The next slides give the answer. Collect predictions first.

## A minimum wage of 14 leaves 12 people without a job

| The village | Wage of 10 | Minimum wage of 14 |
|:------------------------------------------|:---:|:---:|
| People who want to work | 20 | 28 |
| People who work | 20 | 16 |
| People who find no job | 0 | [12] |

- 4 people lose their job, because firms hire less.
- 8 more people look for a job, because it pays more.
- The other 16 earn 40 percent more than before.

[A minimum wage below the market wage changes nothing. We say that it does not **bind**.]

Compare with the predictions. A common wrong answer is 4, the jobs that are lost. The other 8 did not work before the law: at a wage of 14 they want to.

Supply at 14 is 2 × 14 = 28, and demand is 30 − 14 = 16.

The extra line: at 8, the law forbids nothing that happens. The wage stays at 10, and everybody who wants to work at this wage has a job.

Say it clearly: this is the prediction of this model. A policy slide in Act III asks what the model leaves out, and what the evidence says.

## Inputs go in, the model works out the outcomes

[Live mini-model of the labor market. Adapted from Fig. 1.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Now back to Islandia as a whole, with 50 hours of work at a wage of 10. The figure shows the three words of this act: the inputs on the left, the model in the middle, and the outcomes on the right.

How to read it: the left box holds the inputs (parameters and the minimum wage), the middle box is the model, and the right box shows the outcomes it computes. The slider sets the minimum wage.

Do live: start at a low minimum wage (nothing changes), then move it to 10, then 12 (48 hours of work, and 6 hours that find no buyer), then 15. Ask after each step: did we choose the wage or employment? No: we only changed an input, and the model computed them. That is what "endogenous" means, and what running an experiment means.

## A binding minimum wage creates unemployment of $(1+\bar{a})$ hours per dollar

$$U = L^s - L^d = (1+\bar{a})\,(\bar{w}_{\min} - w^*)$$

For each dollar above the market wage $w^*$:

- the firm hires [1 hour] less,
- people offer [$\bar{a} = 2$ hours] more,
- so unemployment $U$ rises by $1 + \bar{a} = 3$ hours.

[Islandia with a minimum wage of 12: $3 \times 2 = 6$ hours. The village with 14: $3 \times 4 = 12$ people.]

The formula holds only when the minimum wage is above the market wage. If it is lower, U is zero.

Derivation: at the floor, supply is ā·w_min + ℓ̄ and demand is f̄ − w_min. Subtract and use f̄ − ℓ̄ = (1 + ā)w* from the solution. Employment is read off demand, because nobody can make the firm hire more hours than it wants at that wage.

No curve moves: the floor is a horizontal line, and the market slides up the demand curve. A floor below w* has no effect at all.

## A minimum wage does not move a curve

[Firms hire less, so the minimum wage moves the demand curve to the left.]

[No curve moves. At each wage, the firm still wants the same hours. The wage is higher, so the firm moves *along* its curve. A curve moves only when something else changes, such as a large order.]

This is a common mistake with supply and demand.

Go back to the two experiments. In question 4 an order arrived, and firms wanted more workers at every wage: the curve moved. In question 5 the law changed the wage: the curve stayed, and the market moved along it. In the graph of the notebook, the lines are in the same place before and after the law.

A quick test for the class. The population grows: does a curve move? Yes, supply. The wage rises because of an order: does supply move? No, people move along their curve.

# Long run, short run and policy

[Act III]

## The long run: how fast does income grow?

[Income per person in the United States has risen for 150 years. How fast, and how steadily?]

Introduce potential output: what the economy would produce if all prices could adjust and all workers and machines were in normal use. Ask for a guess of the average growth rate of U.S. income per person since 1870.

## U.S. income per person grew about 1.9% a year for over 150 years

[Data: BEA via FRED ([`GDPCA`](https://fred.stlouisfed.org/series/GDPCA), [`B230RC0A052NBEA`](https://fred.stlouisfed.org/series/B230RC0A052NBEA), [`A191RD3A086NBEA`](https://fred.stlouisfed.org/series/A191RD3A086NBEA)); CBO potential GDP ([`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT)); before 1929 and other countries: Maddison Project 2023. Chart inspired by Fig. 1.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Say what the two words of this act mean. The long run is about growth over decades. The short run is about the ups and downs over a few years. Potential output, the dashed line, is what the economy produces with normal use of its workers and machines. A slide after the next question defines it.

How to read it: real GDP per person in 2022 dollars on a ratio scale; the solid line is actual output and the dashed line is potential output. A straight line means steady growth.

Point at the three features that organize the whole textbook: the long run (the enormous, almost straight rise), the short run (the swings of actual output around potential, visible mainly in the Great Depression and World War II) and the future (will the line continue?).

Do live: use the menu to choose Japan (2.1 percent a year from 1870 to 2022) and Argentina (only 1.4 percent; its income fell from about half of the U.S. level in 1870 to less than a third in 2022).

## One point more, for a hundred years

[Notebook question 6 · 4 minutes]

[Islandia and its neighbor Mainland begin with the same income per person. It grows by 2 percent a year in Islandia, and by 3 percent in Mainland.]

1. **Predict.** After 100 years, is Mainland 1.1 times, 2 times, or 2.7 times as rich as Islandia?
2. **Test.** Write down the income of year 100. Move the slider **g** from 0.02 to 0.03, and read it again.
3. **Explain.** One point a year for 100 years: why is the answer not simply 100 percent more?

[**Finished early?** Which rate makes income about ten times as large in 100 years?]

Income begins at 1, so the number of year 100 says how many times income has multiplied. The dotted line shows growth without compounding: use it for the step Explain.

The next slides give the answer. Collect predictions first.

## Small growth rates compound into large differences

$$y_t = y_0\,(1+g)^t$$

| Growth rate $g$ | 1% | 2% | 3% | 5% |
|:----------------------------------------|:---:|:---:|:---:|:---:|
| Years to double: about $70$ divided by the rate | 70 | 35 | 23 | 14 |
| Income after 100 years, if it begins at 1 | 2.7 | [7.2] | [19.2] | 131.5 |

[Mainland is $19.2 / 7.2 = 2.7$ times as rich as Islandia. Each year adds to a level that already contains all past growth.]

Compare with the predictions. Twice as rich is the common wrong answer: it adds one point a year, 100 times. But the extra income grows too. In the notebook, the dotted line shows growth without compounding: after 100 years at 3 percent it is at 4, and not at 19.2.

The letters: y is income per person, t is the year, y_0 is income at the start, and g is the growth rate. The rule in the first row is called the rule of 70.

The extra line: about 2.3 percent. The slider goes in steps of 0.002, so students find 8.8 times with 2.2 percent and 10.7 times with 2.4 percent.

Compound growth: substitute y_1 = y_0(1 + g) into y_2 = y_1(1 + g), and so on. Solving for g gives the average annual growth rate between two years: g = (y_T / y_0)^(1/T) − 1. Logs turn compound growth into a straight line: ln y_t = ln y_0 + t ln(1 + g), which is why a ratio scale shows steady growth as a straight line.

Rule of 70: doubling means (1 + g)^T = 2, so T = ln 2 / ln(1 + g) ≈ 0.70/g. The exact doubling times are 69.7, 35.0, 23.4 and 14.2 years.

Ask: how much richer is a country after 100 years at 2 percent rather than 1 percent? 7.2 versus 2.7 times, almost three times as rich.

## Growth of 1.9% a year multiplied U.S. income by 17

- From [\$4,634] per person in 1870 to [\$77,942] in 2022.
- At 1.9% a year, income doubles about every $70/1.9 \approx$ [37 years].
- To rise tenfold in the next century, it must grow by [2.3%] a year.
- Half a point more, for 150 years, makes a country twice as rich as its neighbor.

[The **long run** is about growth: why living standards rise, and why some countries grow faster than others.]

The rate is 1.87 percent a year from 1870 to 2022, and 1.88 percent from 1870 to 2025.

A student may ask why the United States had 75,459 dollars in 2022 in Act I and has 77,942 here. The first number is from the Maddison Project, and the second one from the official accounts of the United States. Two sources, two estimates.

The textbook rounds the growth rate to 2 percent and reports 4,200 dollars for 1870. Our 1870 value is about 10 percent higher because it uses newer historical estimates (Maddison) before 1929.

Small differences compound: in logs, relative income changes by about t(g_1 − g_2), so 0.005 × 150 = 0.75, a factor of e^0.75 ≈ 2.1.

At the historical rate, income would rise by a factor of about 6.4 in the next century; a tenfold rise needs 2.33 percent a year. Is that plausible? That question motivates the growth chapters (Chapters 3 to 6).

## The short run: how far does output stray from potential?

**Potential output** $Y^{pot}$ is what an economy produces with normal use of its workers and machines.

$$\text{output gap} = 100 \times \left(\frac{Y}{Y^{pot}} - 1\right)$$

$Y$ is actual output, GDP. The gap is below zero in a recession, and above zero in a boom.

[In which years was output in the United States furthest from its potential?]

We cannot see potential output. It is an estimate, and it changes when new data arrive.

Define the output gap: gap = 100 × (Y/Y^pot − 1), negative in recessions and positive in booms. Ask students to guess the deepest gap and the year. The next slide has the figure.

## Output gaps are small, except in a depression or a war

[Data: BEA via FRED ([`GDPCA`](https://fred.stlouisfed.org/series/GDPCA), [`B230RC0A052NBEA`](https://fred.stlouisfed.org/series/B230RC0A052NBEA)); CBO potential GDP ([`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT)) from 1949, a smooth trend before. Chart inspired by Fig. 1.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the gap for every year; the slider picks a year, and the title converts that year's gap into dollars per person and for a family of four.

Do live: move to 1933, 1944, 1982 and 2009. Before 1949, potential output is a statistical trend rather than a CBO estimate, so read the early years with care.

## A gap of a few percent is thousands of dollars per family

- **Great Depression, 1933:** [−17%]. **Second World War, 1944:** [+23%].
- **Since 1949:** never more than about [6%]. The deepest year was 1982.
- **2009:** [−4.7%]. That is \$3,100 per person, or \$12,300 for a family of four.

[The **short run** is about ups and downs: why output falls below its potential, and what policy can do.]

The textbook reports a 2009 gap of about 6 percent (4,000 dollars per person). With today's revised data it is 4.7 percent: statistical agencies revise their estimates of the past as new information arrives.

The short-run chapters (9 to 15) study why output deviates from potential and how monetary and fiscal policy respond.

## Potential output is not the most an economy can produce

[Potential output is the maximum. Actual output can only fall short of it.]

[It is what an economy produces with *normal* use of people and machines. Output can be higher: in 1944 it was 23% above potential, because people and machines worked much more than usual for the war.]

A positive gap is a boom, and booms tend to come with rising inflation, a theme of the Phillips-curve chapter. So both signs of the gap are a policy concern, not only recessions.

## A minimum wage is a parameter that policy chooses

[Should the minimum wage rise? Who gains, and who loses?]

### What our model predicts
- Workers who keep their job earn more.
- Firms hire less, and unemployment rises.
- Below the market wage, nothing changes.

### What it leaves out
- Large employers can set low wages. Then a minimum wage can raise employment.
- Prices, training, and workers who quit.
- Many studies find small job losses after moderate increases. The debate is open.

Use this to practice step 3 (compare the model with the facts) and to show that a simple model is a benchmark, not a verdict.

The competitive model predicts job losses. With monopsony (an employer that sets wages because workers have few alternatives), a moderate floor can raise both pay and employment. Influential empirical work includes Card and Krueger (1994) on fast-food jobs in New Jersey and Pennsylvania, and Cengiz, Dube, Lindner and Zipperer (2019), which finds that the number of low-wage jobs changed little after moderate state minimum-wage increases. Other studies find larger losses, especially for large increases or for young workers. Present the debate as open.

Discussion question for policy students: what would you need to measure to apply the model to your country? (How strongly labor supply and demand respond to the wage, and where the floor sits relative to the market wage.)

## Macro policy has no parallel universe, so we use models

[How much did the U.S. stimulus of 2009, about \$800 billion of public money, help?]

- Unemployment rose more than the forecasts said. Did the stimulus fail, or was the crisis worse than people knew?
- To know, we need a second United States without the stimulus. It does not exist.
- A model stands in for it. It shows its assumptions, so others can check them.

[Models do not end a debate. They make clear what it is about.]

This is the key limitation of step 4. Controlled experiments are the norm in much of science, but macroeconomic policy happens once, in one economy. That is why there is so much honest debate over macroeconomic policy: the counterfactual must be inferred, from models and from comparisons across countries and periods.

Ask: what evidence would convince you that the stimulus worked? (Comparisons across U.S. states with different amounts of spending, comparisons with other countries, model-based estimates of multipliers.) Fiscal policy is studied in the stabilization and government chapters.

## "A model with one wage and no schooling is too simple to be useful"

[A skeptic says: "Real labor markets have millions of jobs, skills, and places. A model with one wage tells us nothing."]

[Reply: a map that shows everything is useless. The model isolates one mechanism. It says what drives the result, and what we must measure. Then we can test it with facts, and add what is missing.]

A map at the scale of 1:1 is useless. Abstraction lets us focus on the forces that matter for a question. The test of a model is step 3: does it fit the facts it was built for, quantitatively? When it does not, we add the missing piece (skills, firms with wage-setting power, geography) and check again.

## Two minutes about one country

[Notebook question 7 · to present after class · 4 minutes]

[Tell the story of one country with one graph and one number. Choose a country that you know, or one that you want to know.]

1. **Choose.** Write what you expect: did it come closer to the income of the United States, were its prices calm, and do most adults have a job?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and one question that you want this course to answer.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. For the United States, the first graph does not work, because it is the country of comparison: these students write another name there. Keep the questions that students write: they show what the class wants to learn.

This question has no answer in the slides. Every student brings a different one.

## Back to Ethiopia: what can we say about the gap of 25 times?

- **Act I, the fact:** the gap was 59 times in 2000, so it can become smaller.
- **Act II, the model:** income is an outcome. To explain it, we need the right inputs.
- **Act III, growth:** since 2000, income grew by [5.1%] a year in Ethiopia and [1.1%] in the United States. At these rates, it closes in [84 years].

[Will these rates last? Why some countries grow fast is the first big question of this course.]

Return to the explanations on the board from the start of the class. Ask one student: which of them are facts, and which ones need a model?

The numbers: from 2000 to 2022, income per person went from 996 to 2,954 dollars in Ethiopia, and from 59,201 to 75,459 in the United States (Maddison Project Database 2023, dollars of 2022). That is 5.07 and 1.11 percent a year.

The 84 years: the ratio of 25.5 must become 1. Each year it falls by the factor 1.0507 / 1.0111 = 1.039. So the time is ln(25.5) / ln(1.039) = 84 years. With the rule of 70, the ratio halves about every 18 years, and 25 is between four and five halvings.

This is a calculation, and not a forecast. Growth usually slows down when a country gets closer to the richest ones. Practice problem 3 of the book does the same for China.

What the class still cannot say: why Ethiopia began to grow, and why the United States grew before. Chapters 3 to 6 are about these two questions, and Chapters 4 to 6 build the models.

## What to remember from this chapter

- **Facts first:** gaps in income are huge, recessions take away jobs, and inflation comes in waves. All of them can change.
- **A model** turns parameters and exogenous variables into outcomes. We change an input, and read the result.
- **Labor market:** more demand raises pay and jobs. A minimum wage above $w^*$ creates unemployment in this model.
- **Long run:** growth compounds. **Short run:** the output gap measures ups and downs.

Ask each student to write the one idea that surprised them most.

The two formulas of the chapter to keep: the wage of the labor market, w* = (f − l) / (1 + a), and compound growth, y_t = y_0 (1 + g)^t.

##

Walk the three branches of the mind map in about a minute each: the facts (cyan), how a model works (lavender), long run, short run and policy (green). Click the image to zoom in.

## Big facts, small models: we choose the inputs, compute the outcomes, and run the experiments that a real economy cannot run

[Next: Chapter 2, Measuring the Macroeconomy]

Chapter 2 explains how GDP, the measure behind most of today's charts, is defined and measured.

## Sources

- **Fig. 1, GDP per person.** [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023), Groningen Growth and Development Centre (Bolt and van Zanden 2024, [doi:10.34894/INZBF2](https://doi.org/10.34894/INZBF2)); [BEA GDP deflator (`A191RD3A086NBEA`)](https://fred.stlouisfed.org/series/A191RD3A086NBEA), via FRED. Inspired by Fig. 1.1 in Jones (2024).
- **Fig. 2, employment-population ratio.** [BLS Current Population Survey (`EMRATIO`)](https://fred.stlouisfed.org/series/EMRATIO), via FRED; [NBER business cycle dates](https://www.nber.org/research/business-cycle-dating); Germany and Japan: ILO modelled estimates ([`SL.EMP.TOTL.SP.ZS`](https://data.worldbank.org/indicator/SL.EMP.TOTL.SP.ZS)), via the World Bank. Inspired by Fig. 1.2 in Jones (2024).
- **Fig. 3, inflation.** [World Bank WDI (`FP.CPI.TOTL.ZG`)](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG); [BLS CPI (`CPIAUCNS`)](https://fred.stlouisfed.org/series/CPIAUCNS), via FRED; [World Bank Global Inflation Database](https://www.worldbank.org/en/research/brief/inflation-database) (Ha, Kose and Ohnsorge). Inspired by Fig. 1.3 in Jones (2024).
- **Fig. 4, unemployment.** [BLS `UNRATE`](https://fred.stlouisfed.org/series/UNRATE) and [OECD `LRHUTTTTJPA156S`](https://fred.stlouisfed.org/series/LRHUTTTTJPA156S), via FRED; [European Commission AMECO (`ZUTN`)](https://economy-finance.ec.europa.eu/economic-research-and-databases/economic-databases/ameco-database_en); [ILO modelled estimates (`SL.UEM.TOTL.ZS`)](https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS), via the World Bank. Inspired by Fig. 1.4 in Jones (2024).
- **Figs. 6 and 8, labor-market model.** Adapted from Figs. 1.6 and 1.8 in Jones (2024).
- **Fig. 7, U.S. GDP per person and the output gap.** BEA via FRED ([`GDPCA`](https://fred.stlouisfed.org/series/GDPCA), [`B230RC0A052NBEA`](https://fred.stlouisfed.org/series/B230RC0A052NBEA), [`A191RD3A086NBEA`](https://fred.stlouisfed.org/series/A191RD3A086NBEA)); [CBO potential GDP (`GDPPOT`)](https://fred.stlouisfed.org/series/GDPPOT), via FRED; Maddison Project Database 2023. Inspired by Fig. 1.7 in Jones (2024).
- **Minimum-wage evidence.** Card, D. and A. Krueger (1994), *American Economic Review* 84(4); Cengiz, D., A. Dube, A. Lindner and B. Zipperer (2019), *Quarterly Journal of Economics* 134(3).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 1](https://quarcs-lab.github.io/macro102-site/notebooks/ch01-introduction-to-macroeconomics.html).

## Three questions that the book answers

1. When could income per person in China reach the income of the United States? (Practice problem 3)
2. How many countries were poorer in 2022 than in 1950, and which ones? (Practice problem 5)
3. A government can pay firms to hire people, or set a minimum wage. Both raise the wage to 12. Who pays in each case? (Practice problem 8)

[Read and run Chapter 1 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch01-introduction-to-macroeconomics.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
