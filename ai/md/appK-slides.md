# Lecture slides: K. The Mundell-Fleming Model and Exchange Rate Crises

The deck: https://quarcs-lab.github.io/macro102-site/slides/appK/

## Two countries lost a peg. One collapsed, and the other grew

[−7.6% or +2.3%]
[Growth of output in Thailand in 1998, and in the United Kingdom in 1993, in the year after each one gave up its fixed exchange rate]

Open with the puzzle. Thailand let its currency float in July 1997, and in 1998 its output fell by 7.6 percent. The United Kingdom left the exchange rate system of Europe in September 1992, and in 1993 its output grew by 2.3 percent.

Ask the room: both countries lost a peg. What could explain the difference? Write three answers on the board, and come back to them in Act IV.

This lecture follows Appendix K. It uses the accounts, the reserves, and the balance sheet of the central bank of Appendix J. Students who did not see that lecture need three words: reserves, domestic credit, and short-term debt.

## Four questions for today

- **I. Two markets:** what decides output and the interest rate at home?
- **II. The open economy:** what can policy do with a fixed and with a flexible exchange rate?
- **III. Four crises:** which part of the model breaks when a peg ends?
- **IV. Five cases:** what do Mexico, Chile, East Asia, Argentina, and Bolivia teach?

The four acts follow Parts A to D of the appendix.

Acts I and II build the model of Mundell and Fleming. Act III changes one part of it at a time. Act IV reads real cases with the four types of crisis.

The deck is made for two classes of 90 minutes: Acts I and II, and then Acts III and IV. Press T for the class version.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appK/appK-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 14 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appK/appK-class-notebook.ipynb", "sections": {"K.1": ["Why learn a classical model?", "k.1-why-learn-a-classical-model"], "K.3": ["The goods market", "k.3-the-goods-market"], "K.4": ["The money market", "k.4-the-money-market"], "K.5": ["Output and the interest rate", "k.5-output-and-the-interest-rate"], "K.6": ["External balance", "k.6-external-balance-and-the-mobility-of-capital"], "K.7": ["A fixed exchange rate", "k.7-a-fixed-exchange-rate"], "K.8": ["A flexible exchange rate", "k.8-a-flexible-exchange-rate"], "K.9": ["Which policy, which shock, which regime?", "k.9-which-policy-which-shock-which-regime"], "K.10": ["What people expect", "k.10-what-people-expect"], "K.11": ["One model, four changes", "k.11-one-model-four-changes"], "K.12": ["Reserves run out", "k.12-reserves-run-out"], "K.13": ["Defend or quit", "k.13-defend-or-quit"], "K.14": ["Lending stops", "k.14-lending-stops"], "K.15": ["Debts in foreign money", "k.15-debts-in-foreign-money"], "K.16": ["Latin America in 1982", "k.16-latin-america-in-1982"], "K.17": ["Mexico in 1994", "k.17-mexico-in-1994"], "K.18": ["East Asia in 1997", "k.18-east-asia-in-1997"], "K.19": ["Argentina from 1991 to 2002", "k.19-argentina-from-1991-to-2002"], "K.20": ["Bolivia from 2014 to 2026", "k.20-bolivia-from-2014-to-2026-an-open-case"], "K.21": ["What do crises teach?", "k.21-what-do-crises-teach"]}};

# Two markets at home

[Act I]

## An old model is still the first tool for a crisis

- **Hicks (1937)** drew the goods market and the money market in one diagram.
- **Fleming (1962)** and **Mundell (1963)** opened it to trade and to foreign lending.
- It is quick and transparent, and it gives the right sign for many questions.

[**What it leaves out:** prices are fixed for a year or two, debts are missing, and expectations are simple rules.]

[Three straight lines decide output, the interest rate, and the exchange rate together.]

Both Fleming and Mundell worked at the International Monetary Fund (Boughton 2003). Obstfeld and Rogoff (1995), among others, later rebuilt the subject from the decisions of households.

The limits matter later. We add debts in the fourth crisis, and we let prices move in the first one.

Chapter 20 explains how the interest rate moves the exchange rate. It does not explain when reserves run out, or what happens when firms owe foreign money. This lecture adds both, in Act III.

## The goods market: a weaker currency raises output

$$\widetilde{Y} = \frac{\bar{a} - \bar{b}_i\,i - \bar{b}_e\,e}{1 + \bar{b}_y}$$

- $\bar{a}$ is a change in demand, $i$ is the interest rate, and $e$ is the change in $E$, in percent.
- A **negative** $e$ is a depreciation, so it raises exports and output.
- **Islandia:** $\bar{b}_i = 1$, $\bar{b}_e = 1/3$, and $\bar{b}_y = 0.25$.
- A demand boom of 4 percent raises output by $4/1.25 =$ [3.2 percent].

[Output rises when demand rises, when the interest rate falls, or when the currency loses value.]

Equation (1) of the appendix. Every variable is a change from a starting point.

E is foreign money per unit of home money, as in the rest of the book. When E falls, home money loses value.

The denominator comes from imports. A part of each new dollar of demand goes abroad, so the multiplier is smaller than one.

The sign of e needs a condition. A weaker currency makes each imported good dearer, so quantities must react enough to win. This is the Marshall-Lerner condition.

## The currency loses 10 percent

[Notebook question 1 · 3 minutes]

[The dollar of Islandia loses 10 percent of its value, and the interest rate stays the same.]

1. **Predict.** In which direction does the curve move? How much does output change: 2.7, 3.3, or 10 percent?
2. **Test.** Move the slider **e** from 0 to −10, and then to 10.
3. **Explain.** Who buys more, and who buys less, when home money becomes cheaper?

[**Finished early?** About which fall in demand, **a**, hurts output as much as **e** = 10?]

The arithmetic for the board: 10 times one third is 3.33, and 3.33 divided by 1.25 is 2.7.

The next slides give the answer. Collect predictions first.

## The exchange rate moves the goods market curve

[Equation (1) of Appendix K with the numbers of Islandia. Fig. 1 of Appendix K.]

How to read it: the vertical axis is the interest rate, and the horizontal axis is the output gap. The dashed line is the starting position.

What to do live: move the slider from −20 to +20. A fall in E moves the curve to the right, and a rise moves it to the left. The title gives the change in output at an unchanged interest rate.

Point at: a change in the interest rate moves the economy along the curve. It does not move the curve.

## A stronger currency hurts output like a fall in demand

- The prediction: output rises by [2.7 percent], and the curve moves to the right.
- An appreciation of 10 percent costs as much output as a fall in demand of [3.3 percent].
- The reaction of trade is strong here. On average, a depreciation of 10 percent raises net exports by 1.5 percent of GDP. Our number gives 3.3.

[Use the direction of the model with confidence, and its sizes with care.]

The average comes from an international study (Leigh and others 2015). Countries differ a lot.

With a weaker reaction of trade, the currency must move more, and foreign debts become dangerous sooner. This will matter in the fourth crisis.

Exercise: taxes rise and demand falls by 2 percent of output. Which change in E keeps output constant? It must fall by 6 percent, because −2 − e/3 = 0.

## A change of the interest rate does not move the goods market curve

[The interest rate falls, so the curve of the goods market moves to the right.]

[The economy moves **along** the curve. The curve itself moves only when demand, $\bar{a}$, or the exchange rate, $e$, changes.]

A test for any curve: the variable on an axis never moves the curve. Here the interest rate is on the vertical axis.

Ask the same question for the money market, which comes next. Which variables move that curve? (Money and the demand for money, and not output.)

## The money market: a growing economy asks for more money

$$i = \frac{\widetilde{Y} - m + u}{\bar{\psi}}$$

- $m$ is the change in money, and $u$ is a change in the demand for money.
- $\bar{\psi}$ says how strongly people react to the interest rate. In Islandia it is 2.
- Output 4 percent higher raises the interest rate by [2 points].
- Money 4 percent higher lowers it by [2 points].

[With a fixed quantity of money, a boom makes money scarce, and its price rises.]

Equation (2) of the appendix. Economists call this line the LM curve. The letters stand for liquidity and money.

A picture: a town with a fixed number of coins. When business is good, every shop needs more coins in the drawer. Nobody can create new ones, so people compete for them and offer interest.

## Quantity or price: a central bank must choose

[Can a central bank fix the quantity of money and the interest rate at the same time?]

Take a quick vote. The answer is no, and the figure shows why: the two rules are two different lines.

## Fixed money gives a rising line, and a fixed rate gives a flat one

[Equation (2) of Appendix K with the numbers of Islandia. Fig. 2 of Appendix K.]

How to read it: the green line is the money market when the central bank fixes the quantity of money. The dotted flat line is a central bank that fixes the interest rate.

What to do live: move the slider for money. More money moves the green line down.

Point at: the flat line is the MP curve of Chapter 12. It describes almost every central bank today.

## The two rules differ when people suddenly want more money

- More money moves the line down. A higher demand for money moves it up.
- A panic raises the demand for money by 6 percent. The bank needs [6 percent] more money to keep the rate.
- A bank that fixes its rate does this by itself. It supplies any amount at that rate.

[A fixed interest rate is safer when money demand jumps. Fixed money is safer when spending jumps.]

The takeaway is the result of Poole (1970).

Supplying the money that people want in a panic is what a lender of last resort does.

We use both rules in this lecture. Fixed money makes the results of Mundell and Fleming very clear. A fixed rate describes a modern central bank, and we need it for the last crisis.

## Demand rises at home

[Notebook question 2 · 4 minutes]

[The government cuts taxes, and demand rises by 4 percent of output. The exchange rate does not move.]

1. **Predict.** Does output rise more when the central bank fixes the quantity of money, or when it fixes its interest rate?
2. **Test.** Run both cells, and move **a** to 4 in each graph.
3. **Explain.** What eats a part of the boom in the first graph, and not in the second?

[**Finished early?** Keep **a** at 4 in the first graph. How much money, **m**, brings the interest rate back to zero?]

Students know one answer already: with a fixed interest rate it is 3.2 percent. Ask whether fixed money gives more or less.

The next slides give the answer. Collect predictions first.

## With fixed money, a higher interest rate eats part of the boom

[Equations (1) and (2) of Appendix K with the numbers of Islandia. Fig. 3 of Appendix K.]

How to read it: the blue line is the goods market, and the green line is the money market. The gray dot is the start, and the orange dot is the new equilibrium.

What to do live: move the slider for demand from −6 to +6. The equilibrium moves along the green line.

Point at: the horizontal distance from the start to the new dot is smaller than the shift of the blue line.

## Crowding out: 2.3 percent and not 3.2

| Demand rises by 4 percent | Output | Interest rate |
|------------------------------------------|:-------------:|:-------------:|
| the bank fixes money | [+2.3] | +1.1 points |
| the bank fixes its interest rate | [+3.2] | no change |

- A boom needs more money. If money is fixed, the interest rate rises.
- A higher rate lowers investment. This loss is called **crowding out**.

[What the central bank holds constant decides how much of a tax cut becomes output.]

The arithmetic with fixed money: 4/1.75 = 2.3. The new term in the denominator is b_i/ψ = 0.5, the brake of the money market.

With a fixed rate the bank creates the money that the boom needs, 3.2 percent more.

Four percent more money, with no change in demand, raises output by 1.1 percent and lowers the rate by 1.4 points. Here money works only through the interest rate. In an open economy it finds a second way, through the currency.

## The boom with fixed money, in five steps

| Step | Reason |
|:---------------------------------------------------|:-------------------------------------------------|
| $(1+\bar{b}_y)\,\widetilde{Y} = \bar{a} - \bar{b}_i\,i$ | the goods market, with $e = 0$ |
| $i = \dfrac{\widetilde{Y}}{\bar{\psi}}$ | the money market, with $m = u = 0$ |
| $(1+\bar{b}_y)\,\widetilde{Y} = \bar{a} - \dfrac{\bar{b}_i}{\bar{\psi}}\,\widetilde{Y}$ | put the second line into the first |
| $\widetilde{Y} = \dfrac{\bar{a}}{1+\bar{b}_y+\bar{b}_i/\bar{\psi}}$ | bring $\widetilde{Y}$ to the left side |
| $\widetilde{Y} = \dfrac{4}{1.25+0.5} = 2.3$ | the numbers of Islandia |

Write the first two lines on the board and let students do the third one.

The new term in the denominator, 0.5, is the brake of the money market. If people react strongly to the interest rate, ψ is large, the brake is weak, and the result comes close to 3.2.

# The open economy

[Act II]

## The third line: someone must pay for the imports

$$\Delta FX = \underbrace{-\bar{b}_e\,e - \bar{b}_y\,\widetilde{Y}}_{\text{net exports}} + \underbrace{\bar{b}_k\,(i - i^w - f + e^e)}_{\text{foreign lending}}$$

- Reserves are constant when foreign lending pays for the trade deficit exactly.
- Lenders compare $i$ with the foreign rate $i^w$, a risk premium $f$, and the expected change in $E$, $e^e$.
- $\bar{b}_k$ is **capital mobility**: how much more they lend when the return is 1 point higher.

[The new line carries the main idea of the model: its slope shows how freely money crosses the border.]

Equation (3) of the appendix. It is the balance of payments of Appendix J, with income from abroad left out. Older books call it the BP curve.

The extra return of a home bond is i − i^w − f + e^e. If the home currency is expected to gain value, a foreign investor earns that gain too.

In modern models lenders adjust the stock of their loans once, and then the flow ends. For one or two years the difference is small.

## How wide is the canal between two lakes?

[Notebook question 3 · 4 minutes]

[Interest rates are the levels of two lakes, and capital mobility is the width of the canal. Output rises by 4 percent, so foreign money must pay for more imports.]

1. **Predict.** Lenders react little (a mobility of 0.5), or they react a lot (5). In which case must the interest rate rise more?
2. **Test.** Move the slider **b_k** from 0.5 to 5, and then to 10.
3. **Explain.** What happens to the line, and what does it mean for a country that lenders trust?

[**Finished early?** Keep **b_k** at 5, and move the premium, **f**, to 2. What does the country pay now?]

The picture: money is water, and interest rates are the levels of two lakes. If a wide canal joins them, the levels must be equal. If a dam stands between them, each lake keeps its own level. Capital mobility is the width of the canal.

The next slides give the answer. Collect predictions first.

## The more mobile capital is, the flatter the line

[Equation (3) of Appendix K with the numbers of Islandia. Fig. 4 of Appendix K.]

How to read it: along the line, reserves are constant. Above it more foreign money arrives than the country needs, and below it less.

What to do live: move the slider for mobility from 0.2 to 10. The line turns until it is almost flat. The title gives the interest rate that output of +4 percent needs.

The slider has no stop at 5. At 3 the answer is 0.3 points, and at 10 it is 0.1.

Point at: the two gray dashed lines are the extremes, low mobility and perfect mobility.

## With free capital, the country can finance a deficit at the foreign rate

- The prediction: [2 points] with a mobility of 0.5, and only [0.2 points] with a mobility of 5.
- With low mobility, a boom needs a much higher interest rate, or it drains reserves.
- A higher premium moves the whole line up: the country pays more for the same loan.

[The line is flat only as long as lenders trust the country.]

The slope is b_y divided by b_k.

A special case: a government forbids foreign loans. Then only net exports are left. With a fixed exchange rate and constant reserves, output cannot move at all. The line is vertical.

## Perfect mobility: the world decides the interest rate

$$i = i^w + f - e^e$$

[**Islandia in numbers:** the foreign rate is 4 percent and the premium is 1 point. People expect the dollar to lose 5 percent, so $e^e = -5$. The country must pay $4 + 1 + 5 =$ [10 percent].]

- This is the interest parity of Chapter 20, with a risk premium.
- When people expect a depreciation, the interest rate rises **today**.

[Fear of a devaluation costs money before anything has happened.]

Equation (4) of the appendix. It holds for levels and for changes.

Tell students to remember the last term. It is the most dangerous one, and it opens the door to the second crisis.

The policy trilemma of Chapter 20 follows from this equation. If capital is free and people trust the peg, then e^e = 0, so i = i^w + f. The central bank has no choice about its rate.

## The regime decides what is given and what adjusts

| | Fixed exchange rate | Flexible exchange rate |
|--------------------------|---------------------------------|----------------------------------|
| Given | the exchange rate | the quantity of money, or the interest rate |
| Adjusts | money and reserves | the exchange rate |
| A tax cut works through | money that flows in | a currency that gains value |

[The same three lines give two different economies.]

The three equations have more letters than equations, so something must come from outside. The regime decides what.

On a peg, people exchange as much money as they want at the promised rate. So the public decides the quantity of money, as in Appendix J.

## Two policies on a fixed rate

[Notebook question 4 · 4 minutes]

[Islandia has a fixed exchange rate, and money crosses the border freely.]

1. **Predict.** Which policy raises output: a tax cut, more money, both, or none?
2. **Test.** Move the slider **a** to 4. Then look for a slider for the quantity of money.
3. **Explain.** Which curve follows the other? Why does the graph have no slider for money?

[**Finished early?** Demand falls: move **a** to −4. Which change of the exchange rate, **e**, brings output back to normal?]

Remind students of the rule from Appendix J: on a peg, every dollar of new credit leaves as a dollar of reserves.

The next slides give the answer. Collect predictions first.

## On a peg, money follows the economy

[Equations (1) to (3) of Appendix K with the numbers of Islandia. The diagram is standard; De Gregorio (2007, chapter 20) discusses the same cases. Fig. 5 of Appendix K.]

How to read it: blue is the goods market, dark green is the money market, and the flat light green line is external balance. Dashed lines are the starting positions.

What to do live: move the slider for demand from −4 to +4. The blue line moves because demand moves. The dark green line follows, because foreigners bring money or take it away.

Point at: the new equilibrium is always on the flat line. The interest rate cannot leave it.

## On a peg, fiscal policy is strong and monetary policy is powerless

- **A tax cut:** output [+3.2] percent. Foreign money comes in, so the interest rate does not rise and nothing is crowded out. Reserves rise.
- **More money:** output [0]. Lenders leave, and the new money returns to the bank for euros. Reserves fall.
- **One tool is left:** a devaluation. It works if it is a surprise, and if people believe that it is the last one.

[Lending to the government changes only what the central bank owns: more bonds, and fewer reserves.]

If people expect another devaluation, e^e becomes negative, the interest rate rises, and output falls. The gain is also temporary, because prices at home rise after some time.

A negative shock runs everything backward. Money and reserves fall, and the central bank cannot stop the recession without breaking its promise.

Exercise: demand falls by 4 percent. A devaluation of 12 percent brings output back to zero, because −4 − e/3 = 0.

## A fixed rate: demand moves output with its full strength

$$\widetilde{Y} = \frac{\bar{a} - \bar{b}_i\,(i^w + f - e^e) - \bar{b}_e\,e}{1 + \bar{b}_y}$$

- A demand boom of 4 percent: output [+3.2] percent.
- A rise of 2 points in the foreign rate: output [−1.6] percent.
- A devaluation of 10 percent: output [+2.7] percent.
- The quantity of money does not appear in the formula.

[On a peg with free capital, the central bank gives up its interest rate.]

Equation (5) of the appendix. The interest rate comes from parity, and the goods market then decides output.

On a normal day e is zero. We keep it in the formula for the day of a devaluation.

All results assume that the bank does not sterilize. With free capital, each new dollar leaves at once.

## A fixed rate takes the interest rate away from the central bank

[The country has a fixed exchange rate, and its central bank can still lower the interest rate in a recession.]

[With free capital, lenders leave as soon as the rate is below $i^w + f - e^e$. Reserves fall until the rate is back.]

This is the trilemma of Chapter 20 in one sentence. A country can have two of three things: a fixed rate, free capital, and its own interest rate.

Ask for the exception: controls on capital flows. The figure on mobility shows what they can do and what they cannot do.

## A flexible rate: money moves output with its full strength

$$\widetilde{Y} = m - u + \bar{\psi}\,(i^w + f - e^e)$$

- Four percent more money: output [+4] percent.
- A demand boom of 4 percent: output [0].
- The demand for goods does not appear in the formula.

[With a flexible rate and fixed money, the market finds the exchange rate that keeps output where money puts it.]

Equation (6) of the appendix. It holds when the central bank fixes money, and when people expect the present exchange rate to last.

The interest rate is given by the world. So output must be at the level where people want to hold exactly this money.

The goods market then decides the exchange rate.

## More money with a flexible rate

[Notebook question 5 · 4 minutes]

[The central bank creates 4 percent more money, and the exchange rate is free.]

1. **Predict.** Output rises by 4 percent, and only the currency can bring the demand for it. How much must it lose: 4, 10, or 15 percent?
2. **Test.** Move the slider **m** to 4. Then bring it back to 0, and move **a** to 4.
3. **Explain.** Which policy moves output now? Who pays for the tax cut?

[**Finished early?** Keep **a** at 4, and find the **m** that keeps the exchange rate where it was.]

A hint for the arithmetic: demand must rise by 4 times 1.25 = 5 percent of output, and each percent of depreciation gives one third.

The next slides give the answer. Collect predictions first.

## With a flexible rate, the currency moves the goods market

[Equations (1) to (3) of Appendix K with the numbers of Islandia. Fig. 6 of Appendix K.]

How to read it: the colors are the same as in the figure for the peg. The dark green line moves because the bank creates money. The blue line follows, because the currency moves.

What to do live: move the slider for money from −4 to +4 and read E in the title.

Compare with the figure for the peg. There the money line followed. Here the goods line follows.

## The currency must fall by 15 percent, and exporters gain

- The prediction: $E$ falls by [15 percent], because $4 \times 1.25 \times 3 = 15$.
- After a tax cut the opposite happens: $E$ **rises** by [12 percent] and output does not move.
- Net exports fall by as much as the tax cut added.

[In a closed economy, investors pay for a tax cut. With a flexible rate, exporters pay for it.]

Harbor Boatworks loses foreign orders although it did nothing wrong, and its workers may never learn why.

A check question: one politician says that a fiscal expansion always creates jobs, and another says that it never does. Both are right, in different regimes.

If the bank adds 3.2 percent more money after the tax cut, the currency does not move, and the result is that of the peg.

## The regimes exchange the power of the two policies

| Free capital | Fixed rate | Flexible rate, fixed money |
|----------------------------|:----------------------:|:----------------------:|
| Tax cut of 4 percent | output [+3.2] | output 0, $E$ +12 |
| Four percent more money | output 0, reserves fall | output [+4.0], $E$ −15 |

[A fixed rate gives power to fiscal policy, and a flexible rate gives it to monetary policy.]

This is the classic result of Mundell and Fleming. Ask students to explain each cell in one sentence, without the equations.

The result depends on free capital. The next figure shows what happens when capital is less free.

## What if money cannot cross the border freely?

[China limited capital flows for decades. Do the results of the previous slide still hold there?]

[With almost closed borders, which regime makes a tax cut stronger in the end: the fixed or the flexible one?]

A hint: with closed borders, a trade deficit cannot be financed by lenders. On a peg it drains money.

## The effect of a tax cut depends on the regime and on mobility

[The model of equations (1) to (3) of Appendix K, after all flows of money have ended and without sterilization. Demand or money rises by 4 percent. Fig. 7 of Appendix K.]

How to read it: the horizontal axis is capital mobility on a logarithmic scale, from almost closed on the left to very open on the right. Each line is the change in output.

What to do live: hide the line for money in the legend, and compare the two lines for the tax cut. They cross at a mobility of 0.5.

Point at: more money with a fixed rate is not in the figure. It gives zero at every degree of mobility.

## With closed borders, the ranking of the tax cut is reversed

- The prediction: the **flexible** regime. A tax cut gives [2.7] there, and 0 with a fixed rate.
- With open borders it is the opposite: 0, and [3.2] with a fixed rate.
- *In the end* matters. On the first day, the tax cut on a peg still raises output by 2.3 percent.

[Capital controls give a central bank time, not freedom.]

With closed borders the trade deficit drains money a little each year. The effects fade over one to five years, depending on how much money the economy uses.

This time is the independence that the trilemma gives to a country with controls. A bank that sterilizes can make it longer, and it pays with reserves.

Why 0.5? At that mobility, the money market line and the external balance line have the same slope. The boom raises the interest rate by exactly the amount that attracts the money for the extra imports. There is no pressure on the currency, so the regime does not matter.

## If people expect the currency to come back, the interest rate can differ

$$e = n\,(i - i^w - f)$$

- People expect $E$ to return to its normal value after $n$ years.
- A central bank that raises its rate makes the currency stronger. A premium makes it weaker.
- **Islandia:** $n = 3$, so a cut of 2 points lowers $E$ by [6 percent].

[Now a central bank can move its own interest rate, and the currency helps it.]

Equation (7) of the appendix, and equation (8) of Chapter 20 in our notation.

It changes one earlier result. When people expected the new rate to last, the currency absorbed a fall in demand completely. Now they expect it to come back, so it moves less, and output takes a part of the shock.

## Which regime protects output?

[Notebook question 6 · 4 minutes]

[Four shocks hit Islandia: less demand, a higher interest rate abroad, a lending boom, and a higher demand for money. People expect the exchange rate to return after three years.]

1. **Predict.** For which shock is a fixed exchange rate better than a flexible rate with a fixed quantity of money?
2. **Test.** Run the cell, and compare the three rules for each shock.
3. **Explain.** Why does the third rule have no bars? What must the central bank know to follow it?

[**Finished early?** Move **i_w**, the interest rate abroad, to 3. Which rule turns this bad news into good news? Do you believe it?]

The figure compares a fixed rate, a flexible rate with fixed money, and a flexible rate with a bank that moves its interest rate to protect output. In the lending boom, the risk premium falls by 2 points.

The next slides give the answer. Collect predictions first.

## A flexible rate protects output if the bank moves its interest rate

[The model of equations (1) to (3) and (7) of Appendix K, with the numbers of Islandia. The third rule has no bars, because output does not move. Fig. 8 of Appendix K.]

How to read it: each group is one shock. The bars show the change in output, in percent, under each rule.

What to do live: hover over the bars. Then ask why the third rule has no bars at all. (They are all zero.)

Point at: the last group. The fixed rate has no bar there either.

## The best regime depends on the shock

| Shock | Fixed rate | Fixed money | Bank moves its rate | $E$ in the last case |
|----------------------------------------|:----------:|:----------:|:------------------:|:------------------:|
| Demand falls by 4 percent | −3.2 | −1.8 | [0] | −6 |
| Foreign rate rises by 2 points | −1.6 | +0.9 | [0] | −3 |
| Lending boom | +1.6 | −0.9 | [0] | +3 |
| Demand for money rises by 4 percent | [0] | −1.8 | [0] | 0 |

[The zeros are too good. They need a bank that sees every shock immediately, and an economy without foreign debts.]

The prediction: the fixed rate wins for the shock to money demand, because the bank automatically supplies the money that people want.

Look at the lending boom under a fixed rate. Nobody complains about a boom, and few governments save for the day when the lenders leave. Many crises in Act IV began with this cell.

A fall in exports is different from a fall in demand at home, because it also takes away foreign money. With a mobility of 0.5 and a fixed rate, a fall in demand of 4 percent lowers output by 2.3 percent. A fall in exports of the same size lowers it by 6.9 percent.

## One number in this table looks wrong

[A skeptic says: "The foreign interest rate rises, and your model says that output **rises** by 0.9 percent. Countries that borrow abroad do not celebrate when foreign rates rise."]

[Reply: correct. The result needs a fixed quantity of money and an economy without debts in foreign money. High foreign rates also often come with a recession abroad, and many central banks do not let the currency fall. The missing debts are the door to the fourth crisis.]

The mechanism behind the odd number: a higher interest rate makes people hold less money, so the same quantity of money pays for more output. For the same reason the lending boom lowers output in this column.

De Gregorio (2007, chapter 20) gives the last three reasons in the reply: a recession abroad, central banks that resist the fall, and debts in foreign money.

## The day after the announcement

[Notebook question 7 · 4 minutes]

[The central bank announces 4 percent more money. Prices need three years to follow. In the end, the currency has lost 4 percent.]

1. **Predict.** How far does the currency fall on the first day: 2, 4, or 10 percent?
2. **Test.** Run the cell. Then move the slider **n**, the years that prices need, to 1 and to 5.
3. **Explain.** Why does the currency move more when the prices in the shops move less?

[**Finished early?** With which **n** is the first fall exactly 4 percent?]

Ask for a sketch before anybody runs the cell. Two students can draw theirs on the board.

The next slides give the answer. Collect predictions first.

## The slow price does nothing, and the fast price does too much

[Equation (8) of Appendix K with the numbers of Islandia, after Dornbusch (1976). Fig. 9 of Appendix K.]

How to read it: the horizontal axis is years after the news. Blue is the exchange rate, and green is prices at home. The dotted line is the final level of E.

What to do live: move the slider for the years of fixed prices from 1 to 5. The first fall becomes larger when prices are slower.

Point at: after three years prices jump up by 4 percent, and the two changes agree.

## The fall of the first day is 10 percent, and 4 remain

- The prediction: $E$ falls by $4 \times (1 + 3/2) =$ [10 percent], and then gains 2 percent a year.
- With output free to rise, the first fall is smaller: [6.4 percent].
- The data support the idea only in part. It fits major turning points in monetary policy, but not most other large swings (Rogoff 2002).

[A large fall on one day does not prove that the market is wrong.]

In some economies the overshooting disappears when output can move.

A second complication is that trade reacts slowly. Contracts are signed months ahead. In the first months after a depreciation, the trade balance can even become worse. Over time it looks like the letter J.

Check question: can a central bank make the exchange rate calmer by making prices more rigid? No. A larger n means a larger first fall.

The three steps in numbers, for 4 percent more money, n = 3, and ψ = 2. The interest rate falls by 2 points. The currency must gain 2 percent a year for three years. It ends 4 percent lower. So it must fall by 10 percent on the first day.

## If prices are slow, the first day is special

$$e_{today} = -\,m\left(1 + \frac{n}{\bar{\psi}}\right)$$

- Money rises. Prices do not move for $n$ years, so the interest rate falls first.
- Nobody holds bonds that pay less, unless the currency is about to **gain** value.
- It can gain only if it first falls below its final level.

[Exchange rates move a lot because prices in the shops move so little.]

Equation (8) of the appendix. The idea is from Dornbusch (1976). Output stays at its normal level in this version.

## Advice for one country

[Notebook question 8 · to present after class · 4 minutes]

[A president asks you: fixed or flexible? Choose a real country, and the shock that it fears most.]

1. **Choose.** Which shock is it: demand (**a**), the interest rate abroad (**i_w**), the lenders (**f**), or the demand for money (**u**)? Which rule do you expect to win?
2. **Look.** Run the cell, move the slider of your shock, and read its three bars.
3. **Prepare.** Write the advice in one sentence, with one number, and the condition under which it is wrong.

Start it in class and let students finish at home. At the beginning of the second class, three students present, two minutes each. Ask the others for the condition under which the advice is wrong. A good one is debt in foreign money, which this model does not have.

This question has no answer in the slides. Every student brings a different one.

# Four crises

[Act III]

## One model, four changes: ask which part breaks

| Crisis | Change in the model | What breaks | Warning sign |
|------------------------------|----------------------------------|-----------------------------|-----------------------------------|
| **1. Reserves run out** | credit grows without end | the stock of reserves | a deficit paid by the central bank |
| **2. Defend or quit** | people expect a devaluation | the will to defend the rate | a deep recession |
| **3. Lending stops** | foreign loans end | the supply of loans | short debt above reserves |
| **4. Debts in foreign money** | a fall in $E$ raises debts | firms and banks | loans in dollars, income at home |

[The model of Act II has no crises. Each change opens a door to a different one.]

The authors: Krugman (1979) and Flood and Garber (1984) for the first, Obstfeld (1986, 1996) for the second, and Calvo (1998) and Krugman (1999) behind the last two.

The literature often speaks of generations of models, because the ideas came one after another. The order is one of publication and not of importance. A real crisis can start in one row and end in another.

A practical use: when students read about a new crisis in the news, they can ask which row it is.

## Crisis 1: a central bank pays for the budget, and the peg gets a date

$$T = \frac{1}{g_{DC}}\,\ln\!\left(\frac{M}{DC_0}\right) - \bar{\psi}$$

- Domestic credit $DC$ grows at the rate $g_{DC}$, so reserves fall every year.
- The first term: how long reserves last **without** an attack.
- On the day of the float, people want less money, and all sell. So the attack comes $\bar{\psi}$ years earlier.

[The peg ends when reserves equal the money that people are about to return, not when they are zero.]

Equation (9) of the appendix. The model follows Krugman (1979), in the simpler form of Flood and Garber (1984). Prices are flexible here, because the story lasts for years.

In this model ψ is measured in years, because it multiplies a growth rate per year.

## The attack comes when the shadow rate touches the peg

$$\ln E^s = \ln E_{fix} - \left[\ln\!\left(\frac{DC}{M}\right) + \bar{\psi}\,g_{DC}\right]$$

- $E^s$ is the **shadow exchange rate**: the value of the currency if the peg ended today.
- While it is above the peg, an attack would lose money.
- When it touches the peg, an attack costs nothing. One day later it brings a sure profit.

[Everybody wants to be first, so the attack comes exactly when the two rates are equal.]

Equation (10) of the appendix.

Each year credit grows, and the shadow rate falls. If the exchange rate jumped on the day of the attack, somebody would make a sure profit on that day. The race among investors removes the jump.

## The date of the attack

[Notebook question 9 · 4 minutes]

[Islandia has money of 100, credit of 40, and credit that grows by 15 percent a year. Its reserves would last 6.1 years.]

1. **Predict.** With ψ = 2, does the end come after 2.1, 4.1, or 6.1 years? How many of the 60 units leave on that day: none, 26, or all?
2. **Test.** Run the cell. Then move the slider **g_DC** to 0.10 and to 0.25.
3. **Explain.** Which line jumps on the day of the attack, and which one does not? Why?

[**Finished early?** A foreign loan raises reserves from 60 to 70, so credit, **DC**, is only 30. How much time does it buy?]

The rule on the slides before gives the date. Let students use it before they run the cell.

The next slides give the answer. Collect predictions first.

## The date of the attack, in five steps

| Step | Reason |
|:---------------------------------------------------|:-------------------------------------------------|
| $DC_T = M\,e^{-\bar{\psi}\,g_{DC}}$ | after the attack, credit is all the money that people still want |
| $DC_0\,e^{\,g_{DC}\,T} = M\,e^{-\bar{\psi}\,g_{DC}}$ | credit grows at the rate $g_{DC}$ |
| $\ln DC_0 + g_{DC}\,T = \ln M - \bar{\psi}\,g_{DC}$ | take logarithms on both sides |
| $T = \dfrac{1}{g_{DC}}\,\ln\dfrac{M}{DC_0} - \bar{\psi}$ | solve for $T$ |
| $T = 6.1 - \bar{\psi}$, with $\bar{\psi} = 2$ | the numbers of Islandia |

The first line is the idea of the model, and the rest is algebra. After the attack no reserves are left, so money equals credit. People want less money than before, because they now expect inflation at the rate of credit growth.

Show this slide after students have written their prediction. Let them finish the last line: 6.1 − 2 = 4.1.

## The attack comes before the reserves are gone

[Equations (9) and (10) of Appendix K with the numbers of Islandia, after Krugman (1979) and Flood and Garber (1984). Fig. 10 of Appendix K.]

How to read it: on the left, reserves. The dashed line shows how they would fall without an attack. On the right, the exchange rate is flat until the attack, and the dashed line is the shadow rate.

What to do live: move the slider for the growth of credit from 0.1 to 0.3. The date comes closer, and more money leaves in a day.

Point at: on the left there is a jump, and on the right there is none. The sudden event is in the reserves and not in the price.

## Speculators choose the day, not the outcome

- The prediction: after [4.1 years], and [26] of the 100 units of money leave in one day.
- The reserves jump on that day, and the exchange rate does not. A jump would be a sure profit, so somebody would act earlier.
- With credit growth of 25 percent, the attack comes after only 1.7 years.
- A loan that raises reserves from 60 to 70 moves the date from 4.1 to 6.0 years.

[Reserves, loans, and controls buy time. The remedy is in the budget.]

With credit growth of 10 percent, the attack comes after 7.2 years and 18 units leave in a day. With 25 percent it comes after 1.7 years and 39 units leave.

The loan of 10 units buys almost two years. If the deficit stays the same, it buys only about eight months. With less credit at the start, growth of 15 percent means a smaller deficit. If the central bank must pay for the same deficit, credit grows faster, and the attack comes after about 4.8 years.

What the model cannot explain: it has no recession, and the government watches and does nothing. Obstfeld (1986) showed that a peg with healthy accounts can also fall, if people expect the central bank to print more money after an attack.

A picture: a ferry company has 60 tickets and gives away a few every year. Everybody knows that 26 of the 100 islanders will want to leave on the day on which the ferry stops. If they wait until one ticket is left, 25 of them stay behind. So all 26 go to the harbor on the day on which exactly 26 tickets are left.

## Large reserves do not prove that a peg is safe

[The central bank still has 26 of its 60 units of reserves, so the fixed rate is safe for some years.]

[In crisis 1 the attack comes exactly at this point. The 26 units that are left all leave on one day.]

Two questions are more useful than the size of the stock. How fast does credit grow? And how much of the reserves is promised to others, as in Thailand in 1997?

## Crisis 2: a government can decide that the peg is not worth its cost

$$\widetilde{Y}_{defend} = \frac{\bar{a} - \bar{b}_i\,\delta}{1 + \bar{b}_y}$$

- People fear a devaluation of $\delta$ percent, so the interest rate rises by $\delta$ points.
- **Fear alone lowers output.** A feared loss of 5 percent costs [4 percent] of output.
- The government quits if output would fall below $-\bar{q}$, the value that it gives to its reputation.

[Here the peg ends by a decision, and not because the reserves are gone.]

The idea is from Obstfeld (1996), who works with wages. We use the interest rate.

The case behind this model is the United Kingdom in 1992. The central bank was not paying for its budget, so the first model cannot explain it.

## A peg can be safe, fragile, or doomed

$$\begin{array}{ll} \text{safe:} & \bar{a} > -(1+\bar{b}_y)\,\bar{q} + \bar{b}_i\,\delta \\ \text{fragile:} & \text{in between} \\ \text{doomed:} & \bar{a} < -(1+\bar{b}_y)\,\bar{q} \end{array}$$

[**Islandia in numbers:** $\bar{q} = 5$ and $\delta = 5$. The peg is safe above [−1.25] percent of demand and doomed below [−6.25].]

[In the fragile zone the same economy has two outcomes, and no number in its accounts tells which one will come.]

Equation (11) of the appendix.

A picture: a rumor says that a theater will close. People stop buying season tickets, and the owner loses money every week. Without the rumor the theater would have stayed open. Now closing is the cheaper choice, and the rumor comes true. A rich theater survives any rumor, and a bankrupt one closes without it.

## The same economy, with trust and with fear

[Notebook question 10 · 4 minutes]

[Demand is 3 percent below normal. The government gives up its fixed rate if output falls by more than 5 percent.]

1. **Predict.** Does the fixed rate survive if people trust it? And if they fear a loss of 5 percent?
2. **Test.** Run the cell. Then move **delta**, the loss that people fear, to 0 and to 8.
3. **Explain.** When does the same economy have two possible futures?

[**Finished early?** Move **a** to −7. Can trust still save the fixed rate?]

For the board: with trust, −3/1.25 = −2.4. With fear, (−3 − 5)/1.25 = −6.4.

The next slides give the answer. Collect predictions first.

## Between safe and doomed lies a zone where beliefs decide

[Equation (11) of Appendix K with the numbers of Islandia. The idea is from Obstfeld (1996). Fig. 11 of Appendix K.]

How to read it: the horizontal axis is demand. The green line is output if people trust the peg, and the blue line is output if they fear a devaluation. The dotted line is the deepest recession that the government accepts.

What to do live: move the slider for the feared loss from 0 to 8. With no fear the fragile zone disappears. With more fear it becomes wider.

Point at: find −3 on the horizontal axis. The green line is above the dotted line, and the blue line is below it.

## The belief about the peg comes true

- With trust, output is [−2.4] percent, and the government keeps its promise.
- With fear, output is [−6.4] percent, and the government quits.
- Fear is therefore a cause of crises, and not only their result.

[If beliefs alone decide, a promise of help can save the peg. If the peg is doomed, the same loan pays only the investors who leave.]

In a real crisis nobody knows in which zone the country is. This is the hardest judgment of all.

The debate: Krugman (1996) argued that the fragile zone disappears when everybody can see that the economy is getting worse and the end is certain. Investors then attack on the first day on which they can win. If the end is only possible, the zone becomes smaller and does not disappear.

## The United Kingdom in 1992 fits the second model

- Its economy had shrunk by [1.4 percent] in 1991 and was flat in 1992.
- Germany had raised its interest rate after its unification, and the peg passed that rate on.
- The country left on September 16, 1992, and output grew by [2.3 percent] in 1993.

[For this country a weaker currency was a relief. The fourth crisis shows why others were less lucky.]

Sources: Bank of England (1992), and the Global Macro Database for growth.

How to tell the first type from the second in the data: look at the years before the attack. In the first, domestic credit grows and reserves fall for years. In the second, reserves may be stable until the last weeks, and the country has a recession or high unemployment.

## Crisis 3: when lending stops, the currency or output must close the gap

$$-\bar{b}_e\,e - \bar{b}_y\,\widetilde{Y} = s \qquad\qquad \text{fixed rate:}\quad \widetilde{Y} = -\frac{s}{\bar{b}_y}$$

- Foreigners paid for a trade deficit of $s$ percent of output. Now nobody pays.
- Net exports must rise by $s$, with no reserves to spare.
- Either the currency loses value, or people become too poor to import.

[A country that cannot borrow must sell more abroad or buy less, and it must do it today.]

Equations (12) and (13) of the appendix. Calvo (1998) made the name sudden stop famous.

A picture: a family pays for a part of its spending with a credit card. One morning the card is refused. The family can earn more or buy less.

Mexico is the example. In 1992 and 1993, foreign loans paid for its deficit. In 1994 they paid for about a third, and reserves paid for the rest. In 1995 the deficit was almost zero.

## Three percent of output stops arriving

[Notebook question 11 · 4 minutes]

[Foreigners lent Islandia 3 percent of its output each year. One morning they stop.]

1. **Predict.** Which regime has the deeper recession, fixed or flexible? How deep: 3, 6, or 12 percent?
2. **Test.** Run the cell. Then move **b_y**, the reaction of imports to output, to 0.5.
3. **Explain.** Which two ways does a country have to live without the loans? Which one is closed on a fixed rate?

[**Finished early?** A few lenders stay: move **b_k** to 1. How deep is the recession now?]

3 divided by 0.25 is 12. Ask students whether they believe the number. The discussion comes after the figure.

The next slides give the answer. Collect predictions first.

## The regime that promised stability has the deepest recession

[Equations (1), (2), and (12) of Appendix K with the numbers of Islandia. Fig. 12 of Appendix K.]

How to read it: blue bars are output, and orange bars are the exchange rate, both in percent. There is no orange bar for the fixed rate, because E does not move.

What to do live: move the slider for the size of the stop from 1 to 5 percent of output.

Point at: the first group. With a fixed rate, the whole gap is closed by a recession.

## With a fixed rate, output does all the work

- The prediction: a fall of [12 percent], with an interest rate 15 points higher.
- With a flexible rate, the currency falls by about [11 percent] and closes the gap.
- The 12 is an extreme case. If lenders react a little, it is 3.4. If imports react twice as strongly, it is 6.
- Reserves of 2 percent of output lower it to 4 percent in the first year.

[Trust the sign and the ranking of the regimes, not the 12 percent.]

Three choices make the number so large: no reserves, lenders who do not react at all, and a small import share.

With a flexible rate, output even rises by 2 to 3 percent in this version. Students should doubt it. Chari, Kehoe, and McGrattan (2005) find the same in a modern model: a sudden stop alone does not lower output. Real stops come with deep recessions, so something is missing. The fourth crisis adds it.

## Closed economies need a larger fall in the currency

$$\text{fall in } RER = \frac{x}{1+x} \qquad\qquad x = \frac{1-\omega}{0.4}$$

- $\omega$ is the share of traded goods that a country pays with its own income.
- Foreigners pay for the rest, and that part disappears with the stop.
- If a country trades little, each percent of depreciation moves little trade.

[Trade is a protection: the more a country trades, the smaller the fall that it needs.]

Equation (14) of the appendix, after Calvo, Izquierdo, and Talvi (2003). The number 0.4 is the strength with which demand for home goods reacts to their relative price. The authors use it because it is the lowest estimate that they found, so the true changes may be smaller.

The conversion x/(1+x) is ours. It turns the rise in the relative price of traded goods into a fall of the real exchange rate in the direction of this book.

## Five countries of Latin America after 1998

[Chile pays for 81 percent of its traded goods, and Argentina for 66 percent. Which one needs the larger fall?]

Let students compute one of the two. For Argentina, x = 0.34/0.4 = 0.85, and 0.85/1.85 = 0.46.

## Countries that pay for less need a larger depreciation

[Equation (14) of Appendix K; the points are the published values of [Calvo, Izquierdo, and Talvi (2003)](https://doi.org/10.3386/w9828). Fig. 13 of Appendix K.]

How to read it: the horizontal axis is the share ω. The vertical axis is the fall in the real exchange rate that a stop requires. The line is the formula, and the points are the published numbers.

What to do live: hover over the points.

Point at: the formula gives the published numbers with an error of at most 0.3 points, which comes from the rounding of ω.

## Argentina needed a fall of 46 percent, and Chile 32

- Argentina: $\omega = 0.66$, so the real exchange rate must fall by [46 percent].
- Chile: $\omega = 0.81$, so it must fall by [32 percent].
- In the price of foreign money, that is a rise of 85 percent against 48 percent.

[The size of the deficit alone does not tell you the size of the depreciation. The share $\omega$ does: it is low in a closed economy with large foreign debts.]

A country with ω = 0.56, like Brazil in the table, needs a fall of more than one half.

The numbers of the appendix: the formula gives 45.9 for Argentina and 32.2 for Chile. The paper publishes 46.2 and 32.4.

The share ω is high in a country that trades much, and also in one with a small deficit and small foreign debts.

## Why do all lenders leave on the same day?

Each bank has lent one dollar that falls due today. The **cover** is the foreign money that the country can pay today, for each dollar of short-term debt. Here it is 0.50.

| | Everybody else renews | Everybody else leaves |
|--------------------|:---------------------------:|:---------------------------:|
| **You renew** | [1.06] | 0.10 |
| **You leave** | 1.00 | [0.50] |

[Calm and panic are both possible. If the others leave, leaving is the best answer.]

Play the game. Give each student a card, renew or leave, and let them decide at the same time. Then change the cover to 1.2 and play again.

Read the first column. If the others renew, you earn more by renewing. Read the second column. If the others leave, you get 0.50 by leaving and 0.10 by staying.

This is the logic of a bank run (Diamond and Dybvig 1983). Chang and Velasco (2001) applied it to the banks of a country that borrows abroad.

## A run needs short-term debt above the foreign money at hand

$$0.10 < \frac{FX + CA}{STD} < 1$$

| Reserves at the end of 1996, percent of short-term bank debt | Without gold | With gold |
|-----------------------------------------------|:-----------------:|:-----------------:|
| South Korea | [47] | 47 |
| Thailand | [59] | 61 |
| Malaysia | over 200 | over 200 |

[The debt structure decides who is vulnerable. Nervous lenders decide the date.]

Equation (15) of the appendix. Data: Corsetti, Pesenti, and Roubini (1998, Table 36). The table leaves out the current account, which was negative in all three countries.

If the country can pay all its short-term debt, a run cannot start. The protection is then never used. It can come from reserves, from longer loans, or from a credit line.

A bank panic under a peg is especially hard to stop, because the central bank cannot create foreign money.

## Crisis 4: a weaker currency helps exporters and hurts debtors

$$\widetilde{Y} = \frac{-\bar{b}_i\,(i + f) - (\bar{b}_e - \bar{\beta}\,d)\,e}{1 + \bar{b}_y}$$

- $d$ is debt in foreign money, as a share of GDP, owed by firms with income at home.
- $\bar{\beta}$ is the spending that they cut for each dollar of loss.
- A fall in $E$ helps only if the gain of exporters is larger than the loss of debtors.

[The same depreciation can raise output in one country and lower it in another.]

Equation (16) of the appendix.

A picture: the cafés of Islandia borrowed euros to renovate, and their guests pay in dollars. When the dollar falls, the loan becomes larger and the income does not. They dismiss workers. On the same street, Harbor Boatworks sells more boats abroad and hires.

A firm that owes foreign money and also sells its product for foreign money is not part of d. The dangerous debt belongs to builders, shops, and electric companies.

## A depreciation can hurt from a debt of 22 percent of GDP

| | Critical debt | In Islandia |
|----------------------------------------------------|:----------------------------:|:------------------:|
| while the risk premium does not move | $\bar{b}_e\,/\,\bar{\beta}$ | [44%] |
| once the premium rises with each fall in $E$ | $\bar{b}_e\,/\,(\bar{\beta} + \bar{b}_i\,\bar{\varphi})$ | [22%] |

- Below 22 percent, a fall in $E$ helps.
- Between 22 and 44 percent, a small fall helps and a large one can hurt.
- Above 44 percent, it hurts even while the premium stands still.

[The limit of 44 percent holds only as long as nobody is afraid.]

Equation (17) gives the first line, and equation (18) in equation (16) gives the second. With b_e = 1/3 and β = 0.75: 0.333/0.75 = 44 percent. With φ = 0.75 as well: 0.333/1.5 = 22 percent.

Losses up to a cushion h are absorbed. Beyond it, the premium rises by φ for each percent of loss, up to a maximum.

These are our own numbers. With β = 0.25, the first limit is 133 percent of GDP.

## Fear feeds itself: losses raise the premium, and the premium causes losses

$$f = \bar{\varphi}\,\max(0,\; -d\,e - \bar{h}) \leq \bar{f} \qquad\qquad e = n\,(i - f) - z$$

- A fall in $E$ creates losses, and losses frighten lenders.
- A higher premium lowers $E$ again, and the circle starts anew.
- One round multiplies the fall by $n\,\bar{\varphi}\,d$. Above [one], each round is stronger than the one before.

Equation (18) of the appendix, and equation (7) with an outside shock z that lowers E by z percent.

With n = 3 and φ = 0.75 the limit is a debt of 1/2.25 = 44 percent of GDP. It equals the first critical debt only by an accident of our numbers. Tell students, because they will notice it. The circle starts only when losses exceed the cushion, and it ends when the premium reaches its maximum.

The central bank sets its interest rate in this section, and people expect E to return.

## A small shock in a country with large debts

[Notebook question 12 · 4 minutes]

[A shock takes 2 percent from the currency. Firms owe foreign money equal to 60 percent of GDP.]

1. **Predict.** How far does the currency fall in the end? Is there one answer, or are there several?
2. **Test.** Run the cell. Then move **d**, the debt, to 0.2, and bring it back to 0.6.
3. **Explain.** Where do the two lines meet? What must people believe to end at each point?

[**Finished early?** Keep **d** at 0.6 and raise **i**, the interest rate of the central bank. When does the crisis disappear?]

Let students vote for one or for several. Then ask what would make a second answer possible.

The next slides give the answer. Collect predictions first.

## With large debts, one small shock has two resting points and a border between them

[Equations (7), (16), and (18) of Appendix K with the numbers of Islandia. Krugman (1999) and Aghion, Bacchetta, and Banerjee (2000) study related circles. Fig. 14 of Appendix K.]

How to read it: the horizontal axis is the fall in E that people see. The orange line is the fall that their fear then produces. An equilibrium is a point where the two are equal, so it lies on the dashed line.

What to do live: move the slider for debt from 0.2 to 0.8. With 0.2 the orange line stays below the dashed line after the first crossing, and only one point is left.

Point at: the point in the middle is a border and not a resting point. A slightly larger fall pushes the economy to the crisis.

## Calm or crisis: output falls by 0.2 or by 8.8 percent

| Debt of 60 percent of GDP, shock of 2 percent | $E$ | Output |
|-------------------------------------------------|:-----------:|:-----------:|
| Calm | −2.0 | [−0.2] |
| The border between the two | −13.6 | −4.4 |
| Crisis | −26.0 | [−8.8] |

- In the crisis, the premium costs 6.4 points and the losses on debt cost 9.4. Exporters give back 6.9.
- With debt of 20 percent there is only one outcome, and output **rises** by 0.3.

[The debt does damage twice: it cuts the spending of firms, and it makes credit expensive for everybody.]

The arithmetic of the crisis, from equation (16) with e = −26 and a premium of 8 points: 8/1.25 = 6.4 for the premium, 0.75 × 0.6 × 26/1.25 = 9.4 for the debts, and 26/3/1.25 = 6.9 for exports. After the gain of exporters, the debts cost about 2.4 points net.

A strong defense can remove the crisis. With a bank rate 1.5 points higher, only one outcome is left, and output is about 1 percent below normal. A small and certain loss removes a large and possible one.

Do not present the sizes as a forecast for a real country. The parameters show how the mechanism works.

## The cliff

[If debt in foreign money grows slowly, does the danger grow slowly too?]

Ask for a sketch: debt on the horizontal axis, output after a shock on the vertical axis.

## With little debt a weaker currency helps; with much debt it hurts

[The model of the previous figure. If several outcomes are possible, the line shows the worst one. Fig. 15 of Appendix K.]

How to read it: each line is a shock to the currency of a given size. The horizontal axis is debt in foreign money, in percent of GDP. Above zero the shock raises output.

What to do live: hide two lines in the legend and follow the line for the shock of 2 percent. It is flat for a long time, and then it falls.

Point at: where the line for the shock of 20 percent crosses zero.

## A country can look healthy until the day it does not

- Without debt, a shock of 20 percent **raises** output by more than 5 percent.
- With debt of 60 percent of GDP, the same shock lowers it by [10.5 percent].
- The large shock begins to hurt at a debt of about [27 percent].
- The small shock does almost nothing until [53 percent], and then output falls off a cliff.

[Nothing in the growth of the country warns of the danger. Look at the balance sheet.]

The cliff is sensitive to our numbers. It moves from 53 to 73 percent of GDP if φ is 0.5. It moves to 33 percent if people expect E to return after five years and not three.

Why did a long and stable peg make this crisis more likely? While the peg lasts, a loan in foreign money looks cheap and safe. Firms borrow abroad and buy no insurance. The debt grows exactly in the years of calm.

## Should the central bank raise its interest rate?

[A shock lowers $E$ by 20 percent. Country A has foreign debts of 20 percent of GDP, and country B has 60 percent.]

| Rise in the bank rate | 0 | 2 points | 4 points | 8 points |
|--------------------------|:-----------:|:-----------:|:-----------:|:-----------:|
| Output in country A | [+2.4] | +0.5 | −2.0 | −7.0 |
| Output in country B | −10.5 | −11.5 | −12.6 | [−6.0] |

[Country A should not raise its rate. In country B, only a very strong rise helps, and a small one makes things worse.]

This is practice problem 6 of the appendix. The table shows the worst outcome for each rate.

In country A, exports pay for the losses, and a higher rate only destroys demand. In country B, small increases are not enough to stop the circle.

One warning for the last cell: a rate of 8 points can break firms and banks that have debts in home money. The model does not have that door. This is why the time to act is before the crisis.

## Do debts in foreign money end the case for a flexible rate?

[A skeptic says: "After a shock of 20 percent, with debts of 60 percent of GDP, your float loses 10.5 percent of output and a peg only 5.3. So a country with dollar debts should never float."]

[Reply: in this small model, only if the debts are large. With debts of 20 percent, the float gives +2.4 and the peg −5.3. Our fixed prices also favor the peg. Céspedes, Chang, and Velasco (2004) let prices move. The real exchange rate then falls on a peg too, through falling prices at home. They conclude that a float still absorbs foreign shocks better.]

Frankel (2005) looks at currency crashes in developing countries and names the balance sheet effect as the main reason for the recessions. He does not choose a regime. His advice is to adjust early, not to replace the money that leaves with short-term dollar debt, and to trade more with the world.

# Five cases

[Act IV]

## A diagnosis has three steps

- **Before:** look at the data before the crisis. Which part of the model was weak?
- **After:** look at what happened. Did the model predict the right signs?
- **Honesty:** name the number that supports the reading, and say what is still unknown.

[A crisis is the main one if the case would hardly have happened without it, and if a number supports this reading.]

One figure serves all the cases. It shows the current account, the budget, reserves with gold in yellow, growth, and the value of the currency. The last corner gives short-term debt in the year before, in percent of reserves. The vertical dotted line marks the crisis.

From here on the dollar is the money of the United States, so for all these countries it is foreign money.

## Mexico and Chile in 1982

[Mexico had a budget deficit, and Chile had a surplus. Why did both fall into the same crisis?]

The debt crisis of Latin America began in August 1982.

Ask students which of the four crises needs a budget deficit. Only the first one does.

## Two budgets, one crisis

[Data: World Bank (current account, reserves, short-term debt) and the [Global Macro Database](https://www.globalmacrodata.com/) (growth, budget, exchange rates). The gold of Chile is missing from 1983 to 1985. Fig. 16 of Appendix K.]

How to read it: five small panels for one country, and one corner with two numbers. Read the budget first, then the current account, then growth.

What to do live: move the slider from Mexico to Chile. Compare the budget panels, and then the panels for growth.

Point at: in both countries the currency kept almost all of its value until the end.

## Lending stopped for both; the weak part was different

| | Mexico | Chile |
|------------------------------------|--------------------------------|--------------------------------|
| Budget in 1981, percent of GDP | −4.9 | [+2.6] |
| Current account in 1981 | −6.2 | [−13.4] |
| Current account in 1983 | [+3.8] | about −5 |
| Worst year of growth | −3.5 percent | [−11.5] percent |
| Main crisis | 3, lending stops | 3 and 4, lending and foreign debts |

[No central bank was printing money for a deficit in Chile. Its current account deficit came from private borrowing.]

In Mexico the peso lost 84 percent of its value between 1981 and 1983. Net borrowing fell from 23.6 to 1.0 billion dollars in one year.

With gold, the reserves of Chile fell a little in 1981, because the price of gold fell.

Reserves would not have warned you. Without gold they had grown every year until the end of 1981 in both countries. The warning was in the debt: the short-term debt of Mexico was six times its reserves without gold, and five times with gold.

Why did the lending stop? The usual account names the high interest rates of the United States. A recent paper supports it: the rise in rates made a default much more likely (Almeida, Esquivel, Kehoe, and Nicolini 2026).

Bolivia entered the same years with a budget deficit between 9 and 18 percent of GDP. When foreign loans ended, only the central bank was left to pay for it. The result was the hyperinflation of 1984 and 1985 (Chapter 8).

## Mexico in 1994

[Twelve years later Mexico had low inflation and a small budget deficit. What was still weak?]

A trade agreement with the United States and Canada had begun, and foreign money arrived in large amounts. In December 1994 the peso collapsed within a few days.

## A small budget deficit, and debts that were due at once

[Data: World Bank and the [Global Macro Database](https://www.globalmacrodata.com/). Fig. 17 of Appendix K.]

How to read it: start with the last corner. Short-term debt was 144 percent of reserves in 1993, or 143 with gold.

What to do live: hover over reserves in 1993 and 1994, and over the current account in 1994 and 1995.

Point at: the current account. The deficit almost disappears in 1995.

## Reserves paid for almost two thirds of the deficit of 1994

- Reserves fell from 25.1 to [6.3] billion dollars. The stop had begun before December.
- The government replaced the money that left with new credit. It also exchanged debt in pesos for debt linked to the dollar.
- By December, almost [30 billion] dollars of this debt were due within a year. Reserves were then about 10 billion.
- In 1995 the deficit was 0.4 percent of GDP, and output fell by [5.9 percent].

[Main crisis: lending stops. The timing fits the game of lenders who watch each other.]

The bonds linked to the dollar were called tesobonos. Sources: GAO (1996), and Sachs, Tornell, and Velasco (1996a, 1996b).

On December 20 the government widened the band of the peso by about 15 percent. Two days later it let the currency float. Between 1993 and 1995 the peso lost 52 percent of its value, and the dollar became 107 percent more expensive.

The end also fits the game. In early 1995 the United States and the International Monetary Fund led a package of up to 49 billion dollars. It allowed Mexico to pay the short-term bonds, so the run lost its reason. In 1996 output grew by 6 percent.

## East Asia in 1997

[In 1996 all five countries had a budget surplus, and most investors were calm. What did they share?]

The five countries are Thailand, South Korea, Indonesia, Malaysia, and the Philippines. The crisis began on July 2, 1997, when Thailand let the baht float.

There were warnings. Speculators attacked the baht from 1996, and the International Monetary Fund had told the government that a crisis was likely (Fischer 1997).

## Five budget surpluses did not prevent one crisis

[Data: World Bank; the [Global Macro Database](https://www.globalmacrodata.com/); Corsetti, Pesenti, and Roubini (1998, Table 36) for short-term debt to banks in 1996. Fig. 18 of Appendix K.]

How to read it: the same five panels and the corner with two numbers, one country at a time.

What to do live: divide the class into five groups, one for each country. Each group reads its country and reports two numbers: short-term debt and the fall in output in 1998.

Point at: in Thailand the current account goes from −8.0 to +12.5 percent of GDP in two years.

## Three had debts above reserves, but a crisis can also come from a neighbor

| | Short-term debt, percent of reserves (with gold) | Fall in $E$, percent | Output in 1998, percent |
|--------------------|:------------------------------:|:------------------:|:------------------:|
| South Korea | [213] (212) | 42.5 | −4.9 |
| Indonesia | [181] (170) | 76.7 | [−13.1] |
| Thailand | [169] (165) | 38.5 | −7.6 |
| Philippines | 77 (66) | 36.0 | −0.5 |
| Malaysia | 47 (46) | 35.9 | [−7.4] |

[Main crises: lending stops, and debts in foreign money. Firms with full order books could not pay their loans.]

The fall in E compares the yearly averages of 1996 and 1998. The largest fall within a year was deeper.

Malaysia passed the test and still lost 7.4 percent of output. The Philippines lost the same share of the value of its currency and only 0.5 percent of output.

The first model does not fit in its simple form, because there was no budget deficit. Thailand is a partial exception. Its central bank lent about 18 billion dollars to weak finance companies, and this is also domestic credit.

## Panic or weakness? Economists still disagree

- **A panic:** the weaknesses were real, but too small for so deep a crisis (Radelet and Sachs 1998).
- **Weak banks and bad investments,** which the panic then made worse (Corsetti, Pesenti, and Roubini 1999).
- **Future deficits:** governments would have to save the banks (Burnside, Eichenbaum, and Rebelo 2001).

[A panic calls for a lender of last resort, weak banks for supervision, and hidden promises for honest accounts.]

The third view brings back the first model in a new form. Credit was going to grow, and the attack did not wait.

After the crisis many countries bought their own insurance. The reserves of South Korea grew from 20 billion dollars in 1997 to 199 billion in 2004. Insurance is not the only possible motive, because buying dollars also keeps the home currency cheap for exporters.

## Argentina from 1991 to 2002

[A law fixed one peso to one dollar. It worked for ten years. Why did it end in such a deep recession?]

Argentina had a history of very high inflation. In April 1991 a law fixed the exchange rate to the dollar, and from 1992 one new peso was one dollar. This currency board was one of the strongest promises that a country can make without giving up its money.

## Ten calm years for the peso, and four years of falling output

[Data: World Bank and the [Global Macro Database](https://www.globalmacrodata.com/). Fig. 19 of Appendix K.]

How to read it: look at the value of the currency first. It is flat for ten years, and then it falls. Then look at growth.

What to do live: hover over growth from 1999 to 2003.

Point at: output fell for four years in a row before the recovery of 2003.

## A closed economy with debts in dollars

- Exports were only about [10 percent] of GDP, so $\bar{b}_e$ was small.
- About [90 percent] of the public debt, and about 60 percent of the assets and liabilities of banks, were in foreign currency, so $d$ was large.
- The law did not allow a devaluation, so all the adjustment came through output.
- In 2002 the peso lost [70 percent] of its value, and output fell by [10.9 percent].

[Main crises: lending stops, and debts in foreign money. The board removed the cushion, and the debts removed the cure.]

Sources: IMF (2003) and IEO (2004). In the banks, about 60 percent of assets and liabilities were in dollars.

With a small b_e and a large d, the critical debt is very low. Remember also the required fall of 46 percent in the real exchange rate.

The end came as a run. In 2001 people took their deposits out of the banks, and reserves fell from 25 to 15 billion dollars. In December the government limited withdrawals. In January 2002 the currency board ended.

Three explanations: a sudden stop in a closed economy (Calvo, Izquierdo, and Talvi 2003), weak budgets (IEO 2004), and a fragile combination of policies (Perry and Servén 2003). They differ on the first cause and can be combined for the rest.

## Could you have forecast the end?

[Notebook question 13 · 4 minutes]

[Bolivia fixed its exchange rate in 2011. It is now 2019. Its reserves without gold fell from 13.5 billion dollars in 2014 to 4.4 billion.]

1. **Predict.** In which year do the reserves reach zero, if they go on falling as they did from 2014 to 2019?
2. **Test.** Run the first cell, the world of 2019. Then run the second one, what really happened.
3. **Explain.** What did the line get right? The fixed rate ended in June 2026. What did the line not see?

[**Finished early?** Write **"with gold"** in place of **"without gold"**. How much does the date move?]

Date this slide when you use it. The case describes the situation on December 30, 2026, and it is still moving. For the board: 13.5 divided by 1.7 is 7.9 years after the end of 2014.

The next slides give the answer. Collect predictions first.

## The reserves announced the shortage of dollars, not the date of the float

[Data: World Bank (reserves, to 2025; the gold of 2025 from the [Central Bank of Bolivia 2026b](https://www.bcb.gob.bo/webdocs/11_comunicados/5feb26%20CP%205%20RI%20%282%29.pdf)); International Monetary Fund, Exchange Rates dataset (monthly, to October 2026). Fig. 20 of Appendix K.]

How to read it: above, reserves at the end of each year. Green is foreign money, and yellow is gold at its market price. The dashed line is fitted without gold, and the dotted line with gold. Below, the official value of one boliviano in U.S. cents.

What to do live: hover over the bars of 2014, 2023, and 2025.

Point at: the time between early 2023, when the green bars are almost gone, and the fall of the blue line in June 2026. It is more than three years.

## The line without gold was right about dollars, and wrong about the peg

- Without gold: from 13.5 to [0.6] billion dollars between 2014 and 2025. The line reaches zero **late in 2022**.
- With gold: from 15.1 to [3.7] billion. The line reaches zero **early in 2024**.
- Early in 2023 the central bank stopped selling dollars to everybody.
- The fixed rate ended only in **June 2026**. By October the boliviano had lost [42 percent].

[People ask the central bank for dollars and not for gold.]

The falls: 96 percent without gold and 75 percent with gold.

The gold was not useless. A law of May 2023 allowed the central bank to change it into foreign money. By August the bank had turned 17 tonnes into 1.1 billion dollars. The same law asks the bank to keep at least 22 tonnes, and at the end of 2025 it had 22.3.

Without gold, reserves were 0.1 billion in 2024. With gold, the lowest point was 1.8 billion in 2023.

## The first model explains why the peg could not last

- **Lost income:** gas production fell by [54 percent] between 2014 and 2025.
- **The budget:** a deficit in every year from 2014 to 2025, and 11.6 percent of GDP in 2025.
- **The credit:** the central bank paid a growing part. From 2019 its net credit to the public sector grew by almost [30 percent] a year.

[The first years of the drain came from gas. Later, the money printed for the budget pushed the reserves out.]

Sources: Hausmann and others (2026) for gas production, and Visión 360 (2025) for the credit. Net credit in billions of bolivianos: 3 in 2017, 27 in 2019, and 131 in May 2025.

The revenue of the state from hydrocarbons fell from 12.1 to 2.8 percent of GDP between 2014 and 2024. Spending did not fall as much, as if the loss were temporary.

Other sources give a deficit between 11.4 and 12.2 percent for 2025.

## A fixed rate without reserves is a price tag on an empty shelf

- From early 2023 people waited in lines for dollars, and a **parallel market** grew.
- At its peak, in June 2025, a dollar cost [136 percent] more there than in the law.
- Prices rose by 20 percent in 2025, before the official rate moved.
- The end was a decision and not an attack, which is closer to the second model.

[The promise changed without an announcement. Controls replaced a sudden loss with a long scarcity.]

The parallel rate plays the role of the shadow rate. In terms of E, the boliviano was worth 58 percent less on the street than in the law, because 1 − 1/2.36 = 0.58.

A new government took office in November 2025. In December it more than doubled the prices of fuel, and the central bank stopped its new credit to the government. On June 29, 2026, Bolivia gave up the fixed rate. The first official price of the dollar was 9.73 bolivianos, against 6.96 before. It was near 11.7 at the end of December 2026 (El Deber 2026).

## Four questions about Bolivia are still open

- **Is the budget repaired?** Not yet: a deficit of about 9 percent of GDP was expected for 2026.
- **How far will prices follow?** They rose by 8 percent in the twelve months to November 2026.
- **How large are the debts in dollars?** Small in the banks. The foreign debt of the government rises from 22 to [38 percent] of GDP through the fall in $E$ alone.
- **Will the float last?** The central bank says that it will continue in 2027.

[The model tells us what to look for. It does not contain the answers.]

Situation on December 30, 2026. Sources: International Monetary Fund (2026), El Día (2026), ASFI (2026), and El Deber (2026).

At the end of 2025 only 0.4 percent of bank loans were in foreign currency, against about 60 percent in Argentina.

The arithmetic for the government: 22/0.58 = 38.

In October 2026 the International Monetary Fund approved a program of about 1.9 billion dollars. On December 21 total reserves were 4.1 billion dollars, of which 1.2 billion were in foreign currency.

## Ten crises, one exercise

[Choose a case and cover its name. Which of the four crises fits, and which number supports your answer?]

Work in pairs. Give each pair one case from the slider of the next figure. They write three sentences: the weak part before the crisis, the event that started it, and the model that fits best.

An example for Thailand: banks and firms had short-term debts in dollars above the reserves of the country. Lenders stopped renewing them in 1997, after the central bank had promised most of its reserves. The third model explains the stop, and the fourth explains why output fell by 7.6 percent.

## Reserves and growth often look calm until the year of the crisis

[Data: World Bank; the [Global Macro Database](https://www.globalmacrodata.com/); Corsetti, Pesenti, and Roubini (1998). The exchange rate of Bolivia ends in 2025 in this file. Fig. 21 of Appendix K.]

How to read it: the slider chooses one of ten cases. The five panels and the corner are those of the previous figures.

What to do live: go through three cases quickly, and let the class name the crisis before you do.

Point at: Bolivia is the exception. Its reserves go down like a staircase from 2014. The green steps end in 2024.

## The diagnosis: a judgment with a number behind it

| Case | Main | The number behind it | Also |
|----------------------------|:------:|----------------------------------------------------------------------|:------:|
| Mexico 1982 | [3] | net borrowing fell from 23.6 to 1.0 billion dollars in one year | 1, 4 |
| Chile 1982 | [3, 4] | current account deficit of 13 percent of GDP, with a budget surplus | |
| United Kingdom 1992 | [2] | output fell by 1.4 percent in 1991 and was flat in 1992 | |
| Mexico 1994 | [3] | short-term debt of 144 percent of reserves (143 with gold) | 1, 2 |
| East Asia 1997 | [3, 4] | short-term debt of 169 to 213 percent of reserves in three of five | 1 |
| Argentina 2001 | [3, 4] | 90 percent of the public debt in foreign currency | 1, 2 |
| Bolivia 2026 | [1] | reserves fell by 96 percent, or by 75 percent with gold | 2, 4 |

[**1** reserves run out, **2** defend or quit, **3** lending stops, **4** debts in foreign money]

[You may disagree with a cell. Say which number would convince you.]

In East Asia with gold the range is 165 to 212 percent, and the first crisis applies to Thailand only. In Bolivia the fourth crisis applies to the government.

The table is a judgment and not a measurement. Its purpose is to make the disagreement precise.

## A list of crises cannot tell us how often a sign is wrong

[All ten cases are crises, and most of them had short-term debt above reserves. So this sign predicts crises.]

[To know that, we also need countries that showed the sign and had **no** crisis. The table cannot tell how often a sign gives a false alarm.]

No single sign appears in every case. The current account deficit was large in Chile and Thailand and small in Bolivia. The budget had a deficit in Mexico, Argentina, and Bolivia, and a surplus in Chile and in East Asia.

The ratio of Bolivia, 131 percent without gold and 20 percent with gold, is high because the foreign money is almost gone, and not because the debt is large.

This is a good moment to speak about selection on the outcome, for students who take econometrics.

## Each crisis has its own prevention

[What can a government do in good times, before anybody is afraid?]

| Against | Prevention | Its cost |
|--------------------------------|--------------------------------------------------------|------------------------------------|
| 1. Reserves run out | keep the central bank out of the budget | taxes, or less spending |
| 2. Defend or quit | adjust a peg early, before a recession | some loss of reputation |
| 3. Lending stops | reserves above short-term debt; longer loans | reserves earn less than debt costs |
| 4. Debts in foreign money | borrow in home money; let the rate move a little | trust takes years to build |
| 3 and 4 | supervise banks in good times | a slower lending boom |

[A lending boom under a peg looks like success. It is the time to act.]

The costs in rows 1, 2, and 5 are our own additions for this lecture. The chapter gives the costs of rows 3 and 4.

A peg does not create discipline by itself, as Argentina and Bolivia showed.

It is safer to meet the target for reserves without counting gold.

A country does not need all of these with the same urgency. This is another reason to begin with the diagnosis.

## After the crisis has started, the same policy can help or harm

[Your country is in a crisis. Should you raise the interest rate? Should you cut public spending?]

### A higher interest rate
- It defends the currency in crisis 2, but it deepens the recession.
- In crisis 4 it stops the fear only if it is high enough for the shock.

### A cut in spending
- It is right if the budget caused the crisis.
- It does harm if lending stopped in a country with healthy accounts.

[The first task is the diagnosis, and only then the medicine.]

Controls on capital flows are the most debated tool. In our model they give the central bank some power over its interest rate. They also protect bad policies, as the long scarcity of dollars in Bolivia shows. They buy time, and the question is always what the time is used for.

## Which crisis was it?

[Notebook question 14 · to present after class · 5 minutes]

[Four things can break: the reserves, the will of the government, the lending, or the balance sheets of firms and banks.]

1. **Choose.** Take a country and a year that the slides did not discuss, such as Turkey in 2018, Ghana in 2022, or Sweden in 1992. What do you expect?
2. **Look.** Write the country and the year in the cell, and run it.
3. **Prepare.** Keep the graph. Write which part broke, the number that shows it, and what you do not know yet.

Work in pairs. An example for Thailand: banks and firms had short-term debts in dollars above the reserves of the country. Lenders stopped renewing them in 1997, after the central bank had promised most of its reserves. The third crisis explains the stop, and the fourth one explains why output fell by 7.6 percent. In the next class, three or four pairs present, two minutes each.

This question has no answer in the slides. Every student brings a different one.

## Back to the two countries of the first slide

| | United Kingdom, 1992 | Thailand, 1997 |
|--------------------------|--------------------------------------|--------------------------------------|
| Before the end | output fell by 1.4 percent in 1991 | short-term debt of 169 percent of reserves |
| What broke | the will to defend the rate | the lending, and the firms with debts |
| The weaker currency was | a relief for exporters | a heavier debt for firms |
| Output one year later | [+2.3 percent] | [−7.6 percent] |

[The same event, the end of a peg, is a cure in one country and a disaster in another. The balance sheet decides.]

Return to the three answers on the board from the beginning of the first class. Which of them survives?

With gold, the short-term debt of Thailand was 165 percent of reserves. The United Kingdom had the second crisis. Thailand had the third and the fourth: its lenders left, and its firms owed dollars.

## What to remember from this appendix

- **Two markets** decide output and the interest rate. External balance adds the rest of the world.
- With free capital, a **fixed rate** gives power to fiscal policy, and a **flexible rate** gives it to monetary policy.
- A peg can end in **four ways**: reserves run out, the government quits, lending stops, or foreign debts break firms and banks.
- The same fall in the currency helps a country with **little foreign debt** and harms one with much of it.
- A good **diagnosis** names the part that broke, shows the number, and says what is unknown.

One minute for each point. Then ask students to look at their three answers from the beginning of the lecture.

##

Walk through the four parts in one minute each: two markets at home, the open economy, four crises, and five cases. The next slide gives the main message in one sentence.

## First ask what broke: the reserves, the will, the lending, or the balance sheets. Then choose the policy

[Open the Appendix K notebook in Colab and test every crisis yourself]

The thesis of the lecture. There is no single cause of crises, and no single cure.

For the next class: students choose one country and one year from the data of the appendix, write a diagnosis in one page, and name the number that supports it.

## Sources: figures and data

- **Model figures (Figs. 1 to 12, 14, and 15).** The model of Appendix K with the numbers of Islandia, an imaginary country. The diagrams of Mundell and Fleming are standard; De Gregorio (2007, chapter 20) discusses the same cases.
- **Five countries of Latin America (Fig. 13).** The published values of Calvo, Izquierdo, and Talvi (2003).
- **The cases (Figs. 16 to 19, and 21).** World Bank, World Development Indicators: [current account](https://data.worldbank.org/indicator/BN.CAB.XOKA.GD.ZS), reserves [without gold](https://data.worldbank.org/indicator/FI.RES.XGLD.CD) and [with gold](https://data.worldbank.org/indicator/FI.RES.TOTL.CD), and short-term debt of Latin America. [Global Macro Database](https://www.globalmacrodata.com/) (Müller, Xu, Lehbib, and Chen 2025): growth, budget, and yearly exchange rates. Corsetti, Pesenti, and Roubini (1998, Table 36): short-term debt to banks of East Asia in 1996.
- **Bolivia (Fig. 20).** World Bank; the gold of 2025 from the [Central Bank of Bolivia (2026b)](https://www.bcb.gob.bo/webdocs/11_comunicados/5feb26%20CP%205%20RI%20%282%29.pdf); International Monetary Fund, Exchange Rates dataset.
- **Bolivia, text.** ASFI (2026), [report on the financial system](https://asfi.gob.bo/sites/default/files/2026-02/Evaluaci%C3%B3n%20del%20Sistema%20Financiero%20a%20Diciembre%20de%202025.pdf); [Law 1503 of 2023](https://www.lexivox.org/norms/BO-L-N1503.xhtml); Central Bank of Bolivia (2023), [gold operations](https://www.bcb.gob.bo/webdocs/rendimiento_ingresion_inversion/INFORME%20ORO%20may-ago%2023.pdf), and (2026a), [press conference](https://www.bcb.gob.bo/webdocs/conf-prensa/archivos/PP%20CONFERENCIA%2030%20JULIO.pdf); El Deber (2026), [December 27](https://eldeber.com.bo/economia/maximos-septiembre-caida-diciembre-asi-movio-dolar-2026_1798412183); El Día (2026), [December 3](https://www.eldia.com.bo/2026-12-03/economia/bolivia-registra-inflacion-de-110-en-noviembre-y-la-acumulada-en-2026-llega-a-720-.html); Hausmann and others (2026), [Growth Lab Working Paper 260](https://growthlab.hks.harvard.edu/wp-content/uploads/2026/05/2026-04-glwp-260-bolivia-economic-pivot-summary-english.pdf); International Monetary Fund (2026), [Press Release 26/317](https://www.imf.org/en/news/articles/2026/10/02/pr26317-bolivia-imf-approves-36-month-eff-arrangement); NPR (2023), [March 21](https://www.npr.org/2023/03/21/1164917054/bolivias-banking-issues-are-not-tied-to-recent-u-s-or-swiss-turmoil); Visión 360 (2025), quoted in [eju.tv](https://eju.tv/?p=4700549).
- **Book appendix.** [Intermediate Macroeconomics: An Interactive Python Approach, Appendix K: The Mundell-Fleming Model and Exchange Rate Crises](https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html).

## Sources: the models

- Aghion, P., Bacchetta, P., and Banerjee, A. (2000). A simple model of monetary policy and currency crises. *European Economic Review* 44(4–6), 728–738.
- Boughton, J. M. (2003). On the origins of the Fleming-Mundell model. *IMF Staff Papers* 50(1), 1–9.
- Calvo, G. A. (1998). Capital flows and capital-market crises. *Journal of Applied Economics* 1(1), 35–54. [doi:10.1080/15140326.1998.12040516](https://doi.org/10.1080/15140326.1998.12040516)
- Céspedes, L. F., Chang, R., and Velasco, A. (2004). Balance sheets and exchange rate policy. *American Economic Review* 94(4), 1183–1193. [doi:10.1257/0002828042002589](https://doi.org/10.1257/0002828042002589)
- Chang, R., and Velasco, A. (2001). A model of financial crises in emerging markets. *Quarterly Journal of Economics* 116(2), 489–517.
- Chari, V. V., Kehoe, P. J., and McGrattan, E. R. (2005). Sudden stops and output drops. *American Economic Review* 95(2), 381–387.
- De Gregorio, J. (2007). [*Macroeconomía: Teoría y políticas*](https://docs.degregorio.cl/pdf/Macroeconomia.pdf). Pearson Educación.
- Diamond, D. W., and Dybvig, P. H. (1983). Bank runs, deposit insurance, and liquidity. *Journal of Political Economy* 91(3), 401–419.
- Dornbusch, R. (1976). Expectations and exchange rate dynamics. *Journal of Political Economy* 84(6), 1161–1176. [doi:10.1086/260506](https://doi.org/10.1086/260506)
- Fleming, J. M. (1962). Domestic financial policies under fixed and under floating exchange rates. *IMF Staff Papers* 9(3), 369–380. [doi:10.2307/3866091](https://doi.org/10.2307/3866091)
- Flood, R. P., and Garber, P. M. (1984). Collapsing exchange-rate regimes. *Journal of International Economics* 17(1–2), 1–13.
- Hicks, J. R. (1937). Mr. Keynes and the "Classics". *Econometrica* 5(2), 147–159.
- Krugman, P. (1979). A model of balance-of-payments crises. *Journal of Money, Credit and Banking* 11(3), 311–325. [doi:10.2307/1991793](https://doi.org/10.2307/1991793); (1996). Are currency crises self-fulfilling? *NBER Macroeconomics Annual* 11, 345–378; (1999). Balance sheets, the transfer problem, and financial crises. *International Tax and Public Finance* 6(4), 459–472.
- Mundell, R. A. (1963). Capital mobility and stabilization policy under fixed and flexible exchange rates. *Canadian Journal of Economics and Political Science* 29(4), 475–485. [doi:10.2307/139336](https://doi.org/10.2307/139336)
- Obstfeld, M. (1986). Rational and self-fulfilling balance-of-payments crises. *American Economic Review* 76(1), 72–81; (1996). Models of currency crises with self-fulfilling features. *European Economic Review* 40(3–5), 1037–1047.
- Obstfeld, M., and Rogoff, K. (1995). Exchange rate dynamics redux. *Journal of Political Economy* 103(3), 624–660.
- Poole, W. (1970). Optimal choice of monetary policy instruments in a simple stochastic macro model. *Quarterly Journal of Economics* 84(2), 197–216.

## Sources: evidence and cases

- Almeida, V., Esquivel, C., Kehoe, T. J., and Nicolini, J. P. (2026). Default and interest rate shocks: renegotiation matters. *American Economic Review* 116(12), 4603–4634. [doi:10.1257/aer.20241072](https://doi.org/10.1257/aer.20241072)
- Bank of England (1992). Operation of monetary policy. *Quarterly Bulletin*, 1992 Q4.
- Burnside, C., Eichenbaum, M., and Rebelo, S. (2001). Prospective deficits and the Asian currency crisis. *Journal of Political Economy* 109(6), 1155–1197.
- Calvo, G. A., Izquierdo, A., and Talvi, E. (2003). Sudden stops, the real exchange rate, and fiscal sustainability. NBER Working Paper 9828. [doi:10.3386/w9828](https://doi.org/10.3386/w9828)
- Corsetti, G., Pesenti, P., and Roubini, N. (1998). [What caused the Asian currency and financial crisis?](https://ideas.repec.org/p/bdi/wptemi/td_343_98.html) Bank of Italy, Temi di discussione 343; (1999). *Japan and the World Economy* 11(3), 305–373.
- Fischer, S. (1997). [Speech of October 14, 1997](https://www.imf.org/external/np/speeches/1997/101497.htm). International Monetary Fund.
- Frankel, J. A. (2005). Contractionary currency crashes in developing countries. *IMF Staff Papers* 52(2), 149–192.
- GAO (1996). [Mexico's financial crisis](https://www.govinfo.gov/content/pkg/GAOREPORTS-GGD-96-56/html/GAOREPORTS-GGD-96-56.htm), GGD-96-56. U.S. General Accounting Office.
- IEO (2004). *The IMF and Argentina, 1991–2001*. Independent Evaluation Office, International Monetary Fund.
- IMF (2003). [Lessons from the crisis in Argentina](https://www.imf.org/external/np/pdr/lessons/100803.pdf). International Monetary Fund.
- Leigh, D., Lian, W., Poplawski-Ribeiro, M., and Tsyrennikov, V. (2015). [Exchange rates still matter for trade](https://cepr.org/voxeu/columns/exchange-rates-still-matter-trade). VoxEU.
- Müller, K., Xu, C., Lehbib, M., and Chen, Z. (2025). The Global Macro Database. NBER Working Paper 33714. [doi:10.3386/w33714](https://doi.org/10.3386/w33714)
- Perry, G., and Servén, L. (2003). The anatomy of a multiple crisis. World Bank Policy Research Working Paper 3081.
- Radelet, S., and Sachs, J. D. (1998). The East Asian financial crisis. *Brookings Papers on Economic Activity* 1998(1), 1–90.
- Rogoff, K. (2002). [Dornbusch's overshooting model after twenty-five years](https://www.imf.org/external/np/speeches/2001/112901.htm). *IMF Staff Papers* 49 (Special Issue), 1–34.
- Sachs, J., Tornell, A., and Velasco, A. (1996a). The collapse of the Mexican peso. *Economic Policy* 11(22), 13–63; (1996b). The Mexican peso crisis: sudden death or death foretold? *Journal of International Economics* 41(3–4), 265–283.
- **The main textbook of the book.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.

## Three questions that the book answers

1. A government raises taxes. Who loses with a fixed rate, and who loses with a flexible one? (Practice problem 1)
2. At one degree of capital mobility, the regime makes no difference. Why exactly there? (Practice problem 2)
3. Two countries lose their loans on the same day. One pays for 90 percent of its traded goods itself, and the other for 50. How far must each real exchange rate fall? (Practice problem 5)

[Read and run Appendix K online](https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html). Each problem has a hint and a solution.

Leave this slide on the screen while students pack. The notebook question for the next class: which crisis was it?
