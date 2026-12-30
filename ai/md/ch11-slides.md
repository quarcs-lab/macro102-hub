# Lecture slides: 11. The IS Curve

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch11/

## In 2022–23 the real interest rate rose by 3.4 points, and unemployment did not move

[3.4 points]
[The rise of the real interest rate (after inflation) in the United States from December 2021 to October 2023. Unemployment was 3.9% in both months.]

[A higher interest rate should cool the economy. Why did this one not cause a slump?]

Ask the room: when interest rates go up, who in your family or in your firm changes plans? A car, a house, a new machine? Collect two or three answers.

Leave the question of the slide open. The class comes back to it before the end.

Open with the puzzle. The numbers come from practice problem 3 of the book chapter: the 10-year inflation-indexed Treasury yield (FRED series DFII10), a market measure of the real interest rate, averaged about −1.0 percent in December 2021 and about 2.4 percent in October 2023. Between those months the Federal Reserve raised its target range for the federal funds rate from 0–0.25 percent (March 2022) to 5.25–5.50 percent (July 2023). The U.S. unemployment rate was 3.9 percent in both months.

Do not answer the puzzle now. In Act II the room can compute what the simplest IS curve predicts for this rise. In Act III a skeptic uses that number against the curve, and then the class answers.

## Today: three questions

- **How does the interest rate reach output?** Investment, the six equations of demand, and the IS curve.
- **What moves the economy along the curve, and what shifts it?** Interest rates, demand shocks, a new technology, and the multiplier.
- **Why is consumption so smooth, and what can fiscal policy do?** The life cycle, payments to households, and the program of 2009.

These are the three acts of the deck and the three branches of the mind map on the title slide.

Do not give the results yet. Students find most of them in the notebook.

Short-run output is the word of Chapter 9: how far output is above or below potential output, in percent. Say it once more now.

Where we are in the book: Chapter 9 measured the short run (the output gap, the Phillips curve, Okun's law). This chapter builds the first block of the short-run model. Chapter 12 adds how the central bank sets the real interest rate (the MP curve) and puts the pieces together.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch11/ch11-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch11-the-is-curve.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch11/ch11-class-notebook.ipynb", "sections": {"11.1.1": ["The IS curve", "the-is-curve-1"], "11.1.2": ["The multiplier", "the-multiplier"], "11.1.3": ["Permanent income and consumption smoothing", "permanent-income-and-consumption-smoothing"], "fig1": ["Introducing the IS curve", "fig.-1-introducing-the-is-curve"], "fig2": ["The IS curve and its slope", "fig.-2-the-is-curve"], "fig3": ["An increase in the real interest rate", "fig.-3-an-increase-in-the-real-interest-rate-to-r"], "fig4": ["An aggregate demand shock", "fig.-4-an-aggregate-demand-shock"], "guide": ["What the model predicts", "what-the-model-predicts"], "rounds": ["Key numbers: the multiplier", "key-numbers-the-multiplier"], "fig5": ["The life-cycle model of consumption", "fig.-5-the-life-cycle-model-of-consumption"], "fig6": ["The unemployment forecasts of 2009", "fig.-6-unemployment-forecasts-from-the-congressional-budget-office"], "misses": ["Key numbers: forecasts against outcomes", "key-numbers-forecasts-against-outcomes"], "fig7": ["A reduction in the real interest rate", "fig.-7-a-reduction-in-the-real-interest-rate"], "fig8": ["Pessimistic consumers", "fig.-8-pessimistic-consumers"], "fig9": ["Improvements in information technology", "fig.-9-improvements-in-information-technology"], "end": ["Concluding remarks", "concluding-remarks"], "problems": ["Practice problems", "practice-problems"]}};

# Building the IS curve

[Act I]

## Investment means new things, not shares

[I buy shares of a firm, so I invest.]

[In this chapter, investment is spending on *new* houses, buildings, and machines. Somebody has to build them, so this spending creates work and income. When I buy shares, or an old house, only the owner changes.]

Students need this word for the whole class, and for the first question of the notebook. It is the investment I of Chapter 2: business structures, equipment, software and research, new housing, and changes of stocks of goods.

Ask: a family buys a house that is thirty years old. Is this investment? (No. Nothing new is built. A new kitchen in it is.)

## Houses and machines when money becomes expensive

[Notebook question 1 · 4 minutes]

[From late 2021 to late 2023, the real interest rate of the United States rose by 3.4 points. Investment has two large parts: new houses, and buildings and machines of firms.]

1. **Predict.** Which part fell from 2021 to 2023, in percent of GDP: houses, buildings and machines, or both?
2. **Test.** Run the cell. Compare 2021 with 2023.
3. **Explain.** Who pays for a house, and who pays for a machine? Why could one of them react more to the interest rate?

[**Finished early?** Write 2005 in the place of 2015. Which part fell first?]

The numbers are averages of a whole year, so 2021 is mostly before the rise, and 2023 is near its end. The third small line shows goods that firms made and did not sell yet. Leave it out.

The next slides give the answer. Collect predictions first.

## New houses fell from 4.8% to 4.0% of GDP, and machines did not fall

| United States, % of GDP | 2021 | 2023 | Change |
|:-----------------------------------|:------:|:------:|:------:|
| New houses | 4.8 | 4.0 | [−0.8] |
| Buildings and machines of firms | 13.0 | 13.9 | [+0.9] |
| All private investment | 17.9 | 18.1 | +0.2 |

- A family needs a large loan for a house. At a higher rate, some families wait.
- A firm also asks what the machine earns.

[The interest rate works through investment, but other things change too.]

Compare with the predictions of the room. Most people say that both fall.

The numbers are from the graph of the notebook (U.S. Bureau of Economic Analysis): houses 4.77 and 3.99, buildings and machines 13.01 and 13.93, all private investment 17.89 and 18.06 percent of GDP. The two parts do not add up to the total, because the change of stocks of goods is left out.

Be careful with the cause. Two years of data cannot prove that the interest rate moved the houses. In 2019, before the pandemic, houses were 3.8 percent of GDP, and buildings and machines 13.9 percent. So 2023 also looks like a return to normal after an unusual year. The table shows that one kind of investment fell and another did not. The rest of the act builds the simplest rule for both forces: what a loan costs, and what new capital earns.

The fast student with 2005: houses fell from 6.6 percent of GDP in 2005 to 4.8 in 2007, while buildings and machines still rose, from 12.4 to 13.5. Houses fell first.

Keep the table in mind. It returns at the end of the class.

## A higher real interest rate means less investment and less output

[Model figure: the IS curve with $\bar{a} = 0$, $\bar{b} = 2$, $\bar{r} = 5\%$ and an investment share of 17% at $R = \bar{r}$. Adapted from Fig. 11.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Now the model. Islandia is the imaginary country of the book. Ask first: the interest rate goes from 5 to 7 percent, and nothing else changes. What happens to investment, and what happens to output?

How to read it: short-run output Ỹ (percent above or below potential) across, the real interest rate R up. The line is the IS curve: each point pairs an interest rate with the output it produces. The slider picks the interest rate; the dot moves to it, and the title traces the chain from R to investment (as a share of potential output Ȳ) to output.

Do live:

1. Start at R = 5 percent: investment is 17 percent of potential output, and Ỹ = 0.
2. Move to 7: investment 13 percent, output 4 percent below potential. Ask for the chain in words.
3. Move down to 3: investment 21 percent, output 4 percent above potential.

Point at the convention: the equation makes output a function of the interest rate, yet output sits on the horizontal axis. Economists put the "price" (here, the price of borrowing) on the vertical axis, and in Chapter 12 the interest rate becomes something the model determines.

## Each point on the interest rate costs 2 points of investment, and so of output

| Interest rate $R$ | Investment, % of potential output | Short-run output $\widetilde{Y}$ |
|:----------:|:------------------:|:------------------:|
| 3% | 21 | +4% |
| 5% | 17 | 0 |
| 7% | [13] | [−4%] |

- A loan costs more, so fewer projects pay.
- Firms order fewer machines, and families order fewer houses.
- Those who build them produce less. So output falls.

[Fewer orders, less output. This is the short run.]

Numbers: the slider titles of Fig. 1 (R = 2 to 8 percent: investment 23 to 11 percent of potential, output +6 to −6 percent).

For home, or when the room is not sure about the chain. Some students say "output falls because firms produce less with less capital". That is a long-run effect. In the short run, the effect is through demand: fewer orders for machines and buildings, so the firms that make them produce less.

The slope here is 2: one percentage point on the interest rate moves investment by 2 points of potential output, and output by the same 2 points. The next slides show where the line comes from.

## Six equations: one identity and one rule for each use of output

$$Y = C + I + G + EX - IM$$

$$C = \bar{a}_c\bar{Y} \qquad G = \bar{a}_g\bar{Y} \qquad EX = \bar{a}_{ex}\bar{Y} \qquad IM = \bar{a}_{im}\bar{Y}$$

$$\frac{I}{\bar{Y}} = \bar{a}_i - \bar{b}\,(R - \bar{r})$$

[Four uses follow potential output, $\bar{Y}$. Only investment reacts to the interest rate, $R$.]

Read it from top to bottom. The first line says who buys the output. The second line has four simple rules: each buyer takes a fixed share of potential output. The third line is the only one with an interest rate.

The letters: C consumption, I investment, G government purchases, EX exports, IM imports, R the real interest rate. Ȳ is potential output. All of them are for the same period; the book writes a small t for it.

Six endogenous variables (Y, C, I, G, EX, IM) and six equations. A bar marks something the short-run model takes as given: the parameters, potential output Ȳ and the marginal product of capital r̄, both handed over by the long-run model (Chapters 5 and 6). R has no bar because Chapter 12 will make it endogenous; here we simply take it as given.

Why tie consumption to potential output rather than to actual output? Potential output is far smoother than actual output. In a recession that people expect to be temporary, Y falls but Ȳ hardly moves, and neither does consumption: households keep spending, for instance by running down savings. Act III gives the reason: the life-cycle and permanent-income theories.

The book's baseline shares, in percent of potential output: consumption 65, investment 17, government purchases 20, exports 12, imports 14. As rough U.S. benchmarks, consumption is close to two thirds of GDP and government purchases close to a fifth.

## A firm invests more when a machine earns more than a bond

$$\frac{I}{\bar{Y}} = \bar{a}_i - \bar{b}\,(R - \bar{r})$$

- $\bar{r}$ is the return on new capital, its **marginal product**. $R$ is what a loan costs, or what a bond pays.
- With $\bar{r} = 5\%$ and $R = 3\%$: borrow 100, earn 5, pay 3, and keep [2]. The firm invests more than usual.
- $\bar{b}$ says how strongly firms react to the gap.

[In the long run $R = \bar{r}$. In the short run, a central bank can open a gap.]

The example comes from the book chapter (r̄ = 5, R = 3); the textbook uses 15 and 10 percent. The usual share of investment is ā_i, 17 percent of potential output in Islandia.

Why can the two rates differ? In the long run firms keep adding capital until its marginal product falls to the interest rate (the Solow model of Chapter 5). But building factories takes time. A central bank can move R overnight, while r̄ changes only as new capital is built and put to work.

In the book, r̄ has no small t: on a balanced growth path the return on capital does not change. Ȳ has one, because potential output grows.

Ask: a firm sitting on cash does not need to borrow. Does the interest rate still matter for it? (Yes: the cash could be lent at R instead. R is the opportunity cost of using one's own funds.)

## Six equations become one line, in four steps

| Step | Reason |
|:----------------------------------------------------------|:------------------------------------------|
| $Y/\bar{Y} = \bar{a}_c + I/\bar{Y} + \bar{a}_g + \bar{a}_{ex} - \bar{a}_{im}$ | divide who buys the output by $\bar{Y}$ |
| $Y/\bar{Y} = \bar{a}_c + \bar{a}_i + \bar{a}_g + \bar{a}_{ex} - \bar{a}_{im} - \bar{b}\,(R - \bar{r})$ | put in the rule for investment |
| $\widetilde{Y} = \bar{a} - \bar{b}\,(R - \bar{r})$ | subtract 1; $\bar{a}$ is all the shares minus 1 |
| $\widetilde{Y} = 0 - 2 \times (7 - 5) = -4$ | Islandia with $R = 7\%$: output is 4% below potential |

[The third line is the **IS curve**. Short-run output $\widetilde{Y}$ depends on demand, and on the gap between two rates.]

Do it on the board, one line at a time, and let students say each reason. In the third line, short-run output is Ỹ = Y/Ȳ − 1, the word of Chapter 9. The letter ā is the sum of the five shares minus 1.

The full derivation is in the book chapter's Model overview, steps 1 to 4. In more detail:

1. Divide the identity by Ȳ, so every use of output becomes a share.
2. Substitute the five demand equations. Five of the six unknowns drop out.
3. Short-run output Ỹ, from Chapter 9, is the percent gap between actual and potential output, which equals Y/Ȳ − 1.
4. Subtract 1 from both sides and give the constant terms one name, ā.

ā is the aggregate demand shock: it packs the five demand shares into one number that says how far total spending at normal interest rates sits from potential output.

All quantities are in percent, so Ỹ = −2 means output 2 percent below potential.

## The curve has three letters, and Islandia begins at rest

| Share of $\bar{Y}$, % | Islandia |
|:----------------------------|:------:|
| consumption $\bar{a}_c$ | 65 |
| investment $\bar{a}_i$ | 17 |
| government $\bar{a}_g$ | 20 |
| exports $\bar{a}_{ex}$ | 12 |
| imports $\bar{a}_{im}$ | −14 |
| **total** | [**100**] |

- $\bar{a} = 0$, the **demand shock**: how far the five shares are from 100%.
- $\bar{b} = 2$, the **reaction**: how strongly investment follows the gap.
- $\bar{r} = 5\%$, the **return** on new capital.

[Normally the shares add up to 100%, so $\bar{a} = 0$. A shock pushes $\bar{a}$ away from zero for a while.]

Students need these three letters for all the questions with a model. In the notebook they are called a, b, and r_bar, and the interest rate is R.

The book chapter checks the curve in this way (check 1): for each interest rate it computes every use of output from its own equation, adds them, and compares with the IS curve. At R = 4, 5, and 7 percent, investment is 19, 17, and 13, all the shares together are 102, 100, and 96, and short-run output is +2, 0, and −4 percent. Both ways agree.

Step 5 of the Model overview: put Ỹ = 0 and R = r̄ into the IS curve, and ā = 0. Read through its definition, that means the five shares sum to one at potential: 65 + 17 + 20 + 12 − 14 = 100. So ā = 0 is the normal case, and shocks push it away from zero for a while.

The demand shares are illustrative; the textbook's own diagrams use ā = 0, b̄ = 2 and r̄ = 5 percent, which is our baseline.

## Firms that react more strongly

[Notebook question 2 · 3 minutes]

[Islandia is our imaginary country. New capital earns 5 percent, and the interest rate is 7 percent. So output is 4 percent below potential. Now firms react more strongly to the interest rate: b rises from 2 to 3.]

1. **Predict.** Does the line become steeper or flatter? Is output now 3, 5, or 6 percent below potential?
2. **Test.** Move the slider **b** from 2 to 3.
3. **Explain.** One point of the line does not move. Which one is it, and why?

[**Finished early?** Move **b** to 0.5. What can a central bank do in such a country?]

Many students read "more strongly" as "steeper". Ask them to sketch both lines first. The interest rate is on the vertical axis, and output is on the horizontal one.

The next slides give the answer. Collect predictions first.

## The sensitivity of investment turns the curve around one point

[Model figure: $\widetilde{Y} = \bar{a} - \bar{b}(R - \bar{r})$ with $\bar{a} = 0$ and $\bar{r} = 5\%$. Adapted from Fig. 11.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same experiment as in question 2, with a dashed line for the start.

How to read it: the same axes as Fig. 1. The black dot is the point where R = r̄: there the curve gives Ỹ = ā, here 0. The slider changes b̄, the sensitivity of investment. When b̄ leaves its baseline of 2, the baseline curve stays behind as a dashed gray line and the new curve is labelled IS′. The title writes out the equation.

Do live:

1. Start at b̄ = 2: slope −1/b̄ = −0.5 in the diagram.
2. Move to 4: the line turns around the dot and becomes flatter.
3. Move to 0.5: a steep line. Output hardly reacts to the interest rate.

Point at the dot: whatever b̄ is, the curve passes through (ā, r̄).

## Firms that react more strongly make the curve flatter

$$R = \bar{r} + \frac{\bar{a} - \widetilde{Y}}{\bar{b}} \qquad\text{slope: } -\frac{1}{\bar{b}}$$

- With $\bar{b} = 3$, the rate of 7% puts output at [−6%], not at −4%.
- Each step up now takes output further to the left. So the line is **flatter**.
- All these lines go through one point: $R = \bar{r}$, with $\widetilde{Y} = \bar{a}$. There the gap is zero, so $\bar{b}$ has nothing to multiply.

[A flat IS curve means a powerful interest rate.]

The usual error is to read "more strongly" as "steeper". Look at the axes: the interest rate is up, and output is across.

The equation in the panel is the IS curve, solved for R. With b̄ = 2 the slope is −0.5, and with b̄ = 3 it is −0.33.

The fast student with b = 0.5: output is only 1 percent below potential, although the interest rate is 2 points above the return on capital. A central bank in such a country needs very large steps.

Why it matters for policy: with a flat curve, a central bank can steer output with small steps, but a mistake about the rate is also expensive. A policy slide for home in Act III comes back to a bank that does not know b̄.

## "IS" stands for investment equals saving

$$\underset{\text{private saving}}{(Y_t - T_t - C_t)} + \underset{\text{government saving}}{(T_t - G_t)} + \underset{\text{foreign saving}}{(IM_t - EX_t)} = I_t$$

- It is the first equation again, in another order, with taxes $T_t$ added and subtracted.
- Islandia at potential, with taxes of 18% of $\bar{Y}$: private saving 17, government saving −2 (a deficit), foreign saving 2. Together [17], the share of investment.

[Foreigners save in our country when they sell us more than they buy, and lend us the difference.]

Numbers: the book chapter's check 2. Private saving 100 − 18 − 65 = 17; government saving 18 − 20 = −2; foreign saving 14 − 12 = +2. The sum, 17, equals the investment share at R = r̄.

John Hicks introduced the curve in 1937, as a short form of the General Theory of Keynes.

The equation is an identity, not a theory. It holds in every period. What the IS curve adds is behavior: how investment responds to the interest rate.

For the policy students, a preview of Chapter 18: if the government deficit grows while private saving and investment stay put, foreign saving must rise one for one, and the trade deficit widens. Practice problem 1 looks at it with three real countries, and the last slide of the class invites students to try it.

# Moving along or shifting

[Act II]

## Experiment: the real interest rate rises

[The economy starts at potential, with $R = \bar{r} = 5\%$, $\bar{a} = 0$ and $\bar{b} = 2$. The real interest rate rises to $R' = 6\%$. Where does output end up? Does the IS curve move?]

Ask for a number and for a sketch. The number should come quickly from the equation: Ỹ = 0 − 2 × (6 − 5) = −2.

The second question is the one students get wrong: many draw a new curve shifted to the left. The figure settles it.

## A higher rate moves the economy up along an unchanged curve

[Model figure: the IS curve with $\bar{a} = 0$, $\bar{b} = 2$, $\bar{r} = 5\%$; the slider sets $R'$. Adapted from Fig. 11.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: Islandia is at potential, and the interest rate rises from 5 to 6 percent. Where does output go? And does the curve move? Many students want to draw a new curve.

How to read it: point A is the starting point, R = r̄ = 5 percent and Ỹ = 0. Point B is the economy at the new rate R′ chosen on the slider, with dashed guides to the axes. The title lists the parameters and the move of output from A to B.

Do live:

1. Start at R′ = 6: B sits at Ỹ = −2. The curve has not moved.
2. Move to 7, then 8: −4 and −6 percent.
3. Move back to 5: A and B coincide.

This is the textbook's own example: ā = 0, b̄ = 2, r̄ = 5 and R′ = 6.

## A higher interest rate does not shift the IS curve

[When the central bank raises the interest rate, the IS curve shifts to the left.]

[The curve already contains every interest rate. A higher rate moves the economy *up along it*, from $A$ to $B$. Only a change of another letter redraws the line.]

This is the single most common error in exams on this chapter. Its source is the habit, from supply and demand, of shifting a curve whenever "something happens".

The test to teach: ask which variable changed, and whether it is on one of the axes. R is on the vertical axis, so a change in R is a point on the curve. ā, r̄ and b̄ are not on the axes, so changes in them redraw the curve.

A related trap for Chapter 12: there the central bank's rate becomes the MP curve, and a rate hike shifts the MP curve, not the IS curve.

## Each point on the rate costs 2 points of output, and nothing shifts

- At $R' = 6\%$, output falls to [−2%]; at 7%, to −4%. Only the point moves.
- The IS curve **is** the list of outputs that go with each interest rate. A new rate is read off the same curve: a **movement along** it.
- With $\bar{b} = 3$ the same rise costs [3 points]: the curve is flatter, and the fall is larger.

[A change in $R$ never shifts the IS curve; it picks a different point on it.]

Numbers: the book chapter's "Key numbers: the textbook's example": R = 5, 6, 7 percent gives Ỹ = 0, −2, −4 percent, and with b̄ = 3: 0, −3, −6.

For home: the answer to the experiment is −2 percent, and no shift. Borrowing is more expensive, investment is lower, and output is below potential.

Ask: in Fig. 1 we called this the basic story of the chapter. What is new here? (Only the language: "movement along" versus "shift". It matters because every later diagram depends on it.)

## Experiment: firms become optimistic

[Better information technology makes firms optimistic: they raise investment by 2 points of potential output at every interest rate ($\bar{a}_i$ up by 2). The rate stays at $\bar{r} = 5\%$. Shift or movement along? Where does output go?]

Ask the room to commit: shift or move along, left or right, and by how much. Then ask how the answer would change if the shock came from consumers or from foreigners buying more of our exports.

## An aggregate demand shock shifts the whole curve

[Model figure: the IS curve with $\bar{b} = 2$, $\bar{r} = 5\%$, $R = \bar{r}$; the slider sets the new demand shock $\bar{a}'$. Adapted from Fig. 11.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: firms become optimistic and invest 2 points more at every interest rate. Does the economy move along the line, or does the line move? A demand shock is a change of ā: somebody buys more or less at the same interest rate.

How to read it: the dashed gray line is the old curve IS; the solid line is the new curve IS′ after the demand shock ā′ chosen on the slider. A is the starting point and B the new one, both at R = r̄.

Do live:

1. Start at ā′ = 2: IS′ lies 2 points to the right of IS at every interest rate, and B sits at Ỹ = 2.
2. Move to 4: Ỹ = 4.
3. Move to −2: the curve shifts in, and output falls 2 percent below potential.

The textbook's figure gives no number for ā′; the book starts at 2, the shock of the textbook's multiplier example.

## Demand shocks pass into output one for one at a given rate

- $\bar{a}$ from 0 to 2: at $R = \bar{r}$, output rises from 0 to [+2%]. At every other interest rate, it is also 2 points higher.
- Every buyer can start it: firms ($\bar{a}_i$), households ($\bar{a}_c$), the government ($\bar{a}_g$), or foreigners ($\bar{a}_{ex}$).
- Imports have a minus sign. If people change from local goods to foreign goods, the curve shifts to the left.

[A demand shock changes the output that goes with *every* interest rate. So the whole curve moves.]

Numbers: the slider titles of Fig. 4 and check 3 of the book chapter (a 1-point rise in ā_c raises Ỹ by +1.0; a 1-point rise in ā_im lowers it by −1.0).

A recession abroad lowers ā_ex. Do not say it now: question 3 of the notebook asks for it.

Why "at a given rate" matters: in Chapter 12 the central bank will respond to the shock by moving R, and then output need not move one for one.

## Fewer orders from Mainland

[Notebook question 3 · 4 minutes]

[Mainland has a recession and buys fewer boats. The exports of Islandia fall by 4 percent of potential output: a goes from 0 to -4. The central bank wants output back at potential.]

1. **Predict.** Which interest rate does it need: 1, 3, or 4 percent?
2. **Test.** Move the slider **a** to -4. Then move **R** until output is zero again.
3. **Explain.** Which of your two moves changed the line? Who buys the output now?

[**Finished early?** Move **b** to 1. Which interest rate does the bank need now?]

Ask first where output lands after the fall of exports, before the central bank does anything. Then ask how much one point of the interest rate adds.

The next slides give the answer. Collect predictions first.

## A cut by 2 points brings output back from −4% to potential

| Islandia | $\bar{a}$ | $R$ | Output $\widetilde{Y}$ | Exports | Investment |
|:----------------------------|:----:|:----:|:----:|:----:|:----:|
| before | 0 | 5% | 0 | 12 | 17 |
| recession in Mainland | −4 | 5% | [−4%] | 8 | 17 |
| after the cut | −4 | [3%] | 0 | 8 | 21 |

- The first move **shifts** the curve to the left. This is how a recession travels.
- The second move goes **down along** the new curve: $\;0 = -4 - 2\,(3 - 5)$.
- Output is back, but it is another output: fewer boats for Mainland, more machines.

[This is how monetary policy fights a recession.]

Exports and investment are shares of potential output, in percent. Investment is 17 − 2 × (3 − 5) = 21.

The general rule comes from the IS curve: to keep output at potential after a demand shock ā, set R = r̄ + ā/b̄. Here 5 − 4/2 = 3 percent.

The fast student with b = 1: the bank needs 1 percent. When firms react less, it must cut more. Ask what happens if it would need a rate below zero, or below what it can reach. Chapter 14 studies this case.

Ask also who still has a problem after the cut: the workers of the boat yards, if they cannot build machines. The curve shows only the total.

Chapter 12 builds on this slide: there the central bank chooses R to steer output.

## A cut moves the economy down the curve, above potential

[Model figure: the IS curve with $\bar{a} = 0$, $\bar{b} = 2$, $\bar{r} = 5\%$; the slider sets $R'$ below $\bar{r}$. Adapted from Fig. 11.7 in Jones (2024), the answer to its Exercise 2(a), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: a cut without a demand shock. Output then rises above potential.

How to read it: the same diagram as Fig. 3, with the slider now running from 5 down to 2 percent. A is the start, B the economy at the new rate R′.

Do live:

1. Start at R′ = 4: B sits at Ỹ = +2.
2. Move to 2: Ỹ = +6. A cut of 3 points takes output 6 percent above potential.
3. Back to 5: no change.

The textbook gives no number for R′; the book starts at 4.

## Experiment: consumers turn pessimistic

[Consumers grow gloomy about the economy and cut their spending by 2 points of potential output ($\bar{a}_c$ down by 2). The interest rate stays at 5%. Which way does the curve move, and where does output end up?]

Exercise 2(b) of the textbook. Most students now get the direction right. Ask the follow-up: is this recession caused by a fall in what the economy can produce, or by a fall in what people want to buy? (Demand: potential output has not changed.)

## Pessimistic consumers shift the curve in

[Model figure: the IS curve with $\bar{b} = 2$, $\bar{r} = 5\%$, $R = \bar{r}$; the slider sets the demand shock $\bar{a}'$ from 0 down to −4. Adapted from Fig. 11.8 in Jones (2024), the answer to its Exercise 2(b), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the dashed gray line is the old curve, the solid IS′ the new one after the fall in demand. A and B are at the same interest rate, R = r̄.

Do live:

1. Start at ā′ = −2: IS′ lies 2 points to the left; B at Ỹ = −2.
2. Move to −4: Ỹ = −4.
3. Back to 0: the two curves coincide.

## A recession can start from demand alone

- Households spend 2 points less, so $\bar{a}$ falls to −2. At the same interest rate, output falls to [−2%].
- The country can still produce as much as before. Potential output is the same, and only spending fell.
- Lower government purchases, or more imports, shift the curve in the same way.

[When the interest rate does not move, every point of lost demand is a point of lost output.]

Numbers: the book chapter's check after Fig. 8 ("a = −2.0: at R = r_bar, Y~ = −2.0%") and the slider titles.

Connect to Chapter 10: the Great Recession began with a collapse of housing investment and of consumer confidence, a fall in ā_i and ā_c. The Covid-19 shock was a huge but short fall in spending on services. In the language of this chapter, both were large inward shifts of the IS curve, of very different lengths.

Ask: what could policy do here? (Cut R, as in question 3; or raise ā_g, as in Act III.)

## A higher interest rate, and better machines

[Notebook question 4 · 3 minutes]

[The interest rate in Islandia rises from 5 to 7 percent. At the same time, new technology makes machines better: the return on new capital, r_bar, rises from 5 to 8 percent.]

1. **Predict.** Is output now below potential, at potential, or above it? By how much?
2. **Test.** The cell starts at R = 7. Move the slider **r_bar** from 5 to 8.
3. **Explain.** The news says only that the interest rate went up. What else must you know?

[**Finished early?** Move **b** to 3. Does output move toward potential, or away from it?]

Hint for a quiet room: a firm borrows 100 at the new interest rate, and it buys a machine with the new return. Does the project pay?

The next slides give the answer. Collect predictions first.

## The interest rate rose by 2 points, and output rose too: from 0 to +2%

$$\widetilde{Y} = 0 - 2 \times (7 - 8) = +2$$

- The higher interest rate alone takes output to −4%: up along the old curve.
- The better machines add 6 points: the curve shifts up by 3 points of interest.
- A firm borrows at 7% and earns 8%. So it invests more than usual.

[A high interest rate does not always slow the economy. Compare it with the return on new capital.]

Compare with the predictions of the room. Many students stop after the first half, and say −4 percent.

Why 6 points and not 3: the return is inside the bracket, so b̄ multiplies it: 2 × (8 − 5) = 6. A student who says "+3" has treated r̄ like ā.

The fast student with b = 3: output goes from +2 to +3 percent. With a stronger reaction every gap counts more, also a favorable one. So output moves away from potential.

For the policy students: the rate that keeps output at potential is r̄ itself. If r̄ rises and the central bank does not notice, its policy becomes looser, although nobody decided it.

Ask the room now: could this help with the number of the first slide? Do not answer it yet.

## What matters for investment is the gap, not the level of the rate

[A high interest rate always holds back investment.]

[Only the gap $R - \bar{r}$ counts. At $R = 10\%$, firms invest more than usual if new capital earns 15%. At $R = 2\%$, they invest less than usual if it earns 1%.]

This is a common mistake when students compare countries or decades: "rates were high in the 1990s, so investment must have been weak". The model says to compare the interest rate with the return on new capital.

The 10 and 15 percent example is the textbook's own illustration of the investment equation; the 2 and 1 percent case is its mirror image.

The policy version: a central bank that wants to know whether its rate is tight or loose has to estimate r̄, which cannot be observed. Central bankers call the rate that keeps output at potential r-star (a policy slide for home in Act III).

## Only the interest rate moves the economy along the curve

| One point more of … | Output $\widetilde{Y}$ | The IS curve |
|:------------------------------------------------|:-------------------:|:------------------------------|
| interest rate $R$ | $-\bar{b} =$ [−2] | **no shift** |
| $\bar{a}_c$, $\bar{a}_i$, $\bar{a}_g$, or $\bar{a}_{ex}$ | +1 | shifts right |
| imports $\bar{a}_{im}$ | −1 | shifts left |
| return on capital $\bar{r}$ | $+\bar{b} =$ [+2] | shifts up |
| reaction $\bar{b}$ | 0 at $R = \bar{r}$ | turns, flatter |

[The interest rate is on an axis, so its change is a move along the curve.]

This table closes the first part of the act. Read only the first and the fourth row, and let students explain the difference with their results of questions 3 and 4. A change of any other letter draws a new curve. In general, a rise of b̄ by one point changes output by −(R − r̄), so the effect is zero only at R = r̄.

Numbers: the book chapter's check 3 ("R up 1 point: −2.0; r_bar up 1 point: +2.0; a_c up 1 point: +1.0; a_im up 1 point: −1.0; b doubled, at R = r_bar: +0.0").

The IS curve is linear, so each effect is a constant: the derivative of Ỹ with respect to that input. Each number reads "percent of potential output per percentage point".

A rise in r̄ shifts the curve up by 1 point, which is a shift to the right by b̄ points (Fig. 9). Potential output is not in the table, because it is not in the equation: a change of it moves short-run output by 0. A slide for home explains why.

## A higher return on capital shifts the curve up

[Model figure: the IS curve with $\bar{a} = 0$, $\bar{b} = 2$, $R = 5\%$; the slider sets the new marginal product of capital $\bar{r}'$. Adapted from Fig. 11.9 in Jones (2024), the answer to its Exercise 2(c), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the return on capital rises, and the interest rate stays at 5 percent.

How to read it: the new curve IS′ crosses Ỹ = 0 at the new, higher r̄′, marked by a dotted line, so it lies above the old curve. The interest rate has not changed, so B is at R = 5 on the new curve.

Do live:

1. Start at r̄′ = 6: B at Ỹ = +2.
2. Move to 7: Ỹ = +4.
3. Back to 5: no change.

Point out the vertical distance between the curves (1 point of interest rate) and the horizontal one (b̄ = 2 points of output).

## One more point on the return to capital raises output by $\bar{b} = 2$ points

- $\widetilde{Y} = 2 \times (6 - 5) =$ [+2%]: new capital earns more than it costs, so firms borrow and invest.
- It looks like a demand shock, but its size depends on $\bar{b}$. With $\bar{b} = 3$, the same rise gives +3%.
- An earthquake can do the same. It destroys capital, and the capital that is left earns more.

[A new technology moves the IS curve through investment, not through potential output.]

Numbers: the slider titles of Fig. 9 and the book chapter's "What to notice".

The earthquake example is the textbook's exercise 6: a large earthquake on the West Coast destroys houses and buildings. Actual and potential output fall together, so Ỹ does not change on that account; but rebuilding raises the marginal product of capital, investment jumps, and short-run output can rise above potential.

For the policy students: the rate that keeps output at potential is r̄ itself. If r̄ rises and the central bank keeps R where it was, policy has become looser without anyone deciding it. Central bankers call that rate r-star (Act III).

## Potential output does not appear in the IS curve

[A new technology raises potential output, so it raises short-run output too.]

[$\bar{Y}$ is not in $\widetilde{Y} = \bar{a} - \bar{b}(R - \bar{r})$. When potential output and output rise together, the distance between them is the same. The curve shifts only if the technology also raises $\bar{r}$.]

Students confuse the level of output with the gap. Short-run output is a percentage gap, so anything that moves Y and Ȳ together leaves it alone.

The book chapter's check 3 includes this row: a change in potential output changes Ỹ by 0.

The same reasoning explains why the four non-investment demand equations are written as shares of Ȳ: as potential output grows, consumption, government purchases and trade grow with it, and the gap is unaffected.

## One loss of income becomes the next one

$$\frac{C}{\bar{Y}} = \bar{a}_c + \bar{x}\,\widetilde{Y}$$

- Until now, households spent the same in good years and in bad years.
- Now some of them spend a part $\bar{x}$ of each additional unit of income at once.
- A boat yard loses orders. Its workers earn less, and they buy less in the shops. The shops earn less, and so on.

[A fall in spending does not stay where it begins.]

Stop before you say how large the whole effect is. That is question 5.

x̄ is between 0 and 1. With x̄ = 0 we are back in the first model. The book calls it the reaction of consumption to short-run output, and the page of the graph calls it the marginal propensity to consume.

Who are these households? Those who have no savings and cannot borrow. Act III comes back to them.

## The first loss is not the last one

[Notebook question 5 · 4 minutes]

[Spending in Islandia falls by 3 percent of potential output. Households who lose income buy less, too: for each unit of lost income, they cut one half, so x is 0.5.]

1. **Predict.** How far does output fall in the end: 3, 4.5, or 6 percent, or without end?
2. **Test.** Move the slider **a** from 0 to -3.
3. **Explain.** How does each round follow from the round before? What decides whether the sum stops?

[**Finished early?** Move **x** to 0.2. What could make x small in a real country?]

Let students write the first three rounds on paper before they move the slider.

The next slides give the answer. Collect predictions first.

## When consumption follows income, every shock is multiplied

$$\widetilde{Y} = \frac{1}{1 - \bar{x}}\,\big[\bar{a} - \bar{b}\,(R - \bar{r})\big]$$

| After round, with $\bar{x} = 0.5$ | 1 | 2 | 3 | all |
|:--------------------------------------|:------:|:------:|:------:|:------:|
| Output | −3% | −4.5% | −5.25% | [−6%] |

- Each round is one half of the round before: 3, 1.5, 0.75, … The rounds stop because $\bar{x}$ is below 1.
- The **multiplier** is $1/(1 - \bar{x})$. For $\bar{x} = 0.5$, it is [2].

[A loss of income lowers spending, and that lowers income again.]

Start with the answers of the room. 4.5 percent is the answer after two rounds, or the answer with x̄ = 1/3. The fall stops at 6 percent.

The fast student with x = 0.2: the multiplier is 1.25, and output falls by 3.75 percent. What makes x̄ small in a real country: imports, taxes, and unemployment benefits. Practice problem 10 looks at them.

In the book x̄ is 1/3, so the multiplier is 1.5: a demand shock of 2 percent moves output by 3 percent. The book chapter's "Key numbers: the multiplier" (x = 1/3: multiplier 1.50; shock +2: 2.0 percent without, 3.0 percent with; R up 0.5 point: −1.0 without, −1.5 with). These are the textbook's numbers.

The derivation, in words: redo the IS curve with the new consumption share. Ỹ appears on both sides; collect it on the left and divide by 1 − x̄. Full steps in the book chapter's Model overview.

x̄ stands for households that spend part of a temporary rise in income instead of smoothing it away. Act III shows what households in the United States did with a payment.

A second route to a multiplier: cash flow. If firms invest more when the economy booms because they have more internal funds, investment also rises with Ỹ, and the multiplier becomes 1/(1 − x̄ − z̄), in the book chapter's own notation.

## Round by round, the spending chain adds up to 1.5 times the first push

| After round | $\widetilde{Y}$ |
|:------:|:------:|
| 1 | −2.0000% |
| 2 | −2.6667% |
| 3 | −2.8889% |
| 30 | [−3.0000%] |

- $R$ rises by 1 point: investment falls by 2, a first round of −2%.
- Each later round is $\bar{x} = 1/3$ of the one before: $-2\,(1 + \bar{x} + \bar{x}^2 + \cdots)$.
- The sum stops at $1/(1-\bar{x})$ only because $\bar{x} < 1$.

[The two routes agree: solving the model and adding up the rounds both give −3%.]

For home: the same chain with the numbers of the book, x̄ = 1/3 and one more point of interest.

Numbers: the book chapter's check 4 ("After round 1: −2.0000%; 2: −2.6667%; 3: −2.8889%; 30: −3.0000%; Equation (5): −3.0000%, multiplier 1.50").

The geometric series: call the bracket S. Then x̄S is the same series shifted one place, so S − x̄S = 1 and S = 1/(1 − x̄). If every lost dollar of income cut spending by a dollar or more, the rounds would never die out, which is why the model needs x̄ < 1.

Ask: what would make x̄ smaller in a real economy? (Imports: part of each extra dollar is spent abroad. Taxes and unemployment benefits that cushion income. A central bank that leans against the cycle.) These are the reasons real multipliers are smaller than this simple one.

## The multiplier makes the curve flatter but keeps its form

| Effect | IS curve | with the multiplier | baseline, $\bar{x} = 1/3$ |
|----------------------------------------|:----------:|:------------------:|:--------------------:|
| a 1-point demand shock $\bar{a}$ | $+1$ | $+1/(1-\bar{x})$ | +1 → [+1.5] |
| a 1-point rise in $R$ | $-\bar{b}$ | $-\bar{b}/(1-\bar{x})$ | −2 → [−3] |
| a 1-point rise in $\bar{r}$ | $+\bar{b}$ | $+\bar{b}/(1-\bar{x})$ | +2 → +3 |
| slope in the diagram, $dR/d\widetilde{Y}$ | $-1/\bar{b}$ | $-(1-\bar{x})/\bar{b}$ | −0.5 → −0.33 |

[Write $\bar{a}^m = \bar{a}/(1-\bar{x})$ and $\bar{b}^m = \bar{b}/(1-\bar{x})$, and it is the same IS curve with larger coefficients.]

This is the multiplier table of the book chapter's Model overview.

The last row answers the textbook's exercise 8: the curve with the multiplier is flatter, because output moves more for the same change in R.

Why the rest of the book keeps writing Ỹ = ā − b̄(R − r̄): ā and b̄ can be read as already including any multiplier. That is a modelling convenience, not a claim that the multiplier is 1.

Bridge to Act III: the multiplier depends on how much households spend out of a temporary change in income. The permanent-income theory says: very little. The evidence says: more than the theory predicts.

# Consumption and fiscal policy

[Act III]

## The life cycle of income and consumption

[Income is low at 18, peaks at 50 and falls at retirement. Why does consumption not follow it?]

[People now expect to live 10 years longer, to 90 instead of 80, with the same income at each age. Does the steady level of consumption they can afford rise or fall?]

Ask the room to commit. A common intuition: "more years, more income, so more consumption". The model says the opposite for an unchanged retirement age: the extra years come with low retirement income, but they must be paid for like any other year.

Warm-up question: would you rather have one coffee every morning, or a whole week's worth on Saturday and none on the other days? That preference for smoothness is diminishing marginal utility.

## Over a life, consumption stays flat while income rises and falls

[Model figure: a stylized income profile and the constant consumption it pays for with no interest (average lifetime income). Adapted from Fig. 11.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: income is low at 18, highest at 50, and low again after 65. Would you spend in the same way? Then ask what happens when people live ten years longer.

How to read it: age across, income and consumption up, in illustrative units (only relative sizes matter). Income is low until 20, rises to a peak at 50, stays there until five years before retirement, and drops back at 65. The flat line is consumption. The shaded areas are the gaps: green where people save, blue where they borrow when young or live off savings when old. The slider sets the length of life T; the title gives consumption and the saving years.

Do live:

1. Start at T = 80: consumption 3.23 a year; saving from age 30 to 63.
2. Move to 90: consumption falls to 2.99. More years, almost the same income.
3. Move to 76: consumption 3.35.

## Consumption equals average lifetime income: 3.23 a year

- Income goes from 1 to 7.5 units over the life. Consumption is [3.23] in every year.
- People save in the working years. They borrow when they are young, and use their savings when they are old.
- With a life of 90 years and not 80, consumption falls to [2.99]. The same income has to pay for more years.

[A short slump hardly changes the income of a whole life. So the IS curve ties consumption to *potential* output.]

The idea in one sentence: people like a steady life, so they spend what they earn on average, and not what they earn this year. Economists call this average income permanent income.

Numbers: the book chapter's check before Fig. 5 ("Consumption every year: 3.23; saved over the working years 91.58; borrowed when young + dissaved when old 91.58") and the slider titles (T = 76: 3.35; 80: 3.23; 85: 3.10; 90: 2.99; 95: 2.88).

The theory: the life-cycle model of Franco Modigliani and the permanent-income hypothesis of Milton Friedman, both from the 1950s.

For the policy students (the book chapter's practice problem 7): with life rising from 80 to 88 years and retirement still at 65, consumption falls from 3.23 to 3.03. Raising the retirement age to 68 brings it back to 3.25. Working three of the eight extra years is enough, because each turns a year of low retirement income into a year of high income.

## Permanent income is the steady stream with the same present value

$$\sum_{t=0}^{T-1}\frac{y^p}{(1+R)^t} = \sum_{t=0}^{T-1}\frac{y_t}{(1+R)^t} \quad\Longrightarrow\quad y^p = \frac{\sum_t y_t/(1+R)^t}{\sum_t 1/(1+R)^t}$$

- A household that wants smooth consumption spends $c_t = y^p$ every period; borrowing and saving make the timing work.
- $y^p$ is a weighted average of income, with less weight on years far away. With $R = 0$ it is the simple average: the life-cycle model of Fig. 5.

[Consumption reacts to news about lifetime income, not to the income of this month.]

Equation (6) of the book chapter's Model overview; present values first appear in Chapter 7.

The book chapter's check 6 on a short income stream: permanent income 34.074 against an average income of 34.0; the present value of the stream and of a constant y^p are both 163.817.

What the evidence says: large, predictable changes in income are smoothed well; small surprises are partly spent. Hsieh (2003) is the textbook's example: Alaskans smoothed the large, well-known Permanent Fund payments, but spent part of their federal tax refunds when they arrived.

## A gift raises consumption by its interest, every year

[I just inherited \$50,000, so I will spend \$50,000 more this year.]

[A household that plans for ever keeps the gift and spends only the interest. With $R = 2\%$, this is [\$1,000 more every year]. Today, this stream is worth exactly \$50,000. That is its **present value**.]

Say "present value" in a few words: what a stream of future money is worth today, at the interest rate R. This is the plan of the theory. The next question asks what real households do.

The algebra (step 4 of the permanent-income block): spend R × W more in every future period. The present value of that stream is R × W × (1/R) = W, so the plan uses the whole windfall without ever touching it.

Numbers: the book chapter's check 6 ("Windfall 50,000: consume 1,000 more per year; present value of that = 50,000").

The textbook's exercise 11 uses an interest rate of 10 percent: a 100,000-dollar bequest raises consumption by 10,000 a year. Ask: a lottery that pays 10 million five years from now: does consumption rise today? (Yes, by the interest on its present value.)

## Money from the government in March 2021

[Notebook question 6 · 4 minutes]

[In March 2021, the United States sent payments to households. Their real income after taxes was 23 percent higher than in February.]

1. **Predict.** How much higher was their consumption: not at all, about 4 percent, or about 23 percent?
2. **Test.** Run the cell. Compare February with March 2021 on both lines.
3. **Explain.** What did households do with the rest of the money? Does this fit a household that plans for its whole life?

[**Finished early?** In April 2020 income rose, and consumption fell. Why?]

Each month counts at a yearly rate. Students who know the slide on the gift of 50,000 dollars will predict almost no change: ask them for the reason, and ask the others for theirs.

The next slides give the answer. Collect predictions first.

## Income rose by 23% in a month, and consumption by 4%

| United States, 2021, trillions of dollars | February | March | Change |
|:------------------------------------------|:------:|:------:|:------:|
| Real income after taxes | 16.7 | 20.5 | [+23%] |
| Real consumption | 14.1 | 14.7 | [+4%] |

- Of each additional dollar, households spent about 16 cents in that month.
- The direction fits the theory: consumption is much smoother than income.
- But 16 cents are far more than a plan for a whole life allows.

[Most of the money went into savings, and savings can be spent later.]

Compare with the predictions of the room.

The numbers are from the graph of the notebook (U.S. Bureau of Economic Analysis), in dollars of 2017, and each month counts at a yearly rate. Income: 16.696 and 20.510. Consumption: 14.073 and 14.682. So income rose by 3.81, and consumption by 0.61: 16 percent of it.

Be careful: other things also change from one month to the next, so not all of the 0.61 comes from the payments. The study on the next slide can separate the two, for 2008.

The payment was 1,400 dollars for each person in March 2021. There were two before it, 1,200 dollars in April 2020 and 600 dollars in January 2021 (Chapter 12 of the book).

The fast student with April 2020: income rose by 15 percent in one month, with the first payment, and consumption fell by 11 percent. In those weeks many services could not be bought. That was not a plan for a smooth life.

The last sentence matters for the return to the first slide.

## Should a stimulus be sent as checks?

[In 2008, 2020, and 2021, the United States sent payments to households. Is this a good way to raise demand?]

### What the theory predicts
- One payment hardly changes the income of a whole life.
- With 40 years left, a household spends 0.6% of it in three months.

### What households did (2008)
- In three months, they spent 12 to 30% on goods that do not last.
- With cars and other lasting goods: 50 to 90%.
- Many cannot borrow, so they spend cash at once.

Ask for a vote before you show the columns: would you send payments, or build roads? The households that spend at once are the x̄ of question 5: with them, a payment raises output, and it raises it more than once.

The numbers: Parker, Souleles, Johnson and McClelland (2013, American Economic Review) use the random timing of the 2008 economic stimulus payments: households spent 12 to 30 percent of a payment on nondurable goods and services in the three months after it arrived, and 50 to 90 percent including durables. The book chapter's practice problem 2: with 40 years left, the life-cycle model predicts 1,000/40/4 = 6.25 dollars in three months, 0.6 percent of a 1,000-dollar payment; the lowest estimate is 19.2 times that.

Earlier evidence: Johnson, Parker and Souleles (2006, American Economic Review) on the 2001 tax rebates find similar spending of a sizable share within a few months. Kaplan and Violante (2014, Econometrica) explain it with "wealthy hand-to-mouth" households, who own houses or pensions but hold little cash.

For the IS curve (practice problem 2c): if households spend a share m of any temporary income, a payment of 1 percent of potential output raises output by m/(1 − m): 0.14 percent for m = 0.12, 0.43 for m = 0.30, 1.00 for m = 0.50.

Durables are a subtle case: a car bought with the check gives services for years, so consumption in the sense of services stays smooth, but the national accounts count the full purchase as spending this quarter, and that is what moves ā_c.

Ricardian equivalence (Barro, 1974, Journal of Political Economy) would predict no response at all to a debt-financed check. The evidence rejects the strict version, but the response is far from one for one. Contested points: how much of the 2020–21 checks was spent, and how much went to paying down debt.

## Taxing now or borrowing and taxing later costs the same in present value

$$\text{tax today: } \tau \qquad \text{or} \qquad \text{tax next year: } \frac{(1+R)\,\tau}{1+R} = \tau$$

- At $R = 2\%$, a tax of \$1,000 today and one of \$1,020 next year both have a present value of [\$1,000].
- A household that plans ahead sees no difference, so it spends the same. This idea is called **Ricardian equivalence**.
- When the government buys more now and taxes later, $\bar{a}_g$ rises, and $\bar{a}_c$ falls a little.

[How the spending is paid for decides how far the IS curve shifts.]

Numbers: the book chapter's check 6 ("Tax of 1,000 today vs 1,020 next year: present values 1,000 and 1,000").

The government's budget constraint, which the textbook calls the no-free-lunch principle: spending more today means spending less later or taxing more at some point.

Two cases from the book chapter. If households expect higher taxes to pay for new purchases, their permanent income falls and consumption falls, which offsets part of the outward shift. If the extra spending today is simply spending moved forward from the future (a road built now instead of in five years), there is no extra tax burden, consumption does not fall, and the IS curve shifts out by the full amount.

The idea is named after David Ricardo; its modern statement is Barro (1974). Whether it holds is an empirical question, and the slides on the payments suggest that it holds only in part.

## The forecasts of 2009

[Notebook question 7 · 3 minutes]

[In February 2009, the United States passed a program of 797 billion dollars against the recession. Experts forecast unemployment with the program and without it.]

1. **Predict.** At the end of 2009, unemployment was higher than even the forecast without the program. For how many years did it stay higher: 1, 3, or 7?
2. **Test.** Run the cell. Compare what happened with the forecast without the program.
3. **Explain.** Did the program do harm? Find two different reasons for a miss like this.

[**Finished early?** When do the three forecasts meet, and why?]

The forecasts are for the fourth quarter of each year, so students compare the end of the year. The mind map of the title slide shows the miss of 2009, but not how long it lasted. The sentence above the graph says that nobody can see the economy without the program. Use it: the forecast itself can be wrong.

The next slides give the answer. Collect predictions first.

## Unemployment rose above even the forecast without the program

[Data: BLS, unemployment rate ([`UNRATE`](https://fred.stlouisfed.org/series/UNRATE)), via FRED; forecasts: [Congressional Budget Office, letter of 11 February 2009 to Senator Judd Gregg on the effects of H.R. 1, Table 1](https://www.cbo.gov/publication/20474). Chart inspired by Fig. 11.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the graph of question 7 with all the data to 2026.

Background: the American Recovery and Reinvestment Act (ARRA), signed in February 2009, spent on highways, education, research and grants to state governments, and cut taxes. In the model, more government purchases raise ā_g and shift the IS curve out. How far out was hotly debated, so the Congressional Budget Office (CBO), the nonpartisan budget office of the parliament, published three forecasts: no stimulus, a "low" estimate of its effect and a "high" estimate.

How to read it: the U.S. unemployment rate, in percent. The open circles are the monthly data; the dashed lines are the three CBO forecasts, one per year for the fourth quarter. The dotted line at 4.8 percent is the CBO's long-run unemployment rate, which all three forecasts reach by 2015. The buttons switch between the textbook's window, 2009–2016, and all the data to 2026.

Do live:

1. "2009–2016": the actual rate shoots above every forecast in 2009 and stays above the no-stimulus line for years.
2. "2009–2026": after 2016 unemployment kept falling below 4.8 percent, until the Covid-19 shock of April 2020 took it to 14.8 percent.

Data note: October 2025 has no value; the household survey was not run during the federal government shutdown, and the book leaves the gap rather than invent a number.

## For seven years, unemployment was above even the worst forecast

| Unemployment, end of the year | 2009 | 2010 | 2013 | 2015 | 2016 |
|:----------------------------------------|:------:|:------:|:------:|:------:|:------:|
| Forecast with the program (large effect) | 7.7% | 6.8% | 5.3% | 4.8% | 4.8% |
| Forecast without the program | 9.0% | 8.7% | 5.5% | 4.8% | 4.8% |
| What happened | [9.9%] | [9.5%] | [6.9%] | 5.0% | 4.8% |

[This does not say that the program failed. The forecast itself can be wrong.]

Read the last two rows. From 2009 to 2015, what happened was worse than the forecast without the program. The highest month was October 2009, with 10.0 percent.

What happened is the average of October to December, because the forecasts are for the fourth quarter. The fast student: the three forecasts meet at the end of 2015, at 4.8 percent. The program was a push for some years, and not a change for ever.

Numbers: the book chapter's "Key numbers: forecasts against outcomes" (2009 average 9.28; CBO no-stimulus 9.0; highest 10.0 in October 2009; first month at or below 4.8 percent January 2016) and its fourth-quarter table (actual minus no stimulus: 0.93, 0.80, 1.13, 1.40, 1.43, 0.70, 0.23 for 2009–2015; −0.03 in 2016; negative after).

To compare like with like, the book averages October to December of each year, because the CBO's forecasts are fourth-quarter values.

## The data alone cannot tell a weak program from an optimistic forecast

### Reading 1: the program did little
- Spending worked less well than the experts assumed.
- Or households saved more, because they expected taxes.

### Reading 2: the crisis was deeper
- In February 2009, nobody knew how deep it was.
- Without the program, unemployment would have been higher still.

[A test in the book chapter: the miss grew while the program faded, and it was largest in 2013. This fits reading 2 better.]

The two readings are the textbook's. The test is the book chapter's practice problem 5. Turn unemployment into output gaps with Okun's law (Ỹ = −2(u − 4.8)). In the CBO's high estimate the stimulus did the most at the end of 2010 (3.80 points of output) and had almost faded by 2013 (0.40). The shortfall of actual output against the no-stimulus path was largest in 2013 (−2.87 points), three years later. The correlation of the two columns over 2009–2015 is −0.08, close to zero.

If the stimulus had itself lowered output, the shortfall should have been largest in 2010 and shrunk afterwards. Instead it grew as the stimulus faded: more like private demand that stayed weak for longer than anyone expected, as in reading 2. The shortfall against the high-estimate path does move with the stimulus (correlation −0.87), which leaves room for a middle reading: the stimulus helped, but by less than the high estimate. Seven yearly numbers point one way without proving it.

## How much output does a dollar of government spending buy?

[The case for the program of 2009 rested on a multiplier above 1. Should a government count on it in a recession?]

### What the model says
- More purchases raise $\bar{a}_g$. Output rises by $1/(1-\bar{x})$ for each point.
- Future taxes lower $\bar{a}_c$, so the shift is smaller.

### What the evidence adds
- Estimates go from below 1 to about 1.5.
- They can be larger when interest rates are stuck at zero.
- Laws take time, so the money can be late.

The research, in our words; these are contested estimates.

Nakamura and Steinsson (2014, American Economic Review) compare U.S. regions that received different amounts of military spending and estimate a local multiplier of about 1.5, the "one study" of the book chapter: each dollar of federal spending raises GDP by 1.50 dollars in the short run. A regional multiplier is not the national one, because a region shares one central bank and one tax base with the rest of the country.

Ramey (2019, Journal of Economic Perspectives) surveys a decade of research and concludes that most aggregate estimates of the spending multiplier lie between about 0.6 and 1. Ramey and Zubairy (2018, Journal of Political Economy) find, in a century of U.S. data, little evidence that multipliers are larger in times of slack.

Auerbach and Gorodnichenko (2012, American Economic Journal: Economic Policy) find larger multipliers in recessions than in expansions. Christiano, Eichenbaum and Rebelo (2011, Journal of Political Economy) show in a model that the multiplier can be large when the central bank's rate is stuck at zero, because the bank does not raise R to offset the extra demand. The book chapter mentions this "zero lower bound" result; Chapter 14 studies it.

The model's link: in this chapter the rate is held fixed, which is the case most favorable to fiscal policy. If the central bank raises R in response, the economy moves up the new IS curve and part of the effect is undone.

Timing: discretionary programs need drafting, a vote and signatures; the money may arrive after the recession ends. Automatic stabilizers (taxes that fall and benefits that rise in a slump) act without a vote. The book chapter's practice problem 10 uses Dolls, Fuest and Peichl (2012, Journal of Public Economics): stabilizers absorb 47 to 48 percent of the income lost in an unemployment shock in the EU (published and discussion-paper versions), against 34 percent in the U.S. (discussion paper).

## How far should a central bank move when it does not know $\bar{b}$?

[A boom has pushed demand to $\bar{a} = 3$. If $\bar{b} = 2$, a rise of the interest rate from 5% to 6.5% brings output back to potential. But $\bar{b}$ could be anywhere from 1 to 3.]

### At $R = 6.5\%$, if the true $\bar{b}$ is…
- 1: the boom goes on, $\widetilde{Y} = +1.5\%$.
- 2: output is at potential.
- 3: a slump, $\widetilde{Y} = -1.5\%$.

### The careful answer
- If $\bar{b}$ is 1, 2, or 3 with the same chance, the best of 6.0, 6.25, and 6.5 is [6.25%].
- This is a smaller step than with a known $\bar{b}$.

This is the book chapter's practice problem 8. Certainty: 0 = 3 − 2 × (R′ − 5), so R′ = 6.5. At R′ = 6.5 the gap is 3 − 1.5 b̄: +1.5, +0.75, 0, −0.75, −1.5 for b̄ = 1, 1.5, 2, 2.5, 3. Minimizing the average squared gap over b̄ ∈ {1, 2, 3}: the hike d = R′ − r̄ that minimizes it is 3 Σb̄ / Σb̄² = 18/14 = 1.29, so R′ = 6.29 percent. Of the three candidates, 6.25 is the best.

Why smaller: b̄ multiplies the hike, so a bigger hike also makes the outcome more uncertain. William Brainard (1967, American Economic Review) first showed this; Bernanke (2007, a speech on monetary policy under uncertainty) cites it as one reason central banks move gradually. The result is not universal: uncertainty about the persistence of a shock, or about where inflation is heading, can argue for moving faster.

The companion problem (practice problem 9): uncertainty about r̄ itself, which central bankers call r-star and which the New York Fed estimates (Laubach and Williams, 2003, Review of Economics and Statistics, and later updates). To keep output at potential the bank must set R = r̄, whatever b̄ is. A half-point mistake about r-star costs 0.5, 1.0 or 1.5 percent of output for b̄ = 1, 2, 3: most costly when the curve is flat.

## "The rate hikes of 2022–23 prove the IS curve wrong"

[A skeptic says: "The real interest rate rose by 3.4 points. With $\bar{b} = 2$, the IS curve predicts output 6.8% below potential, and unemployment near 7.3%. It stayed at 3.9%. A curve that misses by so much is useless."]

[Reply: this prediction holds only if *nothing but* $R$ changed. The curve has three other letters. More demand ($\bar{a}$), a better return on capital ($\bar{r}$), or a slow reaction ($\bar{b}$) can hide the effect. Each asks for another interest rate later.]

Let the room compute the first number: −2 × 3.4. The second one uses the law of Okun from Chapter 9: each percent of lost output adds half a point of unemployment. Then ask who can defend the curve, with the results of questions 3 and 4.

Numbers: the book chapter's practice problem 3. ΔR = 2.4 − (−1.0) = 3.4 points; along the IS curve ΔỸ = −2 × 3.4 = −6.8 percent. Okun's law from Chapter 9, u − ū = −½ Ỹ, adds 3.4 points to unemployment: from 3.9 to about 7.3 percent. It stayed at 3.9 percent.

Take the objection seriously. Each explanation is a change in a parameter of the IS curve that worked against the higher R:

1. ā rose: households spent savings built up in 2020–21 (ā_c up), and the government ran large deficits (ā_g up; the U.S. general-government deficit was 7.8 percent of GDP in 2024). The hikes then cooled a boom instead of causing a slump.
2. r̄ rose: if new investment opportunities raised the return on capital, the gap R − r̄ grew less than R did.
3. b̄ was smaller for a while: many households and firms had locked in long-term loans at low fixed rates, so higher rates reached their spending slowly. Part of the effect may simply come later.

Why it matters for the Fed (problem 3d): if ā rose only for a while, rates must come down in time; if r̄ rose for good, rates have to stay higher for longer; if the effects are only delayed, the bank should wait before raising further. The Fed cannot observe ā, b̄ or r̄; it has to infer them as data come in.

The deeper point: a model that holds R fixed and changes one thing at a time is a tool for organizing such arguments, not a forecast. Chapter 12 makes R a choice of the central bank.

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of one country: its real interest rate and its short-run output, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: was output low in the years with a high real interest rate?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. In the last one, each point is a year, and the points do not follow one IS curve. Write the fact, the number, and one shock that moved the curve.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The last graph is the lesson: demand shocks move the curve, and the central bank raises the interest rate when output is high. So the points can slope up, although each IS curve slopes down. Good choices are Japan, Germany, Mexico, South Korea, the United Kingdom, Türkiye, and Bolivia. Peru, Brazil, India, and Indonesia have the first and the last graph, but not the second one. The first graph uses short loans minus inflation. For the United States this rate rose by 5.6 points from 2021 to 2023, more than the 3.4 points of the first slide, which come from bonds of ten years.

This question has no answer in the slides. Every student brings a different one.

## Back to 2022–23: houses fell, and other letters of the curve moved too

- **The curve:** new houses fell from 4.8% to [4.0%] of GDP. This fits a movement along the curve.
- **A shift:** buildings and machines of firms rose from 13.0% to [13.9%]. Something was stronger than the higher rate.
- **Consumption:** in 2022, real income after taxes did not grow, but consumption rose by [1.4%]. Households saved less.

[In our model, the economy moved along the curve while the curve shifted. The data show only the sum.]

Return to the number of the first slide, 3.4 points, and to the first question of the notebook. Ask one student to explain the puzzle in three sentences, one for each act.

Act I: the houses are the movement along the curve. Act II: firms bought more machines at a higher interest rate, so the return on capital, or the demand for their goods, was higher too (question 4). Old loans with a low fixed rate are a third reason: then b̄ is small for a while. Act III: from December 2021 to December 2022 real consumption rose from 15.06 to 15.28 trillion dollars, and real income after taxes went from 16.65 to 16.59. Households had saved most of the payment of March 2021 (question 6), so a part of this demand can come from those savings.

The government also added demand: its deficit was 5.4 percent of GDP in 2022 and 6.2 percent in 2023 (U.S. Office of Management and Budget). Short-run output was 2.1 percent above potential at the end of 2021, and 1.6 percent at the end of 2023.

Say "this fits", and not "this proves". In 2019 the two parts of investment were 3.8 and 13.9 percent of GDP, almost as in 2023, so a part of the change is a return to normal after the pandemic.

What the class cannot say: how large each part was. That needs more than one curve. Chapter 12 adds the central bank and inflation.

## What to remember from this chapter

- **The IS curve:** $\widetilde{Y} = \bar{a} - \bar{b}(R - \bar{r})$. A higher interest rate means less investment and less output.
- **Along or shift:** a change of $R$ moves the economy along the curve. A demand shock $\bar{a}$, or a new return $\bar{r}$, shifts it. Compare a rate with the return on capital.
- **The multiplier:** when consumption follows income, every shock grows by $1/(1-\bar{x})$.
- **Fiscal policy:** households smooth their consumption, but not fully. The size of the effect is still debated.

Ask each student to write one sentence answering the opening question: how does the real interest rate move output in the short run? A good answer: when the real interest rate rises above the return on new capital, firms invest less, demand falls and output drops below potential, by b̄ points for each point of gap, more with a multiplier.

For the policy students, three habits: ask whether a change moves the economy along the curve or shifts it; compare the interest rate with the return on capital, not with its own past; and ask how any new spending will be paid for.

##

Walk the three branches of the mind map in about a minute each: building the IS curve (cyan), moving along or shifting (lavender), consumption and fiscal policy (green). Click the image to zoom in.

## A real rate above the return on capital pulls output below potential; demand shocks shift that link

[Next: Chapter 12, Monetary Policy and the Phillips Curve]

The thesis of the chapter: a real interest rate above the return on capital cuts investment and pulls output below potential. Demand shocks shift the IS curve, the multiplier amplifies them, and how spending is financed decides how far fiscal policy moves it.

Chapter 12 explains how the central bank sets the real interest rate, the MP curve, and joins it with the IS curve and the Phillips curve to complete the short-run model.

## Sources: figures and models

- **Figs. 1–4 and 7–9, the IS curve and its experiments.** Model figures with the textbook's baseline $\bar{a} = 0$, $\bar{b} = 2$, $\bar{r} = 5\%$ and the book chapter's illustrative demand shares; adapted from Figs. 11.1–11.4 and 11.7–11.9 in Jones (2024).
- **Fig. 5, the life-cycle model.** A stylized income profile and the constant consumption it pays for; adapted from Fig. 11.5 in Jones (2024).
- **Fig. 6, the 2009 forecasts.** BLS, Current Population Survey, unemployment rate ([`UNRATE`](https://fred.stlouisfed.org/series/UNRATE)), via FRED; [Congressional Budget Office, letter to Senator Judd Gregg, 11 February 2009, Table 1](https://www.cbo.gov/publication/20474). Inspired by Fig. 11.6 in Jones (2024).
- **Investment, income, and consumption of 2021 to 2023.** U.S. Bureau of Economic Analysis, via FRED: private investment by type, percent of GDP; real income after taxes and real consumption, monthly. Budget balance: U.S. Office of Management and Budget. Potential output: Congressional Budget Office.
- **The 2022–23 puzzle.** Federal Reserve statements of [16 March 2022](https://www.federalreserve.gov/newsevents/pressreleases/monetary20220316a.htm) and [26 July 2023](https://www.federalreserve.gov/newsevents/pressreleases/monetary20230726a.htm); 10-year inflation-indexed Treasury yield ([`DFII10`](https://fred.stlouisfed.org/series/DFII10)), via FRED.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 11](https://quarcs-lab.github.io/macro102-site/notebooks/ch11-the-is-curve.html).

## Sources: research cited

- **The IS curve and consumption.** Hicks, J. R. (1937), *Econometrica* 5(2); Barro, R. J. (1974), *Journal of Political Economy* 82(6); Hsieh, C.-T. (2003), *American Economic Review* 93(1).
- **Fiscal multipliers.** Nakamura, E. and J. Steinsson (2014), *American Economic Review* 104(3); Ramey, V. A. (2019), *Journal of Economic Perspectives* 33(2); Ramey, V. A. and S. Zubairy (2018), *Journal of Political Economy* 126(2); Auerbach, A. and Y. Gorodnichenko (2012), *American Economic Journal: Economic Policy* 4(2); Christiano, L., M. Eichenbaum and S. Rebelo (2011), *Journal of Political Economy* 119(1); Dolls, M., C. Fuest and A. Peichl (2012), *Journal of Public Economics* 96(3–4).
- **Stimulus payments.** Johnson, D. S., J. A. Parker and N. S. Souleles (2006), *American Economic Review* 96(5); Parker, J. A., N. S. Souleles, D. S. Johnson and R. McClelland (2013), *American Economic Review* 103(6); Kaplan, G. and G. L. Violante (2014), *Econometrica* 82(4).
- **Policy under uncertainty.** Brainard, W. (1967), *American Economic Review* 57(2); [Bernanke, B. S. (2007), "Monetary Policy under Uncertainty", speech, 19 October](https://www.federalreserve.gov/newsevents/speech/bernanke20071019a.htm); Laubach, T. and J. C. Williams (2003), *Review of Economics and Statistics* 85(4).

## Three questions that the book answers

1. The United States, Germany, and China: who pays for the investment of whom? (Practice problem 1)
2. After which crisis did unemployment fall faster, 2009 or 2020, and what does the IS curve say about it? (Practice problem 4)
3. How do unemployment benefits make a recession smaller, although nobody votes on them? (Practice problem 10)

[Read and run Chapter 11 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch11-the-is-curve.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
