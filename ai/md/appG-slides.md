# Lecture slides: G. Growth and Institutions

The deck: https://quarcs-lab.github.io/macro102-site/slides/appG/

## In 1995, Chile was more than twelve times as rich as Nigeria

[×12.5]
[Income per person: 11,340 dollars in Chile, and 910 dollars in Nigeria (at comparable prices)]

[Property was also safer in Chile: 7.82 points of 10, and 5.55 in Nigeria. How much of the gap comes from the rules, and how could we know?]

Ask the room: why is one country so much richer than the other? Write three explanations on the board and leave them there. The class comes back to this number before the end.

Then show the second part. The score is the protection of private property against the government, from 0 (none) to 10 (full), the average of 1985 to 1995.

Do not give the answer yet. A simple comparison and a careful one give two very different numbers.

All numbers are in the data of Acemoglu, Johnson and Robinson (2001), which the book uses in Sections G.5 to G.9. This is the pair of countries of their own example (Section G.9.1).

## Three questions for today

- **Institutions and income.** Are countries with better institutions richer? Is that a cause, or only a correlation?
- **The model and the instrument.** How do institutions enter the growth models? Why can a simple regression be wrong?
- **History as a test.** What do the colonies of the past tell us, and how far can we trust the answer?

The three questions are the three acts of the mind map: institutions and income; the model and the instrument; the answer of AJR (Acemoglu, Johnson and Robinson 2001) and its limits.

Institutions are the rules of a society. In this class, they are mostly one rule: is private property safe?

This appendix closes the growth block of the book. Chapter 4 and Appendix D showed that most income gaps come from total factor productivity (TFP). Appendix F showed that saving and schooling explain much, but not all. Here we ask what lies behind TFP.

In the book the regressions take a few lines of pyfixest and linearmodels. In class we only use the graphs.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appG/appG-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appG/appG-class-notebook.ipynb", "sections": {"G.1": ["Why institutions?", "g.1-why-institutions"], "G.3": ["Model overview", "g.3-model-overview"], "G.3.1": ["Institutions in the growth model", "g.3.1-institutions-in-the-growth-model"], "G.3.2": ["Why a simple regression can mislead", "g.3.2-why-a-simple-regression-can-mislead"], "G.3.3": ["An instrument", "g.3.3-an-instrument"], "G.4": ["Simulation: when OLS fails and IV works", "g.4-simulation-when-ols-fails-and-iv-works"], "G.5": ["The data", "g.5-the-data-of-acemoglu-johnson-and-robinson"], "G.6": ["The simple regression", "g.6-the-naive-ols-benchmark"], "G.7": ["The instrument: settler mortality", "g.7-the-instrument-settler-mortality"], "G.8": ["The estimate with the instrument", "g.8-the-2sls-estimate"], "G.9": ["OLS against IV", "g.9-ols-against-iv-what-the-gap-means"], "G.9.1": ["What the coefficient means", "g.9.1-what-the-coefficient-means"], "G.10": ["Discussion and limits", "g.10-discussion-and-limits"], "G.12": ["Concluding remarks", "g.12-concluding-remarks"]}};

# Institutions and income

[Act I]

## Capital and schooling are proximate causes; institutions may be a fundamental one

### Proximate (near) causes
- Capital and schooling
- TFP: how well a country uses them
- The production model measures them (Chapter 4)

### Fundamental (deep) causes
- Geography: climate, disease, soils
- Culture: values and beliefs
- **Institutions**: the rules of the game

[Why do some countries invest little and produce little with what they have? The answer needs a cause behind the causes.]

TFP is total factor productivity. Proximate means near: these causes are close to income, and something else is behind them. Appendix D of the book measures them too.

Proximate causes only push the question back: why do some countries invest so little, school their children so little, and use what they have so badly? The fundamental causes are the answers.

Douglass North (1990) called institutions "the rules of the game in a society". Good economic institutions protect property, enforce contracts and give a broad part of the population the chance to invest. Bad ones let a small elite take what others produce.

Ask: which of the three fundamental causes can a government change?

## Two natural comparisons point to institutions

### North and South Korea
- The same history, culture, and geography until 1945
- Different rules since then
- One is dark at night, and the other is full of light

### Botswana
- Safe property and stable rules after independence
- Fast growth for three decades
- Many of its neighbors stood still

[Examples are easy to remember, but they are not proof.]

These two cases are the examples of Section G.1. The photograph of the Korean peninsula at night is in Chapter 4. They suggest that institutions matter, but two cases could be special for many reasons. We need many countries and a way to tell cause from correlation.

Ask: what else differs between Botswana and its neighbors? Each answer is a possible third factor. This is the problem of omitted variables in Act II.

## One more point of safe property

[Notebook question 1 · 4 minutes]

[A rating firm gave each country a score from 1985 to 1995: 0 if the government could easily take private property, and 10 if property was safe.]

1. **Predict.** One more point goes with how much more income per person: 10, 30, or 70 percent?
2. **Test.** Run the cell, and read the first sentence. Then compare the income of Nigeria with the line.
3. **Explain.** Why can two countries with the same score have very different incomes?

[**Finished early?** Write **"Bolivia"** in the place of Nigeria. The scores are almost the same. And the incomes?]

Income is on a ratio scale, so equal steps up are equal percentages. The rating comes from Political Risk Services, a firm that rates countries for investors.

The next slides give the answer. Collect predictions first.

## Countries with more secure property are much richer

[Data: Acemoglu, Johnson and Robinson (2001), replication files (Table 2), from the World Bank and Political Risk Services. Chart inspired by Figure 2 in AJR (2001).]

This live figure is for home, because the class has just seen the same countries in its notebook.

How to read it: each dot is a country. The horizontal axis is the protection index, 1985–1995; the vertical axis is GDP per person in 1995 at purchasing power parity, on a ratio scale, so the straight line is a straight line in log income. Blue dots are the 64 former colonies of AJR's base sample; grey dots are the other countries.

Live: click the two buttons, All countries (111) and Base sample (64). The slope in the title barely moves. Hover over a few countries at both ends.

## One more point goes with 70 percent more income

- One more point goes with [0.53] more in log income, and $e^{0.53} \approx 1.70$.
- The 64 former colonies alone give almost the same: [0.52].
- Nigeria: with 5.55 points, the line says 1,950 dollars. It had [910], less than half.
- Bolivia has almost the same score, 5.64, and three times the income: 2,770 dollars.

[A steep line, with many countries far from it. The score goes with income, but other things matter too.]

Start with the predictions of the room. Many students guess too low.

A log point: 0.53 more in log income is a factor of e^0.53 = 1.70, so 70 percent more. For the 64 former colonies, the slope of 0.52 gives 69 percent.

Nigeria and Bolivia have scores of 5.55 and 5.64, so the line gives almost the same income to both, about 2,000 dollars. The distance to the line is everything else: soils, climate, history, luck, and errors in the data. In Act II this distance gets the letter u.

Countries with 9 or 10 points are around 20 times as rich as those near 4.

Ask: which way does the arrow point, from rules to income or from income to rules?

## Only the countries of one region

[Notebook question 2 · 3 minutes]

[The 111 countries of question 1 differ in many things, and not only in their rules. Countries of one region have more in common.]

1. **Predict.** Take only sub-Saharan Africa. One more point goes with how much more income: about 0, 30, or 70 percent?
2. **Test.** Run the cell, and compare it with question 1.
3. **Explain.** What is in the line of the whole world that is not in the line of one region?

[**Finished early?** Write **"Latin America and Caribbean"** in the cell. Is the answer closer to the world?]

The region is a simple way to hold a part of geography and history constant. It does not hold everything constant.

The next slides give the answer. Collect predictions first.

## Inside one region, the line is less steep

| One more point goes with | More income | 95% interval |
|:-----------------------------------|:------------:|:------------:|
| All 111 countries | 70% | 61 to 80% |
| Latin America, Caribbean (24) | [53%] | 35 to 73% |
| Sub-Saharan Africa (28) | [28%] | 1 to 63% |

[The interval says how sure we are. With few countries it is wide.]

[Regions differ in more than their rules. A part of the 70 percent can come from there.]

Start with the predictions of the room. The middle number is close: 28 percent.

The line of the world also compares regions: rich regions have safer property, and they differ in climate, health, and history too. The line of one region leaves these gaps out.

A warning: the smaller slope is still only a correlation. A third factor can also differ inside a region. There is a second reason for a flatter line, and it is the topic of question 4. Do not tell it now. Come back to this table after question 4: errors in the score count more when the countries are similar.

The interval for Africa goes from 0.8 to 63 percent: with 28 countries we are much less sure.

The next slide, for home, does the same with regressions that hold latitude and the continents constant.

## The OLS slope is precise, and falls when geography is added

| OLS of log income on institutions | Slope | Std. error | Countries |
|------------------------------------------------------|:----------:|:----------:|:----------:|
| All countries | [0.53] | 0.03 | 111 |
| Base sample: 64 former colonies | [0.52] | 0.05 | 64 |
| + latitude | 0.46 | 0.05 | 111 |
| + latitude and continents | 0.39 | 0.05 | 111 |

[OLS is the simple regression, the line of least squares. It says 50 to 70 percent more income for each point. Is that the effect of institutions?]

These are the four columns of AJR's Table 2, which the book computes in Section G.6 with robust standard errors.

Two points. First, the standard errors are small: OLS is precise. Second, adding latitude and the continents lowers the slope to 0.39: part of the correlation came from geography, since the rich countries are farther from the equator and outside Africa.

e^0.39 − 1 ≈ 48% and e^0.53 − 1 ≈ 70%, so 50 to 70 percent in round numbers.

## A tight correlation is not a causal effect

[Rich countries have safe property, so safe property makes countries rich.]

[Perhaps. But rich countries can also pay for honest courts. And a third factor, such as a healthy climate, can give a country both good rules and a high income. The correlation is the same in all three cases.]

This is the problem that the whole appendix solves. The next act makes the three reasons precise: omitted variables, reverse causality and measurement error.

Ask the MPP students for a policy example of the same problem: do countries with more police have more crime because police cause crime?

# The model and the instrument

[Act II]

## An archipelago where some islands protect their builders

[Islandia lies among many islands with the same boats and tools. On some islands, a boat belongs to the woman who builds it. On others, a chief can take it.]

- On safe islands people build more boats: the rules raise **investment**.
- They also try new ways to fish: the rules raise **productivity**.
- Each island also has its own soil, harbors, climate, and luck.

This is the Model overview of the appendix (Section G.3), in the book's Islandia style. The next slides turn the story into the production model of Chapter 4 and the Solow model of Chapter 5.

The last point, soil, harbors, climate and luck, is the error term: everything else that moves income. Keep it in mind; it is where the trouble starts.

## Institutions raise both productivity and the investment rate

$$\ln \bar{A}_i = a_0 + \bar{\phi}\,R_i + \varepsilon_i^A$$

$$\ln \bar{s}_i = s_0 + \bar{\psi}\,R_i + \varepsilon_i^s$$

- $R_i$: how safe property is on island $i$, from 0 to 10.
- $\bar{\phi}$ (phi) and $\bar{\psi}$ (psi): the effects on productivity and on the investment rate. In Islandia, both are 0.5.
- The $\varepsilon$ terms: everything else. $a_0$ and $s_0$ are constants.

This is assumption 3 of Section G.3.1, the new part of the model. The rest is known: output per worker is A k^(1/3) as in Chapter 4, and capital settles where investment covers depreciation, as in Chapter 5.

Read one line aloud: one more point of safe property raises log productivity by phi. With 0.5, productivity is e^0.5 = 1.65 times as high.

Do not say yet which of the two effects counts more. That is the next question.

## Two ways to a higher income

[Notebook question 3 · 3 minutes]

[On the islands, safe property raises productivity (phi) and the investment rate (psi). Both effects are 0.5.]

1. **Predict.** One of the two effects rises to 0.7. Which one adds more to the effect on income: phi, psi, or both the same?
2. **Test.** Move **phi** from 0.5 to 0.7, and read the true effect. Move it back, and do the same with **psi**.
3. **Explain.** Think of the Solow model. What happens to capital when productivity rises?

[**Finished early?** Set **phi** to 0. What is left of the true effect?]

Students read only the first sentence above the graph, the true effect. Two sliders stay at zero here, confound and noise. They are for the next questions.

The next slides give the answer. Collect predictions first.

## An effect on productivity counts three times as much as one on investment

| phi | psi | Effect on log income | One more point multiplies income by |
|:-------:|:-------:|:--------------:|:------------------------:|
| 0.5 | 0.5 | 1 | $e^{1} \approx 2.7$ |
| [0.7] | 0.5 | [1.3] | 3.7 |
| 0.5 | [0.7] | [1.1] | 3.0 |

[Higher productivity raises output at once. A part of the new output becomes new capital, and this raises output again.]

Start with the predictions of the room.

The same step of 0.2 adds 0.3 through productivity, and 0.1 through investment.

The reason comes from Chapter 5. A higher investment rate works only through capital, and capital has diminishing returns. Higher productivity works directly and through capital.

The fast student sets phi to 0: the effect is 0.25, and one more point multiplies income by 1.28.

With an effect of 1, two more points multiply income by e^2 = 7.4. A few points can explain income gaps as large as those we see. This is only the average: the islands also differ in soil and luck.

## Log income is a straight line in institutions, in five steps

| Step | Reason |
|:------------------------------------------------------|:------------------------------------------|
| $y_i^* = \bar{A}_i^{3/2}\,(\bar{s}_i/\bar{d}\,)^{1/2}$ | the steady state of Solow (Chapter 5) |
| $\ln y_i^* = \tfrac{3}{2}\ln\bar{A}_i + \tfrac{1}{2}\ln\bar{s}_i - \tfrac{1}{2}\ln\bar{d}$ | take logs: a product becomes a sum |
| $\ln y_i = \mu + \left(\tfrac{3}{2}\bar{\phi} + \tfrac{1}{2}\bar{\psi}\right)R_i + u_i$ | put in the two effects of $R_i$ |
| $\ln y_i = \mu + \beta R_i + u_i$ | $\beta$ is the effect that we want |
| $\beta = 1.5 \times 0.5 + 0.5 \times 0.5 = 1$ | the numbers of Islandia |

[The model gives a line for the data. Its slope is the effect of the rules on income.]

Line 1: with a capital share of one third, the exponent of productivity is 3/2 and the one of the investment rate is 1/2.

Line 2: the log of a product is the sum of the logs, and the log of a power is the exponent times the log (Appendix C).

Line 3: replace ln A and ln s with the two equations of the slide before the question. What is the same on every island goes into μ, a constant: 3/2 a0 + 1/2 s0 − 1/2 ln d. What multiplies R goes into β. The rest is u, everything else: 3/2 of the first ε and 1/2 of the second one.

This is the regression that Acemoglu, Johnson and Robinson estimate, with log income per person on the left. The model tells what its slope means.

## The simple regression finds β only if institutions are unrelated to everything else

$$\widehat{b}_{OLS} = \frac{\text{Cov}(\ln y, R)}{\text{Var}(R)} = \beta + \frac{\text{Cov}(R, u)}{\text{Var}(R)}$$

- **Cov**: how two variables move together. **Var**: how much one variable differs. A hat: an estimate from data.
- $u$: soil, harbors, climate, luck. If a healthy climate also helps good rules to grow, the second term is above zero.
- Then OLS, the simple regression, gives the credit for the climate to the rules.

[A variable that moves with $u$ is **endogenous**, and OLS is **biased**: wrong on average.]

Cov is the covariance: how two variables move together. Var is the variance: how much one variable differs between the islands. The hat says that a number is an estimate from data.

Derivation: put ln y = μ + βR + u into the covariance. Cov(μ, R) = 0, Cov(βR, R) = β Var(R), and the rest is Cov(u, R). Divide by Var(R).

Ask: is it plausible that none of them is related to the rules an island chose?

## A rating with errors

[Notebook question 4 · 4 minutes]

[Nobody sees how safe property really is. A firm gives a score: by chance it is too high for some islands and too low for others.]

1. **Predict.** The true effect is 1. With errors in the score, what does the simple regression find: 0.5, 1, or 1.5?
2. **Test.** Move the slider **noise** from 0 to 1.
3. **Explain.** Look at the islands with the highest scores. Do all of them have good rules, or did some have luck?

[**Finished early?** Set **noise** and **confound** (a healthy climate) to 0.5. What does it find, and would you trust it?]

A common answer is 1, because errors by chance seem to cancel. They cancel in an average, but not in a slope. Hint for a quiet room: the errors make the cloud wider from left to right. What happens to a line through it?

The next slides give the answer. Collect predictions first.

## Errors in the score make the line flatter: half of the effect is lost

$$\widehat{b}_{OLS} = \beta\,\frac{\text{Var}(R)}{\text{Var}(R) + \text{Var}(\text{error})} = 1 \times \frac{1}{1 + 1} = 0.5$$

- Some islands have a high score only by luck. Their income is not high, and they pull the line down.
- Economists call this **attenuation bias**.
- More islands do not help: the fraction stays the same.

Start with the predictions of the room. Many students say 1, because errors by chance cancel. They cancel in an average, but not in a slope.

In the graph: the errors move points to the left and to the right, and never up or down. The cloud becomes wider, and the line through it becomes flatter.

Derivation: regress ln y on the score R̃ = R + m, where m is the error. The numerator is Cov(ln y, R̃) = β Var(R), because m is unrelated to everything. The denominator is Var(R̃) = Var(R) + Var(m). In question 4, both variances are 1.

The fast student has noise 0.5 and confound 0.5: the simple regression finds exactly 1, but only by chance. The omitted factor makes the line too steep, and the errors make it too flat. A right number can come from two mistakes, and in real data nobody tells you.

## Three reasons why OLS can miss, in opposite directions

| Problem | The story | OLS is |
|:-------------------------|:-------------------------------------------------|:--------------:|
| **Omitted variable** | a healthy climate raises income *and* helps good rules | [too large] |
| **Reverse causality** | rich islands can pay for honest judges | [too large] |
| **Measurement error** | we see a rating, and not the true safety of property | [too small] |

[Which bias wins? Theory cannot say. We need data.]

The first two make Cov(R, u) positive: a lucky draw of u raises income, and through it (or alongside it) institutions.

The third is the one of question 4: the score comes from the judgment of experts, with errors that are unrelated to everything else.

Hold back the answer for the real data. Question 7 finds it.

## Two conditions make a piece of history an instrument

[Long ago, fevers killed most sailors on some islands. The others left behind trading posts with harsh rules. On healthy islands they stayed, and wrote rules that protect property. The fevers are an **instrument**: they changed the rules, for a reason of their own.]

### Relevance
The fevers changed the rules, until today.

[We can test it with data.]

### Exclusion
The old fevers have no other path to income today.

[We cannot test it. It is an argument about history.]

An instrument is something that changed the rules on some islands, for a reason that has nothing to do with income today.

In symbols: the first stage is R = π0 + π Z + v, equation (5) of the appendix, where Z is how deadly the fevers were. Relevance says that π is not zero. Exclusion says that Cov(Z, u) = 0.

Exclusion is the hard part. It says the fevers that killed sailors long ago do not make today's islanders less productive, except through the rules they left behind. Keep a list on the board of everything that could break it; Act III comes back to it.

## The estimate with an instrument is a ratio of two slopes

$$\widehat{b}_{IV} = \frac{\widehat{\rho}}{\widehat{\pi}} = \frac{\text{slope of log income on the fevers}}{\text{slope of the score on the fevers}}$$

- Below, the **first stage** $\widehat{\pi}$: how much the fevers changed the rules.
- Above, the **reduced form** $\widehat{\rho}$: how much they changed log income.
- If the fevers reach income only through the rules, then $\rho = \beta\pi$.

[IV is short for instrumental variable. It asks: how much income for each point of rules that the fevers changed?]

Step 1: put the first stage into the line of the model. Then ln y = (μ + βπ0) + βπ Z + (βv + u). Log income is a straight line in Z too, the reduced form, with slope ρ = βπ.

Step 2: divide by π. Each slope is a covariance with Z divided by Var(Z), which cancels: the ratio is Cov(ln y, Z) / Cov(R̃, Z).

Intuition for the room: it is a natural experiment. History "assigned" fevers to some islands. Compare the incomes of fever and healthy islands, and scale by how much their rules differ.

## The old fevers and the bad score

[Notebook question 5 · 4 minutes]

[The true effect is 1. The rating has larger errors now, and the simple regression finds only 0.29.]

1. **Predict.** Which slope becomes flatter with the bad score: the first stage, the reduced form, both, or neither?
2. **Test.** Move the slider **noise** from 1 to 2, and watch both slopes and their ratio.
3. **Explain.** What do the errors have to do with the old fevers? What does this mean for the ratio?

[**Finished early?** Set **noise** back to 1, and move **strength** to 0.1. What does the text above the graph warn about?]

The left graph is the first stage, and the right graph is the reduced form. Here confound is 0.5, so the simple regression has two mistakes at the same time. Students write the prediction before they run the cell, because the text above the graph names the ratio at once.

The next slides give the answer. Collect predictions first.

## The ratio stays at 1, because the errors have nothing to do with the old fevers

| Errors in the score | Simple regression | First stage | Reduced form | Ratio |
|:--------------------------|:-------------:|:----------:|:------------:|:------:|
| medium (noise 1) | 0.67 | −0.6 | −0.6 | [1] |
| large (noise 2) | [0.29] | −0.6 | −0.6 | [1] |

- In the first stage, the score is on the vertical axis. Its errors move points up and down, with fevers and without.
- So the two slopes stay, and their ratio too.
- The same is true for the healthy climate, if it is unrelated to the old fevers.

Start with the predictions of the room: neither slope changes. Many students say the first stage, because it uses the bad score. The difference with question 4: there, the score was on the horizontal axis, and errors to the left and to the right make a line flatter. Here it is on the vertical axis, and errors up and down do not turn the line.

In symbols: the score is R̃ = R + m, and m is unrelated to Z. So Cov(R̃, Z) = Cov(R, Z).

IV uses only the part of the differences in the rules that the fevers created.

The fast student finds the price of this method. With strength 0.1 the ratio is still 1 in a very large sample, but the F statistic of the first stage is only 0.3. With 64 islands, a ratio of two very small slopes can be anything. This is a weak instrument.

## Two stages give the same number as the ratio

### Two-stage least squares (2SLS)
1. Regress the score $\widetilde{R}$ on the fevers $Z$, and keep the fitted values $\widehat{R}$.
2. Regress $\ln y$ on $\widehat{R}$.

The slope of the second stage is $\widehat{\rho}/\widehat{\pi}$ again.

[Both ways use only the part of the rules that the instrument created.]

This slide is for home. The book uses the name 2SLS for the same estimate.

The 2SLS step: Cov(ln y, R̂) = π̂ Cov(ln y, Z) and Var(R̂) = π̂² Var(Z), so the second-stage slope is ρ̂/π̂.

This is also why IV can be larger than OLS: IV is not flattened by the noise in the index.

One caution for later: computing the second stage by hand gives the right coefficient but the wrong standard error.

## OLS is precisely wrong; IV is noisily right

[Simulation: 1,000 archipelagos of 64 islands with the model of Appendix G (`simulate_islands`), true effect $\beta = 1$.]

What we do: build 1,000 archipelagos of 64 islands each, because the real data have 64 countries. In each one, compute the simple regression and the estimate with the instrument. The true effect is 1. With so few islands, luck matters too, and the graph shows both: the bias and the luck.

How to read it: two histograms of 1,000 estimates each, OLS in rust and IV in blue, with bars 0.05 wide. The dashed line is the true effect. The title gives the median of each histogram.

Live: click the four buttons in order. Omitted factor only: OLS shifts right. Measurement error only: OLS shifts left. Both: they partly cancel, OLS still below. Weak instrument: the IV histogram spreads out and many estimates fall off the chart.

The book has three sliders for this figure (omitted factor, measurement error, instrument strength).

## IV stays on 1 in every scenario, until the instrument is weak

| Middle of the 1,000 estimates | OLS | IV |
|:------------------------------------------|:---------------:|:---------------:|
| Omitted factor only | [1.20] | 1.00 |
| Errors in the score only | [0.50] | 1.00 |
| Both | [0.67] | 1.00 |
| Both, and the fevers hardly changed the rules | 0.61 | [0.84] |

[The estimates of OLS lie close together, around the wrong number. Those of IV lie around the right one, but far apart.]

The OLS histograms are narrow in every scenario, but centered on the wrong number whenever there is a problem. The IV histograms are wider: IV pays for its honesty with sampling noise.

With instrument strength 0.15 instead of 0.6, the IV median slides toward OLS (0.84) and 20 percent of the IV estimates fall outside −1 to 3. A weak instrument gives no reliable answer in a sample of 64.

The third row is the start of question 5, and the second row is question 4. In the third row the errors in the score outweigh the omitted factor.

## A weak instrument turns a small problem into a large error

$$\widehat{b}_{IV} = \beta + \frac{\text{Cov}(Z, u)}{\text{Cov}(R, Z)}$$

- If exclusion fails a little, the numerator is small but not zero
- If the instrument barely moves institutions, the denominator is small too
- A small number over a small number can be large: hence the **first-stage F** test in Act III

This slide is for home. It gives the reason for the last row of the table before.

Put equation (1) into the numerator of the IV ratio. With perfect exclusion the second term is zero. With a slight violation, or plain bad luck in a sample of 64, the denominator decides how much damage it does.

Rule of thumb, used in Act III: a first-stage F statistic above 10 (Staiger and Stock 1997).

## IV estimates a local effect

- The rules may matter more in some countries than in others.
- IV gives the average for the countries whose rules the instrument **changed**.
- Here: former colonies whose rules depended on how deadly they were for settlers.

[This is a **local** effect (Imbens and Angrist 1994). It is not a number for every country and every reform.]

The full name is local average treatment effect, LATE.

Two reasons why IV and OLS can differ even with a valid instrument: measurement error (IV is not flattened) and locality (IV weights the countries the instrument moved).

Ask: does the effect for former colonies tell us the effect of a reform in, say, Argentina today? Come back to this on the policy slide.

## More data do not fix a biased regression

[With enough countries, the simple regression will find the true effect.]

[More data make it more precise around the *wrong* number. With 200,000 islands it still finds [0.67], and the true effect is 1. Only a better design removes the bias, such as a valid instrument.]

Point back to the simulation: the OLS histograms were the narrow ones. With 200,000 islands (Section G.3.4), OLS lands on 0.67 with tiny noise, a third below the truth, while IV lands on 1.00.

# The test of history, and its limits

[Act III]

## A real instrument: where settlers died, they did not stay

$$\begin{aligned}
&\text{deaths of settlers} \;\Rightarrow\; \text{settlements} \;\Rightarrow\; \text{early rules}\\
&\qquad\Rightarrow\; \text{rules of today} \;\Rightarrow\; \text{income of today}
\end{aligned}$$

- Many deaths from malaria and yellow fever: **extractive** states, built to ship gold, rubber, or slaves.
- Few deaths, as in Australia: settlers stayed, and demanded the rights that they had at home.
- The early rules survived independence.

[This is the argument of Acemoglu, Johnson, and Robinson (2001), or AJR.]

This is the island story with real history. Each arrow is a claim. The first stage looks at the first links of the chain, and the reduced form at the whole chain.

The data: settler mortality is AJR's compilation of the death rates of soldiers, bishops and sailors stationed in the colonies, mostly in the 17th to 19th centuries, in annual deaths per 1,000.

## Settler mortality ranges from 8.55 to 2,940 deaths per 1,000 a year

- [64] former colonies
- [8.55] deaths for 1,000 settlers a year in Australia and New Zealand, and [2,940] in Mali
- More than 1,000 means that each soldier had to be replaced more than once a year.
- Income in 1995: from 450 dollars a person (Ethiopia) to 27,000 (United States)

[Look at your data. A number such as 2,940 comes from a small camp in a few bad years.]

From the summary table of Section G.5. The regressions use the log of mortality, logem4, which keeps the extreme values from dominating.

Keep the warning in mind: the reliability of these numbers is the subject of the Albouy debate at the end of the act.

## Settlers of the past, rules of today

[Notebook question 6 · 4 minutes]

[Settlers died at very different rates in the colonies. We compare these deaths with the safety of property from 1985 to 1995.]

1. **Predict.** The story says: more deaths then, less safe property today. Inside sub-Saharan Africa alone, is this line steeper, the same, or flat?
2. **Test.** Run the first cell for all 64 former colonies, and then the second one.
3. **Explain.** Which countries give the first line its slope? What do you lose when you look at one region?

[**Finished early?** Write **"Latin America and Caribbean"** in the second cell. Is there a clear line?]

The story tells the sign of the first line. The prediction is about the second one. The horizontal axis is a ratio scale: each step multiplies the deaths. The interval in the text says how sure we can be. If it includes zero, the data show no clear slope.

The next slides give the answer. Collect predictions first.

## Where settlers died, property is less secure today

[Data: Acemoglu, Johnson and Robinson (2001), replication files (Table 4). Chart inspired by Figure 3 in AJR (2001).]

How to read it: each dot is one of the 64 former colonies. The horizontal axis is settler mortality on a ratio scale (so the line is straight in log mortality); the vertical axis is the protection index. The title gives the slope, the first-stage F statistic and the IV estimate for the group shown.

Live: click the buttons. Without the neo-Europes the slope falls to −0.39 and F to 7.1. Without Africa it doubles to −1.21 and F rises to 38. Hover over Gambia, well above the line.

Before you click, ask: which countries sit at the two ends? At the top left: the United States, Canada, Australia and New Zealand, which AJR call neo-Europes. At the bottom right: Mali, Nigeria and Sierra Leone.

## Across all colonies the link is clear, but four countries carry much of it

- One more log point of deaths (2.7 times as many): [0.61] points less protection
- The deaths explain about a quarter of the differences ($R^2 = 0.27$).
- Without the United States, Canada, Australia, and New Zealand: only 0.39
- The Gambia: 1,470 deaths, but 8.27 points, far above the line. A tendency is not a law.

[Relevance holds. Always ask how much a result depends on a few countries.]

The first line falls, as the story says: property is less safe where more settlers died.

The notebook says it for twice as many deaths: 0.42 points less. This is the same slope, because 0.61 × ln 2 = 0.42.

The neo-Europes are the United States, Canada, Australia and New Zealand. They have very low mortality and the safest property, so they hold the top left of the line. Hong Kong and South Africa have low mortality too, with fewer points: 8.1 and 6.9. A good habit for students: always see how much a result depends on its most extreme observations.

The F statistic of the first stage is 16.8 for all 64, about 7 without the four neo-Europes, and 38 without Africa. The Gambia is 3.4 points above the line, the largest distance of all.

## Inside sub-Saharan Africa the line is flat

| Twice as many deaths go with | Points of protection | 95% interval |
|:------------------------------------------|:-------------:|:---------------:|
| All 64 former colonies | [−0.42] | −0.64 to −0.20 |
| 25 in sub-Saharan Africa | [+0.01] | −0.41 to +0.43 |
| 24 in Latin America and the Caribbean | −0.10 | −1.3 to +1.1 |

[Much of the slope comes from comparing regions. If regions differ in other things too, exclusion is in danger.]

Now the predictions of the room. Many students expect the same line in a smaller cloud.

Read the intervals too. Both include zero, so the data of one region show no clear slope. They are also wide, so they do not prove that the link is absent. Inside one region the deaths differ less, the numbers are few, and many are borrowed from neighbors (Albouy 2012, later in this act).

What we lose inside a region is the comparison of healthy places, where settlers stayed, with deadly ones. This comparison is the idea of AJR. But it is also a comparison of regions that differ in climate, diseases, and history. If one of these has its own path to income, exclusion fails.

AJR answer this doubt with controls for latitude and the continents. The table with the controls, a few slides later, shows what happens.

The group for Africa has two countries with data that are not in the 64: Liberia and Guinea-Bissau.

## From old deaths to incomes of today

[Notebook question 7 · 4 minutes]

[One more log point of deaths (2.7 times as many) goes with 0.61 points less protection. The simple regression says: one point is worth 0.52 in log income.]

1. **Predict.** If both numbers are right, by how much is log income lower: 0.3, 0.6, or 0.9?
2. **Test.** Run the cell. The percent in the first sentence is the slope in logs. Divide it by 0.61.
3. **Explain.** Compare your ratio with 0.52. Which mistake could explain the difference?

[**Finished early?** Write **country="Ethiopia"** between the first brackets. How far from the line is it?]

The prediction is one multiplication: 0.61 times 0.52. With two ratio scales, "1 percent more deaths goes with x percent less income" is the slope of log income on log mortality.

The next slides give the answer. Collect predictions first.

## Where settlers died, people are poorer today

[Data: Acemoglu, Johnson and Robinson (2001), replication files (Table 4). Chart inspired by Figure 1 in AJR (2001).]

This live figure is for home. The class has just seen the same countries in its notebook.

How to read it: the same 64 countries; settler mortality on a ratio scale against log GDP per person in 1995. The title divides the reduced-form slope by the first-stage slope: that is the IV estimate.

Live: click the same buttons as before and watch the ratio change: 0.94 for all 64, 1.28 without the neo-Europes, 0.58 without Africa, 0.95 without the Americas, 1.01 without Asia.

## The ratio of the two slopes is 0.94, almost twice the simple regression

$$\widehat{b}_{IV} = \frac{\widehat{\rho}}{\widehat{\pi}} = \frac{-0.573}{-0.607} = 0.94$$

- With 0.52 for each point, log income should fall by $0.61 \times 0.52 \approx 0.32$. It falls by [0.57].
- One more point multiplies income by $e^{0.94} \approx 2.6$, and not by 1.7.
- The 95 percent interval goes from 0.60 to 1.29.

[This is the estimate of AJR. It is the effect of institutions only if exclusion holds.]

Start with the predictions of the room: 0.32 is what the simple regression says, and 0.57 is what the data say.

Students who divide 0.57 by 0.61 find 0.93. With three decimals, 0.573 and 0.607, it is 0.944.

Which mistake could explain a simple regression that is too small? Errors in the score, as in question 4. An omitted factor and reverse causality would make it too large. A few slides later we come back to this.

The estimate moves with the sample: 0.58 without Africa, and 1.28 without the four neo-Europes. It is positive and large in every group.

Across the whole range of deaths, almost 6 log points, the line predicts an income gap of about 3.3 log points, a factor of almost 30.

The fast student finds Ethiopia: 26 deaths, and 450 dollars. The line says 7,071 dollars. Few settlers died there by this measure, and it was the poorest of the 64.

## Two-stage least squares gives 0.94, with a confidence interval of 0.60 to 1.29

| Method | Estimate | Std. error | Note |
|------------------------------|:---:|:---:|----------------------------------------------|
| Two stages by hand | 0.944 | 0.120 | wrong standard error |
| pyfixest | [0.944] | 0.179 | robust (HC1) |
| linearmodels | [0.944] | 0.176 | robust; 95% CI [0.60 to 1.29] |
| OLS, same 64 countries | 0.522 | 0.050 | outside the IV interval |

[IV is about 80 percent larger than OLS.]

This slide is for home. It is column 1 of Table 4 in AJR, computed three ways in Section G.8.

The by-hand standard error is wrong because the second stage treats the fitted values as data and forgets they were estimated. The two libraries agree on the estimate to every decimal and differ slightly on the standard error because of different small-sample corrections. Lesson: always say which standard errors you report.

0.944 / 0.522 ≈ 1.8.

## Is the instrument strong enough?

### The test
The $F$ statistic of the first stage: did the deaths change the rules at all?

- $F =$ [16.8]

### The rule of thumb
- $F$ above [10] (Staiger and Stock 1997)
- Stricter: 16.38 (Stock and Yogo 2005)

[Strong enough, but not by a wide margin.]

The F statistic tests that the slope of the first stage is zero. A small F means a ratio with a very small number below, which can be anything: the weak instrument of question 5.

The robust F is 16.85, the effective F of Olea and Pflueger (2013) is 16.32, and the R² of the first stage is 0.27.

The Stock–Yogo threshold of 16.38 is for an instrument whose IV tests are at most a little distorted. AJR's F sits right at it. With controls that are related to mortality, F falls, as the table with the controls shows.

## The Wu–Hausman test says OLS is not enough

$$\text{Wu–Hausman statistic} = 24.22, \qquad p = 0.000007$$

- The question: is the gap between OLS (0.52) and IV (0.94) too large to be chance?
- The answer: yes. If the instrument is valid, the rules are endogenous, and OLS is wrong.
- The test compares OLS with IV. It does not compare IV with the truth.

If institutions were not endogenous, OLS and IV would estimate the same thing, and OLS, being more precise, would be better. The test rejects that.

The third bullet is the most important: a Wu–Hausman rejection says nothing about exclusion.

## A strong first stage does not make an instrument valid

[The first stage is strong, so the data confirm that the deaths of settlers are a good instrument.]

[A strong first stage shows relevance. No test with one instrument can show exclusion: that the deaths have no other path to income is an argument about history and health.]

The Wu–Hausman test does not help here. It compares OLS with IV, and it assumes that the instrument is valid.

With more instruments than endogenous variables, an overidentification test (Hansen J) checks whether the instruments agree. AJR do this in their Table 8 (see Go further in the appendix). But agreeing witnesses can share the same mistake.

## Do latitude and the continents explain the result away?

[AJR add controls that might drive both mortality and income: distance from the equator, and dummies for Africa, Asia and other continents.]

[What happens to the IV estimate when the controls are added? And to its confidence interval?]

This slide and the live figure are for home. Students tend to expect the estimate to fall, as OLS did in Table 2. Ask them also to think about the interval: the controls are related to mortality.

## The IV estimate survives the controls, but the instrument weakens

[Data: Acemoglu, Johnson and Robinson (2001), replication files (Table 4). Chart inspired by Table 4 in AJR (2001) and the tutorial *Do Institutions Cause Prosperity?* (Mendez 2026).]

How to read it: one row per set of controls; OLS in rust and IV in blue, with 95% confidence intervals. The chosen row is in full color, the others faded. The title gives both estimates and the first-stage F.

Live: click the four buttons, None, Latitude, Continents, Latitude and continents. Watch the blue interval widen and F fall.

## With controls for geography the estimate stays near 1, but the instrument becomes weak

| Also in the regression | OLS | IV | 95% interval of IV | $F$ |
|:------------------------------|:---:|:---:|:---:|:---:|
| Nothing | 0.52 | [0.94] | 0.60 to 1.29 | [16.8] |
| Latitude | 0.47 | 1.00 | 0.52 to 1.47 | 10.0 |
| Continents | 0.42 | 0.98 | 0.33 to 1.63 | 5.5 |
| Latitude and continents | 0.40 | 1.11 | 0.12 to 2.09 | [3.3] |

[With all controls, read the wide interval, and not the single number.]

The question: do distance from the equator and the continents drive both the deaths and income? The IV estimate barely moves, but the interval widens a lot. This is question 6 again: when we compare countries of one continent, the deaths say less about the rules. Latitude and the continents are related to mortality, so they absorb part of what the instrument does.

OLS stays precise in every row. Precision is not the same as being right.

## Why is the estimate with the instrument larger?

- **Errors in the score.** A rating is a noisy measure of older and broader rules, so OLS is too flat. AJR explain it like this.
- **A local effect.** The rules may matter more for the colonies that the instrument compares.
- **Or exclusion fails.** If the fevers also lower income today, the ratio is too large.

[A larger number is not a better number. The first two reasons are good news for AJR, and the third one is not.]

Two biases push OLS up: omitted variables and reverse causality. One pulls it down: errors in the score. If the instrument is valid, the data say that the pull down is stronger.

The third point is the check question of Section G.3.3: old fevers that still make people sick would count as an effect of the rules.

Ask: which explanation would you test first, and how? (A better measure of institutions; heterogeneous effects by region.)

## Exclusion is the weak point: disease and human capital

### Disease
- Malaria killed settlers. It still makes workers sick today.
- With controls for health, AJR find a smaller effect: about [0.55 to 0.7].
- But good rules may also improve health.

### Human capital
- Settlers brought skills and schools, and not only rules (Glaeser and coauthors 2004).
- Then the deaths reach income through schooling too.

[In both cases the instrument mixes the effect of the rules with another one.]

The disease controls are AJR's Table 7. Controlling for today's health is a "bad control" problem: if institutions improve health, holding health constant hides part of their effect.

The Glaeser, La Porta, Lopez-de-Silanes and Shleifer (2004) argument is that human capital is the more basic cause, and that institutions follow growth. Present it as an open debate.

## The mortality data are old, and many numbers are borrowed

- Albouy (2012): [36 of the 64] countries have the number of another country, often a neighbor.
- The numbers mix soldiers in barracks, soldiers at war, laborers, and bishops.
- With his corrections, the first stage is weaker, and the estimate is fragile.
- AJR (2012) reply: with deaths limited to 250, the result stays.

[An instrument is only as good as its data.]

Albouy, "The Colonial Origins of Comparative Development: An Empirical Investigation: Comment", AER 2012; AJR's reply in the same issue. Both papers are in the Sources.

A data lesson for every policy student: check where every number in a key variable comes from before building on it.

## Can a country raise its income by importing better institutions?

[Should aid depend on reforms of courts and property rights?]

### What the estimate says
- *If* the instrument is valid, rules that history made have a large effect on income.
- It is an effect over centuries.

### What it does not say
- How to raise the score of a country
- How fast income would follow
- Whether rules from outside work

The question is one that a development agency could ask.

The IV estimate is a local effect of institutions that were set long ago. It does not identify the effect of a particular reform. Reforms can fail, and formal rules can differ from how power is actually used.

Ask the MPP students: what would a credible evaluation of an institutional reform look like?

## Institutions, geography, or both?

[A finance ministry must choose between spending on courts and governance or on disease control and infrastructure. Which matters more for income?]

### "Institutions rule"
- Rodrik, Subramanian and Trebbi (2004): with an instrument for institutions, geography and trade add little directly
- Consistent with AJR

### "Institutions are not all"
- Sachs (2003): malaria risk and geography lower income directly, beyond institutions
- Consistent with the disease doubt about exclusion

Present this as a contested question. Both camps use instrumental variables on cross-country data; they differ on what they instrument, which controls they include, and what they believe about exclusion.

The honest summary for a ministry: the evidence that institutions matter a great deal is strong; the evidence that geography and health have no direct effect is not.

## Maybe settlers brought themselves, not their institutions

[A skeptic says: "Where Europeans settled, they brought their schooling, their skills, and their health. The deaths predict income because they predict who lived there, and not which rules they wrote."]

[Reply: One instrument cannot settle this. With a control for the share of Europeans in 1900, the estimate is almost the same (0.99), but $F$ falls to about 5. So the test is weak, and the debate is still open.]

Use this to build ethos: the key identifying assumption is strong, and the evidence for it is indirect.

The 0.99 and F ≈ 5 come from "Your turn" under Fig. 5 of the book (control for euro1900). Controlling for a link of the chain takes away the variation the instrument works with.

Glaeser and coauthors (2004) make the argument in full.

## Institutions are a candidate answer to the TFP puzzle

- Chapter 4 and Appendix D: most income gaps come from **TFP**
- The model of this appendix: institutions raise TFP and investment
- AJR: if the instrument is valid, the effect is large enough to explain much of the gaps between former colonies
- Hall and Jones (1999) reach a similar conclusion with a different instrument. They call it **social infrastructure**. (Jones is the author of our textbook.)

[Institutions look like a fundamental cause of why some countries use their capital and workers so much better.]

This ties the appendix back to the growth block of the book: accounting (Appendix D), convergence (Appendix E), the augmented Solow model (Appendix F), and now the deep causes.

## Two minutes about one former colony

[Notebook question 8 · to present after class · 3 minutes]

[Tell the story of one of the 64 former colonies, with one graph and one number.]

1. **Choose.** Take a country, and write what you expect: is its property safer than the line says, and is it richer than the line says?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and one thing about the country that the line does not know.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. All 64 former colonies of the sample work. For other countries, such as Japan, only the first cell works. Ask for careful words: "goes with", and not "causes".

This question has no answer in the slides. Every student brings a different one.

## Back to Chile and Nigeria: 12.5 times as rich

| Chile has 2.27 points more. How much higher is its income? | Factor |
|:----------------------------------------------------------------|:------:|
| the simple regression: 1.19 more in logs | [3.3] |
| the estimate with the instrument: 2.15 more in logs | [8.6] |
| the data: 2.52 more in logs | 12.5 |

- The first number is a correlation. Errors in the score can make it too small.
- The second one is an effect, *if* the deaths of settlers have no other path to income.
- In both cases, a part of the gap is left.

Return to the number of the first slide and to the explanations on the board. Ask one student to explain the table in three sentences, one for each act.

The arithmetic, with exact numbers: 0.5221 × 2.273 = 1.19 log points, a factor of 3.3. With the instrument, 0.9443 × 2.273 = 2.15 log points, a factor of 8.6. The gap in the data is 2.52 log points, a factor of 12.5. So the simple regression accounts for about half of the gap in logs, and the estimate with the instrument for 85 percent.

This is the example of AJR. It is a comparison on paper. It does not say that Nigeria would become 8.6 times as rich after a reform: the estimate is a local effect of rules that history made over centuries.

Ask: which number would you report to a minister, and with which warning?

## What to remember from this appendix

- In the growth models, log income is a straight line in institutions: $\ln y = \mu + \beta R + u$.
- The simple regression can miss $\beta$. An omitted factor and reverse causality make it too large, and errors in the score too small.
- An instrument gives $\beta$ as the ratio of two slopes, if it has no other path to income.
- With the deaths of settlers, AJR find [0.94], and not 0.52. The result rests on exclusion and on old data.

In the model, β = 3/2 φ + 1/2 ψ. With settler mortality, the F statistic of the first stage is about 17. If time is short, keep the third bullet: it is the tool students will use again.

##

Walk the three branches in one minute each: institutions and income (a steep correlation, not yet a cause); the model and the instrument (a line, three biases, relevance and exclusion, a ratio of two slopes); the answer of AJR and its limits (first stage −0.61 with F about 17, IV 0.94, a factor of 8.6 between Nigeria and Chile; exclusion, borrowed data, a local effect).

## Safe property looks like a fundamental cause of prosperity, if we accept the exclusion restriction and the old data

[Next: Appendix H, DSGE Modeling with Python]

The thesis of the appendix. The growth block ends here; Appendix H turns to the short run with dynamic stochastic general equilibrium models.

## Sources

- **Simulation.** The model of Appendix G (Section G.3): 1,000 archipelagos of 64 islands, true effect $\beta = 1$.
- **First slide, and data.** Acemoglu, Johnson and Robinson (2001), [replication files](https://economics.mit.edu/people/faculty/daron-acemoglu/data-archive) (Tables 1, 2 and 4), from the World Bank (GDP per person, PPP) and Political Risk Services (protection against expropriation); prepared file [`data/appG/ajr2001.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appG/ajr2001.csv). Charts inspired by Figures 1–3 and Table 4 of AJR (2001).
- **Studies.** Acemoglu, Johnson and Robinson (2001), *AER* 91(5); Acemoglu, Johnson and Robinson (2012), Reply, *AER* 102(6); Albouy (2012), Comment, *AER* 102(6); Glaeser, La Porta, Lopez-de-Silanes and Shleifer (2004), *Journal of Economic Growth* 9(3); Hall and Jones (1999), *QJE* 114(1); Imbens and Angrist (1994), *Econometrica* 62(2); North (1990), Cambridge University Press; Olea and Pflueger (2013), *JBES* 31(3); Rodrik, Subramanian and Trebbi (2004), *Journal of Economic Growth* 9(2); Sachs (2003), NBER Working Paper 9490; Staiger and Stock (1997), *Econometrica* 65(3); Stock and Yogo (2005), in Andrews and Stock (eds.), Cambridge University Press.
- **Tutorial.** Mendez, C. (2026). [Do Institutions Cause Prosperity? An IV Tutorial in Python](https://carlos-mendez.org/tutorials/python_iv/).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book appendix.** [Intermediate Macroeconomics: An Interactive Python Approach, Appendix G](https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.html)

## Three questions that the book answers

1. A factor weakens the rules, but raises income. Is the simple regression too large or too small now? (Section G.4, "Your turn" on Fig. 1)
2. The Gambia has much better rules than its history predicts. Which other countries do? (Section G.7, "Your turn" on Fig. 3)
3. Is the link as strong for output per worker as for income per person? (Section G.5, "Your turn" on Fig. 2)

[Read and run Appendix G online](https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.html). Each question has a hint.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
