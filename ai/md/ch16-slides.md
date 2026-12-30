# Lecture slides: 16. Consumption

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch16/

## In 2005, U.S. households saved less than 2 cents of every dollar they could spend

[1.8%]
[The personal saving rate of the United States in the third quarter of 2005, the lowest since 1970]

[In the 1970s, households put aside about 12 cents of each dollar. Were the households of 2005 careless, or did they have good reasons to save so little?]

Ask the room: think of your own spending this year. Does it depend on what you earn this year, or on what you expect to earn over your life? Many students spend more than they earn. Why can that be sensible?

Then show the number. Why did a whole country save almost nothing in 2005? Collect two or three explanations and leave them on the board. The class comes back to this number before the end, with one explanation from each act.

The number is the lowest quarterly value of the personal saving rate in the book chapter's Fig. 4: 1.8 percent in 2005Q3 (the monthly low is 1.4 percent in July 2005). The 1970s average was 12.2 percent.

Consumption is more than two-thirds of GDP, the biggest piece of spending in the economy. Until now the book treated it simply: a fixed share of income in the Solow model, a fixed share of potential output in the short-run model. This chapter makes it a choice.

## Today: three questions

- **What can a household afford over its whole life?** Total wealth, and the wish to keep consumption smooth.
- **How does it split this wealth between today and the future?** The Euler equation, loans, taxes, and risk.
- **What do debt, saving, and wealth show in the data?** The United States since 1970, and other countries.

These are the three acts of the deck and the three branches of the mind map on the title slide.

The headline result: households spend out of the wealth of a lifetime, and not out of the income of one year, so they smooth. Most of a windfall is saved, and interest rates track growth. But borrowing limits and risk make many households spend almost every extra dollar, and that is why the timing of taxes and transfers can matter.

The model has one character, Irving, named after the economist Irving Fisher. He is the "household" of the chapter, and he lives in Islandia, the imaginary country of the book.

The mind map shows some results. It says that a household without a loan spends all of an extra dollar, and this is a part of question 5. So do not leave it on the screen while people arrive.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch16/ch16-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch16-consumption.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch16/ch16-class-notebook.ipynb", "sections": {"overview": ["Model overview", "model-overview"], "assume": ["The two-period consumption model", "the-two-period-consumption-model"], "solve": ["Solving the two-period model", "solving-the-model"], "predict": ["What the two-period model predicts", "what-the-model-predicts"], "utility": ["Flow utility", "fig.-1-flow-utility"], "smooth": ["The desire to smooth consumption", "fig.-2-the-desire-to-smooth-consumption"], "permanent": ["Permanent income and the life cycle", "permanent-income-and-the-life-cycle"], "limits": ["Taxes, borrowing constraints and uncertainty", "taxes-borrowing-constraints-and-uncertainty"], "extra": ["The marginal propensity to consume", "key-numbers-the-marginal-propensity-to-consume"], "debt": ["Household debt in the United States", "fig.-3-household-debt-as-a-percentage-of-gdp"], "debtworld": ["Household debt in 43 countries", "beyond-the-united-states-household-debt-in-43-countries"], "saving": ["The personal saving rate", "fig.-4-the-personal-saving-rate"], "savingworld": ["Household saving in 35 countries", "beyond-the-united-states-household-saving-in-35-countries"], "wealth": ["Household wealth in the United States", "fig.-5-household-wealth-as-a-ratio-to-income"], "both": ["Wealth and saving together", "wealth-and-saving-together"], "wealthworld": ["Household wealth in 26 countries", "beyond-the-united-states-household-wealth-in-26-countries"], "end": ["Concluding remarks", "concluding-remarks"]}};

# A lifetime budget

[Act I]

## Irving plans for two periods, and can borrow or save at the real rate $R$

$$c_{\text{today}} + \underset{\text{saving today}}{(f_{\text{future}} - f_{\text{today}})} = y_{\text{today}}$$

$$c_{\text{future}} = y_{\text{future}} + (1+R)\,f_{\text{future}}$$

- $c$ is consumption, $y$ labor income, $f$ financial wealth, and $R$ the real interest rate.
- In each period, spending plus saving equals income.
- Saving can be negative: $f_{\text{future}} < 0$ is a loan, and he pays it back with interest.

[Spending does not have to match income in each period, if he pays the loan back.]

Assumptions 1 to 3 of the Model overview. Time has two periods, today and the future. The future is the last period of Irving's life, so he leaves nothing behind.

Today: Irving starts with financial wealth f_today and earns y_today. What he does not spend raises his financial wealth to f_future. In the future: he earns y_future, gets back his savings with interest, (1 + R) f_future, and spends it all.

He can save or borrow as much as he wants at the same real interest rate R. Act II drops this assumption.

Ask: in which period would a student want to borrow? (Today, when income is low.)

## Two budgets merge into one: the present value of spending equals total wealth

$$c_{\text{today}} + \frac{c_{\text{future}}}{1+R} \;=\; \underset{\text{financial wealth}}{f_{\text{today}}} \;+\; \underset{\text{human wealth}}{y_{\text{today}} + \frac{y_{\text{future}}}{1+R}} \;\equiv\; \bar{X}$$

- This is the **lifetime budget**: both periods in one line.
- **Present value**: what a future amount is worth today. We divide it by $1+R$.
- **Human wealth**: the present value of labor income. For most young people it is almost all their wealth.

[Total wealth $\bar{X}$ is what Irving can spend over his whole life.]

Step 1 of the Model overview. From the future budget, f_future = (c_future − y_future)/(1 + R). Substitute into today's budget and move the income terms and f_today to the right. The result is equation (2) of the book chapter.

Present value: one dollar saved today grows to 1 + R dollars, so 1 + R dollars in the future are worth one dollar now. Both sides of the equation are present values: the left side of spending, the right side of resources.

The bar over X marks a number Irving takes as given: he cannot change his total wealth, only how he spends it.

In a diagram with c_today across and c_future up, the budget is the straight line c_future = (1 + R)(X̄ − c_today). The price of consumption today, in units of future consumption, is 1 + R, and the slope of the line is −(1 + R). This is the line in the graph of the class notebook. The book calls the equation the intertemporal budget constraint.

Full derivation: the book chapter's Model overview.

## A student with a small income and a big future is wealthy

| Irving, with $R = 0$ | $f_{\text{today}}$ | $y_{\text{today}}$ | $y_{\text{future}}$ | total wealth $\bar{X}$ |
|-----------------------------------------|:-----:|:-----:|:-----:|:-----:|
| in units of 10,000 dollars | 0 | 1 | 5 | [6] |

- Irving is a student in Islandia, the imaginary country of the book.
- He has no money in the bank. All his wealth is human wealth.
- He earns 1 today, but he can plan with 6.

[What he can afford depends on his total wealth, and not on the income of this year.]

Numbers: the book chapter's shared baseline (the "model in code" cell): total wealth 6.00 (financial 0.00, human 6.00); consumption 3.00 today and 3.00 in the future; saving today −2.00, so Irving borrows. Do not say yet what a higher R does: that is the question of the next slide.

The textbook gives no numbers for its diagrams. These are the book chapter's illustrative values, used in every figure of the book chapter.

A plan of 3 today and 3 in the future is affordable: 3 + 3 = 6 = X̄ at R = 0. Act II shows why he chooses it.

Ask: who in this room has human wealth larger than financial wealth? (Almost everyone.)

## The same wages at a higher interest rate

[Notebook question 1 · 3 minutes]

[Irving, a student in Islandia, earns 1 today and 5 in the future. The interest rate for the whole period rises from 0 to 50 percent.]

1. **Predict.** Does his total wealth stay at 6, fall to about 4.3, or rise to 8.5?
2. **Test.** Move the slider **R** from 0 to 0.5. Read his total wealth above the graph.
3. **Explain.** No wage has changed. Why does his wealth move, or not?

[**Finished early?** A neighbor has money, but no future wages: set **y_future** to 0 and **f_today** to 4. What does **R** change now?]

One period lasts many years, so 50 percent for the whole period is not extreme. Over ten years it is about 4 percent a year. The graph also shows what Irving consumes. Ask students to look only at total wealth for now.

The next slides give the answer. Collect predictions first.

## At a higher interest rate, the same future wages are worth less today

$$\bar{X} = 1 + \frac{5}{1 + 0.5} = 1 + 3.33 = 4.33$$

- One unit today grows to 1.5 units. So one future unit is worth only $1/1.5 = 0.67$ today.
- The present value of the future wages falls from 5 to [3.33].
- The neighbor has no future wages. His total wealth is 5 at every interest rate.

[A higher interest rate makes those poorer who wait for future income.]

Compare with the predictions of the room. The answer 8.5 comes from 1 + 5 × 1.5: it moves the income of the future in the wrong direction. Money moves forward in time by a multiplication with 1 + R, and back by a division.

A simple way to say it: Irving wants to borrow. At 50 percent, a loan that he can pay back with his 5 future units is only 3.33.

The neighbor: he earns 1 today, owns 4, and has no future income, so X̄ = 4 + 1 = 5. The interest rate does not appear. He lives on his wealth, and Act II comes back to a person like him.

With R = 0.05, the value that the next act uses often: X̄ = 1 + 5/1.05 = 5.762.

This is the wealth effect of the interest rate. It is one reason why a higher rate lowers consumption today, in the IS curve of Chapter 11.

## Utility

[How much does one more unit of consumption add to the happiness of Irving? Does it depend on how much he already has?]

[With $u(c) = \log c$, going from 1 to 2 units adds 0.69 of utility. Will going from 8 to 9 units add more, the same, or less? Write down a number.]

Ask students to commit to a number before the reveal. Some will say "the same: one unit is one unit". Others will guess "less", but not by how much.

Flow utility u(c) measures how much Irving enjoys consuming c in one period. The book chapter's figure uses the textbook's log utility.

## Each extra unit adds less utility than the one before

[Model: the flow utility $u(c) = \log c$ and its tangent. Chart adapted from Fig. 16.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Utility u(c) is a number for how much Irving likes to consume c in one period. Ask before you move the slider: does the ninth unit add as much as the second one?

How to read it: consumption c across, utility up. The blue curve is u(c) = log c. The dot is the chosen consumption level; the dashed green line is the tangent at that point, and its slope is the marginal utility u′(c) = 1/c. The slider chooses c; the title reports u(c), the marginal utility, and how much one more whole unit adds.

Do live:

1. Start at c = 2: u = 0.69, marginal utility 0.50, one more unit adds 0.41.
2. Move to c = 1: marginal utility 1.00, one more unit adds 0.69.
3. Move to c = 8: marginal utility 0.12, one more unit adds only 0.12.
4. Move to c = 0.5: utility is negative, −0.69, and the curve plunges toward zero.

Point at the tangent: it flattens as c grows.

## The ninth unit adds about a sixth of what the second one did

- **Utility** $u(c)$ measures how much Irving likes to consume $c$ in one period. Our example is $u(c) = \log c$.
- Going from 1 to 2 units adds [0.69]. Going from 8 to 9 adds only [0.12].
- What one more unit adds is the **marginal utility**, $u'(c) = 1/c$. It falls when $c$ grows.

[A bad period with very little consumption hurts a lot. So a household wants to avoid it.]

Numbers: the slider titles of Fig. 1 and the book chapter's "What to notice". From 2 to 3 the gain is log 3 − log 2 = 0.41, a little less than the slope at 2, because the curve keeps flattening along the way. 0.69/0.12 ≈ 6.

Any concave curve shows diminishing marginal utility. The book chapter's Colab widget also draws the square root, u(c) = √c, with marginal utility 1/(2√c): the same shape, rising and flattening.

Why the shape is plausible: the first meal of the day matters more than the fifth; the first room of a house more than the tenth.

This is the property that drives everything in the chapter. Next: what it implies when income is uneven.

The slopes of the curve: 1 at c = 1, 0.50 at c = 2, and 0.125 at c = 8. This is diminishing marginal utility. The log curve has no floor: when c comes close to zero, utility falls without limit.

## The desire to smooth

[Irving earns 1 today and 5 in the future. He can spend his income in each period, or he can spend 3 in both. Both plans cost the same. Which one does he prefer?]

[Predict how much utility per period the smooth plan adds. If future income were 9 and not 5, would the smooth plan add more or less?]

Set up: β = 1 and R = 0, so the two plans cost the same: 1 + 5 = 3 + 3. The smooth plan is the average, c̄ = (c₁ + c₂)/2 = 3, which is exactly X̄/2.

Ask students to commit to a direction and, if they can, a number. Many will say "they are the same, the totals are equal".

## Because the curve bends, the smooth plan beats the uneven one

[Model: log utility with $c_1 = 1$ and $\beta = 1$, $R = 0$. Chart adapted from Fig. 16.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: Irving can spend 1 today and 5 in the future, or 3 in both. Both plans cost the same. Which one does he prefer?

How to read it: the log curve of Fig. 1. The two outer dots are the uneven plan, c₁ = 1 today and c₂ in the future, both on the curve. The dashed green line joins them; its midpoint (the open circle) is the average utility of the uneven plan. The filled dot in the middle, on the curve above c̄, is the utility of consuming c̄ in both periods. The slider chooses future consumption c₂; c₁ stays at 1.

Do live:

1. Start at c₂ = 5: c̄ = 3, u(c̄) = 1.10 against an average of 0.80, a gain of 0.29.
2. Move c₂ down to 1: the dashed line shrinks to a point, and the gain is 0.
3. Move c₂ up to 9: c̄ = 5, u(c̄) = 1.61 against 1.10, a gain of 0.51.

## The more uneven the income, the more smoothing is worth

| Income of Irving | Average utility, no smoothing | Average utility, smooth plan | Gain |
|:--------------------|:------------------:|:------------------:|:---------:|
| 1 and 5 | 0.80 | [1.10] | 0.29 |
| 1 and 9 | 1.10 | 1.61 | [0.51] |
| 1 and 1 | 0 | 0 | 0 |

[Each unit adds less than the one before. So people spread what they have evenly over their lives.]

Numbers: the slider titles of Fig. 2 and the book chapter's "What to notice". Lifetime utility is twice these numbers, since β = 1: 2.197 with the smooth plan (the baseline cell) against 1.61 with the uneven one.

Geometric reason: for a concave curve the chord between two points lies below the curve. This is Jensen's inequality.

This is the intuition of the permanent-income hypothesis: consumption follows an average of lifetime resources, not this period's income. To smooth, Irving must borrow today, which he can only do if lenders trust his future income. Hold on to that thought: Act II asks what happens when he cannot.

If he spends his income in each period, the average is ½(log 1 + log 5) = 0.80. The smooth plan gives log 3 = 1.10. The gain is 0.294, a little less than the difference of the rounded numbers. With the square root, a less curved utility, the gain is only 0.11: the wish to smooth comes from the curvature of u.

## Good news about the future

[Notebook question 2 · 3 minutes]

[Irving earns 1 today. He learns that he will earn 7 in the future, and not 5. The interest rate is 0.]

1. **Predict.** Does he consume more today: nothing more, 1 more, or 2 more?
2. **Test.** Move the slider **y_future** from 5 to 7.
3. **Explain.** The money arrives later, and he earns the same today. Why does he not wait? Who pays for his consumption today?

[**Finished early?** The news comes together with a bad year: move **y_today** from 1 to 0.5 too. Does he now consume more or less than before the news?]

Hint for a quiet room: with an interest rate of 0 and equal weights, Irving wants the same amount in both periods. Two more units have to be shared.

The next slides give the answer. Collect predictions first.

## Irving shares the good news between both periods

| News | income today | income later | consumes today | consumes later | loan |
|:-------------|:-------------:|:-------------:|:----------------:|:----------------:|:----------:|
| before | 1 | 5 | 3 | 3 | 2 |
| after | 1 | 7 | [4] | 4 | 3 |

- The news adds 2 units to his total wealth. He consumes 1 of them today and 1 later.
- A bank pays today, with a larger loan. He pays it back from the 7.

[Consumption moves when the news comes, and not when the money comes.]

Compare with the predictions of the room. "Nothing more" is the common wrong answer: he earns the same today, so he spends the same. It is right only for a household that cannot borrow, and Act II comes back to this.

Finished early: with an income of 0.5 today and 7 in the future, total wealth is 7.5, and he consumes 3.75. This is more than the 3 before the news, although he earns less this year.

This is the permanent-income hypothesis in a small example. A household that learns today about a promotion next year spends more today.

Ask: did you ever spend money because of good news, before the money came?

## Consumption follows total wealth, and not the income of one year

[Consumption is a fixed share of income: when income is low, spending is low.]

[In the model, consumption depends on total wealth $\bar{X}$. Irving earns 1 and spends [3], because he will earn 5 later. A rich retiree has no wage at all, and spends out of wealth.]

Earlier chapters used the simple rule as a shortcut: the Solow model's constant saving rate, the short-run model's consumption share of potential output. They are useful approximations for the economy as a whole, not a theory of a household.

The correction has a limit, which is the subject of Act II's borrowing constraint: a student who cannot borrow does spend what he earns. The myth is right for some households, for the wrong reason.

Ask: give an example of someone whose spending is far above their income this year, for a good reason. (Students, people between jobs with savings, retirees, a family buying a house with a mortgage.)

# The Euler equation and its lessons

[Act II]

## At the best plan, a unit spent today is worth as much as a unit saved

$$U = u(c_{\text{today}}) + \beta\,u(c_{\text{future}})$$

$$u'(c_{\text{today}}) = \beta(1+R)\,u'(c_{\text{future}})$$

- $U$ adds up both periods. $\beta$ (beta) is **patience**: with $\beta < 1$, the future counts less.
- Save one more unit: he loses $u'(c_{\text{today}})$. Later he has $1+R$ units, each worth $\beta\,u'(c_{\text{future}})$.
- At the best plan, both sides are equal. This is the **Euler equation**.

[Left: what one more unit is worth if he spends it. Right: what it is worth if he saves it.]

Assumptions 5 and 6 and step 2 of the Model overview: equations (1) and (3) of the book chapter.

The small-move argument needs no calculus. If the gain from saving one more unit is larger than the loss, Irving should save more; if smaller, he should borrow one more unit and spend it. At the best plan he is indifferent at the margin.

With calculus: substitute the budget line, c_future = (1 + R)(X̄ − c_today), into U and set the derivative with respect to c_today to zero. By the chain rule the second term contributes −β(1 + R) u′(c_future). Because u′ falls as c rises, the zero is a maximum.

## Irving becomes impatient

[Notebook question 3 · 3 minutes]

[The interest rate for the whole period is 25 percent. Irving was patient, with beta = 1. Now the future counts 20 percent less for him: beta = 0.8.]

1. **Predict.** Does his consumption now rise, stay the same, or fall from today to the future?
2. **Test.** Move the slider **beta** from 1 to 0.8. Compare consumption today with consumption in the future.
3. **Explain.** Which force pulls consumption into the future, and which one pulls it to today? How strong is each one?

[**Finished early?** Move **beta** to 0.6. Then find an **R** that makes consumption equal in both periods again.]

The slide before has the Euler equation in its general form. Students who are fast can put 1/c into it and find the answer without the graph.

The next slides give the answer. Collect predictions first.

## Impatience cancels the interest rate

| With $R = 0.25$ | consumption today | consumption later | later / today |
|:------------------------|:----------------:|:----------------:|:--------------:|
| patient, $\beta = 1$ | 2.50 | 3.13 | 1.25 |
| less patient, $\beta = 0.8$ | [2.78] | [2.78] | 1 |
| impatient, $\beta = 0.6$ | 3.13 | 2.34 | 0.75 |

- The interest rate rewards those who wait. It pulls consumption into the future.
- Impatience pulls it to today. Here $0.8 \times 1.25 = 1$: the two forces have the same strength.

[Total wealth is 5 in all three rows. Patience changes only how he splits it.]

Compare with the predictions of the room. Many say that consumption falls, because he is now impatient. Impatience is only one of two forces.

The Euler equation with log utility: 1/c_today = β(1 + R)/c_future. With β(1 + R) = 1, both marginal utilities are equal, so consumption is equal in both periods. This is the smoothing of Fig. 2.

Total wealth: 1 + 5/1.25 = 5. With β = 1 he spends half of it today. With β = 0.8 he spends 5/1.8 = 2.78.

Finished early: with β = 0.6, consumption falls by a quarter. It is flat again when 1 + R = 1/0.6, so R is about 0.67. The slider has 0.66 as its closest value.

## With log utility, the Euler equation fixes the growth of consumption

$$\frac{1}{c_{\text{today}}} = \beta(1+R)\,\frac{1}{c_{\text{future}}} \;\Longrightarrow\; \frac{c_{\text{future}}}{c_{\text{today}}} = \beta(1+R)$$

- Consumption grows faster when $R$ is higher and when Irving is more patient.
- For small numbers: growth $g_c \approx R + \log\beta$. Impatience makes $\log\beta$ negative.
- His income does not appear. It decides how much he consumes, and not how fast consumption grows.

[The budget says how high the path is. The Euler equation says how steep it is.]

Step 3 of the Model overview: put u′(c) = 1/c into the Euler equation and multiply both sides by c_future. The left side is 1 + g_c, one plus the growth rate of consumption. Taking logs, log(1 + g_c) = log β + log(1 + R), and log(1 + x) ≈ x for small x.

The book chapter's grid-search check with R = 0.05: with β = 1, consumption grows 5 percent, exactly β(1 + R) = 1.05; with β = 0.9, consumption falls a little, since 0.9 × 1.05 = 0.945 < 1.

Ask: a very impatient person facing a low interest rate: rising or falling consumption over time? (Falling: β(1 + R) < 1.)

## Irving spends a fixed share of his total wealth, in five steps

| Step | Reason |
|:----------------------------------------------------|:------------------------------------------------|
| $c_{\text{future}} = \beta(1+R)\,c_{\text{today}}$ | the Euler equation with log utility |
| $c_{\text{today}} + c_{\text{future}}/(1+R) = \bar{X}$ | the lifetime budget |
| $c_{\text{today}} + \beta\,c_{\text{today}} = \bar{X}$ | put the first line into the second: $1+R$ cancels |
| $c_{\text{today}} = \bar{X}/(1+\beta)$ | solve for consumption today |
| $c_{\text{today}} = 6/2 = 3$ | Irving with $\beta = 1$ and $R = 0$: half of his wealth |

[He earns 1 and spends 3. He borrows 2, and he pays it back from his income of 5.]

Write the first two lines on the board and let students do the third one. The whole solution is this substitution.

With log utility the share 1/(1 + β) does not depend on the interest rate or on the timing of income. R works only through total wealth. The last question had R = 0.25 and β = 0.8: 5/1.8 = 2.78.

The slide for home that follows has the same solution with R = 0.05, and a check by a computer search.

## The same solution with an interest rate of 5 percent

$$c_{\text{today}} = \frac{1}{1+\beta}\,\bar{X} \qquad c_{\text{future}} = \frac{\beta(1+R)}{1+\beta}\,\bar{X}$$

| Irving, $R = 0.05$ | $c_{\text{today}}$ | $c_{\text{future}}$ | growth $c_{\text{future}}/c_{\text{today}}$ |
|---------------------------------------------|:-----:|:-----:|:-----:|
| patient, $\beta = 1$ | [2.881] | 3.025 | 1.050 |
| less patient, $\beta = 0.9$ | 3.033 | 2.866 | 0.945 |

[A computer search over every possible plan finds the same answers as the formula.]

Step 4 of the Model overview: from the Euler equation, c_future = β(1 + R) c_today. Substitute into the lifetime budget; the factor 1 + R cancels; (1 + β) c_today = X̄. The textbook solves the case β = 1, where Irving spends half of his total wealth today.

Numbers: the book chapter's Check 1. Grid search with 100,001 candidate values of c_today: 2.8810 for β = 1 and 3.0326 for β = 0.9, equal to the formula X̄/(1 + β) with X̄ = 5.7619. The future values: 1.05 × 2.881 = 3.025 and 0.945 × 3.0326 = 2.866. Both sides of the Euler equation are equal (0.3471 and 0.3298).

Check the budget for β = 1: Irving borrows 2.881 − 1 = 1.881 and repays 1.05 × 1.881 = 1.975, leaving 5 − 1.975 = 3.025 to spend.

With log utility, the share 1/(1 + β) does not depend on R or on the timing of income.

## Interest rates and growth rates are numbers of the same size

$$1+R = \frac{1+g_c}{\beta}$$

| Consumption grows by 2% a year | the interest rate $R$ that fits |
|-------------------------------------------|:-----:|
| $\beta = 1$ | [2.00%] |
| $\beta = 0.99$, a little impatient | [3.03%] |

[Growth models say how fast an economy grows. The Euler equation then says which real interest rate makes households accept this growth.]

This is the Euler equation of the slides before, turned around and read for one year.

Step 5 of the Model overview, equation (7): R = (1 + g_c)/β − 1. For one household, R is given and it chooses the growth of consumption. For the economy, the logic runs the other way: the Solow–Romer model of Chapter 6 pins down growth, and the Euler equation gives the interest rate that makes households content with that path.

Numbers: the book chapter's Check 2. With β = 1, R = 1.02 − 1 = 2.00 percent. With β = 0.99, R = 1.02/0.99 − 1 = 3.03 percent; the approximation gives 3.01. Plugged back in, both give consumption growth of 2.00 percent.

The premium for impatience is about −log β per year, small because β is close to 1. Faster growth raises the required interest rate roughly one for one.

Ask: if growth slowed permanently from 2 to 1 percent a year, what would the model predict for real interest rates? (About one point lower.) This is one reading of the low real rates of the 2010s.

## Each input moves consumption by a predictable amount

| A change in … | $c_{\text{today}}$ | $c_{\text{future}}$ | with $\beta = 1$, $R = 0.05$ | the budget line |
|--------------------|:---------------:|:---------------:|:--------------------:|----------------|
| $y_{\text{today}}$ or $f_{\text{today}}$, +1 | $+\frac{1}{1+\beta}$ | $+\frac{\beta(1+R)}{1+\beta}$ | [+0.5] and +0.525 | shifts out |
| $y_{\text{future}}$, +1 | $+\frac{1}{(1+\beta)(1+R)}$ | $+\frac{\beta}{1+\beta}$ | +0.476 and +0.5 | shifts out |
| $1+R$, +1% | $-\sigma$ % | $+(1-\sigma)$ % | −0.83% and +0.17% | pivots |
| $\beta$, +1% | $-\frac{\beta}{1+\beta}$ % | $+\frac{1}{1+\beta}$ % | −0.5% and +0.5% | does not move |

[The share that he spends of one more unit today, [one half], is the **marginal propensity to consume** (MPC). $\sigma$ is the share of future income in $\bar{X}$.]

The Model overview's comparative statics table. Income and wealth enter X̄ linearly, so their effects are constants: the marginal propensities to consume. For R and β, take logs of the solution.

σ is the share of total wealth that comes from future income: σ = 4.762/5.762 = 0.826 at baseline. A 1 percent rise in 1 + R lowers the present value of future income by about 1 percent, and so X̄ by about σ percent.

The book chapter's Check 3 confirms the elasticities with a 1 percent change: c_today −0.818 percent (predicted −0.826), c_future +0.174 (predicted +0.174), and a 1 percent higher β lowers c_today by 0.498 percent (predicted 0.500). An elasticity is exact only for very small changes.

The two elasticities for 1 + R differ by exactly 1, as the Euler equation requires. The budget line pivots around the no-borrowing point, c_today = f_today + y_today and c_future = y_future, which is affordable at any interest rate.

## A higher interest rate pulls in three directions

- **Wealth effect:** future income is worth less today, so $\bar{X}$ and $c_{\text{today}}$ fall.
- **Substitution effect:** consumption today costs $1+R$ future units, so he moves spending to the future.
- **Income effect:** a saver earns more and can afford more in both periods.

| All wealth financial, $f_{\text{today}} = 6$ | $R = 0$ | $R = 0.05$ | $R = 0.10$ |
|---------------------------------|:-----:|:-----:|:-----:|
| $c_{\text{today}}$, log utility | 3.000 | 3.000 | 3.000 |
| $c_{\text{today}}$, square root | 3.000 | [2.927] | 2.857 |

[With log utility the substitution and income effects cancel exactly; with other utility functions either one can win.]

Step 6 of the Model overview. With log utility, c_today = X̄/(1 + β) and R works only through X̄: the wealth effect. Take an Irving whose wealth is all financial: X̄ = f_today does not depend on R, and neither does c_today. So the other two effects must cancel.

With square-root utility the Euler equation gives c_future/c_today = β²(1 + R)², and c_today = X̄/[1 + β²(1 + R)]. Now R is in the denominator, and a higher R lowers c_today even with X̄ fixed: the substitution effect wins.

Numbers: the book chapter's Check 4. For the baseline Irving at R = 0.05, square-root utility gives c_today = 2.8107 (grid search and formula agree), a little below log utility's 2.881.

The sign of the effect of R on consumption today is an empirical question. This matters for monetary policy: Chapter 11's IS curve assumes higher rates cut spending, and the wealth and substitution effects are two reasons why.

## Higher interest rates do not always make people save more

[If saving pays more, everyone saves more.]

[A person with 6 in the bank gains when the interest rate rises, and can spend more in both periods. With log utility, this cancels the wish to wait: at $R$ = 0, 5%, or 10%, this person spends [3] today and saves the same.]

The common intuition is the substitution effect alone: waiting is rewarded, so people wait. The neighbor of question 1 is an example of the other force. The income effect pushes the other way for anyone who is a net saver: a retiree living on interest income can spend more in every period when rates rise.

Numbers: the book chapter's Check 4 (log utility, f_today = 6, no labor income).

A borrower with future income is different. For Irving a higher rate lowers total wealth, so he spends less today: the wealth effect of question 1.

For policy students: the slide for home on retirement saving has a study of tax incentives (Chetty and coauthors, 2014). They mostly move savings from one account to another.

## With many periods, Irving consumes his permanent income

$$c = \frac{\bar{X}}{T} = \frac{f_{\text{today}} + y_1 + y_2 + \dots + y_T}{T}$$

- With $R = 0$ and $\beta = 1$, consumption is flat over $T$ periods.
- **MPC**: the share of extra income that he spends today.
- The MPC is $1/T$ for a raise of one period, and about 1 for a raise forever.

| Periods of life left | MPC |
|---------------------|:-----:|
| 2 | 0.50 |
| 50 | 0.02 |
| 80 | [0.013] |

[Friedman: consumption follows **permanent income**, the average over a life.]

The second block of the Model overview, equation (8). The Euler equation holds between every pair of neighboring periods, so with β(1 + R) = 1 consumption is the same number c in every period. With R = 0 the lifetime budget is a plain sum.

Numbers: the book chapter's MPC-by-T loop (1/2, 1/3, 1/50, 1/80) and Check 5: a one-time extra 0.01 for a consumer with 60 periods raises consumption by 0.01/60, an MPC of 0.0167 = 1/60.

A further prediction: an anticipated raise does not move consumption on the day it is paid, because it was already part of X̄. The slide for home on the random walk has more on this. MPC is short for marginal propensity to consume.

Friedman, M. (1957), A Theory of the Consumption Function, Princeton University Press.

## One month with much more income

[Notebook question 4 · 4 minutes]

[In March 2021, the real income of households in the United States rose by 23 percent in one month. One month later, most of the rise was gone.]

1. **Predict.** For each extra dollar of income, did consumption rise in the same month by about 15, 50, or 90 cents?
2. **Test.** Run the cell. Compare February with March 2021 on both lines.
3. **Explain.** Does this fit a household that plans for its whole life? Where did the rest of the money go?

[**Finished early?** Income rose in April 2020 too. Why did consumption fall?]

Income is counted after taxes and with the transfers of the government, which were large in the pandemic. That is why it can jump for one month. Each month counts at a yearly rate, so students compare the two jumps and not the levels. Let them divide: the rise of consumption over the rise of income.

The next slides give the answer. Collect predictions first.

## Consumption rose by 16 cents for each extra dollar

| 2021, trillions of dollars | February | March | change |
|:-------------------------|:---------------:|:-------------:|:-----------:|
| Income after taxes | 16.7 | 20.5 | +3.8 |
| Consumption | 14.1 | 14.7 | +0.6 |
| Cents for each dollar | | | [16] |

- They saved most of it. This fits households that plan for their whole life.
- In April, income was down again, but consumption was not. So a part of the 16 cents may have other reasons.

[16 cents is still more than $1/T$. Do some households spend a payment at once? Who are they?]

Compare with the predictions of the room. Each month counts at a yearly rate, in dollars of 2017. The exact numbers are 16.70 and 20.51 for income (+22.8 percent), and 14.07 and 14.68 for consumption (+4.3 percent). 0.61/3.81 = 0.16. In April 2021 income was back at 17.41, so the jump did not last. Consumption stayed at 14.80.

This number is not an MPC. An MPC is an effect: what people spend because of the extra income. Here, consumption was still coming back from the pandemic, and it did not fall when income fell. The data of the whole country cannot tell how much of the rise the extra income caused. The true effect can be smaller or larger. The studies on the policy slide compare households that got their check in different weeks, which is a much better test.

A saver of March could also be a household that found no place to spend. So the high saving fits the permanent-income hypothesis, and it does not prove it.

Finished early: in April 2020, income rose from 15.7 to 18.0 while consumption fell from 13.3 to 11.8. Many purchases were not possible in the pandemic. Saving was not a choice then.

The question at the end leads to the next slides: a household that cannot borrow.

## Saving for retirement makes wealth rise and fall over a life

- Work for $W = 40$ periods at an income of 1. Then retire for 20 periods, so $T = 60$.
- Consume $c = 40/60 =$ [0.667] in every period.
- Save 0.333 in each year of work, and spend the savings after it.

$$\text{peak wealth} = W\cdot\frac{y\,(T-W)}{T} = \text{13.3}$$

[More than 13 years of income, on the day he retires; zero at the end of life.]

[The **life-cycle hypothesis** of Modigliani: wealth rises during the years of work and falls after them.]

Step 3 of the second block of the Model overview. By equation (8), c = Wy/T. While working, Irving saves y − c = y(T − W)/T per period; his wealth climbs to W times that on the day he retires, then falls to zero in the last period.

Numbers: the book chapter's Check 5: consumption 0.667, saving while working 0.333, peak wealth 13.33 (formula 13.33), wealth at the end 0.000000.

Act III has a fact that fits this prediction, on a slide for home: Japan's households saved 12.8 percent of income in 1994 and 0.7 percent in 2024, as the population aged.

Modigliani, F. and R. Brumberg (1954), in Post-Keynesian Economics (K. Kurihara, ed.), Rutgers University Press.

## Without a loan, Irving cannot reach his best plan

$$c_{\text{today}} = \min\left\{\frac{\bar{X}}{1+\beta},\; f_{\text{today}} + y_{\text{today}}\right\}$$

- The first number is his best plan. The second one is all his money today.
- Irving wants 3, but he has only 1. No bank lends to him, so he spends [1] today and 5 later.
- A person who earns 4 today and 2 later wants to save. The limit changes nothing.

[This is a **borrowing constraint**. It binds for those who are poor today and richer later.]

On the slide R = 0 and β = 1. The limit binds when the present value of future income is larger than the money of today: y_future/(1 + R) > f_today + y_today. For Irving, 5 > 1.

The third block of the Model overview, equation (9). The constraint f_future ≥ 0 means c_today ≤ f_today + y_today. When the unconstrained plan is affordable, it is still the best. When it is not, Irving gets as close as he can by spending everything he has today.

Numbers: the book chapter's Check 6: baseline plan 2.881, cash 1.000, binds: True, c_today = 1.000; second Irving (y_today 4, y_future 2): plan 2.952, cash 4.000, binds: False.

Why can people not borrow? No collateral, a bad credit history, or a financial crisis that shuts lenders down (Chapter 10). Students can borrow for tuition, but rarely for rent at the rate a bank pays on deposits.

## A tax cut that comes back

[Notebook question 5 · 4 minutes]

[The government gives Irving 1 today and takes 1 back in the future. The interest rate is 0, and no bank gives him a loan.]

1. **Predict.** Does his consumption today rise by 0, 0.5, or 1? Over his whole life, is he better off or worse off?
2. **Test.** Move **y_today** from 1 to 2, and then **y_future** from 5 to 4.
3. **Explain.** His total wealth is the same as before. What did the government really give him?

[**Finished early?** Now a bank lends to him: move **b_max** to 2. What does the tax cut change?]

The slider b_max is the largest loan that he can get. At 0 he can get none. Utility answers the second part of the prediction: compare consumption of 1 and 5 with 2 and 4.

The next slides give the answer. Collect predictions first.

## For a household without a bank, the tax cut works as a loan

| | consumption today | consumption later | utility, both periods |
|:-----------------------------------|:------------------:|:------------------:|:------------------:|
| no bank, no tax cut | 1 | 5 | 1.61 |
| no bank, tax cut | [2] | 4 | [2.08] |
| with a bank, both cases | 3 | 3 | 2.20 |

- He spends all of it: his MPC is [1]. He has less later, but he is better off.
- With a bank, the tax cut changes nothing.

[When the limit binds, consumption follows the income of today.]

Compare with the predictions of the room. The answer 0.5 forgets the tax of the future, or the missing bank. The answer 0 is right for a household that can borrow.

Utility with β = 1: log 1 + log 5 = 1.61, log 2 + log 4 = 2.08, and 2 × log 3 = 2.20.

His total wealth is 6 in every row. The government gave him nothing over his life. It gave him time: 1 unit now, and he returns 1 unit later. That is a loan without interest, from a lender that everybody has.

Finished early: with b_max = 2, he consumes 3 and 3 before and after the tax cut. Before it he borrows 2, and after it he borrows 1.

Two kinds of households can be behind the average of question 4: some spend all, and others spend almost nothing. The data of that question cannot show it.

## The timing of taxes does not matter, for a household that can borrow

$$\Delta\bar{X} = +\Delta - \frac{(1+R)\,\Delta}{1+R} = 0$$

- The government cuts the tax of today by $\Delta$ and borrows. Later it takes back $(1+R)\Delta$.
- Total wealth does not change. So Irving saves the whole tax cut: **Ricardian equivalence**.
- It fails if he cannot borrow, or if other people pay the later taxes.

[For a household that can borrow, such a tax cut is a loan, and not a gift.]

The third block of the Model overview. With taxes, incomes in the budgets are after tax, and X̄ = f_today + (y_today − τ_today) + (y_future − τ_future)/(1 + R). The government borrows and lends at the same rate R as Irving.

Numbers: the book chapter's Check 6: a tax cut of 0.01, repaid with interest, leaves total wealth at 5.761905 before and after.

The name: David Ricardo discussed the idea in the early 1800s (and doubted it held in practice); Barro (1974, Journal of Political Economy) gave it its modern form, with families that care about their heirs, so even taxes on the next generation count.

Chapter 18 returns to government debt.

## Whether a household can borrow decides its marginal propensity to consume

| Irving receives 100 dollars, as ... | MPC, can borrow | MPC, cannot borrow |
|:--------------------------------------------|:-----------------:|:-------------------:|
| more income today | 0.5 | [1.0] |
| more income in the future | 0.476 | 0.0 |
| more financial wealth | 0.5 | 1.0 |
| a tax cut today, paid by a tax rise later | [0.0] | 1.0 |

[The same 100 dollars can be spent fully, by half, or not at all. It depends on who gets them, and on who pays later.]

The book chapter's MPC table (Key numbers after Fig. 2): each version of the baseline Irving gets 0.01 more, 100 dollars when one unit is 10,000 dollars, with R = 0.05. The textbook's number: 100 extra dollars raise consumption by 50 when Irving can borrow.

Future income counts for a little less, 0.5/1.05 = 0.476, because it is discounted.

The constrained Irving spends every extra dollar he gets today, including the tax cut, and gains nothing today from extra future income.

The last row is Ricardian equivalence, the slide before. With a mix of both kinds of households, the economy's average MPC lies between the two columns.

## If all news is already in consumption, only surprises move it

$$u'(c_{\text{today}}) = \beta(1+R)\;E\big[u'(c_{\text{future}})\big]$$

- With uncertain income, the *expected* marginal utility of the future must balance.
- With $\beta(1+R) = 1$ and nearly straight marginal utility: $c_{\text{future}} = c_{\text{today}} + \text{surprise}$.
- A promotion moves spending on the day of the news, and not on the day of the first payment. A job loss that nobody expected moves it a lot.

[The **random walk** of Hall: nobody should be able to predict the changes of consumption.]

The third block of the Model overview. E[·] is the average over the possible outcomes.

Hall, R. E. (1978), Journal of Political Economy: if households use all they know, past information cannot predict the change in consumption, apart from the trend set by the interest rate.

A famous test, in the textbook's case study: spending falls sharply at retirement, an event everyone anticipates. Aguiar and Hurst (2005, Journal of Political Economy) used food diaries and found that the food people actually eat does not fall; retirees spend more time shopping and cooking and pay less for the same meals. Consumption and expenditure are not the same thing.

Ask: name an anticipated change in your income. Did your spending change when it arrived?

## Risk makes people save, even when their income is low

| Income of Irving in the future | the average | consumption today |
|:----------------------------------------|:-----:|:-----:|
| 5, for sure | 5 | 3 |
| 3 or 7, with equal chance | 5 | [2.44] |

- Very low consumption hurts a lot. So the bad case weighs more than the good one.
- Irving consumes 0.56 less today, to be ready for the bad case. This is **precautionary saving**.

[When the future becomes more risky, households save more, even if they expect the same income.]

The expected Euler equation of this example is 1/c = ½ · 1/(4 − c) + ½ · 1/(8 − c), where c is consumption today. Show it only if students ask where 2.44 comes from.

The worked example of the Model overview with R = 0, β = 1 and the baseline incomes. In the bad case c_future = 3 + (1 − c_today) = 4 − c_today; in the good case 8 − c_today. Multiply out: c² − 9c + 16 = 0, whose root below 4 is (9 − √17)/2 = 2.4384.

Numbers: the book chapter's Check 7: grid search 2.4384; precautionary saving 0.5616; both sides of the expected Euler equation 0.4101.

Carroll (1997, Quarterly Journal of Economics) shows that with income risk many households keep a small "buffer stock" of savings and behave like hand-to-mouth consumers in between.

This closes Act II. Next: what the data say about debt, saving and wealth.

# Debt, saving and wealth in the data

[Act III]

## Household debt

[How much have households in the United States borrowed since 1970, compared with the size of the economy?]

Ask: in 1970, was the debt of U.S. households closer to a quarter, a half or all of a year's GDP? And at the peak? Collect guesses.

## U.S. household debt doubled relative to GDP before 2008, then fell

[Data: Federal Reserve Board, Financial Accounts of the United States, household debt ([`CMDEBT`](https://fred.stlouisfed.org/series/CMDEBT)); BEA, GDP ([`GDP`](https://fred.stlouisfed.org/series/GDP)), via FRED. Chart inspired by Fig. 16.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask before you point: how much did households owe in 1970, compared with the GDP of one year? A quarter, a half, or all of it?

How to read it: the debt of U.S. households and nonprofit organizations (mostly mortgages, plus consumer credit), divided by nominal GDP, in percent, quarterly since 1970. The arrow marks the peak. Hover to read any quarter.

Point at three phases: below 50 percent until the mid-1980s; a steady climb, then a steep one in the 2000s housing boom; the fall after 2008 as households paid down debt or defaulted.

Point at 2020: the jump is a GDP effect. Output collapsed in the pandemic while debt did not.

## Debt peaked at 98% of GDP and is now back at the level of the late 1990s

| Debt of U.S. households | percent of GDP |
|:-------------------------|:-----:|
| before 1985, at most | 48.4% |
| 2000 | 68.8% |
| peak, first quarter of 2008 | [98.0%] |
| second quarter of 2026 | 65.7% |

[To borrow against future income can be rational. The question is what households expected from their income and from their houses.]

After 2008, households paid back debt or defaulted: 77.7 percent in 2014 and 72.8 percent in 2019. The average of 2008 was 2.28 times the average of 1970. The boom in household debt was one half of the balance-sheet crisis of Chapter 10.

Numbers: the book chapter's Fig. 3 key numbers. The textbook says "about 67 percent" in 2000 (our 68.8) and "nearly 100 percent by 2009" (our peak 98.0 in 2008Q1, 97.1 on average in 2009).

Data hygiene, a teaching moment from the book chapter (its second chart for Fig. 3, not shown here): FRED now reports this debt series in millions of dollars but GDP in billions, so a naive ratio gives 42,928 percent in 1970Q1. Always check units. And the 2023 revision of GDP lowered the ratio after 2000 by up to 3.2 points: a larger denominator, a smaller ratio.

Mian, Rao and Sufi (2013, Quarterly Journal of Economics) show that the U.S. counties that lost the most housing wealth in the bust, above all those with highly indebted households, cut their spending most.

## Household debt around the world

[Did households in other countries also borrow a lot before 2008? Did they pay it back later?]

Ask: name a country whose households you think owe more than a year of GDP today. Collect two or three guesses before the chart.

## Some countries deleveraged after 2008; others kept borrowing

[Data: Bank for International Settlements, total credit statistics, credit to households and NPISHs, percent of GDP ([`WS_TC`](https://data.bis.org/topics/TOTAL_CREDIT)). Chart inspired by Fig. 16.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: household debt in percent of GDP for 43 countries, quarterly, from the BIS. The chart opens on the United States; the buttons show a group (the G7, a region, all), and a click on a country in the legend adds or removes it. The axis widens to 140 percent when needed.

Do live:

1. "Textbook": the U.S. BIS series peaks at 98.4 percent in 2007Q4 and is 67.2 percent in 2026Q1, on average 1.3 points above the Federal Reserve ratio.
2. Add Spain and Ireland from the legend: big booms and big deleveraging.
3. Click "All", then point at Australia, Switzerland and Canada at the top, and China rising from the bottom.

## Spain and Ireland paid down their debts; Australia and Canada did not

| Household debt, percent of GDP | then | now |
|:-----------------------------------|:-----:|:-----:|
| Ireland, since 2009 | [117.4%] | 26.3% |
| Spain, since 2010 | 85.7% | 42.5% |
| China, since 2006 | 11.3% | 57.5% |

- Today, households owe more than one year of GDP in Switzerland (127.0%) and Australia (114.1%), and about one year in Canada (100.0%).
- In Ireland, foreign firms report large profits, so its GDP is high. This makes the ratio smaller.

[A ratio to GDP can fall because debt fell, or because GDP rose. Always check both.]

Numbers: the book chapter's "Beyond the United States" notes for Fig. 3.

Countries with high and rising ratios had long house-price booms without a bust of the U.S. kind. High debt is not by itself a crisis: what matters is who holds it, at what interest rate, and what happens to house prices and incomes.

For policy students: several of these countries (Canada, Australia, Sweden) tightened mortgage rules in the 2010s, such as limits on loan-to-value ratios, to slow household borrowing.

## A crisis comes to Ireland

[Notebook question 6 · 3 minutes]

[In 2007, households in Ireland saved less than 1 percent of their income. From 2007 to 2009, unemployment rose from 5 to 13 percent.]

1. **Predict.** How much did they save in 2009: nothing, about 4 percent, or more than 10 percent?
2. **Test.** Run the cell. Point at 2007 and at 2009 on both lines.
3. **Explain.** Why does saving move this way in a crisis? In Germany, unemployment fell. What do you see there?

[**Finished early?** Write **"Greece"** in the place of **"Germany"**. How can households live like that after 2009?]

People who lose their job save less. Ask what the others do, who still have a job or a large debt. The saving rate here is net, in percent of income after taxes.

The next slides give the answer. Collect predictions first.

## Saving in Ireland rose from 0.4 to 11.2 percent

| Average of the year | saving rate, 2007 | saving rate, 2009 | unemployment, 2007 | unemployment, 2009 |
|:-------------------|:-----------:|:-----------:|:-----------:|:-----------:|
| Ireland | 0.4% | [11.2%] | 5% | 13% |
| Spain | 1.8% | 7.8% | 8% | 18% |
| Germany | 10.7% | 10.4% | 9% | 7% |

- **Fear** can be one reason. Those who still have a job may save for a bad year.
- **Debt** can be another one. Households in Ireland owed 117% of GDP, and to pay back is to save.

[The pattern fits **precautionary saving**. It does not prove it, because both reasons came together.]

Compare with the predictions of the room. Many say "nothing", because times were hard.

The numbers are net saving in percent of income after taxes (OECD), and the harmonized unemployment rate, as the average of the twelve months (OECD, through FRED): Ireland 5.0 and 12.7, Spain 8.3 and 17.9, Germany 8.6 and 7.4 percent. In Germany, unemployment fell, and the saving rate hardly moved.

People who lose their job save less. So the rise comes from the others.

Do not say that fear explains it all. In these numbers, those who pay back a debt save. In practice problem 5 of the book, saving rose from 2007 to 2009 in 20 of 25 countries, and it rose more where households had borrowed more (correlation 0.54). Fear and debt arrived in the same years, so this graph cannot tell them apart.

Finished early: the saving rate of Greece was 3.7 percent in 2009, and it fell to −16.5 percent in 2013. Households spent more than their income, and lived on their wealth or on loans. A possible reason: in the deep recession, many households could not save more.

## The personal saving rate

[What share of their income after taxes have households in the United States saved since 1970?]

The personal saving rate is personal saving divided by disposable income, income after taxes. Ask: is it closer to 2, 10 or 25 percent today? What happened in 2020?

## U.S. households saved less and less for two decades

[Data: BEA, Personal Saving Rate ([`PSAVERT`](https://fred.stlouisfed.org/series/PSAVERT)), via FRED; quarterly values are averages of the monthly data. Chart inspired by Fig. 16.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: personal saving as a percent of disposable income. The buttons switch between quarterly averages (as in the textbook) and the monthly data; the title reports the highest and lowest values.

Do live:

1. "quarterly": highest 24.2 percent in 2020Q2, lowest 1.8 percent in 2005Q3.
2. "monthly": highest 31.8 percent in April 2020, lowest 1.4 percent in July 2005. Monthly data are noisier; averaging over a quarter smooths out the extremes.
3. Back to quarterly: point at the slide from the early 1980s to 2005, and at the rise after 2008.

## Saving fell from 12% to 2.5%, then rose in the crisis and in the pandemic

| U.S. personal saving rate | |
|:-----------------------------------|:-----:|
| average of the 1970s | [12.2%] |
| average of 2005 to 2007, the housing boom | [2.5%] |
| second quarter of 2009, the crisis | 6.8% |
| second quarter of 2020, the pandemic | 24.2% |
| second quarter of 2026 | 4.4% |

[Saving can move with fear and with what people can buy, and not only with income.]

Numbers: the book chapter's Fig. 4 key numbers. The textbook says "more than 10 percent" in the 1970s and early 1980s and "around 3 percent" by the mid-2000s. The values after 2000 are up to about 2 points lower than in the textbook's figure, because the 2023 revision of the national accounts lowered measured saving: the low is now closer to 2.5 percent. The textbook exercise's 2007 average of the months: 2.5 percent.

The pandemic saving is not a precautionary story alone: travel, restaurants and services were closed, so forced saving played a big role. Then the excess savings were spent in 2021–22, one of the explanations of the inflation of Chapter 10.

Latest month: 4.1 percent in August 2026.

In 2020, many purchases were not possible, and transfers raised income. The rate then fell to 2.6 percent in the middle of 2022. The average of 1980 to 1984 was 11.2 percent.

## Fast growth and saving in China

[Notebook question 7 · 4 minutes]

[From 2000 to 2022, income in China grew by about 8 percent a year. In the graph, each point is a country, and the line is the model.]

1. **Predict.** In the model, does such a household save or borrow? Can patience change this?
2. **Test.** Run the cell. Read what the model says about China, above the graph. Then move **beta** from 1 to 1.5 (very patient).
3. **Explain.** What do households in China really do? Why, if they expect to be richer?

[**Finished early?** Write **"South Korea"** in the place of **"China"**. Is the model closer there?]

The line falls: a household that will be richer has less reason to save today. It leaves the graph at the bottom before it reaches China, so the text gives the number. With beta above 1, the future counts more than today. Ask what the second act said about risk and about loans.

The next slides give the answer. Collect predictions first.

## Saving rates differ a lot across countries, and the one of China is the highest

[Data: OECD, National Accounts at a Glance, net household saving, percent of net disposable income ([`DSD_NAAG@DF_NAAG_V`](https://data-explorer.oecd.org/), `B8NS1M`). Chart inspired by Fig. 16.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: annual net household saving as a percent of net disposable income, from the OECD, for 35 countries. It is close to the BEA's definition: for the U.S. the OECD's rate is on average 0.2 points above the yearly average of the monthly BEA data. The chart opens on the U.S.; the buttons show groups; the legend adds or removes a country. The zero line marks dissaving.

Do live:

1. Add China from the legend: the country of the last question.
2. Add Japan: the long fall.
3. Add Germany and France: steady high saving.
4. Add Greece: below zero since the debt crisis.

## Households save little in Japan today, and Greece lives on its wealth

| Household saving, percent of income | then | later |
|:-----------------------------------|:-----:|:-----:|
| Japan, 1994 and 2024 | 12.8% | [0.7%] |
| Greece, 2009 and 2013 | 3.7% | [−16.5%] |
| United States, 2005 and 2009 | 2.3% | 5.9% |

- Japan aged. Retired people spend their savings, as the life cycle says.
- Germany and France saved 8% to 16% in every year since 1995.

[Saving did not fall everywhere before 2008. The fall in the United States was not a trend of the whole world.]

Numbers: the notes on Fig. 4 in the book chapter, "Beyond the United States" (OECD data), and the class notebook for Greece and the United States in 2009. These OECD rates for the United States are a little different from the ones of Fig. 4.

In 2020 saving rose in almost every country, by 8 to 12 points in the United States, Japan, the United Kingdom, and Canada: an effect of the pandemic, and not only of policy in the United States. Chinese households saved 28 to 39 percent of their income in every year since 1992.

Practice problem 3 asks how much of the fall in Japan the life cycle can explain.

## China saves more than a third of its income, and patience does not explain it

| China, 2000 to 2022 | saving, percent of income |
|:------------------------------------------|:-----:|
| the model, with $\beta = 1$ | −56% |
| the model, very patient, with $\beta = 1.5$ | −25% |
| the data | [35%] |

- The model says: borrow, because you will be richer. Households do the opposite.
- Two ideas may help: risk without good insurance, and loans that are hard to get.

[A simple model is useful here because it shows what is missing.]

Compare with the predictions of the room. The numbers are the ones of the class notebook. Income grew by 7.8 percent a year. In the model each period has ten years, and the interest rate is 0: 1 − (1 + 1.078^10)/2 = −0.56. With β = 1.5 the line is still at −25 percent. The correlation of the 28 points is 0.55, and without China it is −0.07: in the other 27 countries, growth and saving show no pattern.

Finished early: income in South Korea grew by 3.2 percent a year. The model says −18.5 percent, and the data say 4.8 percent. The distance is smaller, but the sign is wrong there too.

Why does China save so much? Candidate explanations, all debated: a thin social safety net and high costs of health care and education (precautionary saving; Chamon and Prasad, 2010, American Economic Journal: Macroeconomics); the one-child policy and rising sex ratios, with families saving to improve their sons' marriage prospects (Wei and Zhang, 2011, Journal of Political Economy); and borrowing constraints in an underdeveloped credit market. The textbook returns to the puzzle in Chapter 19, on trade.

## Household wealth

[Households in the United States borrowed more and saved less for decades. Did they get poorer, compared with their income?]

Net worth is everything households own (houses, stocks, bonds, deposits) minus everything they owe. Ask: compared with 1970, is household net worth today a smaller or a larger multiple of a year's income?

## Yet U.S. household wealth rose from 5 to more than 8 years of income

[Data: Federal Reserve Board, Financial Accounts of the United States, household and nonprofit net worth as a percent of disposable income ([`HNONWPDPI`](https://fred.stlouisfed.org/series/HNONWPDPI)), via FRED. Chart inspired by Fig. 16.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Net worth is everything that households own (houses, stocks, bonds, deposits) minus everything that they owe. Ask first: after decades with more debt and less saving, are households poorer than in 1970?

How to read it: household net worth divided by one year of disposable income, quarterly. A value of 5 means households own five years of income. Three arrows mark turning points: the dot-com peak, the housing peak and the financial crisis.

Point at the rise of the late 1990s (stock prices), the housing boom and bust, and the climb since 2012 to a new high.

## Wealth rose with stock and house prices, even as saving fell

| Net worth of U.S. households | years of income |
|:-----------------------------------|:-----:|
| 1970 | about 5 |
| end of 2006, the housing peak | [6.76] |
| second quarter of 2009, the crisis | 5.45 |
| second quarter of 2026 | [8.28] |

- Wealth can grow by saving, or by **capital gains**: what you own gets a higher price.
- In the model, a higher $\bar{X}$ means more spending.

[When prices of houses and stocks rise, households feel richer and have less reason to save.]

Numbers: the book chapter's Fig. 5 "What to notice" and title (5.0 to 8.3).

The textbook's explanation: the balance of your 401(k) can rise because you save more each month, or because the assets in it gain value. The stock booms of the 1980s and 1990s and the housing boom before 2008 may have made households feel rich enough to save less and borrow more.

A caveat: capital gains on houses are partly a gain for owners and a loss for future buyers, who must pay more. The economy as a whole is not richer because the price of the existing stock of houses rises.

## A low saving rate does not mean households are getting poorer

[Households in the United States save almost nothing, so their wealth must fall.]

[Saving is what they add from income. Wealth also moves with the prices of houses and stocks. In 2005 to 2007, the saving rate was only [2.5%], and wealth reached a peak of 6.76 years of income.]

The distinction between stocks and flows recurs throughout the book: debt versus the deficit (Chapter 1), capital versus investment (Chapter 5).

The other side: wealth that rests on asset prices can vanish fast. In the crisis the ratio fell from 6.76 to 5.45, and households then saved more (Fig. 4). The first number is the fourth quarter of 2006, and the second one is the second quarter of 2009. Wealth is also very unequally distributed: a high aggregate ratio says nothing about the typical household's buffer.

## Wealth and saving together

[If households save less when they feel wealthy, what should a chart of saving against wealth look like?]

[Each point is one quarter since 1970, with wealth across and the saving rate up. Predict the sign of the correlation. Do the 2020s fit the pattern?]

Ask students to sketch the cloud on paper: upward, downward, or flat. And where the pandemic quarters will sit.

## Households saved less when they were wealthier

[Data: Federal Reserve Board ([`HNONWPDPI`](https://fred.stlouisfed.org/series/HNONWPDPI)) and BEA ([`PSAVERT`](https://fred.stlouisfed.org/series/PSAVERT)), via FRED. Chart inspired by Figs. 16.4 and 16.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: one point per quarter, wealth (net worth over disposable income) across, the personal saving rate up, colored by decade. The line is the best-fitting straight line through all the points. Hover for the quarter; click a decade in the legend to hide it.

Do live:

1. Point at the 1970s and 1980s at the upper left, and the 2000s and 2010s at the lower right.
2. Click "2020s" in the legend to hide it: the downward cloud is clearer.

## The cloud slopes down, but a correlation is not a cause

- The answer is negative. In [226] quarters, the correlation of saving and wealth is [−0.56].
- The 2020s are high on both axes. Saving in the pandemic had little to do with wealth.
- There is a second reading: households expected a higher income. But this story says that China saves little.

[The wealth effect fits the facts of the United States. Loans and age move saving too.]

Numbers: the book chapter's merge of the saving and wealth series: 226 quarters, correlation −0.56.

Why a correlation is not proof: both series respond to other forces. Easier credit (mortgage refinancing, home-equity loans) raises house prices and lets households spend more at the same time. An aging population, interest rates and the share of income going to high savers also move both.

Mian, Rao and Sufi (2013) is one attempt to isolate the wealth effect, using differences across U.S. counties in the house-price bust.

## Household wealth around the world

[Did household wealth rise faster than income in other countries too, or only in the United States?]

Ask: which country do you expect had the largest housing-driven rise in wealth before 2008? Collect guesses (Spain, Ireland, the U.K. are common).

## Wealth rose relative to income almost everywhere

[Data: OECD, National Accounts at a Glance, household balance sheets: net financial worth, dwellings and land over disposable income ([`DSD_NAAG@DF_NAAG_V`](https://data-explorer.oecd.org/)). Chart inspired by Fig. 16.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: annual household net worth (net financial worth plus dwellings and the land under them) in years of disposable income, for 26 OECD countries, from 1995 at the earliest. For the U.S. it is within 9 percent of the Federal Reserve ratio of Fig. 5. The chart opens on the U.S.; buttons and legend add countries; the axis widens when a country leaves the 3-to-9 range.

Do live:

1. Add Spain: a boom and a bust.
2. Add Sweden and Denmark: a long climb.
3. Add the United Kingdom: a sharp fall after 2020.

## Housing booms raised wealth fast, and higher interest rates cut it

| Household wealth, years of income | | | |
|:-----------------------------|:-----:|:-----:|:-----:|
| Spain, 1995, 2007, and 2012 | 6.0 | [11.6] | 8.9 |
| Sweden, 1995 and 2021 | 2.8 | 10.2 | |
| United Kingdom, 2020 and 2024 | 8.8 | 6.0 | |

- The peak of the United States before the crisis was only 6.9.
- When interest rates jumped in 2022, the numbers of Sweden and Denmark fell.

[Wealth is measured at market prices. So it moves with interest rates, and not only with saving.]

Numbers: the book chapter's "Beyond the United States" notes for Fig. 5.

The link to the model: a higher interest rate lowers the present value of future income (human wealth) and, through asset prices, of houses, stocks and pensions (financial wealth). Both are wealth effects that lower consumption: one channel of monetary policy in Chapter 12.

Data lesson: the U.K. drop is partly an accounting change in the value of defined-benefit pension promises, which are discounted at market interest rates.

Denmark reached 12.3 years of income in 2021. Much of the fall in the United Kingdom is a lower value of pension promises, because interest rates rose.

## Should stimulus checks go to the households that cannot borrow?

[In a recession, the government sends checks to households. Who should get them, if spending has to rise fast?]

### What the model says
- Those who can borrow spend half, or $1/T$.
- Those who cannot borrow spend all.
- So send the checks to households with little wealth.

### What it leaves out
- Some rich owners of houses have no cash.
- To find the right households takes time and data.
- The average MPC is contested.

The model's numbers are the MPC table: 0.5 when Irving can borrow, 1.0 when he cannot; 1/T with many periods.

The evidence. Johnson, Parker and Souleles (2006, American Economic Review) use the random timing of the 2001 tax rebate checks and find that households spent a sizeable share on nondurable goods within months of receipt, far more than the permanent-income model predicts, and most among households with little liquid wealth. Parker, Souleles, Johnson and McClelland (2013, American Economic Review) find similar responses to the 2008 stimulus payments, with large additional spending on durables such as cars. Kaplan and Violante (2014, Econometrica) explain why: many households own houses or retirement accounts but keep little cash, so they behave as if constrained. Shapiro and Slemrod (2003, American Economic Review) asked households directly in 2001, and only a minority said they would mostly spend the rebate. The size of the average MPC is contested.

The class has seen one number too: consumption rose by 16 cents for each extra dollar in March 2021. It is not an MPC, because the country was also coming back from the pandemic.

Ask the policy students: a flat check to everyone or a larger check to fewer households? What do you gain and lose?

## Does a tax cut paid for by borrowing raise spending?

[The government cuts taxes today and borrows; taxes must rise later. Will households spend the tax cut?]

### What the model predicts
- If households can borrow and pay the later taxes: no. Total wealth $\bar{X}$ does not change.
- If they are constrained: they spend it all.

### What it leaves out
- Later taxes may fall on other people, or on the next generation.
- Households may not see, or believe, the future tax rise.
- Evidence on full Ricardian saving is weak.

The model: Ricardian equivalence and the last row of the MPC table: 0.0 when Irving can borrow, 1.0 when he cannot.

The research. Barro (1974, Journal of Political Economy) argued that if parents care about their children, even taxes on the next generation count, so government bonds are not net wealth. Bernheim (1987, NBER Macroeconomics Annual) reviews the theory and the evidence and finds strong reasons to doubt full equivalence. The studies of the slide on stimulus checks also reject full Ricardian behavior for many households. Still, few economists think the offset is zero: some households do save tax cuts they expect to be reversed.

Chapter 18 returns to government debt and deficits.

Ask the policy students: would you expect more Ricardian behavior from a government with a high debt, or a low one? (Arguably from a high one: households can see the future tax bill coming.)

## Should saving for retirement be the default?

[Many workers reach retirement with little saved. Should employers enroll them in a pension plan unless they opt out?]

### What the model predicts
- A life-cycle saver builds wealth while working and spends it in retirement.
- A default should not matter: a rational saver picks the same plan.

### What the evidence shows
- Defaults matter a lot: inertia keeps people where they start.
- Present bias: people plan to save, but tomorrow.
- A default can also lock people into a low rate.

The model: the life-cycle check (save 0.333 a year for 40 years; peak wealth 13.3 years of income). In the model the default enrollment of a plan is irrelevant.

The research. Madrian and Shea (2001, Quarterly Journal of Economics) studied a U.S. firm that switched new hires to automatic enrollment in its 401(k) plan: participation jumped to nearly everyone, but many workers stayed at the default contribution rate and default fund. Thaler and Benartzi (2004, Journal of Political Economy) designed "Save More Tomorrow", in which workers commit in advance to save part of future raises; saving rates rose sharply. Laibson (1997, Quarterly Journal of Economics) models present bias: people are especially impatient about the present, so they borrow too much and save too little by their own standards. Chetty, Friedman, Leth-Petersen, Nielsen and Olsen (2014, Quarterly Journal of Economics) find in Danish data that most people are passive: automatic contributions raise total saving, while tax subsidies mostly move savings between accounts.

The U.K. made automatic pension enrollment national law in 2012 ("auto-enrolment"); the U.S. SECURE 2.0 Act of 2022 requires it for many new plans.

Ask the policy students: is a default a gentle nudge or a paternalistic choice? Who sets the default rate?

## "No one solves an Euler equation"

[A skeptic says: "Real people do not compute present values. They spend their paycheck, borrow with expensive credit cards, and forget to save. A model of a perfect planner is useless."]

[Reply: the model is the measure for all these cases. Wealthy households smooth much as it says. The large differences come from missing loans, from risk, and from impatience about today. Each one is a small change of the same model.]

Without the measure we cannot tell a missing loan from a mistake. Impatience about today is present bias: people plan to save, but tomorrow.

Take the objection seriously: behavioral economics documents real departures (the textbook's case study). People borrow at high credit-card rates while holding low-yield savings; defaults and framing change saving (Madrian and Shea, 2001); Laibson's (1997) present bias makes spending sensitive to income.

The reply rests on Act II: a borrowing constraint (equation 9), precautionary saving (the 3 → 2.44 example) and present bias are all modifications of the same lifetime problem, and they explain why MPCs are high for low-wealth households. The textbook's summary of the household evidence: the permanent-income model describes well-off households well; many poorer households have a high MPC; and households are heterogeneous.

Like the Solow model for growth, the neoclassical consumption model is a workhorse: wrong in details, right in its main logic (consumption follows lifetime resources), and the base on which richer models are built.

Ask: name one of your own spending decisions that the model explains well, and one it does not.

## Two minutes about the households of one country

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of the households of one country, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: did its households borrow more since 2000, and do they save more or less than the model says?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. Some countries, such as Bolivia, have no numbers for households alone. The title and the text of the graph then say what it shows. In the last graph each period has ten years, with the growth of the country.

This question has no answer in the slides. Every student brings a different one.

## Back to 2005: each part of this lecture explains a piece

| United States | 2005, quarter 3 | 2009, quarter 2 | What we learned |
|:-------------------------------------|:-----------------:|:-----------------:|:-----------------------|
| Wealth, years of income | 6.6 | 5.5 | less reason to save |
| Household debt, % of GDP | 89% | 98% | easy loans |
| Unemployment rate | 5.0% | 9.3% | little fear |
| Saving rate | [1.8%] | [6.8%] | the result |

[They had reasons. But the averages hide who borrowed, and that decides who gets hurt when prices fall.]

Return to the number of the first slide and to the explanations on the board. Ask one student to answer with the three acts, in three sentences.

The last column is about 2005: wealth was high, so there was less reason to save. Loans were easy to get until 2008. People had little fear of losing their job, so they saved little as a precaution.

Act I: consumption follows total wealth. In the third quarter of 2005, net worth was 6.59 years of income, and in the second quarter of 2009 it was 5.45.

Act II: a household that expects more can borrow. Debt rose from 80 percent of GDP at the start of 2003 to 98 percent in 2008. When people see that others lose their jobs, risk rises, and in the model precautionary saving rises too.

Act III: from 2005 to 2009, wealth fell, unemployment rose, and saving rose. Debt stopped rising in 2008. The third quarter of 2005 has the lowest saving rate since 1970.

This is an explanation that fits, and not a proof. Many things changed at once.

What the class cannot explain with averages: which households borrowed. Mian, Rao, and Sufi (2013) look at counties. Where households had large debts and lost housing wealth, they cut their spending most.

Sources: Federal Reserve Board, Bureau of Economic Analysis, and Bureau of Labor Statistics, through FRED. The unemployment rate is the average of three months.

## What to remember from this chapter

- **Total wealth:** the present value of spending equals financial plus human wealth, $\bar{X}$.
- **The Euler equation:** people smooth consumption. With log utility, $c_{\text{today}} = \bar{X}/(1+\beta)$.
- **The MPC:** it is $1/T$ for those who can borrow, and 1 for those who cannot. Ricardian equivalence holds only for the first.
- **Risk:** in the model, it raises saving. The jump in Ireland, from 0.4% to 11.2%, fits this.
- **Data:** saving can fall while wealth rises, because prices of houses and stocks rise.

Ask each student to write one sentence answering the opening question: how do households decide how much to spend today and how much to save? A good answer: they spend a share of their lifetime wealth, so they borrow when young or temporarily poor and save the rest of a windfall, unless they cannot borrow or fear a fall in income, in which case they spend what they have.

For the policy students, three habits: ask whether an income change is temporary or permanent; ask whether the people who receive it can borrow; and ask who pays the bill later.

##

Walk the three branches of the mind map in about a minute each: a lifetime budget (cyan), the Euler equation and its lessons (lavender), debt, saving and wealth in the data (green). Click the image to zoom in.

## Households spend out of the wealth of a lifetime. Loans and risk decide who spends the next dollar

[Next: Chapter 17, Investment]

This chapter turned consumption from a fixed share of income into a choice over a lifetime. The next chapter does the same for the other big private spending decision: investment by firms, which compare the return on new capital with the real interest rate, the same price that appeared in the Euler equation.

## Sources: data and figures

- **Figs. 1 and 2, utility and smoothing.** Model figures: log utility, the baseline Irving of the book chapter. Adapted from Figs. 16.1 and 16.2 in Jones (2024).
- **Fig. 3, household debt.** Federal Reserve Board, Financial Accounts of the United States (Z.1, table B.101), [`CMDEBT`](https://fred.stlouisfed.org/series/CMDEBT); BEA, [`GDP`](https://fred.stlouisfed.org/series/GDP), via FRED; BIS total credit statistics ([`WS_TC`](https://data.bis.org/topics/TOTAL_CREDIT)) for 43 countries. Inspired by Fig. 16.3 in Jones (2024).
- **Fig. 4, saving.** BEA, Personal Saving Rate ([`PSAVERT`](https://fred.stlouisfed.org/series/PSAVERT)), via FRED; OECD, National Accounts at a Glance (`DSD_NAAG@DF_NAAG_V`, `B8NS1M`), [OECD Data Explorer](https://data-explorer.oecd.org/), for 35 countries. Inspired by Fig. 16.4 in Jones (2024).
- **Fig. 5, wealth.** Federal Reserve Board, [`HNONWPDPI`](https://fred.stlouisfed.org/series/HNONWPDPI), via FRED; OECD household balance sheets (`LES1M_BF90_POP`, `LES1M_N111N_POP`, `LES1M_N211N_POP`, `B6GS1M_POP`) for 26 countries. Inspired by Figs. 16.4 and 16.5 in Jones (2024).
- **Questions of the class.** Income and consumption in 2021: BEA, through FRED. Unemployment: U.S. Bureau of Labor Statistics and OECD, through FRED. Saving in Ireland, Spain, and Germany: OECD national accounts. Growth and saving in 28 countries: Penn World Table 11.0 (Feenstra, Inklaar and Timmer 2015) and OECD.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton. **Book chapter**, with the data, code, derivations and every figure: [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 16](https://quarcs-lab.github.io/macro102-site/notebooks/ch16-consumption.html).

## Sources: research cited

- **Consumption theory.** Friedman, M. (1957), *A Theory of the Consumption Function*, Princeton University Press; Modigliani, F. and R. Brumberg (1954), in K. Kurihara (ed.), *Post-Keynesian Economics*, Rutgers University Press; Hall, R. E. (1978), *Journal of Political Economy* 86(6); Carroll, C. D. (1997), *Quarterly Journal of Economics* 112(1); Aguiar, M. and E. Hurst (2005), *Journal of Political Economy* 113(5).
- **Stimulus and the MPC.** Johnson, D. S., J. A. Parker and N. S. Souleles (2006), *American Economic Review* 96(5); Parker, J. A., N. S. Souleles, D. S. Johnson and R. McClelland (2013), *American Economic Review* 103(6); Kaplan, G. and G. L. Violante (2014), *Econometrica* 82(4); Shapiro, M. D. and J. Slemrod (2003), *American Economic Review* 93(1).
- **Ricardian equivalence.** Barro, R. J. (1974), *Journal of Political Economy* 82(6); Bernheim, B. D. (1987), *NBER Macroeconomics Annual* 2.
- **Saving behavior.** Laibson, D. (1997), *Quarterly Journal of Economics* 112(2); Madrian, B. C. and D. F. Shea (2001), *Quarterly Journal of Economics* 116(4); Thaler, R. H. and S. Benartzi (2004), *Journal of Political Economy* 112(S1); Chetty, R., J. N. Friedman, S. Leth-Petersen, T. H. Nielsen and T. Olsen (2014), *Quarterly Journal of Economics* 129(3).
- **Wealth and China.** Mian, A., K. Rao and A. Sufi (2013), *Quarterly Journal of Economics* 128(4); Chamon, M. D. and E. S. Prasad (2010), *American Economic Journal: Macroeconomics* 2(1); Wei, S.-J. and X. Zhang (2011), *Journal of Political Economy* 119(3).

## Three questions that the book answers

1. In 2001, a law promised checks to households, and they came weeks later. Why does it matter when people spent the money? (Practice problem 2)
2. Japan grew older, and its households save much less. How much of this can the life cycle explain? (Practice problem 3)
3. An insurance for the unemployed makes the future less risky. How much more do households spend today? (Practice problem 7)

[Read and run Chapter 16 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch16-consumption.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
