# Lecture slides: F. Augmented Solow Growth Model

The deck: https://quarcs-lab.github.io/macro102-site/slides/appF/

## Tanzania and the United Kingdom invested the same share of GDP, and one of them was 19 times as rich

[× 19]
[Income for each person of working age in 1985: the United Kingdom, compared with Tanzania. Both countries invested 18 percent of GDP from 1960 to 1985]

[The same investment, and 19 times the income. What does a model of saving and machines leave out?]

Ask the room first: two countries invest the same share of their output for 25 years. How different can their incomes be at the end? Collect two or three numbers.

Then show the number. The data are the ones of the study of this appendix, Mankiw, Romer, and Weil (1992), in international dollars of 1985. Tanzania: investment 18.0 percent of GDP, and income 710 dollars. The United Kingdom: 18.4 percent, and 13,331 dollars. The ratio is 18.8.

Ask what else could differ: schools, population, institutions, history, technology. Leave the answers on the board. The class comes back to the two countries before the end.

## Three questions for today

- **The textbook model.** Do investment and population growth explain why some countries are rich?
- **Human capital.** What changes when schooling counts as a second kind of capital?
- **Convergence.** Do poor countries catch up, and do the answers hold with the data of today?

The three questions are the three acts of the mind map: the textbook model tested; the augmented model; convergence and today's data.

Students have seen the Solow model in Chapter 5. Here we confront it with data from 98 countries, as Mankiw, Romer, and Weil (MRW in these notes) did in 1992, and then repeat the test with the Penn World Table 11.0 for 1990–2023.

Appendix F of the book has the code of every regression and a widget for every chart. In class we only use the charts and the class notebook.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appF/appF-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appF/appF-class-notebook.ipynb", "sections": {"F.1": ["Why augment the Solow model?", "f.1-why-augment-the-solow-model"], "F.3": ["The data of Mankiw, Romer, and Weil", "f.3-the-data-of-mankiw-romer-and-weil"], "F.4": ["From the steady state to a regression", "f.4-the-textbook-solow-model-from-the-steady-state-to-a-regression"], "F.5": ["Testing the textbook model", "f.5-testing-the-textbook-model"], "F.6": ["Adding human capital", "f.6-the-augmented-solow-model-adding-human-capital"], "F.7": ["The steady state with human capital", "f.7-simulation-the-steady-state-with-human-capital"], "F.8": ["Testing the augmented model", "f.8-testing-the-augmented-model"], "F.9": ["The transition after a rise in investment", "f.9-simulation-the-transition-after-a-rise-in-investment"], "F.10": ["Convergence: the theory and its speed", "f.10-convergence-the-theory-and-its-speed"], "F.11": ["Convergence in the data", "f.11-convergence-in-mrws-data"], "F.12": ["Catch-up between two countries", "f.12-simulation-catch-up-between-two-countries"], "F.13": ["Do the results hold today?", "f.13-do-mrws-results-hold-today"], "F.14": ["Go further", "f.14-go-further"], "F.15": ["Concluding remarks", "f.15-concluding-remarks"]}};

# The textbook Solow model, tested

[Act I]

## In 1992, a study put the Solow model to the test in 98 countries

- **The study:** Mankiw, Romer, and Weil (1992), "MRW" from now on.
- **The outcome:** income for each person of working age in 1985. It goes from about 400 dollars to almost 20,000.
- **The causes in the model:** investment, from 4 to 37 percent of GDP, and population growth. Both are averages from 1960 to 1985.

[If the Solow model is right, investment and population growth say who is rich.]

The data come from an early version of the Penn World Table, and schooling comes from UNESCO. The dollars are international dollars of 1985: they buy the same everywhere.

MRW use three samples. The non-oil sample has 98 countries: it leaves out countries that live from oil. The intermediate sample has 75: it also leaves out very small countries and countries with poor data. The OECD sample has 22 rich countries.

Both axes of the next graph have a ratio scale. The slope of a line is then an elasticity: how many percent more income go with one percent more investment.

## Twice the investment

[Notebook question 1 · 3.5 minutes]

[From 1960 to 1985, some countries invested 10 percent of GDP, and others invested 20 percent. The graph has 98 countries.]

1. **Predict.** In 1985, how much richer were the countries with 20 percent, on average: 1.4, 2, or 3 times?
2. **Test.** Run the cell. Read the black line at 10 percent, and then at 20 percent.
3. **Explain.** Tanzania invested almost 20 percent. How far is it from the line? What could the line leave out?

[**Finished early?** Write **"Zambia"** in the place of Tanzania. Did its high investment help?]

Each step on both axes doubles the number, so the line is straight. Point at the marks for 10 and 20 percent. The text above the graph speaks of 1 percent more investment, which means 10.1 and not 11 percent of GDP.

The next slides give the answer. Collect predictions first.

## Twice the investment goes with about three times the income

| Sample | Countries | One percent more investment goes with | Twice the investment goes with |
|:----------------|:-------------:|:------------------------:|:----------------------:|
| Without oil countries | 98 | [1.57%] more income | × [3.0] |
| Better data | 75 | 1.54% | × 2.9 |
| OECD, rich countries | 22 | 0.53% | × 1.4 |

The number 1.57 is the slope of the line, an **elasticity**: $2^{1.57} \approx 3$. The OECD has a small slope, because rich countries invest similar shares.

[This is a correlation. The next step is to ask what the model says.]

Compare with the predictions of the room. In the graph, the line goes from about 1,500 dollars at 10 percent to about 4,500 dollars at 20 percent: three times. Tanzania invested 18 percent, and the line says 3,859 dollars. Its income was 710. Zambia, in the extra line of the question, invested 31.7 percent, and its income was 1,217 dollars.

Do not say yet what the model predicts: this is the next question.

Caveat: this is a correlation of one variable with income. Population growth is left out, and so is everything else that differs across countries. The regression that follows adds population growth, as the model says we should.

## Investment and income go together in every sample

[Data: Mankiw, Romer and Weil (1992), from the Penn World Table 4.0 (Summers and Heston 1988). Chart inspired by Fig. 5.3 in Jones (2024), *Macroeconomics*, 6th ed.]

How to read it: each dot is a country. The horizontal axis is the average investment share of GDP, 1960–1985; the vertical axis is GDP per working-age person in 1985. Both axes are on a ratio scale, so the slope of the dashed line is an elasticity. Colors mark regions.

For home: students have seen the graph of 98 countries in the notebook, and this figure has the same data. Live: click the three sample buttons, Non-oil (98 countries), Intermediate (75) and OECD (22). Watch the elasticity in the title. Hover over a few countries at both ends: Burkina Faso and Niger at the bottom left, the European and North American countries at the top right.

Point out that within the OECD the cloud is almost flat.

## The textbook model: new machines against everything that spreads them thin

$$y = k^{\alpha}, \quad \alpha = \tfrac{1}{3} \qquad\qquad \dot{k} = \underbrace{\bar{s}_K\,y}_{\text{investment}} - \underbrace{(\bar{n}+\bar{g}+\bar{d})\,k}_{\text{dilution}}$$

- $k$ and $y$: capital and output **per effective worker**, a worker times the level of technology. More workers and better technology spread the machines more thinly.
- $\dot{k}$: the change of $k$. $\bar{s}_K$ is the investment rate.
- $\bar{n}$, $\bar{g}$, $\bar{d}$: growth of the population, growth of technology, and depreciation.

[Steady state: investment just replaces what is diluted. Then $k$ and $y$ stay where they are.]

This is the Solow model of Chapter 5, with two additions: the population grows, and technology grows. An effective worker is a worker times the level of technology: k is K/(AL), and y is Y/(AL).

At the steady state, output per effective worker is constant, and output per worker grows at the rate of technology, 2 percent a year here.

Islandia, the imaginary country of the book, has n = 0.01, g = 0.02, and d = 0.03. MRW set g + d = 0.05 in every country. The exponent of one third is the share of capital in income (Chapter 4).

## Four times the investment in the model

[Notebook question 2 · 3 minutes]

[Islandia, the imaginary country of the book, has only machines: beta, the share of human capital, is 0. It raises its investment from 10 to 40 percent of output.]

1. **Predict.** In the long run, how much larger is output: 1.2, 2, or 4 times?
2. **Test.** Move the slider **s_K** from 0.10 to 0.40. Compare the two paths in year 150.
3. **Explain.** Investment is four times as large. Why is output not four times as large?

[**Finished early?** Now move **n** from 0.01 to 0.04: the population grows by 4 percent a year. What happens, and why?]

This is the Solow model of Chapter 5 with population growth and new technology. Tell students to leave beta at 0. Hint for a quiet room: what does the tenth machine add, compared with the first one?

The next slides give the answer. Collect predictions first.

## In the model, four times the investment only doubles income

$$y^* = \left(\frac{\bar{s}_K}{\bar{n}+\bar{g}+\bar{d}}\right)^{\frac{\alpha}{1-\alpha}} \qquad \text{with } \alpha = \tfrac{1}{3}: \quad \frac{\alpha}{1-\alpha} = \tfrac{1}{2}$$

| | In the model | On the line of the data |
|:-----------------------------|:---------------:|:--------------------:|
| Twice the investment | × 1.4 | × 3.0 |
| Four times the investment | × [2] | × [8.8] |

[Diminishing returns: each new machine adds less than the one before. The model has the right direction, and a much smaller size.]

Compare with the predictions of the room. In the notebook, output goes from 1.29 to 2.58, so it doubles: four to the power one half is two. The right column uses the slope of question 1: two and four to the power 1.57.

The formula comes from the steady state: s_K times k to the power α equals (n + g + d) k. Solve for k, and put it into y = k to the power α. Section F.4 has all steps.

The extra line of the question: with n = 0.04, output falls from 2.58 to 2.11. The sum n + g + d rises from 0.06 to 0.09, so output falls by the square root of 0.06/0.09. More people share the same investment.

## The model becomes a regression that we can test

$$\ln\frac{Y}{L} = a + \underbrace{\frac{\alpha}{1-\alpha}}_{0.5}\ln\bar{s}_K - \underbrace{\frac{\alpha}{1-\alpha}}_{0.5}\ln(\bar{n}+\bar{g}+\bar{d}) + \varepsilon$$

- This is the steady state in logs, for output per worker, $Y/L$.
- $a$ is the technology that all countries share. $\varepsilon$ is what is special about a country: institutions, geography, climate.
- Two predictions: the coefficients have **opposite signs**, and both have the **size 0.5**.

Take the formula of the last slide (the full derivation is in Section F.4 of the appendix). Taking logs and moving from effective workers to workers gives the regression.

The constant a holds ln A(0) and ḡt; the error ε is the country-specific part of A(0): institutions, geography, climate. The key assumption for OLS is that saving and population growth are unrelated to ε. MRW, like the Solow model, treat them as given from outside. Come back to this on the slide with the skeptic, near the end.

MRW set ḡ + d̄ = 0.05 in every country.

## The first test: the signs are right, and the sizes are far too large

| Coefficient on | The model says | 98 countries | 75 countries | OECD (22) |
|:---------------------------|:-----------:|:-----------:|:-----------:|:-----------:|
| investment, $\ln\bar{s}_K$ | 0.5 | [1.42] | 1.32 | 0.50 |
| dilution, $\ln(\bar{n}+\bar{g}+\bar{d})$ | −0.5 | [−1.99] | −2.02 | −0.74 |
| Part of the differences explained (adjusted $R^2$) | | [59%] | 59% | 1% |

[Two variables explain 59 percent of the differences in log income. But their coefficients are about three to four times too large.]

These are MRW's Table I, reproduced in the appendix from their own data. (MRW print −1.97 for the non-oil coefficient on ln(n+g+d); their rounded data give −1.99.)

Read the table in two steps: signs (right in all samples) and fit (59 percent in the two large samples, nothing in the OECD). A third step is not on the slide: the model says that the two coefficients add up to zero. The p-values of this test are 0.36, 0.26, and 0.81, so the data do not reject it, and we can impose it.

The OECD column is a lesson about variation: 22 rich countries differ little in saving and population growth, so the regression has little to work with.

## The estimates imply a capital share of 0.60, not one third

[0.60]
[The share of capital in income, $\alpha$, that the regression needs in 98 countries]

[In national accounts, capital earns about one third of income (Chapter 4). So the regression gives saving too much weight.]

With the restriction imposed, the coefficient c on ln s_K − ln(n+g+d) equals α/(1−α), so α = c/(1+c). The non-oil estimate c = 1.49 gives α = 0.60; the intermediate sample 0.59; the OECD 0.36, but imprecisely.

This is MRW's puzzle. Ask: what could make saving matter more than the capital share says? Let students guess: externalities, missing variables, endogeneity. MRW's answer is a missing kind of capital.

## A coefficient that is too large is a clue, not a refutation

[The coefficients are far too large, so the Solow model is wrong.]

[The signs and the fit are right. Suppose that countries with many machines also have many schools. Then a regression without schools gives the machines the credit for the schools. A second kind of capital is **missing**.]

Economists call this omitted-variable bias: if countries that invest in machines also invest in schooling, a regression without schooling credits the machines with the effect of the schools. The fix is not to discard the model but to add the missing variable, which is Act II.

Good question to ask: which way would the bias go if schooling were negatively related to saving? (Downward.)

# Adding human capital

[Act II]

## Schooling is a second kind of capital, built by giving up consumption

$$y = k^{\alpha}h^{\beta}, \qquad \alpha + \beta < 1$$
$$\dot{k} = \bar{s}_K\,y - (\bar{n}+\bar{g}+\bar{d})\,k \qquad\qquad \dot{h} = \bar{s}_H\,y - (\bar{n}+\bar{g}+\bar{d})\,h$$

- $h$ is **human capital**: the skills of the workers. $\beta$ (beta) is its share in income.
- $\bar{s}_H$ is the part of output that a country invests in skills.
- In the data: the share of the people of working age who are in secondary school.
- $\alpha + \beta < 1$: diminishing returns still hold, so there is still a steady state.

Human capital H is the stock of skills of the workforce. Like machines, it is built by investing a share s_H of output (schooling), and it depreciates and is diluted by population growth.

α + β < 1 means diminishing returns to all capital together, so there is still a steady state.

In levels, the production function is Y = K^α H^β (AL)^(1−α−β). Do not solve for the steady state yet: the formula comes after the question.

We measure s_H with MRW's SCHOOL: the share of the working-age population in secondary school. Ask the room what it misses: primary and university education, quality, learning on the job, health.

## Schools count as capital

[Notebook question 3 · 3.5 minutes]

[Without human capital, one percent more investment in machines raises output by 0.5 percent in the long run. Now output needs skills too, and a fixed part of output pays for schools.]

1. **Predict.** With beta = 0.3, what does one percent more investment in machines bring: 0.5, 0.7, or 0.9 percent?
2. **Test.** Move the slider **beta** from 0 to 0.3.
3. **Explain.** The country only bought machines. How did it get more skills?

[**Finished early?** Move **beta** to 0.39. Why does the effect grow so fast?]

The gray curve is the model without human capital, and the blue one is the model with it. Beta is the share of human capital in income. The answer is in the first sentence above the graph after the slider has moved.

The next slides give the answer. Collect predictions first.

## With human capital, one percent more investment brings 0.9 percent more output

| Share of human capital, $\beta$ | 0 | 0.1 | 0.2 | 0.3 | 1/3 |
|:-------------------------------------------|:------:|:------:|:------:|:------:|:------:|
| One percent more investment in machines brings | 0.50% | 0.59% | 0.71% | [0.91%] | 1.00% |

1. More machines raise output.
2. A fixed part of the extra output pays for more schools.
3. More skills raise output again.

[The country bought only machines, and it got skills too.]

Compare with the predictions of the room: 0.91, so almost twice the effect without human capital. The numbers are the first sentence above the graph of the notebook, for each value of beta. All of them have a share of machines of one third.

The extra line of the question: with beta = 0.39 the number is 1.2. The two shares together are 0.72. The closer their sum is to one, the weaker are diminishing returns to all capital, and the larger is the effect. The next slide shows where this comes from.

## Why investment counts twice, in five steps

| Step, with $D = \bar{n}+\bar{g}+\bar{d}$ | Reason |
|:-------------------------------------------------------|:-------------------------------------------|
| $k^* = \bar{s}_K\,y^*/D, \quad h^* = \bar{s}_H\,y^*/D$ | investment replaces what is diluted |
| $y^* = \left(\bar{s}_K\,y^*/D\right)^{\alpha}\left(\bar{s}_H\,y^*/D\right)^{\beta}$ | put both into $y = k^{\alpha}h^{\beta}$ |
| $(y^*)^{1-\alpha-\beta} = \left(\bar{s}_K/D\right)^{\alpha}\left(\bar{s}_H/D\right)^{\beta}$ | divide by $(y^*)^{\alpha+\beta}$ |
| $y^* = \left(\bar{s}_K/D\right)^{\frac{\alpha}{1-\alpha-\beta}}\left(\bar{s}_H/D\right)^{\frac{\beta}{1-\alpha-\beta}}$ | take the root |
| $y^* = (0.2/0.06) \times (0.1/0.06) = 5.56$ | $\alpha=\beta=\tfrac{1}{3}$: both exponents are 1 |

[The exponent of investment is 1 with human capital, and 0.5 without it.]

Write the first line on the board, and let students do the second one. The trick is in the third line: output stands on both sides, because output pays for both kinds of capital. When we collect it, the exponent 1 − α − β goes to the left.

Without human capital, β is 0, and the exponent of the investment rate is α/(1 − α) = 0.5. With α = β = 1/3, it is (1/3)/(1/3) = 1.

The last line has the numbers of Islandia: 20 percent in machines, 10 percent in schools, and 1 + 2 + 3 = 6 percent of dilution. The library gives the same 5.56. Section F.6 of the book has the longer way, with k and h one after the other.

## With human capital, saving and population growth matter more

| One percent more of | Textbook model | With human capital, $\alpha=\beta=1/3$ |
|:-----------------------------------------|:---------------:|:---------------------------:|
| investment in machines, $\bar{s}_K$ | +0.5% | [+1%] |
| investment in schools, $\bar{s}_H$ | no effect | [+1%] |
| dilution, $\bar{n}+\bar{g}+\bar{d}$ | −0.5% | [−2%] |

[In the long run, a fast-growing population dilutes both kinds of capital. So its effect is four times as large.]

The numbers are changes of output in the steady state. They are the exponents of the five steps, and the exponent of the dilution is the sum of the two others with a minus. The mechanism: with a fixed share of output going to schooling, a richer economy also invests more in skills. So a rise in s_K raises income twice: directly through machines, and indirectly through the extra human capital it pays for.

Population growth now dilutes both kinds of capital, so its effect is four times larger.

A second point: if s_H is correlated with s_K and n, the textbook regression credits their coefficients with part of the schooling effect. That is the story of the common mistake at the end of Act I.

## Human capital makes income more sensitive to investment

[Model: the textbook and augmented Solow models, with $\bar{s}_H = 0.10$, $\bar{n} = 0.01$, $\bar{g} = 0.02$, $\bar{d} = 0.03$. Adapted from the Solow model of Chapter 5 in Jones (2024), *Macroeconomics*, 6th ed.]

How to read it: both axes are on a ratio scale. The horizontal axis is the investment rate s_K; the vertical axis is steady-state income relative to its value at s_K = 0.20 (the white dot). On a ratio scale each line is straight and its slope is the elasticity.

Live: move the β slider from 0.33 down to 0. At β = 0 the two lines coincide. Then move it to 0.4: the augmented line gets steeper still. The title gives both elasticities.

## Twice the investment doubles income with human capital, and adds 41 percent without it

- With $\alpha = \beta = 0.33$ the elasticity is [0.97], and not [0.49]. From 20 to 40 percent of investment, income about [doubles].
- The larger $\beta$, the steeper the line. The strength of diminishing returns, $1-\alpha-\beta$, gets smaller.
- $\bar{s}_H$, $\bar{n}$, $\bar{g}$, and $\bar{d}$ move the level of income, and not the slope.

[Human capital makes saving matter twice as much.]

Income roughly doubles, against 41 percent more in the textbook model.

Connect to the data: MRW's textbook regression gave an elasticity of about 1.4. With α = 1/3, the augmented model gets there with β a little above 0.4, which students can check on the slider of the figure.

## In logs, the augmented model is a regression with three variables

$$\ln\frac{Y}{L} = a + \frac{\alpha}{1-\alpha-\beta}\ln\bar{s}_K + \frac{\beta}{1-\alpha-\beta}\ln\bar{s}_H - \frac{\alpha+\beta}{1-\alpha-\beta}\ln(\bar{n}+\bar{g}+\bar{d}) + \varepsilon$$

[The three coefficients add up to zero. This is the restriction that the regression can test.]

For home, or for a class with econometrics. The coefficients are the exponents of the steady state in five steps. As in Act I, a is common to all countries, and ε is what is special about each of them.

We measure s_H with SCHOOL of MRW: the share of the people of working age who are in secondary school.

## A better prediction for Tanzania?

[Notebook question 4 · 4 minutes]

[In 1985, income in Tanzania was 710 dollars. A regression with investment and population growth predicts 3,098 dollars. Only 0.5 percent of the people of working age were in secondary school.]

1. **Predict.** With schooling in the regression, what is the prediction: about 2,000, 1,300, or 750 dollars?
2. **Test.** Run the first cell, and then the second one. Compare the two predictions.
3. **Explain.** Do the other countries come closer to the line too? Do schools make a country rich, or is it the other way round?

[**Finished early?** Write **"Philippines"** in both cells. Does schooling help here?]

The horizontal axis has the true income, and the vertical axis has the prediction. The first cell repeats the number of the question. The dollars are the international dollars of 1985, for each person of working age.

The next slides give the answer. Collect predictions first.

## With schooling, the prediction for Tanzania falls from 3,098 to 744 dollars

| Income in 1985, in dollars | Tanzania | United Kingdom | Philippines |
|:--------------------------------------|:-------------:|:--------------:|:-------------:|
| In the data | [710] | 13,331 | 2,430 |
| Predicted without schooling | 3,098 | 7,074 | 2,309 |
| Predicted with schooling | [744] | 9,981 | 4,709 |

[Across 98 countries, the part that is explained rises from 60 to 79 percent. The predictions are better on average, and worse for some countries.]

Compare with the predictions of the room: 744 dollars, very near the true 710. Tanzania had investment, but almost nobody in secondary school: 0.5 percent of the people of working age, against 8.9 percent in the United Kingdom and 10.6 percent in the Philippines.

The Philippines is the extra line of the question. Many people were in school there, so the prediction almost doubles, and it is wrong: income was only half of it. Something else kept the country poor. The regression does not say what.

The two percentages above the graphs of the notebook, 60 and 79, are the usual R². The tables of the study have the adjusted R², 59 and 78 percent, which subtracts a little for each variable.

The second question of the task has no simple answer: rich countries can also afford more schools. The skeptic near the end of the class says so.

## The second test: both shares are near one third, and the fit is 78 percent

| | The model says | 98 countries | 75 countries | OECD (22) |
|:---------------------------|:-----------:|:-----------:|:-----------:|:-----------:|
| investment, $\ln\bar{s}_K$ | 1 | [0.70] | 0.70 | 0.28 |
| schooling, $\ln\bar{s}_H$ | 1 | [0.65] | 0.73 | 0.77 |
| dilution, $\ln(\bar{n}+\bar{g}+\bar{d})$ | −2 | −1.75 | −1.50 | −1.08 |
| Adjusted $R^2$ | | [78%] | 77% | 24% |
| Implied $\alpha$ and $\beta$ | 0.33, 0.33 | [0.31, 0.27] | 0.29, 0.30 | 0.14, 0.37 |

[With schooling, the estimates are close to a model with sensible shares.]

MRW's Table II, reproduced in the appendix. The first column of numbers has the exponents of the model with α = β = 1/3. The last row comes from the regression with the restriction. Three things:
1. Schooling enters with a large positive coefficient in every sample.
2. The coefficient on investment falls from 1.42 to 0.70 in the non-oil sample: part of what looked like the effect of machines was the effect of schooling.
3. The fit jumps from 0.59 to 0.78.

The restriction (the three coefficients add to zero) is not rejected: p-values 0.39, 0.88 and 0.97. With it imposed, α = c_K/(1+c_K+c_H) and β = c_H/(1+c_K+c_H).

The OECD estimates are imprecise: 22 similar countries cannot pin down two shares.

## Machines get a smaller coefficient, but they do not matter less

[With schooling in the regression, the coefficient of machines falls from 1.42 to 0.70. So human capital makes machines less important.]

[The first number was too large: it also had the effect of the schools. In the model, human capital makes investment **more** important: 1, and not 0.5. Now the model and the data are close.]

Two numbers move in opposite directions, and students mix them up. The estimate falls, because it no longer has the credit for the schools. The prediction of the model rises, because more output pays for more schools. They meet: 0.70 and 1, in place of 1.42 and 0.5.

## Predicted and actual income, textbook and augmented models

[Data: Mankiw, Romer and Weil (1992); unrestricted regressions of their Tables I and II. Chart inspired by Fig. 5.3 in Jones (2024), *Macroeconomics*, 6th ed.]

For home: the notebook has shown the same two clouds, with the axes the other way round. Which countries do you expect the models to miss? Countries with unusual institutions or histories, which sit in A(0).

How to read it: each dot is a country. The horizontal axis is the log income the model predicts, the vertical axis the actual log income in 1985. Dots on the dotted 45-degree line are predicted exactly. The panel titles give the adjusted R².

Live: switch between the samples. Hover over the dots far from the line in the augmented panel and ask what is special about them.

## The fit rises from 59 to 78 percent, most among the poorest countries

- In the 98 countries, the adjusted $R^2$ rises from [59] to [78] percent. The dots are closer to the line.
- The gain is largest at the bottom, where schooling is lowest.
- Some countries are still far from the line. They differ in what the model leaves out: $A(0)$, their technology and institutions.

[Saving, schooling, and population growth go with about four fifths of the differences in income.]

The phrase "almost a complete explanation" is MRW's spirit, but the remaining fifth matters: that is technology, institutions and history. Appendix D's development accounting comes back to it with a different method.

## Machines or schools?

[Notebook question 5 · 4 minutes]

[Islandia invests 20 percent of output in machines and 10 percent in schools. Now it can invest 5 more percent of output, in one of the two. Both have the same share in income.]

1. **Predict.** Which plan gives more output in the long run: machines, schools, or are they equal?
2. **Test.** Move **s_K** from 0.20 to 0.25. Move it back. Then move **s_H** from 0.10 to 0.15.
3. **Explain.** Compare output in year 150. Then read year 20: which part of the gain is there?

[**Finished early?** At which **s_K** do machines give as much as schools?]

Many students say that the plans are equal, because the two shares are equal. Ask them: 5 more percent of output, but how much is this compared with what the country does now?

The next slides give the answer. Collect predictions first.

## The same 5 percent of output does twice as much in schools

| | More machines | More schools |
|:----------------------------------|:-----------------:|:-----------------:|
| The rate goes from, to | 20% to 25% | 10% to 15% |
| So it rises by | 25% | [50%] |
| Output after 20 years (before: 5.56) | 6.01 | 6.44 |
| Output in the long run | 6.94 | [8.33] |

[The exponents are equal, so the *relative* rise decides. After 20 years, only a third of the gain is there.]

Compare with the predictions of the room. The country had fewer schools than machines, so 5 percent of output changes more there. The government pays now, and most of the gain comes much later. Both exponents are 1, so output rises in the long run by 25 percent with the machines and by 50 percent with the schools. A gain of 0.45 of 1.39, or of 0.88 of 2.78, is about a third.

In the notebook, year 150 shows 6.87 and 8.19: even then the country is not quite there. How long the way is, and why, is the topic of Act III.

The extra line of the question: 30 percent. The rate for machines must also rise by half.

This is the model, with equal shares and equal depreciation. The policy slide says what it leaves out.

## The move to a new steady state

[Model: the textbook and augmented Solow models from the baseline $\bar{s}_K = 0.20$, $\bar{s}_H = 0.10$, $\alpha = 1/3$. Adapted from Fig. 5.5 in Jones (2024), *Macroeconomics*, 6th ed.]

How to read it: years on the horizontal axis; on the vertical axis, income per worker above the path it would have followed without the change, in log points (100 × the log difference, close to percent for small gaps). Dotted lines mark the long-run gains.

Live: move the slider for the size of the rise. In the book the widget also switches the rise to the investment rate in schooling, s_H: then the textbook line stays flat, because the textbook model has no schooling.

## Twice the long-run gain, on a longer road

- The investment rate goes from 0.20 to 0.25. The long-run gain is [11] log points in the textbook model, and [22] with human capital.
- With human capital the way is much longer: skills keep rising as income rises.
- A rise in $\bar{s}_H$ does nothing in the textbook model, because it has no schools.

[With human capital, more investment pays more, but later.]

Log points are 100 times a difference in logs: 22 log points are a rise of 25 percent. The textbook economy is close to its new path after a few decades, the augmented one is still climbing after a century.

This slow transition is the same fact as the slow convergence of Act III: with α + β = 2/3, diminishing returns bite weakly.

## Does investing in schools pay off like investing in machines?

[A finance ministry can pay for more schools or for more public investment. Which one raises income more in the long run?]

### What the model predicts
- With equal shares, the plan with the larger *relative* rise wins.
- In Islandia, these are the schools.
- Both gains take decades.

### What it leaves out
- Quality: years in school are not skills.
- Delay: a pupil starts to work years later.
- Cause: do schools bring growth, or does growth pay for schools?

The model gives a clean answer only because it assumes the same share and depreciation for both kinds of capital. The policy debate is about the right-hand column.

Evidence: Hanushek and Woessmann (2012) find that test scores (cognitive skills) are much more strongly related to growth than years of schooling; the causal interpretation is debated. Bring this up as a contested question, not a settled fact.

Ask the MPP students: which column would a ministry of finance care most about, and how would they measure school quality?

# Convergence, and the data of today

[Act III]

## An economy closes a fixed share of its gap each year

$$\text{gap in year } t = e^{-\lambda t} \times \text{gap today} \qquad\qquad \text{half-life} = \frac{\ln 2}{\lambda} \approx \frac{0.69}{\lambda}$$

- The **gap** is the distance to the steady state of the country, in logs.
- $\lambda$ (lambda) is the **speed of convergence**: the share of the gap that closes each year.
- The **half-life** is the time until half of the gap is gone. With 4 percent a year, it is 17 years.

[Far from its steady state a country grows fast. Near it, growth fades.]

Until now we compared steady states. Now we ask how fast a country gets there. In symbols: ln y(t) − ln y* = e^(−λt) [ln y(0) − ln y*].

The idea comes from Chapter 5: the farther a country is below its steady state, the faster it grows. Here the idea becomes a number.

Do not say yet how λ depends on human capital: this is the next question. A note on the letters: Appendix E writes this speed as β, following Barro and Sala-i-Martin. Here β is the share of human capital, as in MRW, so the speed is λ.

## Half of the way

[Notebook question 6 · 3.5 minutes]

[Islandia starts at 80 percent of its steady state. Without human capital, half of the gap is gone after 17 years.]

1. **Predict.** With beta = 0.3, how many years does it take: about 10, about 17, or more than 30?
2. **Test.** Move the slider **beta** from 0 to 0.3.
3. **Explain.** Human capital makes the country richer in the end. Why does it take longer to get there?

[**Finished early?** Move **n** from 0.01 to 0.03. Why is the way shorter when the population grows faster?]

The vertical axis compares output with its steady state, so 1 is the end of the way. The dot on each curve is the half-life. The text above the graph of question 5 has already named a half-life. Ask a student who has seen it for the reason, and not for the number.

The next slides give the answer. Collect predictions first.

## Human capital halves the speed of convergence

$$\lambda = (\bar{n}+\bar{g}+\bar{d})\,(1-\alpha-\beta)$$

| Share of human capital, $\beta$ | 0 | 0.3 | 1/3 |
|:--------------------------------|:----------:|:----------:|:----------:|
| Speed $\lambda$, a year | 4% | 2.2% | [2%] |
| Half-life, years | 17 | [31.5] | 35 |

[More output pays for more schools, and more schools raise output. So growth fades more slowly, and the way is longer.]

Compare with the predictions of the room: 31.5 years with β = 0.3. The numbers have n + g + d = 0.06 and α = 1/3. The extra line of the question: with n = 0.03 the sum is 0.08, the speed is 2.9 percent, and the half-life is 23.6 years. Dilution pulls a country to its steady state faster, but this steady state is lower.

The speed of convergence is the share of the remaining log gap to the steady state that closes each year. The derivation (Section F.10) linearizes the two laws of motion around the steady state: the 2×2 system has two speeds, D and D(1−α−β) with D = n+g+d. The fast one closes gaps in the ratio of the two capitals; the slow one governs income.

The formula says 2 percent: keep this number for the data.

## The gap closes at 4 percent a year without schooling, and at 2 percent with it

[Model: the textbook and augmented Solow models with $\bar{g} + \bar{d} = 0.05$, starting at 80 percent of the steady state. Adapted from the transition dynamics of Chapter 5 in Jones (2024), *Macroeconomics*, 6th ed.]

How to read it: the vertical axis is the log gap between steady-state income and current income; it starts at 0.22 (80 percent of the steady state) and falls to zero. The dotted vertical lines mark the half-lives of the formula.

Live: move the β slider. At 0 the two lines coincide; at 0.4 the augmented economy is very slow.

## Half-lives of 17 and 34 years, as the formula says near the steady state

- With $\alpha = \beta = 0.33$: [17] years without human capital, and [34] with it. In the simulation, the gaps halve close to the dotted lines.
- The formula holds near the steady state. From a quarter of it, the half-lives are only [6] and [27] years.
- Faster population growth makes convergence *faster*: it pulls more strongly to the steady state.

[The data say about 2 percent a year: the number of the model with human capital.]

The readout says 17 and 34 years (it uses 0.33 rather than exactly 1/3, so 34 rather than 35).

The second bullet is a teaching point about approximations: far below the steady state the returns to capital are very high, and the economy grows faster than the straight line says. The speed λ describes the last part of the journey. Section F.10 of the book prints all four numbers.

## Did poor countries grow faster from 1960 to 1985?

[If the Solow model is right, should the poorest countries of 1960 have grown fastest?]

[Draw the cloud that you expect: growth from 1960 to 1985, against income in 1960. Does it go up, go down, or stay flat?]

Many students say "down": diminishing returns. Ask the follow-up: does the model say that all countries share one steady state?

## Growth against income in 1960, for all countries and for similar countries

[Data: Mankiw, Romer and Weil (1992). Chart inspired by Figure I of Mankiw, Romer and Weil (1992) and Fig. 5.9 in Jones (2024), *Macroeconomics*, 6th ed.]

Ask before you point at a panel: which one shows that poor countries grew faster? The word "controls" in the figure means that we compare countries with the same investment and population growth, and in panel C with the same schooling too.

How to read it: panel A is log growth 1960–1985 against log income in 1960, no controls. Panels B and C plot the same relation after removing the part of both variables that the controls explain: saving and population growth (B), and schooling too (C). By the Frisch–Waugh theorem, the slope in each panel is the coefficient on initial income in the multiple regression. Each variable's mean is added back, so the axes keep their units.

Live: switch between the samples. In the OECD all three panels slope down.

## No unconditional convergence, but clear conditional convergence

| 75 countries, 1960 to 1985: we compare | Slope of the line |
|:-----------------------------------------------------------------|:-------------------:|
| all countries | [0.00] |
| countries with the same investment and population growth | [−0.23] |
| countries with the same schooling too | [−0.37] |

A negative slope means that the poorer countries grew faster. Among all countries they did not: there is no **unconditional** convergence.

[**Conditional convergence:** countries converge, but each one to its own steady state.]

The table has the slopes of panels A, B, and C for the intermediate sample. The slope is the one of growth against income in 1960: the difference in log growth over 25 years for a difference of one in log income. In the OECD all three panels slope down: similar countries have similar steady states.

Panel A is flat: no unconditional convergence. Poor countries in 1960 were mostly poor because their steady states were low, so they had no reason to grow fast. Once we hold the steady state constant, the model's prediction appears.

Appendix E studies β- and σ-convergence on 84 countries up to 2019; this slide is the conditional version.

## In the data, 1.4 to 2.1 percent of the gap closes each year

| Speed $\lambda$, a year. We compare countries with the same | 98 countries | 75 countries | OECD (22) |
|:-------------------------------------------|:------------:|:------------:|:------------:|
| investment and population growth | 0.6% | 1.0% | 1.7% |
| investment, population growth, and schooling | 1.4% | 1.8% | 2.0% |
| the same, and the coefficients add up to zero, as in the model | [1.4%] | [1.9%] | [2.1%] |

[Close to the 2 percent of the model with human capital, and far from the 4 percent of the textbook model.]

MRW's Tables III to VI, reproduced. The coefficient b on log initial income equals −(1−e^{−λT}), so the speed is λ = −ln(1+b)/T, with T = 25 years. With two decimals the last row is 1.41, 1.86, and 2.06 percent.

Without controls, the slopes b are 0.094, −0.004, and −0.341. The non-oil slope is positive: the poorer countries grew a little slower, so the implied "speed" is negative, meaningless.

The restricted regressions also imply α of 0.38–0.48 and β of 0.23, a bit higher α than the levels regressions; MRW read the two sets of results as broadly consistent.

## A poor country that invests half as much

[Notebook question 7 · 4 minutes]

[The rich country has an output of 5.56, its steady state. A poor country starts at 0.79. It has the same technology, but it invests half as much, in machines and in schools.]

1. **Predict.** Where does its output end: near 5.56, 2.78, or 1.39?
2. **Test.** The cell has the rates of the rich country. Move **s_K** from 0.20 to 0.10, and **s_H** from 0.10 to 0.05.
3. **Explain.** Does it grow? What does it converge to?

[**Finished early?** Move **s_K** to 0.075 and **s_H** to 0.04. How much does it grow now?]

Let students say the end point first. Many say that a poor country grows fast, so it must catch up. The numbers are per effective worker: a country at its steady state still grows with technology, by 2 percent a year.

The next slides give the answer. Collect predictions first.

## Half of the investment leads to a quarter of the output

| The poor country starts at 0.79 | With the rates of the rich country | With half of them |
|:------------------------------------|:-------------------:|:-------------------:|
| Investment in machines, in schools | 20%, 10% | 10%, 5% |
| Output after 50 years | 3.30 | 1.15 |
| Output in the long run | 5.56 | [1.39] |
| Compared with the rich country | × 1 | × [1/4] |

Half in machines and half in schools: $\tfrac{1}{2} \times \tfrac{1}{2} = \tfrac{1}{4}$.

[The poor country grows, and it stays poor. It converges to its own steady state.]

Compare with the predictions of the room. Both exponents are 1, so we multiply: half of the machines and half of the schools give a quarter of the output. Many students choose 2.78, half of 5.56.

The numbers are output per effective worker. In the steady state both countries grow with technology, 2 percent a year, and the poor one stays at a quarter.

The extra line of the question: with 0.075 and 0.04 the steady state is 0.83. The country starts at 0.79, so it hardly grows beyond technology. A poor country does not grow fast because it is poor. It grows fast when it is far below its own steady state.

## Two countries, one technology, different steady states

[Model: the augmented Solow model with $\alpha = \beta = 1/3$, $\bar{n} = 0.01$, $\bar{g} = 0.02$, $\bar{d} = 0.03$ in both countries. Adapted from the transition dynamics of Chapter 5 in Jones (2024), *Macroeconomics*, 6th ed.]

For home: the same idea as in question 7, with growth of technology and with a start at a tenth of the rich country.

How to read it: income per worker, relative to the rich country in year 0, on a ratio scale. The rich country sits on its balanced growth path, growing at 2 percent. The poor country starts at 0.1. The dotted orange line is the poor country's own balanced growth path.

Live: move the slider for the poor country's investment rates (as a share of the rich country's). At 1.0 the paths converge; at 0.5 the poor country converges to a path a quarter as high; at 0.3 or below it grows slower than the rich country.

## Below about a third of the rich rates, a poor country falls behind

- **Same rates:** it grows by [6.9%] a year in the first 25 years, against 2.0% in the rich country. The gap closes.
- **Half of the rates:** its steady state is [one quarter] of the rich country. It grows fast at first, and then it stays below.
- **Below about [0.32] of the rates:** its path lies below its start. It grows more slowly than the rich country.

[Poverty lasts when the steady state is low, and not because convergence fails.]

The steady state of the poor country is the share squared times the rich one, because the elasticities to s_K and s_H add up to 2 with α = β = 1/3.

The threshold: with a starting income of 0.1, the poor country grows at the rich rate when its steady state equals its starting income, share² = 0.1, so share ≈ 0.32.

Link to panel A of the figure with growth from 1960 to 1985: countries that fell behind between 1960 and 1985 are what this model predicts for low steady states.

## Poor countries not catching up does not refute the Solow model

[Poor countries did not grow faster than rich ones. So the Solow model is wrong about convergence.]

[The model says that each country converges to **its own** steady state. Among countries with the same investment, schooling, and population growth, the poorer ones did grow faster. Between 1.4 and 2.1 percent of the gap closed each year.]

This is the most common mistake about convergence. Unconditional convergence needs the same steady state everywhere. In the OECD, where steady states are similar, we do see it.

## Have the data changed since 1992?

[MRW used an early version of the Penn World Table (PWT). Do the numbers of today tell the same story for the same countries and years?]

The appendix rebuilds MRW's variables from the Penn World Table 11.0 and the World Bank's WDI for 1960–1985 and 1990–2023. Before re-running the regressions, compare the data.

## The data of 1992 and of today for the same countries, 1960 to 1985

[Data: Mankiw, Romer and Weil (1992); Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015).]

How to read it: each dot is one of 95 countries. Left: the average investment share in MRW (horizontal) and in PWT 11.0 (vertical). Right: income in 1985, MRW (per working-age person, 1985 dollars) against PWT 11.0 (per person, 2021 dollars). Both on ratio scales.

Hover over the outliers in the left panel.

## Incomes agree; investment rates do not

- **Income in 1985:** the correlation of the logs is [0.93]. The order of the countries is almost the same.
- **Investment rates:** only [0.54]. PWT 11.0 uses the prices of each year, and MRW used constant prices.
- Machines are expensive in poor countries. So with the measure of today, many of them invested a larger share.

[A new version of the same data can change a regression.]

A data lesson for policy students: the same concept, "the investment rate", measured two ways, gives quite different numbers for poor countries. Results that depend on it can move with the data vintage.

Other differences in our rebuilt data: output and population growth are per person rather than per working-age person (a choice made for this appendix), and the WDI's secondary enrollment is missing before 1986 for most OECD members, so the 1960–1985 OECD regression with schooling is skipped.

## The estimates, then and now

[Data: Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015); World Bank WDI (`SE.SEC.ENRR`, `SP.POP.1564.TO`). Benchmark: MRW (1992), non-oil sample.]

The estimates of 1992 are repeated here with the Penn World Table 11.0 (PWT), the version of today. In class, show α first, and then the speed.

How to read it: bars are implied parameters by sample (MRW's non-oil, intermediate and OECD samples matched by country, plus a full sample of 123 economies in 1990–2023), for two measures of human capital: MRW's schooling recipe (teal) and PWT's hc index (orange). Panels: 1960–1985 and 1990–2023. The dotted line is MRW's own non-oil estimate.

Live: click the buttons for α, β, the speed of convergence and the fit.

## From 1990 to 2023, the answers hold, but they depend on the measure of schooling

- **Without schooling:** $\alpha$ is about [0.7] outside the OECD, and it was 0.6. The puzzle is still there.
- **With schooling:** $\beta$ is about [0.26], close to 0.27 in 1992. But $\alpha$ is [0.47], and it was 0.31. Fit: [72 to 77 percent].
- **Speed:** [1.3 to 2.0 percent] a year.
- **With an index of years in school:** $\beta$ is above 1. The model forbids this.

[The story holds, with a larger share for machines. The measure of schooling can change it.]

The numbers are for 1990 to 2023 and for samples outside the OECD; with both measures and both periods, the speed is 1.2 to 2.2 percent. With the measure of 1992, β is 0.25 to 0.27, and α is 0.46 to 0.47: this is above the share of capital in national accounts. The study of 1992 prints β = 0.28, and its rounded data give 0.27. The other measure is the hc index of the Penn World Table: its β is about 1.2 to 1.3 in these years, and up to 1.9 from 1960 to 1985. Its fit is 81 to 84 percent, but the share is impossible.

Within the OECD in 1990–2023, nothing fits (adjusted R² near zero or negative): rich countries have become too similar in saving, schooling and population growth.

The hc index puzzle: its log has a standard deviation of about 0.3 across countries, against 1.2 for log income, so the regression needs a coefficient of about 2.5 on it. That is the measurement problem that Klenow and Rodríguez-Clare (1997) raise in the opposite direction: the variable SCHOOL of MRW varies much more across countries than years of schooling do.

## To lift the path of a poor country, change its steady state

[A development bank asks: will poor countries catch up on their own if we just wait?]

### What the model predicts
- Only if their steady states are similar.
- More investment or more schooling lifts the path. So does slower population growth.
- About 2% of the gap closes a year: this takes decades.

### What it leaves out
- Technology, institutions, geography: the part that is not explained.
- Why saving and schooling differ at all.
- Ideas and long-run growth (Chapter 6).

The model's policy message: waiting is not enough when the steady state is low; the levers are investment, schooling and population growth, and their effects take decades.

The right column is where the debate is. Appendix D's development accounting finds that TFP carries most of today's income gaps; Klenow and Rodríguez-Clare (1997) make the same point against MRW. Present the size of the TFP share as contested.

## Saving and schooling may be high because countries are rich

[A skeptic says: "Rich countries save more and build more schools *because* they are rich. Good institutions raise both. The regressions show only a correlation."]

[Reply: this is the main limit of the study. It assumes that saving and population growth have nothing to do with the technology of a country. Islam (1995) gives each country its own level of technology. The result is faster convergence, and a smaller role for capital.]

Use this to build ethos: the key identifying assumption is strong, and we said so on the regression slide.

The signs and the orders of magnitude of the model still hold, but the exact shares are open.

Two directions of bias: reverse causality (income raises saving and schooling) and omitted variables (institutions raise both). Both push the coefficients up. Bernanke and Gürkaynak (2001) re-run MRW on later data: the levels results hold, but long-run growth rates are correlated with saving, which the exogenous-growth Solow model cannot explain.

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[Is one country as rich as its investment, its schooling, and its population growth say? Tell its story with one graph and one number.]

1. **Choose.** Take one country. How much of the income of the model does it have: almost all, half, or a quarter? Has it come closer to the United States since 1960?
2. **Look.** Write its name in the first line, and run the three cells. Divide the income in the data by the income in the model.
3. **Prepare.** Keep one graph. Write the fact, the number, and one thing that the model does not count and that could explain the difference.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The second graph takes the shares of the model, one third each, and the same technology everywhere. So almost every country is poorer than the model says, and a typical one has about a quarter of the predicted income. The regression of question 4 is different: there, about half of the countries are richer than predicted. The graph leaves out countries that live from oil, such as Ecuador, and Venezuela, because hyperinflation broke its price data. The third graph compares with the United States, so students cannot choose the United States. Afghanistan has no data.

This question has no answer in the slides. Every student brings a different one.

## Back to Tanzania and the United Kingdom

| The United Kingdom, compared with Tanzania, in 1985 | Income is |
|:-----------------------------------------------------------------|:---------------:|
| Predicted with investment and population growth | × 2.3 |
| Predicted with schooling too | × [13] |
| In the data | × [19] |

- **Act I:** investment was equal. Only population growth differed.
- **Act II:** 8.9 percent were in secondary school, against 0.5 percent.
- **Act III:** the gap was × 20 in 1960, and it hardly changed. Tanzania was near its own low steady state.

Return to the number of the first slide, and to the answers on the board. Ask one student to explain it with the three acts, in three sentences.

The predictions are the ones of question 4: 7,074 against 3,098 dollars, and 9,981 against 744 dollars. The data have 13,331 against 710 dollars. The working-age population grew by 2.9 percent a year in Tanzania, and by 0.3 percent in the United Kingdom.

Act III: in 1960, income was 383 dollars in Tanzania and 7,634 in the United Kingdom, a factor of 19.9. From 1960 to 1985, income grew by 2.5 percent a year in Tanzania and by 2.2 percent in the United Kingdom, in logs. In 1985, income in Tanzania was 95 percent of the prediction with schooling: this is what we mean by near its own steady state.

What the class cannot explain: the step from 13 to 19, and why there were so few secondary schools in the first place. The regression describes, and does not prove a cause.

## What to remember from this appendix

- **The textbook model** has the right signs. But the effects in the data need a capital share of 0.6, and not one third.
- **Human capital** doubles the effect of saving. Both shares are then near one third, and the fit rises from 59 to 78 percent.
- **Convergence is conditional.** Each year, a country closes about 2 percent of the gap to its own steady state.
- **Today** the answers hold, but the measure of human capital matters.

One takeaway per act, plus the data lesson. If time is short, the second bullet is the one to keep.

##

Walk the three branches in one minute each: the textbook model tested (signs right, sizes wrong); adding human capital (elasticity doubles, shares near one third, slower transitions); convergence and today's data (2 percent a year, conditional, results survive, measurement matters).

## Saving, schooling, and population growth go with most of the differences in income, and each country converges to its own steady state

[Next: Chapter 6, Growth and Ideas]

The thesis of the appendix. Chapter 6 asks what the Solow model takes as given: where technology and its growth come from.

## Sources

- **Fig. 1, 3 and 6.** Data: Mankiw, Romer and Weil (1992), Appendix, from the Penn World Table 4.0 (Summers and Heston 1988); prepared file [`data/appF/mrw1992.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/mrw1992.csv). Charts inspired by Fig. 5.3 and Fig. 5.9 in Jones (2024) and Figure I of MRW (1992).
- **Fig. 2, 4, 5 and 7.** Model: the textbook and augmented Solow models of Appendix F. Adapted from the Solow model and Fig. 5.5 of Chapter 5 in Jones (2024).
- **Fig. 8 and 9.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015); World Bank, World Development Indicators, [`SE.SEC.ENRR`](https://data.worldbank.org/indicator/SE.SEC.ENRR) and [`SP.POP.1564.TO`](https://data.worldbank.org/indicator/SP.POP.1564.TO); prepared file [`data/appF/pwt_mrw.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appF/pwt_mrw.csv).
- **Studies.** Mankiw, Romer and Weil (1992), *QJE* 107(2); Islam (1995), *QJE* 110(4); Klenow and Rodríguez-Clare (1997), *NBER Macroeconomics Annual* 12; Bernanke and Gürkaynak (2001), *NBER Macroeconomics Annual* 16; Hanushek and Woessmann (2012), *Journal of Economic Growth* 17(4).
- **Tables from the class notebook.** Models of Islandia, and predictions of the two regressions for Tanzania, the United Kingdom, and the Philippines: library `pymacro102` 0.8.0, with the data of MRW (1992).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book appendix.** [Intermediate Macroeconomics: An Interactive Python Approach, Appendix F](https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.html)

## Three questions that the book answers

1. In 1985, which country was the farthest below the prediction of the model with schools? (Section F.8)
2. With a capital share of 0.6, how much richer is a country that invests 30 percent of GDP than one that invests 10 percent? (Section F.5)
3. With better measures of schooling, how much of the differences in income is left for technology? (Section F.14)

[Read and run Appendix F online](https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.html). The sections have hints and the code.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions. The first two are exercises of the appendix with a hint, and the third one is a topic of its last section.
