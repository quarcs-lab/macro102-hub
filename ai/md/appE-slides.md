# Lecture slides: E. Growth and Convergence Across Countries

The deck: https://quarcs-lab.github.io/macro102-site/slides/appE/

## Bolivia was further behind the United States in 2000 than in 1960. Then it came closer

[8.2 → 6.6 → 13.6]
[GDP per person in Bolivia, in percent of the one in the United States: 1960, 2000, and 2019]

[Is this normal for a poor country? And will the number go on rising to 100?]

Ask the room: a poor country can copy machines and ideas that rich countries already have. Should it grow faster or more slowly than a rich one? Collect two or three reasons for each side, and leave them on the board.

Then read the number. In 1960 GDP per person was 1,547 dollars in Bolivia and 18,903 in the United States. In 2000 it was 3,305 and 50,090, and in 2019 it was 8,625 and 63,381 (Penn World Table 10.0, the data of the appendix, dollars of 2017).

The way down was not straight. The lowest year was 1988, with 5.7 percent, and the number was between 6 and 7.5 percent in the 1990s.

Do not explain it now. The class comes back to these three numbers before the end, with one explanation from each act.

A warning for a careful student: the level depends on the source. The Maddison data give 14.2 percent in 1960 and 11.9 percent in 2019, and the lowest number, 8.9 percent, in 2004. So the fall and the rise are in both sources, but not the size, and not the comparison of 1960 with 2019. Some graphs of the notebook use version 11.0 of the Penn World Table: there Bolivia has 9.1 percent in 1960 and 14.1 in 2019.

How the deck fits the book: Appendix E tests the transition dynamics of Chapter 5 with data. It uses the Penn World Table and two simple tools, a regression and a variance.

## Today: three questions

- **How fast should a poor country catch up?** The Solow model gives a speed, and a test.
- **Did poor countries catch up?** The growth of 84 countries from 1960 to 2019.
- **Did incomes become more equal?** The spread between countries, and what each country can do.

The three acts mirror the mind map on the title slide.

Act I builds the prediction from the Solow model: a speed of convergence and a half-life, then a regression that tests them.
Act II runs that regression on 84 countries from 1960 to 2019, and asks whether the answer depends on the period.
Act III looks at a second definition of convergence, the spread of incomes, and explains why the two definitions can disagree.

Two words come later, each in its act. β-convergence: poorer countries grow faster (a negative slope of growth on initial income). σ-convergence: the spread of incomes across countries shrinks over time.

Do not give the results yet. Students find most of them in the notebook.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appE/appE-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appE/appE-class-notebook.ipynb", "sections": {"E.1": ["Why convergence?", "e.1-why-convergence"], "E.2": ["From the Solow model to a convergence regression", "e.2-from-the-solow-model-to-a-convergence-regression"], "E.3": ["The data", "e.3-the-data-84-countries-19602019"], "E.4": ["Do poor countries grow faster?", "e.4-β-convergence-do-poor-countries-grow-faster"], "E.5": ["A structural break", "e.5-a-structural-break-at-2000"], "E.6": ["From the slope to the speed", "e.6-from-the-slope-to-the-speed-the-ols-route"], "E.8": ["Rolling windows", "e.8-rolling-windows-when-did-convergence-start"], "E.9": ["Are incomes becoming more equal?", "e.9-σ-convergence-are-incomes-becoming-more-equal"], "E.10": ["Why β-convergence is not enough", "e.10-why-β-convergence-is-not-enough"], "E.11": ["The spread over time", "e.11-σ-over-time"], "E.12": ["Every start and end year", "e.12-convergence-heatmaps-every-start-and-end-year"], "E.13": ["Discussion and summary", "e.13-discussion-and-summary"], "E.14": ["Concluding remarks", "e.14-concluding-remarks"]}};

# The Solow prediction

[Act I]

## The further below its steady state, the faster an economy grows

- The **steady state** is the place where an economy stops moving: new capital only replaces what is lost.
- Far **below** it, machines are scarce. Each new one adds a lot of output, so the economy grows fast.
- Near it, a new machine adds little, and growth slows down.

[Take two economies with the *same* steady state. The poorer one grows faster, and catches up.]

This is the principle of transition dynamics of Chapter 5. The word "scarce" does the work: diminishing returns make the first machines the most useful ones.

Recall Chapter 5: the growth rate of capital per person is larger the further the capital stock is below its steady-state value. In Chapter 5's notation, g_k = d̄[(k*/k)^(2/3) − 1]: when k is far below k*, the bracket is large.

Use a picture: a ball rolling down a slope toward a valley floor (the mind map's sketch). It moves fast on the steep part and slows near the floor.

The takeaway card is the key qualifier of the whole deck: the model predicts catch-up among economies with the same saving rate, population growth, depreciation and technology. Keep it in mind for Act III.

## A half-life says how fast a gap closes

$$t_{1/2} = \frac{\ln 2}{\beta} \approx \frac{0.69}{\beta}$$

- The **speed** $\beta$ is the share of the gap that closes each year.
- The **half-life** is the number of years until half of the gap is gone.
- A speed of 1% a year means a half-life of [69 years]. After 138 years, one quarter of the gap is left.

[Fast or slow? A half-life turns a small percentage into years.]

Two words for the whole class. The gap is measured in logs: the log of the steady state minus the log of output today.

Why 0.69: a gap that loses the share β each year is e^(−βt) of its size after t years. One half is left when βt = ln 2 = 0.69 (equation 4 of the appendix).

Students know this rule from Chapter 3 in another form: something that grows by 2 percent a year doubles in about 35 years. Here something shrinks.

Say it with an example: a gap of 100 is 50 after one half-life, 25 after two, and 12.5 after three. It never becomes exactly zero.

## More people, every year

[Notebook question 1 · 3 minutes]

[Islandia is an imaginary country below its steady state. Its population grows by 1 percent a year, and half of the gap closes in 13 years. Now it grows by 3 percent.]

1. **Predict.** How many years does half of the gap take now: 10, 13, or 16?
2. **Test.** Move the slider **n** from 0.01 to 0.03. Read the half-life near the steady state.
3. **Explain.** What happens to the machines when more people work? Does the speed alone say if this is good?

[**Finished early?** Put **n** back, and move **g** to 0.04. Why is the answer the same?]

Output per effective worker is output per worker after we take out the progress of technology. The graph compares it with the steady state, which is 1. The text above the graph gives two half-lives. Students need the first one, near the steady state. The second one is for the start at three quarters.

The next slides give the answer. Collect predictions first.

## More people close the gap sooner, but below a lower ceiling

| Islandia | Speed $\beta$ | Half-life | Steady state |
|:------------------------------|:-------------:|:-------------:|:----------------:|
| population grows by 1% a year | 5.3% | 13 years | 100 |
| population grows by 3% a year | [6.7%] | [10 years] | [89] |

- New workers need machines too, so the old ones are shared.
- So capital is scarce again sooner, and the pull to the steady state is stronger.
- But the steady state itself is lower.

[A high speed is not good news by itself. Ask also where the road ends.]

Many students say 16: more people sounds like a slower country. Others say 13, because nothing changed in the factories.

The numbers: β goes from 0.0533 to 0.0667, and the half-life from 13.0 to 10.4 years. The steady state of output per effective worker is proportional to (n + g + d) to the power of −1/2 when α is one third. So it falls to the square root of 0.08/0.10, which is 0.894.

The fast student with g = 0.04: the same sum, 0.10, so the same speed. New ideas make workers more effective, and more effective workers need more machines. But here output per worker also grows faster forever.

The graph gives a second number, 8.4 years, for the start at three quarters of the steady state. Far from the steady state the true path is faster than the rule.

## The speed of convergence, in five steps

| Step | Reason |
|:------------------------------------------------------|:-------------------------------------------|
| $g_k = \bar{s}\,\hat{k}^{\alpha-1} - (\bar{n}+\bar{g}+\bar{d})$ | new capital, minus what is lost or shared |
| $\bar{s}\,(\hat{k}^*)^{\alpha-1} = \bar{n}+\bar{g}+\bar{d}$ | in the steady state, growth is zero |
| $g_k \approx (1-\alpha)(\bar{n}+\bar{g}+\bar{d}) \times \text{gap}$ | 1% less capital earns $(1-\alpha)$% more |
| $\beta = (1-\alpha)(\bar{n}+\bar{g}+\bar{d})$ | the share of the gap that closes each year |
| $\beta = \frac{2}{3} \times 0.08 = 0.053$, and $\frac{0.69}{0.053} = 13$ | Islandia: 1% + 2% + 5% = 8% |

[$\hat{k}$: capital per effective worker (star: steady state). $\bar{s}$: saving rate. $\alpha$: share of capital. $\bar{n}$, $\bar{g}$, $\bar{d}$: growth of population, of technology, and depreciation.]

[Saving is not in the fourth line. It does not change the speed.]

Do it on the board, one line at a time, and let students say each reason. The hat means per effective worker, so capital is measured after we take out the growth of people and of technology. α is the share of capital in income, one third in Islandia. The gap is ln k̂* − ln k̂.

The third line in words: when capital is 1 percent below its steady state, each unit of it brings in (1 − α) percent more new capital than it needs. The sum n̄ + ḡ + d̄ is how much each unit needs.

The full derivation is in Section E.2 of the appendix. In more detail:

1. The law of motion for capital per effective worker, k̂ = K/(AL), with Cobb–Douglas production Y = K^α (AL)^(1−α), population growth n̄, technology growth ḡ, saving s̄ and depreciation d̄.
2. Take logs and draw the tangent at the steady state (a first-order approximation). The slope of the tangent is −(1−α)(n̄+ḡ+d̄). That number is the speed of convergence β.
3. The log gap then decays exponentially: ln ŷ(t) − ln ŷ* = e^(−βt) [ln ŷ(0) − ln ŷ*]. Half of the gap is gone when e^(−βt) = 1/2, so the half-life is ln 2 / β.

Notation: β is the Barro–Sala-i-Martin speed. Appendix F, which follows Mankiw, Romer and Weil, calls the speed λ, because β there is human capital's share.

## A slower world

[Notebook question 2 · 4 minutes]

[In Islandia, 5.3 percent of the gap closes each year. Many studies of real countries find about 2 percent.]

1. **Predict.** Which share of capital in income brings the model to 2 percent: one half, two thirds, or three quarters? Use the last lines of the slide before.
2. **Test.** Move the slider **alpha** until the speed is 0.02.
3. **Explain.** In the data, machines and buildings earn about one third of income. What else could count as capital?

[**Finished early?** Keep this value, and move **n** to 0.03. How fast is the economy now?]

Help with the algebra: 1 minus alpha, times 0.08, must be 0.02. So 1 minus alpha is 0.02 divided by 0.08.

The next slides give the answer. Collect predictions first.

## With a capital share of three quarters, the model agrees with 2 percent

| Share of capital $\alpha$ | Speed $\beta$ | Half-life |
|:----------------------------------|:------------------:|:------------------:|
| one third | 5.3% a year | 13 years |
| three quarters | [2.0% a year] | [35 years] |

- $1 - \alpha = 0.02 / 0.08 = 1/4$, so $\alpha = 3/4$.
- Schooling is capital too: we give up income today for more income later.
- With people and machines together, returns fall slowly, so the gap closes slowly.

[Fast or slow, this is a matter of decades, not of centuries.]

The usual error is one half, which gives 4 percent. Two thirds gives 2.7 percent.

The fast student with n = 0.03 and α = 0.75: the speed is 2.5 percent, and the half-life 28 years. The sum of the three rates still counts, but less.

The numbers are from the check in Section E.2 of the appendix: β = 0.0533 (5.3 percent a year), half-life from the formula 13.0 years, half-life in the simulation 10.5 years.

Why might α be larger than 1/3? One reading (Mankiw, Romer and Weil 1992): "capital" should include human capital, so the share of output paid to all accumulated factors is closer to 2/3 or more. Appendix F takes up that model.

Write both half-lives on the board, 13 and 35 years. Act II compares them with the data.

## The gap to the steady state shrinks exponentially

[Model: the Solow model with population growth and technology (Appendix E, Section E.2); the economy starts at three-quarters of its steady-state output per effective worker.]

For home: the same experiment as in questions 1 and 2, with the gap itself on the vertical axis.

How to read it: years on the horizontal axis; the log gap between steady-state output per effective worker and the economy's current level on the vertical axis (0.29 at the start: the economy is at three-quarters of its steady state). The solid blue line is the exact simulation of the nonlinear law of motion; the dashed teal line is the exponential approximation. The dotted vertical line marks the half-life from the formula ln 2 / β.

What to do: start at α = 0.33 (title: β = 5.4% a year, half-life 13 years). Then move the slider to 0.75 and read the title again: 2.0% a year, half-life 35 years. Finally try 0.9.

Point at: the exact path lies a little below the approximation. Away from the steady state, convergence is faster than the linear formula says.

## Diminishing returns and dilution set the speed; the saving rate does not

| A rise in … | Speed $\beta$ | Why |
|:------------------------------------|:-----------:|:-------------------------------------------------------|
| capital share $\alpha$ | [↓] | returns fall more slowly |
| population growth $\bar{n}$ | ↑ | more people share the capital |
| technology growth $\bar{g}$ | ↑ | more effective workers share it |
| depreciation $\bar{d}$ | ↑ | capital wears out faster |
| saving rate $\bar{s}$ | [no change] | only the steady state moves |

[The saving rate decides where an economy goes, not how fast it gets there.]

Dilution means that the same capital is shared among more workers, or among more effective ones. Read only the first and the last row, and let students explain the others with question 1.

All rows follow from β = (1 − α)(n̄ + ḡ + d̄). The saving rate is not in the formula: it changes the steady state k̂* but not the slope of the law of motion at the steady state, once we evaluate it there.

Ask: a country that doubles its saving rate. Does it catch up faster? No: it moves to a higher steady state, and it grows faster for a while because it is now further below its new steady state, but the share of the gap that closes each year is the same.

## One regression turns the prediction into a test

$$\text{growth}_i = a + \lambda \,\ln(\text{income in the first year})_i + \varepsilon_i$$

- One point for each country $i$, and one line with height $a$ and slope $\lambda$. The distance of a point from the line is $\varepsilon_i$.
- $\lambda < 0$: the line falls. Poorer countries grew faster. This is **β-convergence**.
- $\lambda > 0$: the line rises. Richer countries grew faster: divergence.
- A formula turns the slope $\lambda$ into a speed $\beta$ for one year.

[Look at the line only. If it falls, the poor catch up.]

Growth is the average over the whole period, in logs: (1/T) ln(y_T / y_0). ε is what the line does not explain. The formula is β = −ln(1 + λT)/T, where T is the number of years, and the other way round λ = −(1 − e^(−βT))/T. For short periods, λ is close to −β.

This is the Barro–Sala-i-Martin equation (Section E.2, equations 5 to 7 of the appendix). Average annual growth of country i over T years is regressed on the log of its initial income.

The slope λ depends on the length of the period: over long periods most of the gap has closed, so λ is smaller in absolute value than β. Example from the appendix: with β = 0.02 and T = 59 years, λ = −0.0117. That is why we convert slopes into speeds before comparing periods of different lengths.

The conversion needs 1 + λT > 0. Under divergence (λ > 0) the speed is negative, and there is no half-life.

## A formula turns the slope into a speed for one year

$$\lambda = -\frac{1-e^{-\beta T}}{T} \qquad\Longleftrightarrow\qquad \beta = -\frac{\ln(1+\lambda T)}{T}$$

[In a long period most of the gap has closed, so the slope is flatter. The speed can be compared across periods.]

For home. T is the number of years. With β = 0.02 and T = 59 years, λ = −0.0117 (Section E.2). For short periods, λ is close to −β.

## One line for all countries assumes that all countries share one steady state

[Poor countries should catch up with rich countries. This is what the Solow model says.]

[It says so only for countries with the *same* steady state: the same investment, population growth, and technology. If these differ, each country goes to its own place.]

[One steady state for all: *absolute* convergence. One for each country: *conditional* convergence.]

In the regression, the intercept a holds the steady state, the level of technology, and its growth rate. One line for all countries has one intercept, so it assumes that all these are the same.

This slide sets up the interpretation of everything in Acts II and III.

Absolute (unconditional) convergence: one regression line for all countries, i.e. one steady state. That is what the regression of Act II tests.

Conditional convergence: add controls for each country's steady state (investment rate, schooling, population growth, institutions). The Solow model predicts conditional convergence, not absolute convergence. The last slide of the class invites students to add population growth as a first control (Section E.10).

# β-convergence in 84 countries

[Act II]

## The test follows the same 84 countries from 1960 to 2019

| Rule for the sample | Why |
|:----------------------------------------|:--------------------------------------------------|
| no oil producers | their income depends on oil, not on investment |
| at least 1 million people | very small economies are special cases |
| data in every year since 1960 | the same countries in every period |

[The price of these rules: 40 countries, many of them poor, are not in the sample.]

The data are the Penn World Table 10.0: real GDP per person (rgdpe divided by pop), in dollars of 2017.

The sample follows the tutorial the appendix is based on (Mendez, Beta and Sigma Convergence Across Countries: A Stata Tutorial). It has 84 countries × 60 years = 5,040 observations.

The 40 countries dropped for lack of 1960 data are mostly in Eastern Europe and the former Soviet Union, and in Africa. Many are poor, so this is a sample-selection caveat: results for a larger, unbalanced sample can differ.

Why logs? Income per person is very skewed (mean about 11,951 dollars, median about 5,197 in this panel). The log of income has a nearly symmetric distribution (skewness 0.12).

## From 1960, the cloud of countries has no slope

[Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015), real GDP per person, 84-country balanced panel; prepared file `data/appE/pwt100_convergence.csv`.]

Ask the room before you show the chart. Name a few countries that were poor in 1960 (South Korea, India, Ethiopia, Mozambique) and a few that were rich (the United States, Switzerland, Australia). Who grew faster?

How to read it: each dot is a country. Horizontal axis: log GDP per person in the start year. Vertical axis: average annual growth from the start year to 2019 (0.02 = 2 percent a year). The orange line is the OLS fit; the title gives its slope λ and p-value.

What to do live: hover over the dots at the top (South Korea, Singapore, Taiwan) and at the bottom left. Do not move the slider yet: question 3 asks what happens with a later first year.

Data caveat: growth is in log points per year; the regression uses robust (HC1) standard errors.

## Over 1960–2019 there was no catch-up

- The slope is $\lambda =$ [+0.0006]. It is so close to zero that chance can explain it.
- Income in 1960 explains almost nothing of growth: $R^2 =$ 0.001, on a scale from 0 (nothing) to 1 (all).
- South Korea, Singapore, and Taiwan grew by 5 to 6% a year. Some other poor countries did not grow at all.

[Over the whole period, poor countries as a group did not catch up.]

Statistically: with a true slope of zero, we would see a slope of this size or more in two of three samples (p = 0.66).

Numbers from the first regression of the appendix (Section E.4): coefficient 0.0006 on log initial income, standard error 0.001, p = 0.661, R-squared 0.0013, N = 84.

This is the famous "no absolute convergence" result for a broad sample of countries (Pritchett 1997 called the long-run pattern "Divergence, Big Time").

Point out the fast growers: the East Asian economies show that catch-up is possible; they are not typical.

## Start in 1990

[Notebook question 3 · 4 minutes]

[From 1960 to 2019, the line of the 84 countries is flat. Now we measure growth from 1990 to 2019.]

1. **Predict.** Does the line rise, fall, or stay flat? What would each case say about poor countries?
2. **Test.** Pull the slider beside **Play** to 1990. Read the text above the graph.
3. **Explain.** One line is an average of many years. What could it hide?

[**Finished early?** Try other first years, one by one. For which of them does the text say that poorer countries grew faster?]

The horizontal axis is income in the first year on a ratio scale, and the vertical axis is growth until 2019. A line that falls means that poorer countries grew faster. China has its name in the graph, and students can find another country in the list.

The next slides give the answer. Collect predictions first.

## From 1990 the line is flat again: ten bad years cancel nineteen good ones

| Period | Slope $\lambda$ | Who grew faster? |
|:---------------------------|:-----------------:|:------------------------------|
| 1990 to 2019 | −0.0001 | nobody, on average |
| 1990 to 2000 | [+0.0088] | richer countries |
| 2000 to 2019 | [−0.0035] | poorer countries |

[An average over a long period can be zero, and nothing in it was calm.]

Compare with the predictions. Most students say that the line falls, because they think of China and India after 1990.

The slope of 1990 to 2019 is −0.00008, with a t statistic of −0.06. The 1990s were the decade with the strongest divergence of the whole sample: 0.0088 a year (Section E.10). China grew fast in both periods, but every country counts as one point here, large or small.

The fast student: the first years 2000 to 2008, without 2003. For 1999 and 2003 the t statistic is −1.94 and −1.90, just short of the limit of 1.99. So the year itself is not magic. Warn the room: whoever tries fifty years and reports only the best one can find a pattern in noise.

## Before 2000 the line slopes up; after 2000 it slopes down

[Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015), real GDP per person, 84-country balanced panel.]

How to read it: two panels, the same axes as before. Left: growth from 1960 to the breakpoint. Right: growth from the breakpoint to 2019. The title gives both slopes and their verdict at 5 percent.

What to do live: start at 2000. Then move the breakpoint slider to 1990 and to 2005, and watch the right-hand verdict.

Hover over the right panel: Ethiopia, Romania, India and Bangladesh were among the fastest growers after 2000.

## Two eras: divergence until 2000, convergence after

- **1960 to 2000:** $\lambda =$ [+0.0044]. Richer countries grew faster.
- **2000 to 2019:** $\lambda =$ [−0.0035]. Poorer countries grew faster.
- Both slopes are too large for chance alone.

[The flat line of the whole period hides two eras with opposite signs.]

Numbers from Section E.5: slope +0.00437 (SE 0.00158, p = 0.007) for 1960–2000; −0.00352 (SE 0.00147, p = 0.019) for 2000–2019.

Caution about choosing breakpoints after looking at the data: we may find a "break" that is only noise. That is why the slides for home use rolling windows and a heatmap, which do not choose a single year. With a first year from 2000 to 2008, the slope is significant at 5 percent in every case except 2003 (t = −1.90).

A recent study documents the same shift in a larger sample: Patel, Sandefur and Subramanian (2021), "The new era of unconditional convergence".

## The best years of catching up

[Notebook question 4 · 4 minutes]

[Among all first years, 2008 gives the fastest catch-up until 2019. A half-life is about 69 divided by the speed in percent.]

1. **Predict.** At this speed, how many years does it take to close half of the gaps: 15, 35, or 130?
2. **Test.** Pull the slider beside **Play** to 2008. Read the speed, and divide 69 by it.
3. **Explain.** Compare your number with the 13 years of Islandia. What could explain the difference?

[**Finished early?** Do the same for the first year 2005. How many more years does it take?]

The number 69 is 100 times the logarithm of 2. Let students say the two speeds of Act I again: 5.3 percent in the model, and 2 percent in many studies.

The next slides give the answer. Collect predictions first.

## Even in the best years, half of the gap needs about 130 years

| Case | Speed $\beta$ | Half-life |
|:----------------------------------------------|:-------------:|:---------------:|
| Islandia, one steady state | 5.3% | 13 years |
| many studies, similar countries | 2% | 35 years |
| 84 countries, 2008 to 2019 | [0.52%] | [132 years] |

[On average, a country with half the income of another grew only 0.35 points a year faster.]

The division: 69 by 0.52 is about 133. The exact number is 132.1 years.

Where 0.35 comes from: the slope for 2008 to 2019 is −0.0051, and half the income is a difference of 0.69 in logs. The product is 0.0035, so 0.35 points a year.

The fast student with 2005: the speed is 0.44 percent, and the half-life 157 years, 25 years more.

"Similar countries" are countries with about the same investment, schooling, and population growth: this is conditional convergence (Barro and Sala-i-Martin 1992). The next question looks at such a group.

## The measured speeds are far below the 2 percent benchmark

[Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015). The 2 percent benchmark is the speed of conditional convergence in Barro and Sala-i-Martin (1992).]

For home: the three main periods in one chart.

How to read it: one bar per period; the bar is the speed β in percent a year, converted from the OLS slope with β = −ln(1 + λT)/T. Blue: significant convergence; orange: significant divergence; gray: no significant relation. The dashed line is the 2 percent benchmark.

Point at: the only blue bar, 2000–2019, at 0.36; the orange bar for 1960–2000 at −0.40.

## At the pace since 2000, half of the gaps between countries would close in two centuries

[190 years]
[The half-life of the income gaps across 84 countries, at the speed of 2000 to 2019: 0.36% a year]

[The Solow model says 13 years for countries with one steady state. So these countries do not share one.]

The number comes from the appendix (Section E.6): since 2000, poorer countries have grown faster than richer ones, but only fast enough to close about 0.36 percent of the log gap each year.

Compare with the board: 13 years in the model, 35 years in many studies, 190 years here. The half-life of question 4 was shorter, because 2008 is the first year with the highest speed.

This is the most important comparison of the act. The model is not slow. The assumption of one steady state for all countries is wrong.

## Since 2000: 0.36% a year, a half-life of about 190 years

- 2000 to 2019: $\beta =$ [0.36% a year], and a half-life of about [190 years].
- Another way to estimate $\beta$ gives the same number. Its 95% interval goes from about 0.05% to 0.68% a year.
- The model with $\alpha = 1/3$ predicts more than 5% a year. The data are more than ten times slower.

[Countries do not converge to one common steady state.]

For home: the same result with its uncertainty. The other way is nonlinear least squares (NLS), which estimates β directly.

Numbers from Sections E.6 and E.7: OLS-route speed 0.00365 (shown as 0.36 percent), half-life 190 years; NLS speed 0.00365, SE 0.00157, p = 0.023, 95% interval [0.00052, 0.00678].

OLS and NLS agree to about nine decimal places, because the formula linking λ and β is an exact one-to-one transformation. The standard errors differ a little: NLS measures the uncertainty of β directly, the OLS route measures it for λ.

Why this matters for policy: at 0.36 percent a year, today's income gaps would persist for generations. Catch-up is not automatic.

## The speed is clearly above zero only for first years from 2000 on

[Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015), real GDP per person, 84-country balanced panel.]

For home. The rolling window: keep the end year at 2019, move the start year from 1960 to 2010, and estimate again each time. The shortest window is 9 years.

How to read it: start year on the horizontal axis; the estimate for the window from that year to 2019 on the vertical axis; the shaded band is the 95 percent confidence interval. The buttons switch between the slope λ, the speed β by the OLS route and the speed β by NLS.

What to do live: start on the speed (OLS route). Then switch to the slope λ: it is the mirror image. Then switch to NLS: the line is the same, only the band differs slightly.

The β band comes from the λ band with the bounds swapped: a larger slope means slower convergence.

## Catch-up is a phenomenon of the last two decades

- For first years up to 1999, the band contains zero. There is no clear convergence.
- For first years from 2000 to 2008, it lies above zero, with one exception: 2003.
- The speed is highest for 2008, about [0.5% a year]. Later periods are short, and the band is wide again.

[We did not choose a year here. The data still place the change around 2000.]

The estimate itself is above zero from 1990 on, but until 1999 chance can explain it (for 1999, t = −1.94, and the limit is 1.99).

Numbers from Section E.8's table: start 2000: speed 0.00365; start 2005: 0.00441 (half-life 157 years); peak at start 2008: 0.00525 (half-life 132 years); start 2010: 0.00309, not significant (p = 0.135).

Discussion: what changed around 2000? The appendix does not test any cause, so each idea of the room is a hypothesis.

## Most periods show divergence; the blue corner starts around 2000

[Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015). Colors capped at ±1% a year.]

For home. One cell for each start year (vertical) and end year (horizontal): 60 × 59 / 2 = 1,770 regressions. Guess before you count: in how many of them did poorer countries grow faster?

How to read it: start year on the vertical axis, end year on the horizontal axis; only the triangle above the diagonal exists (the end comes after the start). Blue: convergence (β > 0); red: divergence. Colors are capped at ±1 percent a year so that small values stay visible; hover a cell for its exact value.

What to do live: hover the top-right corner (start 2000 or later), then a cell with start 1970 and end 2019. Switch to the λ button: the same picture with the colors reversed in meaning, blue still meaning convergence.

Cells near the diagonal are one- or two-year periods: their colors jump around because short-run shocks dominate.

## Only about one period in six shows convergence

- In about [16%] of the 1,770 periods, poorer countries grew faster ($\beta > 0$).
- Periods that start before the 1990s show divergence almost everywhere.
- The three buttons of the figure tell the same story.

[From every side, convergence is recent and slow.]

Numbers from Section E.12's printout: 1,770 periods, 0 failed NLS searches, largest gap between the two routes about 1.5e-7, share of periods with convergence 16 percent.

β-convergence exists only recently, and it is slow. The heatmaps for the speed by OLS and by NLS are the same, and the one for the slope λ is their mirror image.

## A club of rich countries

[Notebook question 5 · 4 minutes]

[The OECD is a club of mostly rich countries. We measure the growth of 30 members until 2019.]

1. **Predict.** Did its poorer members grow faster? If yes, does half of the gap close in 13, 50, or 190 years?
2. **Test.** Run the cell. Read the period from 1960, and compare its bar with the dashed line (2 percent).
3. **Explain.** The list has the members of today. Who is missing from it, and what does this do to the result?

[**Finished early?** Write **"Latin America and Caribbean"** in the place of **"OECD"**. Is this a club too?]

The thin lines are intervals of 95 percent. They are wide, because 30 countries are few. Give the room one minute for the last step: it is the most important one, and few students see it alone.

The next slides give the answer. Collect predictions first.

## Inside the club, the poorer members caught up: 1.4% a year

| 1960 to 2019 | Speed $\beta$ | Half-life |
|:---------------------------------------|:---------------:|:---------------:|
| 84 countries | about 0 | none |
| 30 members of the OECD | [1.4%] | [49 years] |

- When investment, schooling, and institutions are similar, steady states are close.
- Then the poorer members, such as South Korea and Portugal, move to the same place.

[Convergence works inside a club. The question is how a country gets into it.]

Numbers: Penn World Table 11.0. The speed is 1.41 percent, with an interval from 0.33 to 5.22, and the half-life is 49 years. For the 84 countries the speed is −0.06 percent (Penn World Table 10.0), and chance can explain it.

The first point is the reading of the Solow model, and not a result of this regression. Mankiw, Romer, and Weil (1992) test it with data on investment, schooling, and population growth. Appendix F has that model.

The fast student: 21 countries in Latin America and the Caribbean have a speed of 0.99 percent and a half-life of 70 years. The interval begins at 0.01, so the result is just clear. For 1980 or later first years it is not.

Do not stop here. The next slide says what is wrong with this comparison.

## Who is on the list decides a part of the result

[The OECD shows that every poor country can catch up.]

[The list was made at the end. A country that stayed poor did not become a member, so we do not see it. We chose winners, and then we found that they had won.]

This is the answer to the last step of question 5. Ask the room which countries had about the income of South Korea in 1960: Thailand, India, and Pakistan, with 1,212, 1,147, and 1,286 dollars, against 1,225. They are not members, so the club does not show them.

The word is selection bias. A fair test would take the list of 1960, before anybody knew who would grow. The 84 countries of the appendix are closer to that, but they have a selection too: 40 countries without early data are missing.

So read the last table with care. Similar countries can converge, but a list that was made at the end gives some convergence by itself.

# σ-convergence and lessons

[Act III]

## The spread of incomes nearly doubled between 1960 and 2019

[Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015), variance of log real GDP per person across 84 countries.]

For home. σ-convergence is about the spread: the variance of log GDP per person across the 84 countries. Logs make the measure independent of units: if every country became twice as rich, the variance would not change.

How to read it: two bars, the variance in 1960 (gray) and in a second year (blue); the whiskers are 95 percent confidence intervals from the chi-squared distribution. The slider changes the second year.

What to do live: move the second year through 1970, 1990, 2006 and back to 2019. Every later year is above 1960.

## Incomes diverged: the variance rose by 91%

- The **variance** of log income says how far countries are from each other: [0.92] in 1960, and [1.76] in 2019.
- In 1960, a typical rich country had 2.6 times the average income. In 2019, it had [3.8 times].
- If this number falls, we speak of **σ-convergence**. It rose.

[Over the whole period, incomes across countries became more unequal.]

Ask before you show it: is the spread of incomes in 2019 smaller or larger than in 1960? Many students say "smaller", because of the catch-up since 2000.

The second point translates the standard deviation, 0.96 and 1.33 in logs: e to the power of 0.96 is 2.6, and e to the power of 1.33 is 3.8. "Typical rich country" means one standard deviation above the average of the logs.

The two confidence intervals do not overlap, so the rise is not noise.

Numbers from Section E.9: variance 0.924 [0.697, 1.285] in 1960 and 1.764 [1.330, 2.452] in 2019; standard deviation 0.961 and 1.328.

Link to Act II: the divergence of 1960–2000 is what pushed the spread up.

## The spread peaked in 2006 and has narrowed only slightly since

[Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015), variance of log real GDP per person across 84 countries.]

Ask the room to sketch the path from 0.92 in 1960 to 1.76 in 2019 on a piece of paper before you show the chart. Did it rise all the way, or did it turn?

How to read it: the variance in every year from 1960 to 2019, with its 95 percent confidence band. The annotation marks the peak.

Point at: the steady rise to the mid-2000s, the peak, and the small decline after it. The band is wide: the recent narrowing is small relative to the uncertainty.

## A slight narrowing, far from undoing the divergence

- The variance roughly doubled from 1960 to its peak of [1.93 in 2006].
- By 2019 it was about [8%] lower than at the peak.
- It is still far above its level of 1960, 0.92.

[At about 0.4% a year, it would take generations to undo the divergence of 1960 to 2000.]

Numbers from Section E.11: peak 1.927 in 2006; 2019 is about 8 percent lower (1.764).

For home. The confidence intervals of 2006 and 2019 overlap widely, so the recent narrowing is not yet statistically clear.

## Divergence in every decade until 2000, convergence after

[Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015), 84-country balanced panel.]

For home. This chart combines the two definitions, one decade at a time: when did poor countries grow faster, and what happened to the spread?

How to read it: left panel, the slope λ of growth on initial income in each decade (orange: positive, divergence; blue: negative, convergence). Right panel: the variance of log income at the start of each decade. The last decade is nine years long, because the data end in 2019.

Hover the bars for the exact values.

## The spread stopped rising when the slopes turned negative

- From the 1960s to the 1990s, the slope was positive in every decade, and the variance rose from 0.92 to [1.89] in 2000.
- In the 2000s and 2010s, the slopes were negative, and the variance stopped rising.
- Ten years of data are few. Chance could explain each of the last two slopes alone.

[Divergence widened the spread. The recent catch-up has only stopped it from growing.]

Numbers from Section E.10's decade table: slopes 0.00594, 0.00555, 0.00686, 0.00882 (all significant) for the four decades to 2000; −0.00379 (p = 0.055) and −0.00305 (p = 0.135) for 2000–2010 and 2010–2019. Variance at the start of each decade: 0.924, 1.082, 1.289, 1.538, 1.894, 1.826.

## A world without surprises

[Notebook question 6 · 4 minutes]

[From 2000 to 2019, poorer countries grew faster. But the variance fell only from 1.89 to 1.76. A surprise is growth that income in 2000 does not explain.]

1. **Predict.** Suppose that no country had a surprise. What is the variance in 2019: 0.92 as in 1960, 1.65, or 1.76?
2. **Test.** Pull the slider beside **Play** to 2000. Look at the end of the dotted line.
3. **Explain.** Some surprises are good, and others are bad. What does each kind do to the distance between countries?

[**Finished early?** Start in 1990. What did catch-up do, and what did surprises do?]

The page calls the surprises new shocks. The dotted line shows the way of the variance without them, and the other line is the data. Ask for examples: a war, a new mine, a good reform, a bank crisis.

The next slides give the answer. Collect predictions first.

## Catch-up took 0.24 away, and new shocks gave half of it back

| Variance of log income, 84 countries | |
|:-----------------------------------------------------------------|:-------------:|
| in 2000 | 1.89 |
| after catch-up alone | 1.65 |
| new shocks (the surprises) | + 0.11 |
| in 2019 | [1.76] |

- Good and bad surprises do not cancel out. Both push countries apart: a war, a boom, a new policy.

[Without catch-up, the spread cannot fall. With it, the spread *can* fall, but it does not have to.]

Compare with the predictions. Who chose 1.76 thought that good and bad surprises cancel out. They do so for the average, but not for the spread. The true fall is 0.13, about half of 0.24.

The next slide, for home, has the formula.

The fast student with 1990: catch-up did almost nothing (1.54 to 1.53), and new shocks added 0.23, so the variance rose to 1.76.

The text above the graph says that the fall from 2000 to 2019 is not statistically clear (p = 0.21).

Derivation (Section E.10): write the regression in levels, ln y_T = Ta + (1 + λT) ln y_0 + Tε. OLS residuals are uncorrelated with the regressor, so the variance splits exactly into the two terms.

The first term shrinks the spread when λ < 0. The second term (wars, crises, booms, good or bad policies) spreads countries apart. The variance falls only if catch-up beats the new shocks.

Numbers from the check in the appendix: variance in 2000 1.8937; catch-up term 1.6487; shock term 0.1148; sum 1.7635, equal to the actual 2019 variance 1.7635. The identity holds exactly.

## β-convergence is necessary for σ-convergence, but not sufficient

$$\sigma_T^2 = \underbrace{(1+\lambda T)^2\,\sigma_0^2}_{\text{catch-up}} + \underbrace{T^2\,\mathrm{Var}(\varepsilon)}_{\text{new shocks}}$$

[The first part falls when $\lambda < 0$. The second part is never negative.]

For home. This is equation (10) of the appendix. σ² is the variance of log income, λ the slope of the regression, T the number of years, and ε what the line does not explain.

If λ is zero or positive, both parts work in the same direction, and the spread cannot fall. If λ is negative, the result depends on the size of the shocks. For 2000 to 2019: 1.65 + 0.11 = 1.76.

## Faster growth of the poor does not by itself make the world more equal

[Poor countries have grown faster since 2000, so the differences between countries must be shrinking fast.]

[Catch-up pulls countries together, and new shocks push them apart. In 2019 the spread was still 91% above 1960.]

This is the β versus σ distinction in one sentence. Think of a race: the last runners are faster now, but some runners fall and others get a push. The numbers are from the table with the answer to question 6 (1.89 → 1.65 from catch-up, then +0.11 from shocks → 1.76) and from Section E.9 (+91 percent since 1960).

## No absolute convergence does not refute the Solow model

[The data show no catch-up from 1960 to 2019, so the Solow model is wrong.]

[The model says that each country converges to its **own** steady state. The data reject only the extra assumption that all countries share one.]

Countries differ in saving rates, population growth, schooling, technology and institutions, which the intercept of the regression absorbs. With controls for these (conditional convergence), studies such as Barro (1991) and Mankiw, Romer and Weil (1992) find negative slopes and speeds near 2 percent a year.

Appendix F estimates the augmented Solow model of Mankiw, Romer and Weil on this question.

## Bolivia invests twice as much

[Notebook question 7 · 4 minutes]

[From 2000 to 2019, Bolivia invested 15 percent of its GDP. Suppose that it invests 30 percent from now on, forever.]

1. **Predict.** In the long run, is GDP per person about 1.4, 2, or 4 times as high as without this change?
2. **Test.** Move the slider **s** to 0.3. Compare year 0 with year 60.
3. **Explain.** Growth is fast at first, and then it stops. Why? Is this enough to catch up with the United States?

[**Finished early?** Run the cell again, and move **A** (productivity) to 1.3. What is different in year 0?]

This is the Solow model of Chapter 5, without progress of technology. So the line shows only what investment adds. The economy begins in its steady state with the old investment rate.

The next slides give the answer. Collect predictions first.

## Twice the investment gives 1.4 times the income, and then growth ends

$$\frac{y^*_{\text{new}}}{y^*_{\text{old}}} = \left(\frac{30}{15}\right)^{1/2} \approx 1.4$$

- In the first year, GDP per person grows by 2.2%. Then growth becomes slower and slower.
- In the end, new machines only replace old ones and equip new workers.
- Bolivia had 14% of the income of the United States. With 1.4 times as much, it would have [19%].

[Investment moves the goal, but not far enough. The larger part must come from productivity.]

Many students say 2, because investment is twice as high. The power is α/(1 − α), one half when α is one third (Chapter 5).

Exact numbers of the graph: the investment rate goes from 14.8 to 30 percent, and output per person from 1.50 to 2.09 after 60 years, and to 2.13 in the steady state. The ratio is 1.42, and almost all of the gain is there after 60 years. So 13.6 percent becomes 19.4 percent.

The fast student with A = 1.3: output is higher on the first day (1.94 and not 1.50), because better ideas make the old machines more useful. Then it still grows for some time, because the higher income pays for more machines. In the long run the gain is 1.3 to the power of 3/2, which is 1.48.

The model leaves out the growth of technology. If ideas grow at the same rate in both countries, the comparison with the United States stays as it is.

## Catch-up needs a higher goal, not only more time

[The finance minister of a poor country asks: will we catch up by ourselves, or does policy matter?]

### What the model says
- Without a change, a country goes to its own steady state, not to the one of the rich world.
- Investment, schooling, and better technology raise it.

### What it leaves out
- *Which* policies raise investment and productivity.
- The role of institutions and ideas (Chapter 6).

Use the result of question 7: twice the investment gives 1.4 times the income. Slower population growth also raises the steady state.

Conditional-convergence studies (Barro 1991; Mankiw, Romer and Weil 1992) find that, controlling for investment, schooling and population growth, poorer countries do grow faster. That means policies that raise those determinants raise the steady state, and catch-up follows.

Caution: these are cross-country correlations, not causal estimates of any single policy. Which policies work remains debated.

## Can transfers to poor regions speed up convergence?

[The EU spends a large share of its budget on cohesion policy: transfers that help its poorest regions to catch up. Does convergence analysis say that they work?]

### What the analysis says
- A policy must raise the *growth* of poor regions for years, not their income once.
- Transfers that raise investment move the steady state of a region up.

### What it leaves out
- Is the money spent well? The effects differ across regions.
- Regions that receive funds are different from those that do not.

Evidence, presented as contested. Becker, Egger and von Ehrlich (2010) use the EU's eligibility threshold (75 percent of average EU GDP per head) as a regression discontinuity and find that the poorest regions' growth rises with Objective 1 transfers. The same authors (2013) find that the effects depend on the regions' absorptive capacity: human capital and the quality of government. Other studies find smaller or no effects.

Link to the appendix: the same tools (β- and σ-convergence) are standard for measuring the success of regional policy, for example across EU regions.

## A skeptic: "A negative slope may be only regression to the mean"

[A skeptic says: "A country with one very bad year looks poor at the start, and then it grows fast, only because it comes back to normal. Your line proves nothing."]

[Reply: this is a real problem, and it has a name, the fallacy of Galton (Quah 1993). So we also look at the spread. It stopped rising, and since 2006 it has fallen by about 8%. The catch-up is there, but it is small.]

The fall of the spread since 2006 is small, and it is not statistically clear. Say so.

"Regression to the mean" is the name for the return to normal. In any noisy series, extreme observations tend to be followed by less extreme ones. A negative β can then appear even when the distribution is not narrowing. Quah (1993) made this point about convergence regressions.

Two further caveats to mention: the sample leaves out 40 countries whose data start after 1960, many of them poor; and the breakpoint in 2000 was chosen after looking at the data (the rolling windows and the heatmap, two slides for home in Act II, help here). Convergence clubs, groups converging to different steady states, are another way to read the data.

## Two minutes about one country

[Notebook question 8 · to present after class · 3 minutes]

[Did one country catch up with the United States between 1960 and 2019? Tell its story with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: did it come closer, and did it invest more or less than the United States?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The first graph has only the 84 countries of the appendix. Oil producers, very small countries, and countries without data since 1960 are not in it, for example Vietnam and Poland. The other two graphs have them, and begin with the first year of their data. The United States does not work, because the other two graphs compare with it.

This question has no answer in the slides. Every student brings a different one.

## Back to Bolivia: two eras, and a goal of its own

- **1960 to 2000:** Bolivia grew by 1.9% a year, and the United States by 2.4%. It fell from 8.2% to [6.6%].
- **2000 to 2019:** 5.0% against 1.2%. It rose to [13.6%]. The gap closed by 1.6% a year. The average speed was 0.36%.
- **The goal:** investment and population give Bolivia 75% of the income of the United States. The rest is productivity.

[Will the number go on to 100? Not with time alone.]

Return to the three numbers of the first slide, and to the reasons on the board. Ask one student to explain them now in three sentences, one for each act.

Act I: a country closes the gap to its own steady state, and quickly. Act II: until 2000 Bolivia did what most poor countries did, and after 2000 it did better than most. Growth rates are averages in logs, as in the regression. The gap in logs was 2.72 in 2000 and 1.99 in 2019, which is 1.6 percent less each year, a half-life of about 43 years. Act III: the investment rate of Bolivia was 14.8 percent of GDP from 2000 to 2019, against 24.1 in the United States, and its population grew by 1.6 percent a year. The Solow model of Chapter 5 then predicts 0.745 of the income of the United States. In the data it is 0.14. In that model, productivity would have to be about one third of the one in the United States.

What the class cannot say: why growth was so fast after 2000, and if it will last. The number was already 12.8 in 2014, so it rose little in the last five years. The year 2000 is the turning point of the 84 countries, and not exactly the one of Bolivia: its lowest year was 1988. The appendix does not test any cause. A country can also be pushed up by a lucky shock, and question 6 shows how large such shocks are.

## What to remember

- **The prediction:** an economy closes the share $\beta = (1-\alpha)(\bar{n}+\bar{g}+\bar{d})$ of its gap each year. With $\alpha = 1/3$, the half-life is 13 years.
- **The data:** no catch-up from 1960 to 2019. Divergence until 2000, and then slow convergence, 0.36% a year.
- **The spread** of incomes nearly doubled. Catch-up is necessary to reduce it, but new shocks work against it.
- **The lesson:** each country converges to its own steady state. Policy must raise it.

One point for each act, and the lesson. If time is short, these four points are the lecture.

##

Walk the three branches in one minute each: the Solow prediction (speed and half-life, the regression), β-convergence in 84 countries (no catch-up overall, a break at 2000, slow speed, every period), σ-convergence and lessons (the spread, the peak, β is not enough, own steady states).

## Poor countries catch up only with their own steady states. Across 84 countries, incomes diverged until 2000, and have converged only slowly since

[Next: Appendix F, the augmented Solow growth model]

The thesis of the mind map. Appendix F adds human capital to the Solow model and estimates it with the Mankiw, Romer and Weil data, including their conditional-convergence regressions.

## Sources: the live figures

- **Speed of convergence.** Model: the Solow model with population growth and technology, Appendix E, Section E.2.
- **β-convergence, the break at 2000, speeds, rolling windows, heatmap.** Data: [Penn World Table 10.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015), real GDP per person (`rgdpe`/`pop`), 84-country balanced panel, 1960–2019. Prepared file: [`data/appE/pwt100_convergence.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/pwt100_convergence.csv) ([data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appE/README.md)).
- **σ-convergence, σ over time, decades.** Same data: variance of log GDP per person with χ² confidence intervals.
- **Class notebook.** The OECD, Latin America, and the investment and population of Bolivia: Penn World Table 11.0. The model of question 7: the Solow model of Chapter 5.
- **2 percent benchmark.** Barro and Sala-i-Martin (1992).

One line per group of live figures, in deck order. All charts are figures of the appendix.

## Sources: studies and further reading

- **Tutorial.** Mendez, C. [Beta and Sigma Convergence Across Countries: A Stata Tutorial](https://carlos-mendez.org/tutorials/stata_convergence/).
- Barro, R. J., and X. Sala-i-Martin (1992). [Convergence](https://doi.org/10.1086/261816). *Journal of Political Economy* 100(2).
- Barro, R. J. (1991). [Economic Growth in a Cross Section of Countries](https://doi.org/10.2307/2937943). *Quarterly Journal of Economics* 106(2).
- Mankiw, N. G., D. Romer and D. N. Weil (1992). [A Contribution to the Empirics of Economic Growth](https://doi.org/10.2307/2118477). *Quarterly Journal of Economics* 107(2).
- Quah, D. (1993). [Galton's Fallacy and Tests of the Convergence Hypothesis](https://doi.org/10.2307/3440905). *Scandinavian Journal of Economics* 95(4).
- Pritchett, L. (1997). [Divergence, Big Time](https://doi.org/10.1257/jep.11.3.3). *Journal of Economic Perspectives* 11(3).
- Patel, D., J. Sandefur and A. Subramanian (2021). [The New Era of Unconditional Convergence](https://doi.org/10.1016/j.jdeveco.2021.102687). *Journal of Development Economics* 152.
- Becker, S. O., P. H. Egger and M. von Ehrlich (2010). [Going NUTS](https://doi.org/10.1016/j.jpubeco.2010.06.006). *Journal of Public Economics* 94; (2013) [Absorptive Capacity](https://doi.org/10.1257/pol.5.4.29). *AEJ: Economic Policy* 5(4).
- Feenstra, R. C., R. Inklaar and M. P. Timmer (2015). [The Next Generation of the Penn World Table](https://doi.org/10.1257/aer.20130954). *American Economic Review* 105(10).
- **Book appendix.** [Intermediate Macroeconomics: An Interactive Python Approach, Appendix E](https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.html) (with the Colab notebook). Textbook: Jones, C. I. (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612), Chapter 5.

Every study cited on the slides and in the notes, with links. Students who want more should start with Barro and Sala-i-Martin (1992) and Mankiw, Romer and Weil (1992); Appendix F follows the latter.

## Three questions that the book answers

1. How many times richer is a rich country than a poor one, in 1960 and in 2019? (Section E.9)
2. If we take the growth of the population into account, did poorer countries grow faster? (Section E.10)
3. Which period of at least ten years shows the fastest catch-up, and which one the fastest divergence? (Section E.12)

[Read and run Appendix E online](https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.html). Each question is a task called "Your turn", with a hint.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions. The appendix has the data, the code to change, and a hint, but no written solution.
