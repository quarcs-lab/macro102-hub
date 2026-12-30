# Lecture slides: D. Growth and Development Accounting

The deck: https://quarcs-lab.github.io/macro102-site/slides/appD/

## A worker in Mexico fell from two thirds to less than one third of the U.S. level

[66% → 29%]
[Output of a worker in Mexico, in percent of the output of a worker in the United States, in 1970 and in 2023]

[Mexico has many more machines and workers than in 1970. So why did it fall behind?]

Ask the room: what do you think Mexico did not have enough of? Machines, schools, or something else? Collect two or three explanations and leave them on the board. The class comes back to this number before the end, with one explanation from each act.

The number compares two countries in the same year, in the same international prices (Penn World Table 11.0, output per worker). It does not say that a worker in Mexico produces less than half of what a worker produced in 1970. In dollars of 2021 it was 46,129 in 1970 and 43,660 in 2023, so almost the same. In the United States it went from 69,485 to 149,427.

The mind map on the title slide shows some results: the growth of the United States, China, and Mexico, and the numbers 0.71 and 16 percent. The questions of the notebook use other numbers, but do not leave the map on the screen for a long time.

## Today: three questions

- **Data.** What can we measure in every country, and which numbers can we compare?
- **Growth accounting.** Why did a country grow? How much came from more capital, more workers, and higher productivity?
- **Development accounting.** Why is one country so much poorer than another? Is it capital, schooling, or productivity?

These are the three acts of the deck and the three branches of the mind map on the title slide: the Penn World Table and the framework (cyan), growth accounting (lavender), development accounting (green).

Both methods are accounting, not explanation. They say where the differences show up in the production function, not why an economy invested, schooled or innovated more. Chapters 5 and 6 explain the why.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appD/appD-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appD/appD-class-notebook.ipynb", "sections": {"D.1": ["Two questions, two methods", "d.1-two-questions-two-methods"], "D.2": ["Setup", "d.2-setup"], "D.3": ["The Penn World Table", "d.3-the-penn-world-table"], "D.4": ["Growth accounting: the theory", "d.4-growth-accounting-the-theory"], "D.5": ["Growth accounting for one economy", "d.5-growth-accounting-for-one-economy-step-by-step"], "D.6": ["Growth accounting for your countries", "d.6-growth-accounting-for-your-countries"], "D.7": ["Averages over periods and decades", "d.7-averages-over-periods-and-decades"], "D.8": ["Development accounting: the theory", "d.8-development-accounting-the-theory"], "D.9": ["Development accounting for your countries", "d.9-development-accounting-for-your-countries"], "D.10": ["How much do inputs explain?", "d.10-how-much-do-inputs-explain"], "D.11": ["Hours, labor shares, and natural resources", "d.11-robustness-hours-labour-shares-and-natural-resources"], "D.12": ["Go further", "d.12-go-further"], "D.13": ["Concluding remarks", "d.13-concluding-remarks"]}};

## Two methods, one production function

| | Growth accounting | Development accounting |
|:----------|:-----------------|:---------------------|
| Question | Why did *this* country grow? | Why is *this* country poorer? |
| Compares | a country with its own past | countries in one year |
| Uses | growth of output, capital, labor | levels of output per worker, capital, schooling |
| Result | points of growth | parts of the gap with the United States |

[In both, **total factor productivity** (TFP) is what is left: the output that the measured inputs do not explain.]

The table is Section D.1 of the appendix. TFP means the same as productivity in the class notebook. Economists call the leftover the **residual**.

Where the methods come from: the growth accounting follows the method of the Growth Atlas, a study companion that decomposes GDP growth with Penn World Table 11.0; the development accounting translates Julieta Caunedo's Stata code for the STEG (Structural Transformation and Economic Growth) lectures into Python.

Our growth accounting reproduces the Growth Atlas numbers for all six default economies, 204 country-years, to within 0.012 percentage points (its rounding).

# The Penn World Table and the framework

[Act I]

## One production function frames both methods

$$Y = A\,K^{\alpha}\,L^{1-\alpha}, \qquad \alpha = 0.33$$

- $Y$ output, $K$ capital (machines and buildings), $L$ labor: **measured** in national accounts.
- $A$ productivity (TFP): **not measured**. It is what is left over.
- $\alpha$ the share of capital in income: about one third, the same for all countries (Hall and Jones 1999).

[Measure what you can, and call the rest productivity.]

This is equation (1) of the appendix, the Cobb–Douglas production function of Chapters 4 to 6.

The capital share alpha = 0.33 is a classroom standard and the default of both the Growth Atlas and Caunedo's code. It is not each country's measured factor share; Section D.11 tests what happens with country labor shares.

Ask: why can't we measure A directly? Because no statistical office measures "efficiency". It is defined by the equation itself.

## The Penn World Table makes output and inputs comparable across 185 economies

### What it measures
- Output, capital, workers, and hours.
- Human capital: an index from the years of schooling.
- 185 economies, 1950 to 2023.

### Two kinds of prices
- **National prices** for growth over time in one country.
- **International prices** (PPP) for a comparison of countries in one year. A dollar buys the same everywhere.

[Growth accounting uses the first kind of prices, and development accounting the second.]

Feenstra, Inklaar and Timmer (2015) describe the database; it is maintained at the Groningen Growth and Development Centre.

The distinction in the right column matters and students often miss it. PWT itself recommends the national-price series to compare growth rates over time, and the PPP series to compare levels across countries. That is why the two halves of the appendix use different variables.

Section D.3 downloads the official file (pwt110.dta, about 4 MB, from DataverseNL) and checks that the book's prepared file agrees with it: the largest relative difference in rgdpna is 4.9e-05, which is rounding.

The names in the data: `rgdpna` and `rnna` are output and capital at national prices. `rgdpo`, `cgdpo`, and `cn` are output and capital at purchasing power parity (PPP). The version is 11.0.

## A large economy is not always a rich one

[China produces more than the United States. So a worker in China produces more than a worker in the United States.]

[In 2023, China produced 1.24 times the output of the United States, but with 4.5 times as many workers. So a worker produced only [28 percent] of the U.S. level.]

Both numbers are true, and they answer different questions. Total output says how large an economy is. Output per worker says how productive its workers are. All levels of this class are per worker.

The numbers are at international prices (Penn World Table 11.0): 30.9 trillion dollars of 2021 in China and 25.0 trillion in the United States, with 751 and 168 million workers. The ratio is 1.236 / 4.48 = 0.276.

Ask: which number would you use to compare the living standards of two countries? (Output per person, because children and old people do not work. Here we want to explain production, so we divide by workers.)

## Who counts the hours of work?

[Notebook question 1 · 3 minutes]

[You want to know how much people produce in one hour, in many countries, since 1980. The Penn World Table has 185 countries.]

1. **Predict.** How many of them have data on hours of work in 1980: about 50, 100, or 150?
2. **Test.** Run the cell. Point at 1980 on the line for hours of work, and then on the one for real GDP.
3. **Explain.** Which countries are probably missing? What does this do to your comparison?

[**Finished early?** Write **"Sub-Saharan Africa"** in the brackets after data_coverage. When do hours begin there?]

The text above the graph names the numbers of 2023, and not those of 1980. Ask who counts hours in a country with many small farms and street sellers.

The next slides give the answer. Collect predictions first.

## Hours exist for far fewer economies than GDP or capital

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015); file `data/appD/pwt_accounting.csv`. Chart inspired by the discussion of the Penn World Table in Chapter 3 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the number of economies (out of 185) with a value for each variable, year by year, from 1970. Hover to read the counts; click a legend entry to hide a line.

Point at: GDP, capital and workers for about 180 economies since 2000; human capital (hc) for 145; hours (avh) for only about 50 before 1990, rising to 130 since 2005; labor shares (labsh) for 140.

## Coverage decides which comparisons we can make

| Countries with data | 1980 | 2023 |
|:----------------------|:-------:|:-------:|
| Real GDP | 158 | 185 |
| Number of workers | 148 | 179 |
| Human capital | 129 | 145 |
| Hours of work | [48] | 130 |

[In 1980, not one country in Africa has data on hours. So we count **workers**. Hours are an option.]

[Look at your data before you analyze it. A sample with hours leaves out many of the poorest countries.]

Compare with the predictions of the room: about 50. The number of hours stays near 50 until 1990, is 68 in 2000, and jumps to 130 in 2005. In Sub-Saharan Africa the first number is from 2001 (one country), and in 2023 there are 28.

This is why the Growth Atlas, and our appendix, use persons engaged by default. Per-hour development accounting, as in Caunedo's code, keeps 119 economies in 2023 instead of 143.

A data-science habit to stress: always check coverage before choosing a method, because the sample can change the answer.

## South Korea catches up with Mexico

[Notebook question 2 · 3 minutes]

[In 1970, a worker in Mexico produced 66 percent of the output of a worker in the United States. In South Korea it was 12 percent.]

1. **Predict.** In which year did South Korea pass Mexico: about 1980, 1993, or 2005?
2. **Test.** Run the cell. Find the year in which the two lines cross.
3. **Explain.** Did South Korea rise, did Mexico fall, or both? What do you want to know about them to explain it?

[**Finished early?** Write **"China"** as a third name in the list. Has China passed Mexico too?]

Keep the reasons of the students on the board: more machines, more schooling, better firms, better government. The rest of the class sorts them into inputs and productivity.

The next slides give the answer. Collect predictions first.

## South Korea passed Mexico in 1993

| Output per worker, United States = 100 | 1970 | 1990 | 2023 |
|:-----------------------------------|:-----:|:-----:|:-----:|
| South Korea | 12 | 42 | [69] |
| Mexico | 66 | 49 | [29] |
| China | 2 | 4 | 28 |

- Why did South Korea grow so fast? **Growth accounting** follows one country over time.
- Why is Mexico so far behind? **Development accounting** compares it with the United States.

Both things happened: South Korea rose, and Mexico fell. In 1992 the two were almost equal (47.6 percent each), and in 1993 South Korea was ahead, with 50.8 against 45.2 percent. It has stayed ahead since then.

For fast students: China had 27.6 percent in 2023 and Mexico 29.2, so China has not passed Mexico yet.

The numbers have international prices, and they compare each year with the United States of the same year. So a country can fall in this table and still grow a little.

These are the two questions of the next two acts. Point at the reasons that the students gave.

## Loading the data takes two lines of pandas

[Open Appendix D in Colab, replace two codes in `COUNTRIES`, and choose *Runtime → Run all*: every chart updates.]

The appendix shows both routes: the official Stata file straight from DataverseNL, and the book's prepared CSV with the nine variables we need from 1970 to 2023. The prepared file is what the rest of the appendix uses, because it is small and fast.

COUNTRIES holds ISO codes. The appendix prints all 185 codes. In Colab, every chart also has a menu of country names.

# Growth accounting

[Act II]

## The growth of output has three parts, in four steps

| Step | Reason |
|:----------------------------------------------|:------------------------------------------------------|
| $\ln Y = \ln A + \alpha \ln K + (1-\alpha)\ln L$ | in logs, a product becomes a sum |
| $g_Y = g_A + \alpha\, g_K + (1-\alpha)\, g_L$ | the change of a log is about the growth rate $g$ |
| $g_A = g_Y - \alpha\, g_K - (1-\alpha)\, g_L$ | we cannot measure $g_A$, so it is what is left |
| $1 = 3 - \tfrac{1}{3}\times 3 - \tfrac{2}{3}\times 1.5$ | output +3%, capital +3%, labor +1.5% |

[$g_A$ is the **Solow residual**. Each part counts in percentage points, and the three parts always add up to the growth of output.]

The last line is an example with simple numbers: capital gives 1 point, labor gives 1 point, and 1 point is left for TFP. Write the third line on the board, because students need it for the next question.

Equations (2) and (3) of the appendix. The full derivation is in Section D.4: take logs (a product becomes a sum, a power becomes a coefficient), write the same equation a year earlier, subtract, and use the approximation that a change in a log is a growth rate.

Because TFP growth is what is left, the three contributions add up to GDP growth exactly, even though the log approximation is not exact. Like the Growth Atlas, we use simple yearly growth rates, 100 × (X_t/X_{t−1} − 1).

Intuition with alpha = 0.33: 3 percent more capital adds about 1 point to GDP growth; 3 percent more labor adds about 2 points.

## In Python, the whole method is a `groupby` and a subtraction

[`groupby("iso3")` keeps the growth rates of each economy apart. The first year of one economy is never compared with the last year of another.]

This is the core of the appendix's growth_accounting function (Section D.5). The labor input L is persons engaged, or persons × hours, or persons × hours × the human capital index, depending on the labor argument.

The appendix first does the same thing by hand for the United States, column by column, and checks that the largest gap between the sum of contributions and GDP growth is 4e-16, zero up to rounding.

## The year of the pandemic

[Notebook question 3 · 4 minutes]

[In 2020, the number of workers in the United States fell by 5.5 percent, and output fell by 2.2 percent. The stock of capital still grew.]

1. **Predict.** What happened to productivity in this year: about -3, 0, or +1 percent?
2. **Test.** Run the cell. Then imagine that nobody had lost a job: move the slider **g_L** to 0.
3. **Explain.** Is this number about new ideas? What else can the leftover of one single year measure?

[**Finished early?** Write 2009 in the place of 2020, twice. Is that recession the same story?]

Let students use the third line of the four steps: multiply the fall in workers by 0.67, and compare with the fall in output. With g_L at 0, output still falls by 2.2 percent, because the slider changes one number at a time.

The next slides give the answer. Collect predictions first.

## Choose any economy: where did its GDP growth come from?

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015), `rgdpna`, `rnna`, `emp`. Method: the [Growth Atlas](https://growthatlas.org/#/method). Chart inspired by the growth accounting of Chapter 6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: stacked bars are the contributions of capital (blue), labor (green) and TFP (orange) to GDP growth, in percentage points, each year from 1990 to 2023; the white line is GDP growth. The bars of each year add up to the line. α = 0.33, labor in persons engaged.

Students have just seen 2020 alone. This figure shows all the other years. Do live: hover 2020 for the United States (labor −3.67, TFP +0.97). Then open the menu (top right) and pick China, then Mexico, then the economy of a student in the room. The menu lists the 147 economies with complete data from 1990 to 2023.

## In 2020, measured TFP rose: a composition effect

| United States, percentage points | Output | Capital | Labor | TFP |
|:--------------------------------|:------:|:------:|:------:|:------:|
| 2020 | −2.2 | 0.5 | −3.7 | [+1.0] |
| 2020, the same output with no job lost | −2.2 | 0.5 | 0 | [−2.7] |
| Average of 1990 to 2023 | 2.5 | 0.7 | 0.6 | 1.1 |

[Workers fell much more than output. Those who kept their jobs were, on average, more productive: a change in the *composition*.]

[The residual of one year is not technology. It also holds who works, how hard machines run, and errors in the data.]

Compare with the predictions of the room. The fall in workers alone takes away 0.67 × 5.5 = 3.7 points. Output fell by only 2.2, so something must have given back about 1 point.

The second row is the slider of the notebook. It keeps output as it was, so it is an exercise and no forecast: with more workers, output would have been higher.

Output per worker rose by 3.3 percent in this year. For fast students: in 2009 labor took away 2.25 points, and TFP fell too, by 0.65 points. So a recession does not always raise measured TFP.

Employment fell sharply while output fell much less, so the residual went up. The workers who kept their jobs were, on average, more productive: a composition effect, not a burst of innovation.

The averages are printed in Section D.5 and match the Growth Atlas (2.49, 0.73, 0.63, 1.13).

## "TFP growth measures technological progress"

[TFP growth is the rate of technological progress.]

[TFP growth is what is left. Over decades it shows new ideas, better organization, and workers who move to better jobs. In one single year it also holds changes in hours and skills, idle machines, and errors, as in 2020.]

Solow (1957) called it technical change, and Abramovitz (1956) called the residual "a measure of our ignorance". Both views are useful: the long-run average is informative; single years are not.

## Average contributions of capital, labor, and TFP in six countries

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015). Method: the [Growth Atlas](https://growthatlas.org/#/method). Chart inspired by the growth accounting of Chapter 6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: for each of the six default economies, the average contribution of capital, labor and TFP over the period on the slider; the diamond is average GDP growth.

Do live: stay at 1990–2023, and ask for the country with the largest and the smallest orange part. **Do not move the slider yet:** the decades of South Korea are the answer to question 4. After that question, come back and move it to 1990–1999, 2000–2009, 2010–2019 and 2020–2023.

## TFP explains more than half of the growth of China, and none of the growth of Mexico

| Average of 1990 to 2023, points a year | Output | Capital | Labor | TFP |
|:-----------------------------------|:------:|:------:|:------:|:------:|
| China | 8.8 | 3.5 | 0.4 | [4.9] |
| India | 6.1 | 2.2 | 1.4 | 2.5 |
| Nigeria | 4.2 | 0.4 | 2.2 | 1.7 |
| United States | 2.5 | 0.7 | 0.6 | 1.1 |
| Mexico | 2.3 | 0.8 | 1.6 | [−0.1] |

[Investment alone did not make China grow. Productivity did more than half of the work.]

Read the first and the last row. Then ask where the growth of Nigeria comes from: from more workers. The parts are rounded, so they do not always add up exactly.

The share of TFP in GDP growth: China 56 percent, the United States 45, India 41, Nigeria 39, Korea 37, Mexico none. The numbers are the appendix's averages for 1990–2023 with persons engaged and α = 0.33.

What is behind the TFP of China? This table does not say. One possible part is workers who move from farms to factories: they become more productive, and no input of the formula counts it.

## Why did South Korea slow down?

[Notebook question 4 · 4 minutes]

[Output in South Korea grew by 7.4 percent a year in the 1990s, and by only 2.0 percent a year from 2020 to 2023.]

1. **Predict.** Growth lost more than 5 points. Which part lost the most: capital, labor, or productivity?
2. **Test.** Run the cell. Compare the bars of the 1990s and the 2020s. Then move the slider **alpha** from 0.33 to 0.40.
3. **Explain.** Does your answer change with alpha? Which part of the story stays the same?

[**Finished early?** Write **"China"** in the place of **"South Korea"**. Which part lost the most there?]

alpha is the share of capital in income. Nobody knows it exactly, so a good study shows the result for more than one value. Students read the size of the bars: point at a bar to see its number.

The next slides give the answer. Collect predictions first.

## What slowed down South Korea? It depends on α

| South Korea, points a year | 1990s | 2020s | Lost |
|:-----------------------------|:------:|:------:|:------:|
| Capital, with α = 0.33 | 3.6 | 1.1 | 2.5 |
| TFP, with α = 0.33 | 2.9 | 0.1 | [2.8] |
| Capital, with α = 0.40 | 4.3 | 1.3 | [3.0] |
| TFP, with α = 0.40 | 2.2 | 0.0 | 2.2 |

[Labor lost only 0.2 points in both cases.]

[Whether capital or TFP lost more depends on a number that nobody knows exactly. That both slowed down does not.]

Compare with the predictions of the room. Output lost 5.4 points a year. With the usual α, TFP lost a little more than capital: 2.75 and 2.47 points before rounding. With α = 0.40 it is 2.24 and 3.00. The share of capital in income is not measured without error, so say what is sure and what is not.

A higher α gives each percent of capital growth more weight. Capital in South Korea grew much faster in the 1990s than now, so a higher α makes the loss from capital larger.

The 2020s are the years 2020 to 2023, and they include the pandemic. For fast students: in China, TFP lost the most by far, 3.4 points. Labor lost 1.2 and capital 0.7.

## Decade by decade, for any economy

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015). Method: the [Growth Atlas](https://growthatlas.org/#/method). Chart inspired by the growth accounting of Chapter 6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: average contributions in each decade (the 2020s are 2020–2023), for the economy chosen in the menu. It starts on China.

Do live: China's TFP contribution was 5.84 points in the 1990s and 5.91 in the 2000s, then 3.99 and 2.48. Switch to Republic of Korea: 2.88, 2.00, 1.25, 0.13. Then Mexico: negative TFP in the 2000s (−1.06) and the 2020s (−0.64).

## As economies mature, their TFP contributions shrink

- South Korea: TFP gave [2.9] points a year in the 1990s, and only [0.1] in the 2020s.
- China: about 5.9 points in the 1990s and in the 2000s, and 2.5 in the 2020s.
- A poor country can use ideas that exist elsewhere. When it comes closer to the best, fewer are left to copy.

[Fast growth of TFP belongs to catching up. It does not last forever.]

Link to Chapter 6: in the combined Solow–Romer view, economies far below the frontier can grow fast by adopting existing ideas; as they converge, growth slows toward the frontier's rate. The decade table in Section D.7 holds the numbers.

## The answer depends on two choices: α and the labor measure

| Average of 1990 to 2023, points a year | Labor | TFP |
|:-------------------------------------------|:------:|:------:|
| South Korea, workers, α = 0.33 | 0.95 | 1.82 |
| South Korea, **hours**, α = 0.33 | [0.26] | [2.52] |
| China, workers, α = 0.33 | 0.36 | 4.92 |
| China, workers, **α = 0.40** | 0.32 | [4.21] |

[In South Korea, each worker now works fewer hours. If we count hours, labor grew less, and more is left for TFP. In China, a higher α gives more of the growth to capital.]

In the appendix, the Fig. 4 widget has a slider for α and a menu for the labor measure: persons engaged, total hours (emp × avh), quality-adjusted hours (emp × avh × hc).

Quality-adjusted hours move growth from TFP to labor in economies where schooling rose fast. Ask students to try Nigeria with hours: its hours data start only in 2005, so its hours-based accounting starts in 2006.

## Mexico invested, but its productivity did not grow

[Mexico opened to trade, stabilized prices, and invested. Productivity still gave nothing to its growth since 1990. What should policy target?]

### What the accounting says
- Growth of 2.3% a year: 0.8 points from capital, and 1.6 from labor.
- TFP gave −0.1 points.

### What it leaves out
- **Why?** Levy (2018): taxes and social insurance keep workers and capital in small informal firms with low productivity.
- The output of informal firms is hard to measure.

Evidence: Santiago Levy (2018), Under-Rewarded Efforts: The Elusive Quest for Prosperity in Mexico, Inter-American Development Bank, argues that the allocation of capital and labor toward small, informal, low-productivity firms explains the stagnation of Mexican productivity. This is one influential reading, not a settled consensus.

The accounting itself only says where the growth came from: inputs, not productivity.

# Development accounting

[Act III]

## Add schooling, then write capital relative to output

[Each worker has human capital $h$, an index from the years of schooling. Then output per worker is:]

$$y = A\,k^{\alpha}\,h^{1-\alpha}$$

[Write capital per worker as $k = (K/Y)\,y$, and solve for $y$:]

$$y = \underbrace{A^{\frac{1}{1-\alpha}}}_{\text{TFP term}} \times \underbrace{\left(\frac{K}{Y}\right)^{\frac{\alpha}{1-\alpha}}}_{\text{capital term}} \times \underbrace{h}_{\text{human capital}}$$

[Compare each term with the United States: 0.5 means half of the U.S. level.]

Equation (5) of the appendix; the derivation is in Section D.8: write k = (K/Y) y, so y = A (K/Y)^α y^α h^(1−α); divide by y^α, so y^(1−α) = A (K/Y)^α h^(1−α); raise both sides to 1/(1−α).

h is PWT's human capital index (hc), built from years of schooling and the returns to schooling. Output per worker is rgdpo/emp, and K/Y is cn/cgdpo, both at PPPs.

## Why the capital–output ratio, and not capital per worker?

- A more productive country produces more, saves more, and **builds more capital**. So a part of its high $k$ comes from TFP.
- In the steady state of the Solow model, $K/Y$ depends on investment, the growth of the population, and depreciation. It does **not** depend on $A$.
- So the capital term counts only the capital that TFP does not explain.

[Credit TFP for the capital that it creates, and capital for the rest.]

This is the choice of Hall and Jones (1999) and of Caunedo's code. Chapter 4's development accounting, y = A k^(1/3), credits capital for all capital. Section D.10 shows how much the choice matters: the success of the inputs doubles in the capital-per-worker form.

The formula of Chapter 5 is K/Y = s/(n̄ + d̄): s is the investment rate, n̄ the growth of the population, and d̄ the depreciation rate. Say it in one sentence: K/Y is capital for each unit of output, so it answers whether a country has little capital *for what it produces*.

## Splitting the gap into three shares

[$T$, $K$, and $H$ say how many times the U.S. level is larger, for TFP, for the capital term, and for human capital:]

$$\frac{y_{US}}{y} = T \times K \times H$$

$$\text{share of TFP} = \frac{T}{T + K\times H}$$

[If the gap in TFP is as large as the gap that the two inputs create together, the share of TFP is one half. If it is three times as large, the share is three quarters.]

Equation (8). Each gap factor is the U.S. level divided by economy i's level. This is the split in Caunedo's code (share_due_to_TFP, then the rest divided between human and physical capital in proportion to their gap factors). The three shares add up to one; the appendix checks it (largest error 1e-16).

The rest of the gap, one minus the share of TFP, is divided between the two inputs in proportion to K and H: the share of capital is K/(K + H) times the rest, and the share of human capital is H/(K + H) times the rest.

One warning: this measure is made for terms below one. When a term is above the U.S. level, that input makes the gap smaller, but the formula still gives it a small positive share.

## The method in Python: three columns and a division

[Per hour instead of per worker? Divide by `emp * avh`. That is the only change.]

The core of dev_levels and relative_to_us in Section D.9. The appendix also drops Venezuela, whose PWT output after 2017 is not plausible because hyperinflation broke its price data, and checks that the three ratios multiply to the output ratio (equation (7)).

## Three reasons for a large gap

[Notebook question 5 · 4 minutes]

[In 2023, a worker in Nigeria produced 8.5 percent of the output of a worker in the United States.]

1. **Predict.** Three terms multiply to this number: capital for each unit of output, human capital, and productivity. Which one is the lowest, compared with the United States? Is one of them above 1?
2. **Test.** Run the cell. Compare each bar with 1, the U.S. level.
3. **Explain.** Workers in Nigeria have few machines. Does the bar of capital agree? Why?

[**Finished early?** Write **"Bolivia"** in the place of **"Nigeria"**. Is capital above 1 there too?]

Ask for three numbers on paper before anybody runs the cell. Many students expect capital to be the lowest. Remind the room that the term of capital compares capital with output, and not with workers.

The next slides give the answer. Collect predictions first.

## Choose any economy: its three terms relative to the United States

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015), `rgdpo`, `cgdpo`, `cn`, `emp`, `hc`. Method: Caunedo, [STEG Lecture 2](https://github.com/julicaunedo/STEG_Lecture2). Chart inspired by the development accounting of Chapter 4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: four bars for the economy in the menu, each relative to the United States (the dashed line at 1), per worker, 2023: output per worker, the capital term, human capital and the TFP term. The output bar is the product of the other three.

Do live: students have seen Nigeria in the notebook, so go to Mexico first, then to South Korea and to the country of a student. Do not stay long at India: it is in the next question, which gives its human capital. The menu lists the 142 economies with data in 2023 (the United States excluded).

## Capital is not the problem; productivity is

| 2023, United States = 1 | Output per worker | Capital term | Human capital | TFP term |
|:------------------|:-------:|:-------:|:-------:|:-------:|
| Nigeria | 0.085 | [1.73] | 0.56 | [0.088] |
| Mexico | 0.29 | 1.13 | 0.74 | 0.35 |
| South Korea | 0.69 | 1.25 | 1.01 | 0.54 |

[In Nigeria, TFP explains 92 percent of the gap.]

[A worker in Nigeria has few machines. But Nigeria has a lot of capital **for what it produces**. In this accounting, capital per worker is low because output is low.]

Compare with the predictions of the room. Check the first row together: 1.73 × 0.56 × 0.088 is 0.085.

For fast students: in Bolivia the capital term is 0.96, just below the United States, human capital is 0.81, and TFP is 0.15.

Numbers from Section D.9: Nigeria's y_rel 0.085, ky_rel 1.729, h_rel 0.557, tfp_rel 0.088, share_tfp 0.916. India 0.775, China 0.761, Mexico 0.709, Korea 0.702.

In South Korea, the capital term and human capital are both above the U.S. level. So its whole gap is a gap in TFP. The formula of the shares gives only 70 percent, because it is made for terms below one.

## What if schools teach less than we think?

[Notebook question 6 · 4 minutes]

[In the data, a worker in India has 60 percent of the human capital of a U.S. worker. But the data count years in school, and not what students learn.]

1. **Predict.** Productivity explains 77 percent of the gap. At which human capital does it explain only half: 50, 40, or 32 percent?
2. **Test.** Move the slider **h** down until productivity explains about 50 percent of the gap.
3. **Explain.** Output did not change. Why does productivity explain less now?

[**Finished early?** Move **h** back to 0.60, and **alpha** to 0.50. Does productivity explain more now?]

The text above the graph gives two shares. Use the first one, the measure of the book. This is a test of the result: how wrong must the data be before the conclusion changes? Ask at the end how else we can measure skills.

The next slides give the answer. Collect predictions first.

## Even much lower skills would leave half of the gap to TFP

| India, 2023: human capital, United States = 1 | TFP term | Share of TFP in the gap |
|:--------------------------------------|:---------:|:------------:|
| 0.60, the data | 0.19 | 77% |
| 0.45 | 0.26 | 66% |
| 0.32 | 0.36 | [50%] |

- The skills of a worker would have to be about half of what the data say.
- Years of schooling do miss a part. Hendricks and Schoellman (2023) find a larger role for human capital.

[What we do not measure in the inputs, we call productivity.]

Compare with the predictions of the room. Output per worker is 0.129 in every row, because we did not change the economy. We only changed our measure of one input. So the leftover changes.

Why 0.32: the share of TFP is one half when the gap in TFP is as large as the gap of the inputs together. Then the product of the capital term and human capital is the square root of 0.129, so 0.36. The capital term of India is 1.11, and 0.36 / 1.11 = 0.32.

The answer is not that TFP is safe. Human capital can be lower than the index says, because the index counts years, and not what students learn or the skills that they bring to work. Hendricks and Schoellman use the wage gains of migrants.

For fast students: with α = 0.50 the share of TFP is 81 percent, a little more than before. The capital term of India is above one, and a higher α makes it larger.

## Across all economies, the poorer the economy, the larger the TFP share

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015). Method: Caunedo, [STEG Lecture 2](https://github.com/julicaunedo/STEG_Lecture2). Chart inspired by the development accounting of Chapter 4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: each dot is an economy; horizontal, output per worker relative to the United States on a ratio scale; vertical, the share of its gap due to TFP. The six default economies are orange and labeled. It opens on 2023.

Do live: hover the far left (Burundi, D.R. Congo, Madagascar). **Do not press play yet:** the next question asks what happens over time. After that question, play 1990 to 2023: the cloud drifts up.

## TFP carries most of the gap, and more so where the gap is largest

- 31 countries produce less than a tenth of the U.S. output per worker. In the typical one, TFP explains [81 percent] of the gap.
- Six countries, such as Ireland, Norway, and Qatar, are ahead of the United States. There the share explains their *lead*.

[The income gaps of the poorest countries are, above all, productivity gaps.]

Interquartile range of the TFP share among the 31 poorest economies: 0.705 to 0.878, median 0.809 (the appendix's 2023 data).

Data hygiene: oil economies (Qatar, Brunei, Norway) look rich partly because of resource rents, which Section D.11 removes.

A warning for the figure: the output of a country is on both axes, because TFP is computed from output. So a part of the pattern comes from the way of counting.

## Fifty years of income gaps

[Notebook question 7 · 3 minutes]

[Since 1970, the gap in schooling between poor countries and the United States has become smaller.]

1. **Predict.** What happened to the part of productivity in the income gap of a typical country: did it fall, stay, or rise?
2. **Test.** Run the cell. Follow the line of productivity from 1970 to 2023.
3. **Explain.** The three parts always add up to 100 percent. Can the line alone say if productivity itself became better or worse?

[**Finished early?** Write **"measures"** in the place of **"over time"**. Is it the same story when we count hours?]

The typical country is the median: half of the countries are above it, and half are below.

The next slides give the answer. Collect predictions first.

## The TFP share of the typical economy has risen since 1970

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015). Method: Caunedo, [STEG Lecture 2](https://github.com/julicaunedo/STEG_Lecture2). Chart inspired by the development accounting of Chapter 4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the three solid lines are the medians, across economies, of the TFP share, the physical capital share and the human capital share of the gap with the United States, each year since 1970. The dotted amber line is the TFP share of the economy in the menu (starting with Nigeria).

Do live: switch the menu to China, India, Mexico, Korea.

## The other gaps closed, but the productivity gap did not

| The typical country, United States = 1 | 1970 | 2023 |
|:-----------------------------------|:------:|:------:|
| Output per worker | 0.21 | 0.27 |
| Capital term | 0.75 | [1.13] |
| Human capital | 0.49 | [0.74] |
| TFP term | 0.56 | [0.34] |

[Medians of the same 98 countries in both years. The share of TFP in the gap rose from 44 to 70 percent.]

[Two things raised the share of TFP: the other gaps closed, and the gap in TFP became larger.]

Compare with the predictions of the room: the share rose. The graph of the notebook shows 44 percent in 1970 and 71 percent in 2023, but with 102 and 136 countries. This table uses only the countries with data in both years that were below the United States, so the change does not come from new countries. The numbers are computed with the library, from the same table.

A lower TFP term does not mean that a country became less productive than before. It means that it fell further behind the United States.

A median is the country in the middle, and it is another country in each row. So the three terms do not multiply to the first row.

For fast students: with hours, the share in 2023 is 73 percent, so the story is the same.

The medians of the appendix include the countries ahead of the United States: the TFP share is 0.438 in 1970, 0.551 in 1990, 0.626 in 2010, 0.706 in 2023; physical capital 0.243 → 0.110; human capital 0.309 → 0.172 (Section D.10).

## In the typical country, 71 percent of the income gap is a productivity gap

[0.71]
[The median share of TFP in the gap in output per worker with the United States, 142 economies, 2023]

[Not machines, and not schooling: this is the part that capital and workers leave unexplained.]

The number is in Section D.10 of the appendix: the median of the TFP share in equation (8), over the 142 economies that we can compare with the United States in 2023 (0.706). Six of them are ahead of the United States. Without these six, the median is 0.713, and this is the number that the library prints.

Everything in the charts of this deck can be done again for any economy: the charts of single economies have a menu, and the appendix has a list of countries.

## Inputs explain only 16 percent of the spread of incomes

[$y^{KH}$ is the output per worker that a country would have if TFP were the same everywhere. The variance (var) says how far countries are from each other:]

$$\text{success} = \frac{\operatorname{var}\left[\ln y^{KH}\right]}{\operatorname{var}\left[\ln y\right]}$$

| How we count capital | Success, 143 economies, 2023 |
|:-------------------------------------------|:---:|
| capital for each unit of output (this class) | [0.16] |
| capital for each worker (Chapter 4) | [0.30] |

[With the same TFP everywhere, 84 percent of the variance would disappear. If capital gets the credit for what TFP creates, it is 70 percent.]

In words: the variance measures how far countries are from each other. A success of 1 means that capital and schooling explain all differences in output per worker, and 0 means that they explain nothing. The formula multiplies the capital term by human capital: y^KH = (K/Y)^(α/(1−α)) × h. The exact numbers are 0.157 and 0.301. All variances are variances of logs.

Equation (9), the success measure of Caselli (2005): the share of the cross-country variance of log output per worker that a factor-only model, with the same TFP everywhere, would reproduce.

Physical capital alone 0.053, human capital alone 0.068 (the two do not add up, because they are correlated).

The success fell from about 0.21 in 1990 to 0.14 in 2010 and was 0.16 in 2023.

## The result survives hours and resource rents, but not country labor shares

| Variant | Economies | Success of inputs | Median TFP share |
|---|:---:|:---:|:---:|
| per worker (baseline) | 143 | 0.157 | 0.706 |
| per hour (Caunedo) | 119 | 0.151 | 0.713 |
| net of resource rents | 140 | 0.150 | 0.734 |
| country labor shares | 119 | [1.944] | 0.846 |

[A success above 1 makes no sense for a part of the variance. Where the labor share is tiny (Qatar 0.18), the exponent of capital, $(1-0.18)/0.18 \approx 4.6$, is far too large.]

Section D.11. Net of rents: GDP is scaled by (1 − rents/100), with the World Bank's total natural resource rents, and Ireland and Macao are dropped, as in Caunedo's code. Labor shares: PWT's labsh, which counts resource rents and the income of the self-employed as capital income in many economies; Gollin (2002) shows that adjusting for self-employment makes labor shares much more similar across countries. That is why development accounting keeps one common α.

## The rising TFP share holds per hour and net of resource rents

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015); World Bank WDI, [total natural resources rents](https://data.worldbank.org/indicator/NY.GDP.TOTL.RT.ZS). Method: Caunedo, [STEG Lecture 2](https://github.com/julicaunedo/STEG_Lecture2).]

How to read it: the median TFP share of the gap, 1990–2023, under the four variants. The three variants with a common α stay close together and rise; the labor-share line lies above them for the reason on the previous slide. Click a legend entry to hide a line.

## "Poor countries are poor because they lack machines"

[Poor countries are poor mainly because they have too little capital.]

[For what they produce, most poor countries have about as much capital as the United States. The capital term is 1.73 in Nigeria and 1.11 in India. In this accounting, capital per worker is low because output is low, and output is low mainly because TFP is low.]

This is the central lesson of development accounting since Hall and Jones (1999) and Caselli (2005). It does not mean capital is unimportant: TFP-induced capital is real capital; the accounting credits it to TFP because TFP caused it.

The word most is important. Among the 31 countries with less than a tenth of the U.S. output per worker, the median of the capital term is 0.99. But it is only 0.53 in Malawi and 0.68 in Sierra Leone.

## If productivity is the gap, what should policy target?

[A government wants to close the gap with rich countries. Should it pay for investment, for schools, or remove what keeps productivity low?]

### What the accounting suggests
- $K/Y$ is already near or above the U.S. level in most countries.
- With U.S. schooling, Nigeria would reach 15 percent of the U.S. level, and not 8.5.

### What it leaves out
- **What is TFP?** Institutions (Hall and Jones 1999), or inputs in the wrong firms (Hsieh and Klenow 2009).
- Are skills measured well?

Skills: Hendricks and Schoellman (2023), as in question 6.

Where the 15 percent come from: output per worker is the product of the three terms. With human capital at 1 in the place of 0.557, it is 1.73 × 1 × 0.088 = 0.152. This is a calculation, and no forecast: it keeps TFP and the capital term as they are.

A third idea about TFP is the use of new technology.

Hsieh and Klenow (2009) estimate that reallocating capital and labor across manufacturing plants to U.S. levels of efficiency would raise manufacturing TFP by 30–50 percent in China and 40–60 percent in India. Hall and Jones (1999) relate output per worker to institutions and government policies. Both are influential; the size of the effects is debated.

Development accounting itself prescribes nothing; it tells policymakers where the gap is.

## A skeptic: "TFP is just a measure of our ignorance"

[A skeptic says: "You call the leftover productivity, but it is only what you failed to measure. To say that it explains 70 percent of the gap says nothing."]

[Reply: the skeptic is half right. Abramovitz (1956) called it "a measure of our ignorance". But now we know how large our ignorance is. And it does not go away when we count hours or take out natural resources. What makes TFP grow is the question of Chapter 6.]

Use this to motivate Chapters 5 and 6 and the research on institutions and misallocation. The residual is large and robust; explaining it is the open question.

The checks are in the slides for home: the median share of TFP is 0.71 per worker, 0.71 per hour, and 0.73 without the income from natural resources.

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of one country with one graph and one number. Did it catch up with the United States, and where did its growth come from?]

1. **Choose.** Take one country, and write what you expect: did it come closer to the United States since 1970? What was more important, machines, workers, or productivity?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The United States does not work, because it is the other country of the graphs. Venezuela and many small countries have no data for at least one of the three graphs. Then students take a neighbor, or use the other graphs.

This question has no answer in the slides. Every student brings a different one.

## Back to Mexico: each act explains a piece

- **Data.** Output per worker fell from 66 to 29 percent of the U.S. level. In South Korea it rose from 12 to 69.
- **Growth.** Since 1990, output grew by 2.3 percent a year, all from capital and workers. TFP gave [−0.1] points.
- **The gap.** The capital term is 1.13, and human capital 0.74. TFP is only [0.35] of the U.S. level.

[Mexico added machines and workers, but did not use them better. Accounting shows where to look, and not why.]

Return to the two numbers of the first slide, and to the explanations on the board. Ask one student to explain them now with the three acts, in three sentences.

Act I: the number is a comparison with the United States of the same year. In dollars, a worker in Mexico produced almost the same in 2023 as in 1970.

Act II: labor gave 1.6 of the 2.3 points, because the number of workers grew. More workers raise total output, but not output per worker. For that, a country needs more capital for each worker or higher TFP.

Act III: 1.13 × 0.74 × 0.35 is 0.29. With the formula of the class, TFP is 71 percent of the gap.

What stays open is the reason. Levy (2018) points to rules that keep workers and capital in small informal firms. A good idea of a student can become a presentation.

## What to remember from this appendix

- **Data.** The Penn World Table has output and inputs for 185 economies: national prices for growth, and international prices for levels.
- **Growth accounting.** Since 1990, TFP gave more than half of the growth of China, and nothing in Mexico.
- **Development accounting.** In a typical country, TFP explains about 70 percent of the gap with the United States.
- Both are **accounting**. They say where the differences are, and not why.

One takeaway for each act, in the order of the branches of the mind map. Close to half of the growth of the United States is TFP, and inputs explain only 16 percent of the variance of output per worker. Ask students which number surprised them most, and what they would measure better.

##

Walk the three branches in a minute each: the Penn World Table and the framework (cyan, upper left), growth accounting (lavender, upper right), development accounting (green, bottom). Then the thesis on the next slide.

## Measured inputs explain much of growth but little of income gaps; productivity, the residual, carries most of the difference

[Open Appendix D in Colab, choose your own countries, and redo every chart]

The thesis of the appendix and of the mind map. Accounting splits output into what measured inputs explain and a residual, TFP. Since 1990, TFP explains more than half of China's growth, close to half of U.S. growth and none of Mexico's. Across 143 economies in 2023, the capital term is near or above the U.S. level in most countries and schooling explains part of the gap, but TFP carries most of it. Accounting says where the differences are, not why.

## Sources: data, methods and figures

- **Data.** Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015), [rug.nl/ggdc/productivity/pwt](https://www.rug.nl/ggdc/productivity/pwt/), [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR); World Bank, World Development Indicators, [total natural resources rents (% of GDP)](https://data.worldbank.org/indicator/NY.GDP.TOTL.RT.ZS). Prepared files `data/appD/pwt_accounting.csv` and `nat_res_rents.csv`.
- **Growth accounting method.** The [Growth Atlas](https://growthatlas.org/#/method), PWT growth accounting 1990–2023; our numbers reproduce it.
- **Development accounting method.** Caunedo, J. (2021), [STEG Lecture 2: income accounting](https://github.com/julicaunedo/STEG_Lecture2), Stata code, translated to Python.
- **Live charts (eight).** Built for this deck with the functions of the appendix (`growth_accounting`, `dev_accounting`, `relative_to_us`, `success`); each menu offers every economy with data.
- **Class notebook, and new tables of this deck.** The Python library of the book, `pymacro102` 0.8.0, with the same Penn World Table.
- **Book appendix.** [Intermediate Macroeconomics: An Interactive Python Approach, Appendix D: Growth and Development Accounting](https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html).

## Sources: research cited

- Abramovitz, M. (1956). Resource and output trends in the United States since 1870. *American Economic Review* 46(2), 5–23.
- Caselli, F. (2005). Accounting for cross-country income differences. In P. Aghion and S. Durlauf (eds.), *Handbook of Economic Growth*, vol. 1A, 679–741. Elsevier.
- Feenstra, R. C., Inklaar, R., and Timmer, M. P. (2015). The next generation of the Penn World Table. *American Economic Review* 105(10), 3150–3182.
- Gollin, D. (2002). Getting income shares right. *Journal of Political Economy* 110(2), 458–474.
- Hall, R. E., and Jones, C. I. (1999). Why do some countries produce so much more output per worker than others? *Quarterly Journal of Economics* 114(1), 83–116.
- Hendricks, L., and Schoellman, T. (2023). Skilled labor productivity and cross-country income differences. *American Economic Journal: Macroeconomics* 15(1), 240–268.
- Hsieh, C.-T., and Klenow, P. J. (2009). Misallocation and manufacturing TFP in China and India. *Quarterly Journal of Economics* 124(4), 1403–1448.
- Levy, S. (2018). *Under-Rewarded Efforts: The Elusive Quest for Prosperity in Mexico*. Inter-American Development Bank.
- Solow, R. M. (1957). Technical change and the aggregate production function. *Review of Economics and Statistics* 39(3), 312–320.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton (Chapters 3–6).

## Three questions that the book answers

1. Vietnam and Indonesia both grew fast. In which of the two did productivity give more points of growth? (Section D.6)
2. People in South Korea work more hours a year than people in the United States. How does the gap change when we count hours? (Section D.9)
3. Nigeria sells oil. What happens to its gap when we take out the income from natural resources? (Section D.11)

[Read and run Appendix D online](https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html). Each question has a solution.

Do not answer the three questions. In the appendix they have the name "Your turn", and the solution opens with one click. Give the first one as preparation for the next class if you want.
