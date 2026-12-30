# Lecture slides: G. Growth and Institutions

The deck: https://quarcs-lab.github.io/macro102-site/slides/appG/

## With Chile's institutions, Nigeria would be about nine times as rich

[×8.6]
[What AJR's estimate predicts for Nigeria's income if its protection of property rose to Chile's level]

[A simple regression predicts only ×3.3. Today: why the two numbers differ, and which one to believe.]

Open with the number. On the 0 to 10 scale of protection against expropriation, Nigeria scores 5.55 and Chile 7.82, a gap of 2.27 points. Acemoglu, Johnson and Robinson (2001), "AJR", estimate that one more point raises log income by 0.94, so the gap is worth 0.94 × 2.27 = 2.15 log points, a factor of e^2.15 ≈ 8.6. That is close to the actual gap between the two countries.

The simple regression of income on institutions gives a slope of 0.52, so it predicts only e^1.19 ≈ 3.3.

Ask the room: which number would you report to a minister? Keep the question open until Act III.

All numbers come from the Appendix G notebook (Section G.9, "What the coefficient means").

## Three questions for today

- Are countries with better institutions richer, and is that a cause or a correlation?
- How do institutions enter the growth models, and why can a simple regression get their effect wrong?
- What do AJR find with the history of colonial settlement, and how far can we trust it?

The three questions are the three acts of the mind map: institutions and income; the model and the instrument; AJR's answer and its limits.

This appendix closes the growth block of the book. Chapter 4 and Appendix D showed that most income gaps come from total factor productivity (TFP). Appendix F showed that saving and schooling explain much, but not all. Here we ask what lies behind TFP.

In the notebook the regressions take a few lines of pyfixest and linearmodels. In class we only use the charts.

# Institutions and income 

[Act I]

## Capital and schooling are proximate causes; institutions may be a fundamental one

### Proximate causes
- Capital per worker
- Schooling
- TFP: how well a country uses both
- *Measured* by the production model (Chapter 4, Appendix D)

### Fundamental causes
- Geography: climate, disease, soils
- Culture: values and beliefs
- **Institutions**: the rules of the game
- *Why* some countries invest, school and produce more

[Explaining TFP needs a cause behind the causes.]

Proximate causes only push the question back: why do some countries invest so little, school their children so little, and use what they have so badly? The fundamental causes are the answers.

Douglass North (1990) called institutions "the rules of the game in a society". Good economic institutions protect property, enforce contracts and give a broad part of the population the chance to invest. Bad ones let a small elite take what others produce.

Ask: which of the three fundamental causes can a government change? (Institutions, slowly; geography, not at all.)

## Two natural comparisons point to institutions

### North and South Korea
- Same history, culture and geography until 1945
- Different rules since then
- The night-time satellite photograph of Chapter 4

### Botswana
- Kept secure property and stable rules after independence
- Grew faster than almost any country for three decades
- Many of its neighbours stagnated

[Examples are vivid, but they are not proof.]

These two cases are the motivating examples of Section G.1. They suggest that institutions matter, but two cases could be special for many reasons. We need many countries and a way to tell cause from correlation.

Ask: what else differs between Botswana and its neighbours? (Diamonds, a small population, a stable ruling party.) This is exactly the omitted-variables problem of Act II.

## How much richer are countries with more secure property?

[Countries are rated from 0 (no protection) to 10 (full protection) against the risk that the government seizes private property.]

[A country scores one point higher on that scale. How much higher do you expect its income per person to be? 10 percent? 50? 100?]

The scale is "average protection against expropriation risk", 1985–1995, from Political Risk Services, a firm that rates countries for investors. It is AJR's measure of institutions.

Collect two or three guesses with numbers. Keep them for the interpretation slide.

## Countries with more secure property are much richer 

[Data: Acemoglu, Johnson and Robinson (2001), replication files (Table 2), from the World Bank and Political Risk Services. Chart inspired by Figure 2 in AJR (2001).]

How to read it: each dot is a country. The horizontal axis is the protection index, 1985–1995; the vertical axis is GDP per person in 1995 at purchasing power parity, on a ratio scale, so the straight line is a straight line in log income. Blue dots are the 64 former colonies of AJR's base sample; grey dots are the other countries.

Live: click the two buttons, All countries (111) and Base sample (64). The slope in the title barely moves. Hover over a few countries at both ends.

## One more point goes with about 65 percent more income

- All 111 countries: slope [0.53]; the 64 former colonies: [0.52]
- About half a log point: $e^{0.5} - 1 \approx$ [65%] more income per point of protection
- Countries scoring 9 or 10 are around [20 times] as rich as those near 4

[A steep and tight relation. But which way does the arrow point?]

Answer the prediction: about 65 percent per point. Most students guess too low.

The slope is in log points: one more point of the index goes with 0.52 more log income. Converting to percent with the rounded slope: e^0.5 − 1 ≈ 0.65 (with 0.52 exactly, 68 percent).

## The OLS slope is precise, and falls when geography is added

| OLS of log income on institutions | Slope | Std. error | Countries |
|------------------------------------------------------|:----------:|:----------:|:----------:|
| All countries | [0.53] | 0.03 | 111 |
| Base sample: 64 former colonies | [0.52] | 0.05 | 64 |
| + latitude | 0.46 | 0.05 | 111 |
| + latitude and continents | 0.39 | 0.05 | 111 |

[OLS says 40 to 70 percent more income per point. Is that the effect of institutions?]

These are the four columns of AJR's Table 2, reproduced in the notebook (Section G.6) with robust standard errors.

Two points. First, the standard errors are small: OLS is precise. Second, adding latitude and the continents lowers the slope to 0.39: part of the correlation came from geography, since the rich countries are farther from the equator and outside Africa.

e^0.39 − 1 ≈ 48% and e^0.53 − 1 ≈ 70%, hence "40 to 70 percent" in round numbers.

## A tight correlation is not a causal effect

[Rich countries have secure property, so secure property makes countries rich.]

[Rich countries can also afford honest courts, and a third factor, such as a healthy climate, can give a country both good institutions and high income. The correlation alone cannot tell which way the arrow points.]

This is the problem that the whole appendix solves. The next act makes the three reasons precise: omitted variables, reverse causality and measurement error.

Ask the MPP students for a policy example of the same problem: do countries with more police have more crime because police cause crime?

# The model and the instrument 

[Act II]

## An archipelago where some islands protect their builders

[Picture Islandia in an archipelago of island countries with the same boats and tools. On some islands, a boat a builder makes stays hers; on others, a chief can seize it.]

- Secure islands build more boats: institutions raise **investment**
- Secure islands also try new ways to fish: institutions raise **productivity**
- Each island also has its own soil, harbours, climate and luck

This is the Model overview of the appendix (Section G.3), in the book's Islandia style. The next slides turn the story into the production model of Chapter 4 and the Solow model of Chapter 5.

The "own soil, harbours, climate and luck" line is the error term: everything else that moves income. Keep it in mind; it is where the trouble starts.

## Institutions raise both productivity and the investment rate

$$y_i = \bar{A}_i\,k_i^{1/3} \qquad\Longrightarrow\qquad y_i^* = \bar{A}_i^{3/2}\left(\frac{\bar{s}_i}{\bar{d}}\right)^{1/2}$$

[Production per worker (Chapter 4) and the Solow steady state (Chapter 5)]

$$\ln \bar{A}_i = a_0 + \bar{\phi}\,R_i + \varepsilon_i^A \qquad\qquad \ln \bar{s}_i = s_0 + \bar{\psi}\,R_i + \varepsilon_i^s$$

[$R_i$: how secure property is, 0 to 10. The $\varepsilon$ terms: everything else that makes an island productive or thrifty.]

Assumption 1 is the Cobb–Douglas production function with a capital share of one third. Assumption 2 is Solow: capital settles where investment s y just covers depreciation d k, which gives the steady state on the right. With α = 1/3, the exponent α/(1−α) is 1/2 and 1/(1−α) is 3/2.

Assumption 3 is the new part: institutions enter both TFP and the investment rate, linearly in logs. φ̄ and ψ̄ are the two effects.

## The model gives a straight line between log income and institutions

$$\ln y_i^* = \tfrac{3}{2}\ln \bar{A}_i + \tfrac{1}{2}\ln \bar{s}_i - \tfrac{1}{2}\ln \bar{d}$$

$$\ln y_i = \mu + \beta R_i + u_i, \qquad \beta = \tfrac{3}{2}\bar{\phi} + \tfrac{1}{2}\bar{\psi}$$

$$\underset{\text{constant}}{\mu = \tfrac{3}{2}a_0 + \tfrac{1}{2}s_0 - \tfrac{1}{2}\ln\bar{d}} \qquad \underset{\text{everything else}}{u_i = \tfrac{3}{2}\varepsilon_i^A + \tfrac{1}{2}\varepsilon_i^s}$$

[The regression AJR estimate, and what its slope means.]

Step 1: take logs of the steady state (the log of a product is the sum of logs; the log of a power is the exponent times the log; Appendix C).

Step 2: substitute the two rules for ln A and ln s and collect terms: those that are the same on every island go into μ, those with R into β R, the rest into u.

Productivity gets the larger weight, 3/2, for the same reason as in Chapter 5: higher TFP raises output directly, and the extra output is partly invested, which raises capital and output again. A higher investment rate works only through capital, with diminishing returns.

## In Islandia's baseline, one point of institutions multiplies income by 2.7

### The baseline
- $\bar{\phi} = \bar{\psi} = 0.5$
- $\beta = 0.75 + 0.25 =$ [1]
- One more point: $e^{1} \approx$ [2.7] times as rich
- Two more points: $e^{2} \approx$ [7.4] times

### Check yourself
- Institutions raise productivity only: $\bar{\phi} = 0.5$, $\bar{\psi} = 0$. What is $\beta$?
- [$\beta = 1.5 \times 0.5 = 0.75$: still large, through TFP alone]

[A few points of institutions can explain income gaps as large as those we see.]

Write equation (1) for two islands and subtract: the constant cancels, and the income gap is β times the institutions gap plus the gap in u. So a 2-point gap is worth e^2 ≈ 7.4 on average, not exactly: the islands also differ in soil and luck.

The check question is from the "Check your understanding" box in Section G.3.1.

## The OLS slope finds β only if institutions are unrelated to everything else

$$\widehat{b}_{OLS} = \frac{\text{Cov}(\ln y, R)}{\text{Var}(R)} = \beta + \frac{\text{Cov}(R, u)}{\text{Var}(R)}$$

[A regressor that moves with the error term $u$ is **endogenous**. Then OLS is biased, by the second term.]

Derivation: put ln y = μ + βR + u into the covariance. Cov(μ, R) = 0, Cov(βR, R) = β Var(R), and the rest is Cov(u, R). Divide by Var(R).

Ask: in the Islandia story, what is in u? Soil, harbours, climate, luck. Is it plausible that none of them is related to the rules an island chose?

## Three reasons why OLS can miss, in opposite directions

| Problem | The story | Bias of OLS |
|--------------------------------|-------------------------------------------------------|:----------------------:|
| **Omitted variables** | a healthy climate raises income *and* lets good rules grow | [too large] |
| **Reverse causality** | rich islands can pay for honest judges | [too large] |
| **Measurement error** | we see an expert rating $\widetilde{R} = R + m$, not the true $R$ | [too small] |

[Which bias wins is an empirical question, with a surprising answer.]

The first two make Cov(R, u) positive: a lucky draw of u raises income, and through it (or alongside it) institutions.

The third is different: the index of expropriation risk is built from the judgment of experts, with an error m unrelated to everything else. Noise in the regressor flattens the line.

Hold back the answer: in AJR's data, OLS turns out to be too small, so measurement error must be the strongest of the three. We find this in Act III.

## Noise in the measure of institutions flattens the line

$$\widehat{b}_{OLS} = \beta\,\frac{\text{Var}(R)}{\text{Var}(R) + \text{Var}(m)}$$

- The fraction is below one: **attenuation bias**
- If the noise has half the variance of the true institutions: $1 \times \dfrac{1}{1 + 0.5} =$ [0.67], a third of the effect lost
- More countries do not help: the bias does not depend on the sample size

Derivation: regress ln y on the index R̃ = R + m. The numerator is Cov(ln y, R̃) = β Var(R), because m is unrelated to everything; the denominator is Var(R̃) = Var(R) + Var(m).

The third bullet is the second check question of Section G.3.2: more data make the OLS slope more precise, but precisely wrong. It settles on β plus the bias.

## Two conditions make a piece of history an instrument

[Long ago, deadly fevers on some islands killed most newcomers. Sailors set up trading posts with harsh rules there and left; on the healthy islands they settled and wrote rules that protected property. The rules outlived the sailors.]

### Relevance
The fevers $Z_i$ changed institutions:
$$R_i = \pi_0 + \pi Z_i + v_i, \quad \pi \neq 0$$
[Testable in the data]

### Exclusion
The old fevers have no other path to income today:
$$\text{Cov}(Z, u) = 0$$
[Not testable: an argument about history]

The first equation is the first stage, equation (5) of the appendix.

Exclusion is the hard part. It says the fevers that killed sailors long ago do not make today's islanders less productive, except through the rules they left behind. Keep a list on the board of everything that could break it; Act III comes back to it.

## The IV estimate is a ratio of two slopes

$$\ln y_i = (\mu + \beta\pi_0) + \beta\pi\,Z_i + (\beta v_i + u_i) \qquad\Longrightarrow\qquad \rho = \beta\pi$$

$$\widehat{b}_{IV} = \frac{\widehat{\rho}}{\widehat{\pi}} = \frac{\text{Cov}(\ln y, Z)}{\text{Cov}(\widetilde{R}, Z)}$$

- $\widehat{\pi}$: how much the fevers moved institutions (the **first stage**)
- $\widehat{\rho}$: how much they moved income (the **reduced form**)
- If the fevers reach income only through institutions, the ratio is $\beta$

Step 1: put the first stage into equation (1). Log income is a straight line in Z too, the reduced form, with slope ρ = βπ.

Step 2: divide. Each slope is a covariance with Z divided by Var(Z), which cancels.

Intuition for the room: it is a natural experiment. History "assigned" fevers to some islands. Compare the incomes of fever and healthy islands, and scale by how much their rules differ.

## Why measurement error does not fool IV, and why two stages give the same number

### Noise drops out
- $\widetilde{R} = R + m$ appears only in $\text{Cov}(\widetilde{R}, Z)$
- The noise $m$ is unrelated to the old fevers
- So $\text{Cov}(\widetilde{R}, Z) = \text{Cov}(R, Z)$: no flattening

### Two-stage least squares
1. Regress $\widetilde{R}$ on $Z$; keep the fitted $\widehat{R}$
2. Regress $\ln y$ on $\widehat{R}$
- The slope is again $\widehat{\rho}/\widehat{\pi}$

[IV uses only the part of institutions that the instrument created.]

The 2SLS step: Cov(ln y, R̂) = π̂ Cov(ln y, Z) and Var(R̂) = π̂² Var(Z), so the second-stage slope is ρ̂/π̂.

This is also why IV can be larger than OLS: IV is not flattened by the noise in the index.

One caution for later: computing the second stage by hand gives the right coefficient but the wrong standard error.

## In 1,000 simulated archipelagos, which estimate lands on the truth?

[We build 1,000 archipelagos of 64 islands with a true effect of $\beta = 1$, and run OLS and IV in each. Four scenarios: an omitted factor only, measurement error only, both, and a weak instrument.]

[For each scenario, guess where the OLS histogram is centered (above 1, at 1, below 1), and which histogram is wider.]

64 islands because AJR have 64 countries. With so few, every estimate also has sampling noise; the simulation shows bias and noise at once.

Let students fill a 4 × 2 table: scenario by method, centre and spread.

## OLS is precisely wrong; IV is noisily right 

[Simulation: 1,000 archipelagos of 64 islands with the model of Appendix G (`simulate_islands`), true effect $\beta = 1$.]

How to read it: two histograms of 1,000 estimates each, OLS in rust and IV in blue, with bars 0.05 wide. The dashed line is the true effect. The title gives the median of each histogram.

Live: click the four buttons in order. Omitted factor only: OLS shifts right. Measurement error only: OLS shifts left. Both: they partly cancel, OLS still below. Weak instrument: the IV histogram spreads out and many estimates fall off the chart.

In the notebook the widget has three sliders (omitted factor, measurement error, instrument strength).

## IV stays on 1 in every scenario, until the instrument is weak

| Scenario | OLS centre | IV centre |
|------------------------------------------|:---------------:|:---------------:|
| Omitted factor only | [1.20] | 1.00 |
| Measurement error only | [0.50] | 1.00 |
| Both (baseline) | [0.67] | 1.00 |
| Weak instrument | 0.61 | [0.84], 20% off the chart |

[A narrow histogram is not a correct one: OLS is precise, but precisely wrong.]

Answer the prediction. The OLS histograms are narrow in every scenario, but centred on the wrong number whenever there is a problem. The IV histograms are wider: IV pays for its honesty with sampling noise.

With instrument strength 0.15 instead of 0.6, the IV median slides toward OLS (0.84) and 20 percent of the IV estimates fall outside −1 to 3. A weak instrument gives no reliable answer in a sample of 64.

The baseline 0.67 is the number of the attenuation slide: in that design the measurement error outweighs the omitted factor.

## A weak instrument turns a small problem into a large error

$$\widehat{b}_{IV} = \beta + \frac{\text{Cov}(Z, u)}{\text{Cov}(R, Z)}$$

- If exclusion fails a little, the numerator is small but not zero
- If the instrument barely moves institutions, the denominator is small too
- A small number over a small number can be large: hence the **first-stage F** test in Act III

Put equation (1) into the numerator of the IV ratio. With perfect exclusion the second term is zero. With a slight violation, or plain bad luck in a sample of 64, the denominator decides how much damage it does.

Rule of thumb, used in Act III: a first-stage F statistic above 10 (Staiger and Stock 1997).

## IV estimates a local effect

- If institutions matter more in some countries than others, IV averages over the countries whose institutions the instrument **moved**
- Here: former colonies whose rules were set by how deadly they were for settlers
- A **local average treatment effect** (LATE; Imbens and Angrist 1994), not a statement about every country

[IV trades the many assumptions of OLS for one strong one: exclusion.]

This is the last idea of the model. Two reasons why IV and OLS can differ even with a valid instrument: measurement error (IV is not flattened) and locality (IV weights the countries the instrument moved).

Ask: does the effect for former colonies tell us the effect of a reform in, say, Argentina today? Come back to this on the policy slide.

## More data do not fix a biased regression

[With enough countries, OLS will find the true effect of institutions.]

[The bias of OLS does not depend on the number of countries. More data make OLS more precise around the wrong number; only a better design, such as a valid instrument, removes the bias.]

Point back to the simulation: the OLS histograms were the narrow ones. With 200,000 islands (the notebook's check), OLS lands on 0.67 with tiny noise, a third below the truth, while IV lands on 1.00.

# AJR's answer and its limits 

[Act III]

## AJR's instrument: where settlers died, they did not settle

$$\begin{aligned}
&\text{settler mortality} \;\Rightarrow\; \text{settlements} \;\Rightarrow\; \text{early institutions}\\
&\qquad\Rightarrow\; \text{current institutions} \;\Rightarrow\; \text{current income}
\end{aligned}$$

- High death rates from malaria and yellow fever: **extractive** states, built to ship gold, rubber or slaves
- Low death rates (North America, Australia, New Zealand): settlers who demanded the rights they had at home
- Early institutions persisted after independence

This is the island story with real history. The first stage tests the first links of the chain; the reduced form tests the whole chain.

The data: settler mortality is AJR's compilation of the death rates of soldiers, bishops and sailors stationed in the colonies, mostly in the 17th to 19th centuries, in annual deaths per 1,000.

## Settler mortality ranges from 8.55 to 2,940 deaths per 1,000 a year

- [64] former colonies in the base sample
- From [8.55] deaths per 1,000 a year (Australia and New Zealand) to [2,940] (Mali)
- Over 1,000: each soldier had to be replaced more than once a year, on average
- Income ranges from about 450 dollars a person (Ethiopia) to 27,000 (the United States): a factor of 60

[Look at your data: numbers like 2,940 come from small garrisons in a few bad years.]

From the notebook's summary table (Section G.5). The regressions use the log of mortality, logem4, which keeps the extreme values from dominating.

Keep the warning in mind: the reliability of these numbers is the subject of the Albouy debate at the end of the act.

## Did settler mortality shape institutions?

[The first stage asks: do former colonies where settlers died more have less secure property today, 1985–1995?]

[Guess the sign of the slope. Then guess which countries sit at the two ends of the cloud.]

Most students get the sign (negative). The ends are harder: at the top left, the neo-Europes (the United States, Canada, Australia, New Zealand); at the bottom right, West African countries.

## Where settlers died, property is less secure today 

[Data: Acemoglu, Johnson and Robinson (2001), replication files (Table 4). Chart inspired by Figure 3 in AJR (2001).]

How to read it: each dot is one of the 64 former colonies. The horizontal axis is settler mortality on a ratio scale (so the line is straight in log mortality); the vertical axis is the protection index. The title gives the slope, the first-stage F statistic and the IV estimate for the group shown.

Live: click the buttons. Without the neo-Europes the slope falls to −0.39 and F to 7.1. Without Africa it doubles to −1.21 and F rises to 38. Hover over Gambia, well above the line.

In the notebook the widget also highlights any country you pick.

## The first stage is strong, and leans on a few countries

- One more log point of mortality: [0.61] points less protection; mortality explains about a quarter of the differences ($R^2 = 0.27$)
- First-stage $F =$ [16.8]: relevance holds
- Without the four neo-Europes: slope −0.39, $F$ about [7]; without Africa: $F = 38$
- Gambia sits [3.4] points above the line: a tendency, not a law

[Relevance holds, but four countries carry much of it.]

Answer the prediction: negative, with the neo-Europes at the top left and Mali, Nigeria and Sierra Leone at the bottom right.

The neo-Europes are the United States, Canada, Australia and New Zealand. They have the lowest mortality and the best institutions, so they anchor the line. A good habit for students: always see how much a result depends on its most extreme observations.

Gambia: very high mortality but a score of 8.3, the largest first-stage residual.

## Did settler mortality shape income today?

[The reduced form asks: do former colonies where settlers died more have lower income in 1995?]

[The first-stage slope is −0.61. If the IV estimate is about 0.9, what reduced-form slope do you expect? Use $\rho = \beta\pi$.]

The arithmetic: 0.9 × −0.61 ≈ −0.55. Students who do it get very close.

## Where settlers died, people are poorer today 

[Data: Acemoglu, Johnson and Robinson (2001), replication files (Table 4). Chart inspired by Figure 1 in AJR (2001).]

How to read it: the same 64 countries; settler mortality on a ratio scale against log GDP per person in 1995. The title divides the reduced-form slope by the first-stage slope: that is the IV estimate.

Live: click the same buttons as before and watch the ratio change: 0.94 for all 64, 1.28 without the neo-Europes, 0.58 without Africa, 0.95 without the Americas, 1.01 without Asia.

## The ratio of the two slopes is AJR's estimate: 0.94

$$\widehat{b}_{IV} = \frac{\widehat{\rho}}{\widehat{\pi}} = \frac{-0.57}{-0.61} = 0.94$$

- Across the range of mortality, almost 6 log points, the line predicts an income gap of about 3.3 log points: a factor of almost [30]
- Dropping a continent moves the ratio between [0.58] (without Africa) and [1.28] (without the neo-Europes)
- Every group gives a positive and large effect

Answer the prediction: −0.57.

The subsample range is a fair warning: the point estimate moves with the sample, but its sign and order of magnitude do not.

## Two-stage least squares gives 0.94, with a confidence interval of 0.60 to 1.29

| Method | Estimate | Std. error | Note |
|------------------------------|:---:|:---:|----------------------------------------------|
| Two stages by hand | 0.944 | 0.120 | wrong standard error |
| pyfixest | [0.944] | 0.179 | robust (HC1) |
| linearmodels | [0.944] | 0.176 | robust; 95% CI [0.60 to 1.29] |
| OLS, same 64 countries | 0.522 | 0.050 | outside the IV interval |

[IV is about 80 percent larger than OLS.]

This is column 1 of AJR's Table 4, computed three ways in Section G.8.

The by-hand standard error is wrong because the second stage treats the fitted values as data and forgets they were estimated. The two libraries agree on the estimate to every decimal and differ slightly on the standard error because of different small-sample corrections. Lesson: always say which standard errors you report.

0.944 / 0.522 ≈ 1.8.

## Is the instrument strong enough?

### The tests
- First-stage $F$ (robust): [16.85]
- Effective $F$ (Olea and Pflueger 2013): [16.32]
- First-stage $R^2$: 0.27

### The thresholds
- Rule of thumb: $F > 10$ (Staiger and Stock 1997)
- Stricter: 16.38 (Stock and Yogo 2005)

[Strong enough, but not by a wide margin.]

The F statistic tests that the instrument's coefficient in the first stage is zero. It measures the denominator of the weak-instrument equation from Act II.

The Stock–Yogo threshold of 16.38 is for an instrument whose IV tests are at most a little distorted. AJR's F sits right at it. With controls related to mortality, F falls, as the next chart shows.

## The Wu–Hausman test says OLS is not enough

$$\text{Wu–Hausman statistic} = 24.22, \qquad p = 0.000007$$

- The question: is the gap between OLS (0.52) and IV (0.94) too large to be chance?
- The answer: yes. Institutions are endogenous, and IV is needed
- The test **assumes** the instrument is valid: it compares OLS with IV, not IV with the truth

If institutions were not endogenous, OLS and IV would estimate the same thing, and OLS, being more precise, would be better. The test rejects that.

The third bullet is the most important: a Wu–Hausman rejection says nothing about exclusion.

## A strong first stage does not make an instrument valid

[The first stage is strong and the Wu–Hausman test rejects OLS, so the data confirm that settler mortality is a good instrument.]

[The data can test relevance, and compare OLS with IV. They cannot test exclusion with one instrument: whether mortality has no other path to income is an argument about history and health.]

With more instruments than endogenous variables, an overidentification test (Hansen J) checks whether the instruments agree. AJR do this in their Table 8 (see Go further in the appendix). But agreeing witnesses can share the same mistake.

## Do latitude and the continents explain the result away?

[AJR add controls that might drive both mortality and income: distance from the equator, and dummies for Africa, Asia and other continents.]

[What happens to the IV estimate when the controls are added? And to its confidence interval?]

Students tend to expect the estimate to fall, as OLS did in Table 2. Ask them also to think about the interval: the controls are related to mortality.

## The IV estimate survives the controls, but the instrument weakens 

[Data: Acemoglu, Johnson and Robinson (2001), replication files (Table 4). Chart inspired by Table 4 in AJR (2001) and the tutorial *Do Institutions Cause Prosperity?* (Mendez 2026).]

How to read it: one row per set of controls; OLS in rust and IV in blue, with 95% confidence intervals. The chosen row is in full colour, the others faded. The title gives both estimates and the first-stage F.

Live: click the four buttons, None, Latitude, Continents, Latitude and continents. Watch the blue interval widen and F fall.

## IV stays near 1 while the first-stage F falls from 17 to 3

| Controls | OLS | IV | IV 95% interval | First-stage $F$ |
|------------------------------|:---:|:---:|:---:|:---:|
| None | 0.52 | [0.94] | 0.60 to 1.29 | [16.8] |
| Latitude | 0.47 | 1.00 | 0.52 to 1.47 | 10.0 |
| Continents | 0.42 | 0.98 | 0.33 to 1.63 | 5.5 |
| Latitude and continents | 0.40 | 1.11 | 0.12 to 2.09 | [3.3] |

[With all controls the instrument is weak: read the wide interval, not the point estimate.]

Answer the prediction: the IV estimate barely moves, but the interval widens a lot. Latitude and the continents are related to mortality, so they absorb part of what the instrument does.

OLS stays precise in every row. Precision is not the same as being right.

## What 0.94 means: Nigeria with Chile's institutions

### The arithmetic
- Nigeria [5.55], Chile [7.82]: a gap of 2.27 points
- IV: $0.94 \times 2.27 = 2.15$ log points, a factor of [8.6]
- OLS: $0.52 \times 2.27 = 1.19$, a factor of [3.3]

### The reading
- One more point: $e^{0.94} - 1 \approx 156$ percent more income
- The IV prediction is close to the actual gap between the two countries

[If AJR are right, institutions explain most of the gap between Nigeria and Chile.]

Back to the opening number. This is AJR's own example. The comparison is hypothetical: it assumes the effect for the former colonies applies to a change in Nigeria's institutions, which is the LATE caveat.

## Why is IV larger than OLS?

- **Measurement error** wins: the expropriation index is a noisy measure of broader, older institutions, so OLS is flattened (the "Measurement error only" scenario of the simulation)
- **A local effect**: IV is the effect for colonies whose institutions settler mortality shaped; it can be larger than an average over all countries
- Omitted variables and reverse causality push OLS up, so they must be weaker than the two above

[The surprise of the paper: the naive regression *understates* the effect of institutions.]

This resolves the puzzle from Act II: two biases push OLS up, one pulls it down, and the data say the downward pull is stronger.

Ask: which of the two explanations would you test first, and how? (A better measure of institutions; heterogeneous effects by region.)

## Exclusion is the weak point: disease and human capital

### Disease
- The malaria that killed settlers still makes workers sick today
- AJR control for malaria and life expectancy: the effect falls to about [0.6 to 0.7] but stays large
- But health is partly an *outcome* of institutions

### Human capital
- Settlers brought skills and schooling, not only rules (Glaeser and coauthors 2004)
- Then mortality reaches income through schooling too
- The IV estimate would mix the two effects

The disease controls are AJR's Table 7. Controlling for today's health is a "bad control" problem: if institutions improve health, holding health constant hides part of their effect.

The Glaeser, La Porta, Lopez-de-Silanes and Shleifer (2004) argument is that human capital is the more basic cause, and that institutions follow growth. Present it as an open debate.

## The mortality data are old, and many numbers are borrowed

- Albouy (2012): [36 of the 64] countries are assigned mortality rates from other countries, often neighbours
- Rates from very different groups are combined: soldiers in barracks and on campaign, labourers, bishops
- Correcting for this, the first stage weakens and the IV estimates become fragile
- AJR (2012) reply: limiting the outliers, such as capping mortality at 250, leaves the results intact

[An instrument is only as good as the data it is built from.]

Albouy, "The Colonial Origins of Comparative Development: An Empirical Investigation: Comment", AER 2012; AJR's reply in the same issue. Both papers are in the Sources.

A data lesson for every policy student: check where every number in a key variable comes from before building on it.

## Can a country raise its income by importing better institutions?

[A development agency asks: if AJR are right, should aid be tied to reforms of property rights and courts?]

### What the estimate says
- Institutions set by history have large effects on income
- The effect works through TFP and investment
- It is a long-run effect, over centuries

### What it does not say
- How to raise an expropriation score
- How fast income would respond
- Whether reforms imposed from outside work: they change rules in ways history did not

The IV estimate is a local effect of institutions that were set long ago. It does not identify the effect of a particular reform. Reforms can fail, and formal rules can differ from how power is actually used.

Ask the MPP students: what would a credible evaluation of an institutional reform look like?

## Institutions, geography, or both?

[A finance ministry must choose between spending on courts and governance or on disease control and infrastructure. Which matters more for income?]

### "Institutions rule"
- Rodrik, Subramanian and Trebbi (2004): once institutions are instrumented, geography and trade add little directly
- Consistent with AJR

### "Institutions don't rule"
- Sachs (2003): malaria risk and geography lower income directly, beyond institutions
- Consistent with the disease doubt about exclusion

Present this as a contested question. Both camps use instrumental variables on cross-country data; they differ on what they instrument, which controls they include, and what they believe about exclusion.

The honest summary for a ministry: the evidence that institutions matter a great deal is strong; the evidence that geography and health have no direct effect is not.

## Maybe settlers brought themselves, not their institutions

[A skeptic says: "Where Europeans settled, they brought their schooling, their skills and their health. Mortality predicts income because it predicts who lived there, not which rules they wrote."]

[Reply: A serious challenge, and one instrument cannot settle it. Controlling for the European share of the population in 1900 barely moves the estimate (0.99), but that share is also a link of their chain, so the instrument weakens: $F$ falls to about 5. The debate on human capital and institutions is still open.]

Use this to build ethos: the key identifying assumption is strong, and the evidence for it is indirect.

The 0.99 and F ≈ 5 come from the notebook's Your turn on Fig. 5 (control for euro1900). Controlling for a link of the chain takes away the variation the instrument works with.

Glaeser and coauthors (2004) make the argument in full.

## Institutions are a candidate answer to the TFP puzzle

- Chapter 4 and Appendix D: most income gaps come from **TFP**
- The model of this appendix: institutions raise TFP and investment
- AJR: the effect is large enough to explain much of the gaps across former colonies
- Hall and Jones (1999), with the author of our textbook, reach a similar conclusion with a different instrument: **social infrastructure**

[Institutions look like a fundamental cause of why some countries use their capital and workers so much better.]

This ties the appendix back to the growth block of the book: accounting (Appendix D), convergence (Appendix E), the augmented Solow model (Appendix F), and now the deep causes.

## What to remember from this appendix

- In the growth models, log income is a straight line in institutions: $\ln y = \mu + \beta R + u$, with $\beta = \tfrac{3}{2}\bar{\phi} + \tfrac{1}{2}\bar{\psi}$
- OLS can miss: omitted variables and reverse causality push it up, measurement error pulls it down
- An instrument that moves institutions and has no other path to income gives $\beta$ as the ratio of two slopes
- With settler mortality, AJR find [0.94], 80% above OLS, with a first-stage $F$ of about 17; the result rests on exclusion and old data

One takeaway per act, plus the caveat. If time is short, keep the third bullet: it is the tool students will use again.

## 

Walk the three branches in one minute each: institutions and income (a steep correlation, not yet a cause); the model and the instrument (a line, three biases, relevance and exclusion, a ratio of two slopes); AJR's answer and its limits (first stage −0.61 with F about 17, IV 0.94, Nigeria ×8.6; exclusion, borrowed data, a local effect).

## Secure property looks like a fundamental cause of prosperity, as long as one accepts the exclusion restriction and the old mortality data 

[Next: Appendix H, DSGE Modeling with Python]

The thesis of the appendix. The growth block ends here; Appendix H turns to the short run with dynamic stochastic general equilibrium models.

## Sources 

- **Simulation.** The model of Appendix G (Section G.3): 1,000 archipelagos of 64 islands, true effect $\beta = 1$.
- **Data.** Acemoglu, Johnson and Robinson (2001), [replication files](https://economics.mit.edu/people/faculty/daron-acemoglu/data-archive) (Tables 1, 2 and 4), from the World Bank (GDP per person, PPP) and Political Risk Services (protection against expropriation); prepared file [`data/appG/ajr2001.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appG/ajr2001.csv). Charts inspired by Figures 1–3 and Table 4 of AJR (2001).
- **Studies.** Acemoglu, Johnson and Robinson (2001), *AER* 91(5); Acemoglu, Johnson and Robinson (2012), Reply, *AER* 102(6); Albouy (2012), Comment, *AER* 102(6); Glaeser, La Porta, Lopez-de-Silanes and Shleifer (2004), *Journal of Economic Growth* 9(3); Hall and Jones (1999), *QJE* 114(1); Imbens and Angrist (1994), *Econometrica* 62(2); North (1990), Cambridge University Press; Olea and Pflueger (2013), *JBES* 31(3); Rodrik, Subramanian and Trebbi (2004), *Journal of Economic Growth* 9(2); Sachs (2003), NBER Working Paper 9490; Staiger and Stock (1997), *Econometrica* 65(3); Stock and Yogo (2005), in Andrews and Stock (eds.), Cambridge University Press.
- **Tutorial.** Mendez, C. (2026). [Do Institutions Cause Prosperity? An IV Tutorial in Python](https://carlos-mendez.org/tutorials/python_iv/).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book appendix.** [Intermediate Macroeconomics: An Interactive Data Science Approach, Appendix G](https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.html)
