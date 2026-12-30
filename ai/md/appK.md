<!-- K. The Mundell-Fleming Model and Exchange Rate Crises — from "Intermediate Macroeconomics: An Interactive Python Approach" by Carlos Mendez, https://quarcs-lab.github.io/macro102-site/ (CC BY-NC 4.0). Web page: https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html -->

# K. The Mundell-Fleming Model and Exchange Rate Crises

## Learning goals

Some currencies lose half of their value in a few weeks, and the country then falls into a deep recession. Other currencies lose value and the economy recovers. This appendix explains the difference with one simple model.
You first build the model of Mundell and Fleming from three curves. You then change one part of it at a time and obtain four types of crisis.
At the end you use the four types to read real cases, from Mexico in 1982 to Bolivia in 2026.
By the end of this appendix you will be able to:

- **derive** the goods market curve, the money market curve, and the external balance curve;
- **solve** the model with a fixed and with a flexible exchange rate, by algebra and in Python;
- say which policy works in each regime, and which regime protects output from which shock;
- compute the date of an attack on a fixed exchange rate;
- explain why a fixed rate can fall although reserves are large, and why lending can stop in one day;
- judge when a weaker currency helps an economy and when it hurts;
- **diagnose** a crisis from data, and say what remains uncertain.

### A map of the appendix

| Section | What you do | Builds on |
|-----|----------------------|----------|
| K.1 to K.5 | Build output and the interest rate from two markets | Chapters 11 and 12 |
| K.6 to K.10 | Open the economy, and compare fixed and flexible rates | Chapter 20, Appendix J |
| K.11 to K.15 | Change one part of the model and obtain four crises | Sections J.5 and J.7 |
| K.16 to K.20 | Read the crises of Latin America and East Asia | Four crises |
| K.21 and K.22 | Compare all cases, and practice | All |

Read [Appendix J](https://quarcs-lab.github.io/macro102-site/notebooks/appJ-balance-of-payments-and-exchange-rates.html) first if words like *reserves*, *financial account*, or *domestic credit* are new to you. The two appendices share the symbols for the exchange rate, reserves, credit, and the premium, and a table in Section K.1 lists all of them. Both also follow the order of topics of De Gregorio (2007), with our own text, graphs, and numbers.

## Why learn a classical model?

**Part A. From two markets to one equilibrium.**

In July 1997 Thailand let its currency float, and within a year the economy had shrunk by almost 8 percent. In September 1992 the United Kingdom also gave up a fixed exchange rate. Its economy grew by more than 2 percent in the next year. Both countries lost a peg. Why did one collapse and the other grow?

The question needs a model in which the exchange rate, the interest rate, and output are decided together. Chapter 20 gives you part of it, because it explains how the interest rate moves the exchange rate. It does not explain when the central bank runs out of reserves, or what happens when firms owe foreign money.
The model of Mundell and Fleming adds what is missing, and it does so with three straight lines.

#### A short history

The model has two parents and one grandparent. Hicks (1937) drew the goods market and the money market in one diagram. Marcus Fleming (1962) and Robert Mundell (1963) opened that diagram to trade and to foreign lending. Both worked at the International Monetary Fund (Boughton 2003).
Obstfeld and Rogoff (1995), among others, later rebuilt the subject from the decisions of households. The old model is still the first tool that many policy makers use. It is quick, it is transparent, and it gives the right sign for many questions.

#### What the model cannot do

Every model leaves something out, and you should know what. The three limits below will matter when we reach the crises. We will remove the second one in Section K.15, and Section K.12 lets prices move.

- **Prices are fixed.** The model describes one or two years. It does not explain inflation.
- **Debts are missing.** The basic version has flows of lending but no stock of debt. We add debts in Section K.15.
- **Expectations are simple rules.** People expect the present exchange rate to last, or they expect it to return to a normal value. We say each time which rule we use.

**[The big idea]**

**The question.** Why do some countries recover after a devaluation while others collapse?

**The answer in one sentence.** The result depends on what breaks: the reserves, the belief in the peg, the supply of foreign loans, or the balance sheets of firms.

**What goes in and what comes out.** Shocks and policies go in: spending, money, foreign interest rates, risk premiums. Output, the interest rate, and the exchange rate or the reserves come out.

**Road map.**

1. [Two markets at home](https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html#k.5-output-and-the-interest-rate): the goods market and the money market.
2. [Two regimes](https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html#k.9-which-policy-which-shock-which-regime): the same shock with a fixed and with a flexible rate.
3. [Four crises](https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html#k.11-one-model-four-changes): one change for each.
4. [Five cases](https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html#k.21-what-do-crises-teach): what the model explains, and what it does not.

The table collects the symbols. You do not need to learn them now. In Islandia the dollar is home money and the euro is foreign money. In the real cases the dollar is **foreign** money.

| Symbol | Meaning | Section |
|----|--------------------|----|
| $\tilde{Y}$, $i$, $e$, $m$ | changes in output, the interest rate, the exchange rate $E$, and money | K.3, K.4 |
| $\bar{a}$, $u$ | other changes in demand at home, and in the demand for money | K.3, K.4 |
| $\bar{b}_i$, $\bar{b}_e$, $\bar{b}_y$, $\bar{\psi}$ | reactions of investment, trade, imports, and money demand | K.3, K.4 |
| $\bar{b}_k$, $i^w$, $f$, $e^e$ | capital mobility, foreign rate, risk premium, expected change in $E$ | K.6 |
| $n$ | years until $E$ returns, or until prices adjust | K.9, K.10 |
| $M$, $DC$, $g_{DC}$, $T$ | money, domestic credit and its growth rate, date of the attack | K.12 |
| $E_{fix}$, $E^s$ | the promised exchange rate, and the shadow rate | K.12 |
| $\delta$, $\bar{q}$ | devaluation that people fear, and the cost of quitting | K.13 |
| $s$, $\omega$, $x$ | loans that stop, share of traded goods paid with own income, rise in their price | K.14 |
| $FX$, $CA$, $STD$ | reserves, current account, and short-term debt, as in Appendix J | K.14 |
| $d$, $d^*$, $\bar{\beta}$ | debt in foreign money, its critical value, spending lost for each percent of loss | K.15 |
| $\bar{h}$, $\bar{\varphi}$, $\bar{f}$, $z$ | cushion, reaction and maximum of the premium, outside shock to $E$ | K.15 |

## Setup

The setup cells load the libraries, set the look of the charts, and store the address of the data. Run them once.
They are the same as in Appendix J. The last cell draws curves with their names next to them, so that you can read a diagram without a legend.

## The goods market

How much do firms produce when the interest rate and the exchange rate change? Chapter 11 answered the first half with the IS curve. This section adds the second half. The result is a curve that moves whenever the currency moves.

#### Assumptions

1. **Prices are fixed for a year or two.** The nominal and the real interest rate therefore move together, and so do the nominal and the real exchange rate.
2. **Firms produce what buyers want**, as in the short-run model of Chapter 11.
3. **Every variable is a change from a starting point.** At the start, all of them are zero. Output $\tilde{Y}$ is in percent of potential output, and the interest rate $i$ is in percentage points.
4. **The exchange rate is the $E$ of this book**, foreign money per unit of home money. We write $e$ for its change in percent, measured in logarithms. A negative $e$ is a depreciation.

#### Solving the model

**Step 1: spending at home.** A higher interest rate lowers investment by $\bar{b}_i$ percent of output for each point. Other changes in demand at home, such as a tax cut that people spend, are in $\bar{a}$. We leave out the reaction of consumption to income of Chapter 11.

**Step 2: net exports.** A stronger currency makes home goods expensive, so net exports fall by $\bar{b}_e$ for each percent. This sign needs a condition. A weaker currency makes each imported good dearer, so quantities must react enough to win. The elasticities of exports and imports must add to more than one, which is known as the **Marshall-Lerner condition**.

Higher output also raises imports, by $\bar{b}_y$ for each percent of output. Together,

$$nx = -\bar{b}_e\,e - \bar{b}_y\,\tilde{Y}.$$

**Step 3: production equals spending.** A boom abroad raises exports, so it enters net exports and total demand at the same time. We write only its effect on demand, inside $\bar{a}$. Add the two parts:

$$\tilde{Y} = \bar{a} - \bar{b}_i\,i - \bar{b}_e\,e - \bar{b}_y\,\tilde{Y}.$$

Output is on both sides, because imports leak part of the demand to other countries. Move the last term to the left and divide by $1 + \bar{b}_y$. The leak makes the multiplier smaller than one. With the reaction of consumption of Chapter 11 it would be about one.

**[Key result: the goods market of an open economy]**

$$\tilde{Y} = \frac{\bar{a} - \bar{b}_i\,i - \bar{b}_e\,e}{1 + \bar{b}_y} \tag{1}$$

Output rises when demand rises, when the interest rate falls, and when the currency loses value.

**Islandia in numbers.** We use $\bar{b}_i = 1$, $\bar{b}_e = 1/3$, and $\bar{b}_y = 0.25$. A demand boom of 4 percent raises output by $4/1.25 = 3.2$ percent. A depreciation of 10 percent ($e = -10$) raises it by $3.33/1.25 = 2.7$ percent.

Two of these numbers come from Chapter 20. There, investment and net exports each fall by 1 percent of output when the interest rate rises by 1 point. The interest rate moves the currency, and the currency moves trade. Chapter 20 used a return after five years. We use three years, so one point moves the currency by 3 percent, and each percent must move trade by one third.

This reaction is strong. In an international study, a depreciation of 10 percent raises net exports by 1.5 percent of GDP on average (Leigh and others 2015). Countries differ a lot. Our number gives 3.3. With a weaker reaction the currency must move more, and foreign debts become dangerous sooner. The number for imports is an illustration of our own.

**[In words: why the currency is in the curve]**

Harbor Boatworks sells boats to Mainland. If the dollar becomes cheaper, the same boat costs fewer euros, and more buyers come. Firms in Islandia produce more, and they also buy more engines and steel from abroad. So the effect at home is smaller than the value of the new orders.

### Fig. 1: The goods market curve

**Goal.** See that the interest rate moves you along the curve, while demand and the currency move the curve itself.

```python
# Numbers of the economy, used in the whole appendix
B_I = 1.0          # investment falls by this much, percent of output, for 1 point of interest
B_E = 1 / 3        # net exports fall by this much when E rises by 1 percent
B_Y = 0.25         # imports rise by this much when output rises by 1 percent

def goods_output(i, demand=0.0, e=0.0):
    """Equation (1): output for an interest rate, a change in demand and a change in the currency."""
    return (demand - B_I * i - B_E * e) / (1 + B_Y)

def is_curve(Y, demand=0.0, e=0.0):
    """Equation (1) solved for the interest rate, to draw the curve."""
    return (demand - B_E * e - (1 + B_Y) * Y) / B_I

print(f"demand +4:         output {goods_output(0, demand=4):+.1f}")
print(f"interest rate +1:  output {goods_output(1):+.1f}")
print(f"currency -10%:     output {goods_output(0, e=-10):+.1f}")
```

```python
def is_figure(demand=0.0, e=-10.0):
    """Fig. 1: the goods market curve before and after a shock."""
    curves = [("before", Y_GRID, is_curve(Y_GRID), GRAY, "dash"),
              ("after", Y_GRID, is_curve(Y_GRID, demand, e), BLUE, "solid")]
    Y = goods_output(0, demand, e)
    title = f"At an unchanged interest rate,<br>output moves by {Y:+.1f} percent"
    return curves_figure(title, curves, [("", Y, 0, BLUE)])

is_figure()
```

**Source.** Equation (1) with the numbers of Islandia.

**What to notice.**

- The curve slopes down, as in Chapter 11. A higher interest rate means less investment.
- A fall in $E$ moves the whole curve to the right. A rise moves it to the left.
- An appreciation of 10 percent costs as much output as a fall in demand of 3.3 percent.

**Your turn.** The government raises taxes, and demand falls by 2 percent of output. Which change in $E$ would keep output constant at an unchanged interest rate?

**Hint.**

The top of equation (1) must stay at zero, so $-2 - e/3 = 0$ and $e = -6$. The currency must lose 6 percent. Check with `goods_output(0, demand=-2, e=-6)`.

## The money market

The goods market gives one line and two unknowns, output and the interest rate. We need a second relation. It comes from the demand for money, which Chapter 12 studied for a given level of output.

#### Assumptions

1. **People need more money when output is higher**, one percent more for each percent of output, as in the quantity theory of Chapter 8.
2. **People hold less money when the interest rate is higher**, because money pays nothing. The quantity theory leaves this out. Each point lowers the demand by $\bar{\psi}$ percent.
3. **The demand can also move by itself**, by $u$. A panic that sends people to cash is one example.

#### Solving the model

The central bank decides the supply of money, and the public decides the demand. Let $m$ be the change in the quantity of money, in percent. Demand equals supply when

$$m = \tilde{Y} - \bar{\psi}\,i + u.$$

Compare this line with equation (12) of [Chapter 12](https://quarcs-lab.github.io/macro102-site/notebooks/ch12-monetary-policy-and-the-phillips-curve.html), where the interest rate was the demand for money minus its supply. The new parts are output and the size of the reaction, $\bar{\psi}$. Solve for the interest rate to obtain the second curve.

**[Key result: the money market]**

$$i = \frac{\tilde{Y} - m + u}{\bar{\psi}} \tag{2}$$

The interest rate rises when output needs more money, and it falls when the central bank supplies more.

**Islandia in numbers.** With $\bar{\psi} = 2$, output 4 percent higher and unchanged money raise the interest rate by 2 points. Four percent more money at unchanged output lowers it by 2 points.

Economists call this line the **LM curve**. The letters stand for liquidity and money. The curve slopes up for one reason: a growing economy asks for more money, and with a fixed supply the price of money must rise.

**[In words: a town with a fixed number of coins]**

Imagine a town with a fixed number of coins. When business is good, every shop needs more coins in the drawer. Nobody can create new ones, so people compete for them and offer interest. The rate rises until some people decide that they can live with an emptier drawer.

### Fig. 2: The money market curve

**Goal.** Compare a central bank that fixes the quantity of money with a central bank that fixes the interest rate.

```python
PSI = 2.0          # people hold this much less money, in percent, for 1 point of interest

def lm_curve(Y, money=0.0, panic=0.0):
    """Equation (2): the interest rate at which people hold the existing money."""
    return (Y - money + panic) / PSI

print(f"output +4:           interest rate {lm_curve(4):+.1f}")
print(f"money +4:            interest rate {lm_curve(0, money=4):+.1f}")
print(f"money demand +4:     interest rate {lm_curve(0, panic=4):+.1f}")
```

```python
def lm_figure(money=4.0, panic=0.0):
    """Fig. 2: the money market curve after a change in the supply or the demand for money."""
    curves = [("before", Y_GRID, lm_curve(Y_GRID), GRAY, "dash"),
              ("fixed money", Y_GRID, lm_curve(Y_GRID, money, panic), TEAL, "solid"),
              ("fixed rate", Y_GRID, 0 * Y_GRID, RUST, "dot")]
    i = lm_curve(0, money, panic)
    title = f"At unchanged output, the interest<br>rate moves by {i:+.1f} points"
    return curves_figure(title, curves, [("", 0, i, TEAL)])

lm_figure()
```

**Source.** Equation (2) with the numbers of Islandia.

**What to notice.**

- More money moves the curve down, and a higher demand for money moves it up. The two are mirror images.
- A central bank that fixes its interest rate faces the dotted flat line. It supplies any amount of money at that rate.
- The flat line is the MP curve of Chapter 12. It is the money market of almost every central bank today.

**Your turn.** A panic raises the demand for money by 6 percent. How much money must the central bank create to keep the interest rate unchanged?

**Hint.**

In equation (2) the terms $m$ and $u$ enter with opposite signs. Six percent more money cancels the panic completely. This is what a lender of last resort does.

## Output and the interest rate

Now put the two lines together. For the moment the exchange rate does not move, and we ask what fiscal policy and monetary policy do at home. The answer depends on what the central bank holds constant.

#### Solving the model

**Case 1: the central bank fixes money.** Substitute the interest rate of equation (2) into equation (1) and collect output:

$$\tilde{Y} = \frac{\bar{a} - \bar{b}_e\,e + (\bar{b}_i/\bar{\psi})\,(m - u)}{1 + \bar{b}_y + \bar{b}_i/\bar{\psi}}.$$

The new term $\bar{b}_i/\bar{\psi}$ in the denominator is the brake of the money market. A boom needs more money, the interest rate rises, and investment falls. Demand of 4 percent now raises output by $4/1.75 = 2.3$ percent and the interest rate by 1.1 points.

**Case 2: the central bank fixes the interest rate.** The flat line has no brake. The bank creates the money that the boom needs, and equation (1) alone decides output. The same demand raises output by 3.2 percent, and money grows by 3.2 percent too.

**[In words: two ways to run a central bank]**

A central bank can fix the quantity of money and let the interest rate move, or fix the rate and let money move. It cannot do both. Textbooks of the 1960s described the first, and most central banks now do the second. The two give the same answers for policy if you remember which one you use.

#### Which one should we use?

We will use both, and for a reason. A fixed quantity of money is the classical case, and it makes the great results of Mundell and Fleming very clear. A fixed interest rate describes a modern central bank, and we need it for the last crisis.
Section K.9 compares them. Poole (1970) showed that the choice matters for stability. A fixed rate is safer when money demand jumps, and fixed money is safer when spending jumps.

### Fig. 3: Output and the interest rate at home

**Goal.** Move demand and money, and compare the two ways to run a central bank.

```python
def home_equilibrium(demand=0.0, money=0.0, e=0.0, bank="fixed money"):
    """Output and the interest rate where both markets clear, for a given exchange rate."""
    if bank == "fixed money":
        brake = B_I / PSI                                    # the reaction of the money market
        Y = (demand - B_E * e + brake * money) / (1 + B_Y + brake)
        return Y, lm_curve(Y, money)
    return goods_output(0, demand, e), 0.0                   # the bank keeps its interest rate

for bank in ("fixed money", "fixed rate"):
    Y, i = home_equilibrium(demand=4, bank=bank)
    print(f"demand +4, {bank}: output {Y:+.1f}, interest rate {i:+.1f}")
Y, i = home_equilibrium(money=4)
print(f"money +4:             output {Y:+.1f}, interest rate {i:+.1f}")
```

```python
def home_figure(demand=4.0, money=0.0, bank="fixed money"):
    """Fig. 3: the goods market and the money market in one diagram."""
    Y, i = home_equilibrium(demand, money, bank=bank)
    second = lm_curve(Y_GRID, money) if bank == "fixed money" else 0 * Y_GRID
    curves = [("", Y_GRID, is_curve(Y_GRID), GRAY, "dash"),
              ("goods", Y_GRID, is_curve(Y_GRID, demand), BLUE, "solid"),
              ("money", Y_GRID, second, TEAL, "solid")]
    title = f"Output {Y:+.1f} percent,<br>interest rate {i:+.1f} points"
    return curves_figure(title, curves, [("start", 0, 0, GRAY), ("new", Y, i, RUST)])

home_figure()
```

**Source.** Equations (1) and (2) with the numbers of Islandia.

**What to notice.**

- With fixed money, part of the boom is lost to a higher interest rate. Economists call this loss **crowding out**.
- With a fixed interest rate there is no crowding out, and output moves more.
- Here money moves output only through the interest rate. In an open economy it will find a second way, through the currency, but only if the exchange rate is free to move.

**Your turn.** The government cuts spending by 4 percent of output and asks the central bank to keep output constant. How much must money grow?

**Hint.**

Output is zero when $-4 + 0.5\,m = 0$, so $m = 8$ percent, and the interest rate falls by 4 points. Check with `home_equilibrium(demand=-4, money=8)`.

**[Takeaway]**

Two lines decide output and the interest rate. What the central bank holds constant decides how steep the second line is.

**[Check your understanding]**

**1.** Why does the multiplier fall when imports react more strongly to output?

**Answer.**

A larger $\bar{b}_y$ sends more of each new dollar of demand abroad. The denominator of equation (1) grows, and output at home rises less. Small open economies therefore have small multipliers.

**2.** A new payment app lowers the demand for money by 3 percent. What happens to output if the central bank fixes money, and if it fixes its interest rate?

**Answer.**

With fixed money, the interest rate falls and output rises by $1.5/1.75 = 0.9$ percent. With a fixed interest rate, the bank withdraws the money that nobody wants and output does not change. The app matters only in the first case.

## External balance and the mobility of capital

**Part B. The open economy.**

So far the economy could buy abroad without asking how it pays. Appendix J showed that this is not possible: a current account deficit must be financed by lenders or by reserves. We now add that condition as a third curve.
The new curve carries the main idea of Mundell and Fleming, because its slope shows how freely money crosses the border.

#### Assumptions

1. **The current account equals net exports.** We leave out income from abroad, and we keep the capital account and the errors at zero.
2. **Foreign lending follows returns.** Lenders compare what they earn at home and abroad. They look at the interest rate $i$, the foreign rate $i^w$, a risk premium $f$, and the change in $E$ that they expect, $e^e$.
3. **The strength of the reaction is $\bar{b}_k$.** It says how much more foreigners lend each year, in percent of output, when the return is 1 point higher. This is the classical assumption. In modern models lenders adjust the stock of their loans once, and then the flow ends. For one or two years the difference is small.

#### Solving the model

**Step 1: the return.** A bond of Islandia pays $i$. If the dollar is expected to gain $e^e$ percent, a foreign investor earns that gain too. The extra return over a foreign bond is $i - i^w - f + e^e$.

**Step 2: the payments.** Equation (1) of Appendix J said that the change in reserves equals the current account plus all net borrowing outside reserves. With our two assumptions it becomes a line.

**[Key result: external balance]**

$$\Delta FX = \underbrace{-\bar{b}_e\,e - \bar{b}_y\,\tilde{Y}}_{\text{net exports}} + \underbrace{\bar{b}_k\,(i - i^w - f + e^e)}_{\text{foreign lending}} \tag{3}$$

Reserves are constant when foreign lending pays for the trade deficit exactly.

**Islandia in numbers.** Output rises by 4 percent, so imports rise by 1 percent of output. If $\bar{b}_k = 0.5$, the interest rate must rise by 2 points to attract the money. If $\bar{b}_k = 5$, it must rise by only 0.2 points.

Set $\Delta FX = 0$ and draw the interest rate against output. The slope is $\bar{b}_y/\bar{b}_k$. This is the **external balance curve**, which older books call the BP curve. Points above it bring in more foreign money than the country needs, and points below it bring in less.

**Step 3: perfect mobility.** Suppose that lenders react very strongly, so that $\bar{b}_k$ is very large. The smallest gap in returns would then attract an endless flow of money. The gap must disappear, and the curve becomes a flat line.

**[Key result: interest parity]**

$$i = i^w + f - e^e \tag{4}$$

With perfect mobility the home interest rate equals the foreign rate, plus the risk premium, minus the gain that people expect on the home currency.

The equation holds for levels and for changes.

**Islandia in numbers.** Take levels. The foreign rate is 4 percent and the premium is 1 point. If people expect the dollar to lose 5 percent ($e^e = -5$), Islandia must pay $4 + 1 + 5 = 10$ percent.

Equation (4) is the interest parity of Chapter 20, equation (7) there, written in percent and with a risk premium. The last term is the most dangerous one. When people expect a depreciation, the interest rate rises today, before anything else has happened.

**[In words: water and a dam]**

Think of money as water and of interest rates as the level of two lakes. If a wide canal joins them, the levels must be equal. If a dam stands between them, each lake keeps its own level. Capital mobility is the width of the canal.

### Fig. 4: External balance and the width of the canal

**Goal.** See how capital mobility changes the slope of the external balance curve.

```python
PERFECT = 1e6                                    # a very large reaction of foreign lenders

def bp_curve(Y, mobility=PERFECT, e=0.0, foreign=0.0):
    """Equation (3) with constant reserves: the interest rate that attracts enough lending.

    foreign: the foreign interest rate plus the premium minus the expected gain on the currency
    """
    return foreign + (B_E * e + B_Y * Y) / mobility

for b_k in (0.2, 0.5, 3, PERFECT):
    print(f"mobility {b_k:>9}: output +4 needs an interest rate of {bp_curve(4, b_k):+.2f}")
```

```python
def bp_figure(mobility=0.5, foreign=0.0):
    """Fig. 4: the external balance curve for one degree of capital mobility."""
    curves = [("low mobility", Y_GRID, bp_curve(Y_GRID, 0.2), GRAY, "dash"),
              ("perfect", Y_GRID, bp_curve(Y_GRID, PERFECT), GRAY, "dash"),
              ("yours", Y_GRID, bp_curve(Y_GRID, mobility, foreign=foreign), GREEN, "solid")]
    title = f"Output +4 needs an interest rate<br>of {bp_curve(4, mobility, foreign=foreign):+.1f} points"
    return curves_figure(title, curves, [("", 4, bp_curve(4, mobility, foreign=foreign), GREEN)])

bp_figure()
```

**Source.** Equation (3) with the numbers of Islandia.

**What to notice.**

- With low mobility the curve is steep. A boom needs a much higher interest rate, or it drains reserves.
- With high mobility the curve is almost flat. The country can finance any deficit at the foreign rate, as long as lenders trust it.
- A higher premium moves the whole curve up. The country then pays more for the same loan.

**Your turn.** A government forbids foreign loans, so $\bar{b}_k = 0$. What does equation (3) say about output if reserves must stay constant and the exchange rate is fixed?

**Hint.**

Only net exports are left, so $-\bar{b}_y\tilde{Y} = 0$ and output cannot move at all. The curve is vertical. With closed borders for money, the balance of trade rules the economy. The function `bp_curve` divides by the mobility, so it cannot draw this case.

### The complete model in one function

The three equations have more letters than equations, so something must be given from outside. The **regime** decides what is given. With a fixed rate, $e$ is given and money adjusts. With a flexible rate, the central bank chooses money or its interest rate, and $e$ adjusts.

The function below writes the three equations and the rule of the regime as a system of four lines, and then it solves the system. Every section from here to the end uses this function. The later arguments, such as `stop`, stay at zero until we need them.

```python
def mundell_fleming(regime, demand=0.0, money=0.0, panic=0.0, foreign_rate=0.0, premium=0.0, expected=0.0,
                    devaluation=0.0, stop=0.0, exports=0.0, mobility=PERFECT, bank_rate=None, returns=False):
    """Equations (1), (2) and (3) with the rule of the regime. All values are changes from the start.

    regime: "fixed" (E is given) or "flexible" (money is given, or the interest rate if bank_rate is a number)
    expected: expected change of E, percent; returns=True uses the rule of Chapter 20 instead
    exports: a boom abroad; it enters demand and net exports
    stop: foreign loans that end; use it with mobility=0, or other lenders fill the gap
    """
    if regime not in ("fixed", "flexible"):
        raise ValueError('regime must be "fixed" or "flexible"')
    if bank_rate is not None and mobility >= PERFECT and not returns:
        raise ValueError("with perfect mobility the bank can choose its rate only if returns=True")
    size = max(mobility, 1.0)                                # divide the third line by it: safer arithmetic
    A, b = np.zeros((4, 4)), np.zeros(4)                     # unknowns: Y, i, e, money
    A[0], b[0] = [1 + B_Y, B_I, B_E, 0], demand + exports    # goods market
    A[1], b[1] = [1, -PSI, 0, -1], -panic                    # money market
    A[2] = [-B_Y / size, mobility / size, -B_E / size, 0]    # external balance
    b[2] = (mobility * (foreign_rate + premium - expected) + stop - exports) / size
    if returns:                                              # people expect E to come back in N_YEARS
        A[2, 2] -= mobility / size / N_YEARS
    if regime == "fixed":
        A[3], b[3] = [0, 0, 1, 0], -devaluation
    elif bank_rate is None:
        A[3], b[3] = [0, 0, 0, 1], money
    else:
        A[3], b[3] = [0, 1, 0, 0], bank_rate
    Y, i, e, m = np.linalg.solve(A, b)
    return {"output": Y, "interest": i, "E": e, "money": m, "net exports": exports - B_E * e - B_Y * Y}

N_YEARS = 3.0                                                # years until E returns (Sections K.9 and K.15)
cases = {"tax cut, fixed rate": mundell_fleming("fixed", demand=4),
         "tax cut, flexible rate": mundell_fleming("flexible", demand=4),
         "more money, flexible rate": mundell_fleming("flexible", money=4)}
pd.DataFrame(cases).T.round(1) + 0.0                         # + 0.0 turns -0.0 into 0.0
```

The table already contains the main results of Part B. A tax cut raises output with a fixed rate and does nothing with a flexible rate. More money raises output with a flexible rate. The next two sections explain why.

## A fixed exchange rate

Suppose that the Bank of Islandia promises 0.92 euros per dollar and keeps the promise. Capital moves freely, and people believe the bank. What can the government still do?

#### Solving the model

**Step 1: the interest rate is given.** With $e = 0$ and $e^e = 0$, equation (4) gives $i = i^w + f$. The bank has no choice about the interest rate.

**Step 2: output follows from the goods market.** Put this rate into equation (1). On a normal day $e$ is zero, and we keep it in the formula for the day of a devaluation.

**[Key result: output with a fixed exchange rate]**

$$\tilde{Y} = \frac{\bar{a} - \bar{b}_i\,(i^w + f - e^e) - \bar{b}_e\,e}{1 + \bar{b}_y} \tag{5}$$

Demand moves output with its full strength. The quantity of money does not appear in the formula.

**Islandia in numbers.** A demand boom of 4 percent raises output by 3.2 percent. A rise of 2 points in the foreign rate lowers it by 1.6 percent. A devaluation of 10 percent raises it by 2.7 percent.

**Step 3: money adjusts.** The public chooses how much money it holds, as we saw in Section J.7. With output 3.2 percent higher and an unchanged interest rate, people want 3.2 percent more money. They sell euros to the bank to get it, and reserves rise.

#### Why fiscal policy is strong

In the closed economy a tax cut raised the interest rate and crowded out investment. Here the interest rate cannot rise, because foreign money comes in at once. The bank buys that money to hold the peg, and it creates dollars in exchange.
The inflow removes the brake, so the full multiplier works.

#### Why monetary policy is powerless

Suppose that the bank creates 4 percent more money by lending to the government. The interest rate begins to fall, and lenders leave. They bring their dollars to the bank and take euros. The process ends when the new money has disappeared.
Only one thing has changed: the bank owns more government debt and fewer reserves. This is the drain of Appendix J, and Section K.12 will turn it into a crisis.

Could the bank sterilize, and create new money again and again? With free capital each new dollar leaves at once, so the reserves would soon end. All results of this section assume that the bank does not sterilize.

#### The only tool that is left

The bank can still change the promise itself. A **devaluation** lowers $E$ and makes home goods cheaper, so output rises. It works if it is a surprise, and if people believe that it is the last one. If they expect another, $e^e$ becomes negative, the interest rate rises, and output falls. The gain is also temporary, because prices at home rise after some time.

### Fig. 5: Fiscal policy and a devaluation with a fixed rate

**Goal.** Follow the money market curve as it moves without any decision of the central bank.

```python
def regime_figure(regime, title, demand=0.0, money=0.0, devaluation=0.0, mobility=PERFECT):
    """The three curves before and after a policy. Dashed lines show the situation before."""
    new = mundell_fleming(regime, demand=demand, money=money, devaluation=devaluation, mobility=mobility)
    Y, i, e = new["output"], new["interest"], round(new["E"], 1) + 0.0
    curves = [("", Y_GRID, is_curve(Y_GRID), BLUE, "dash"),
              ("", Y_GRID, lm_curve(Y_GRID), TEAL, "dash"),
              ("goods", Y_GRID, is_curve(Y_GRID, demand, e), BLUE, "solid"),
              ("money", Y_GRID, lm_curve(Y_GRID, new["money"]), TEAL, "solid"),
              ("external", Y_GRID, bp_curve(Y_GRID, mobility, e), GREEN, "solid")]
    Y_text, m_text = round(Y, 1) + 0.0, round(new["money"], 1) + 0.0         # + 0.0 turns -0.0 into 0.0
    title = title + f"<br>output {Y_text:+.1f}, E {e:+.0f}, money {m_text:+.1f} percent"
    return curves_figure(title, curves, [("start", 0, 0, GRAY), ("new", Y, i, RUST)])

def fixed_figure(demand=4.0, devaluation=0.0):
    """Fig. 5: policy with a fixed exchange rate and perfect capital mobility."""
    return regime_figure("fixed", "Fixed rate:", demand=demand, devaluation=devaluation)

fixed_figure()
```

**Source.** Equations (1) to (3) with the numbers of Islandia. The diagram is standard. De Gregorio (2007, chapter 20) discusses the same cases.

**What to notice.**

- The goods market curve moves because the government acts. The money market curve follows because foreigners bring money.
- The new equilibrium is again on the flat green line, since the interest rate cannot leave it.
- With a negative demand shock, everything runs backward. Money and reserves fall, and the central bank cannot stop the recession without breaking its promise.

**Your turn.** Demand falls by 4 percent. Which devaluation would bring output back to zero?

**Hint.**

In equation (5) the numerator must be zero: $-4 - e/3 = 0$, so $e = -12$. A devaluation of 12 percent does it. Check with `mundell_fleming("fixed", demand=-4, devaluation=12)`.

## A flexible exchange rate

Now the bank makes no promise about the currency. It chooses the quantity of money, and the market finds the exchange rate. We keep perfect mobility, and for the moment people expect the present exchange rate to last.

#### Solving the model

**Step 1: the interest rate is given again.** Equation (4) with $e^e = 0$ gives $i = i^w + f$. The world decides the interest rate in both regimes.

**Step 2: output follows from the money market.** With $i$ given and $m$ chosen by the bank, equation (2) has only one unknown left. Output must be at the level where people want to hold exactly this money.

**[Key result: output with a flexible exchange rate and fixed money]**

$$\tilde{Y} = m - u + \bar{\psi}\,(i^w + f - e^e) \tag{6}$$

Money moves output with its full strength. The demand for goods does not appear in the formula.

**Islandia in numbers.** Four percent more money raises output by 4 percent. A demand boom of 4 percent does not change output at all.

**Step 3: the exchange rate closes the goods market.** Equation (1) now decides $e$. After 4 percent more money, demand must rise by 5 percent, so $E$ must fall by 15 percent. After the tax cut, $E$ rises by 12 percent, and net exports fall by as much as the tax cut added.

#### Two transmission channels, two regimes

With a fixed rate, policy worked through money that flows in or out. With a flexible rate, it works through the price of the currency.
A tax cut pushes the interest rate up a little, and lenders arrive. The dollar gains value until exporters have lost what the tax cut gave. More money pushes the rate down a little, and lenders leave. The dollar loses value until exports have grown enough.

**[In words: who pays for the tax cut?]**

In a closed economy, investors pay for a tax cut, because the interest rate rises. With a flexible exchange rate, exporters pay for it. Harbor Boatworks loses foreign orders although it did nothing wrong, and its workers may never learn why.

### Fig. 6: Monetary and fiscal policy with a flexible rate

**Goal.** Follow the goods market curve as it moves without any decision of the government.

```python
def flexible_figure(money=4.0, demand=0.0):
    """Fig. 6: policy with a flexible exchange rate and perfect capital mobility."""
    return regime_figure("flexible", "Flexible rate:", demand=demand, money=money)

flexible_figure()
```

**Source.** Equations (1) to (3) with the numbers of Islandia.

**What to notice.**

- The bank moves the money curve, and the currency moves the goods curve until all three lines meet.
- Move only the slider for demand. The goods curve does not stay where demand puts it, because the currency brings it back.
- The change in $E$ is large. Money has to move output by 4 percent, and only the currency can do it, so it must move a lot.

**Your turn.** The government cuts taxes, demand rises by 4 percent of output, and it wants the exchange rate to stay constant. How much must money grow?

**Hint.**

A constant $E$ means the result of the fixed rate, so output rises by 3.2 percent and people want 3.2 percent more money. If the bank supplies it, the exchange rate does not move. A flexible rate with this policy looks exactly like a peg.

**[Check your understanding]**

**1.** Two politicians disagree. One says that a fiscal expansion always creates jobs, and the other says that it never does. Who is right in this model?

**Answer.**

Both, in different regimes. With free capital and a fixed rate, the expansion works with its full strength. With a flexible rate and fixed money, the currency gains value and cancels it.

**2.** Why does the interest rate return to the same value in both figures?

**Answer.**

With perfect mobility the external balance curve is flat. Any other interest rate would bring in or push out an endless flow of money. Quantities or the exchange rate must therefore adjust, and the interest rate cannot.

## Which policy, which shock, which regime?

We can now answer the questions that Section J.9 left open. First we ask which policy works at each degree of capital mobility. Then we ask which regime keeps output steadier when a shock arrives.

### Fig. 7: Policy at every degree of capital mobility

**Goal.** Find out how much the results depend on perfect mobility.

```python
grid = np.round(10 ** np.linspace(-2, 2, 81), 4)          # from almost closed (0.01) to very open (100)
rows = []
for b_k in grid:
    rows.append([b_k, "tax cut, fixed rate", mundell_fleming("fixed", demand=4, mobility=b_k)["output"]])
    rows.append([b_k, "tax cut, flexible rate", mundell_fleming("flexible", demand=4, mobility=b_k)["output"]])
    rows.append([b_k, "more money, flexible rate", mundell_fleming("flexible", money=4, mobility=b_k)["output"]])
policy = pd.DataFrame(rows, columns=["mobility", "policy", "output"])

fig = px.line(policy, x="mobility", y="output", color="policy", log_x=True,
              labels={"mobility": "Capital mobility (logarithmic scale)", "output": "Output, percent", "policy": ""},
              title="The effect of a tax cut depends on<br>the regime and on mobility")
fig.update_layout(legend=dict(orientation="h", y=-0.2), xaxis=dict(tickvals=[0.01, 0.1, 1, 10, 100]))
fig
```

**Source.** The model of equations (1) to (3). Demand or money rises by 4 percent. The central bank does not sterilize, and all flows of money have ended.

**What to notice.**

- With perfect mobility the policies change places completely. A tax cut gives 3.2 with a fixed rate and 0 with a flexible rate.
- With closed borders the ranking of the tax cut is reversed. A fixed rate gives 0 in the end, because the trade deficit drains money. A flexible rate gives 2.7, because the currency falls and trade stays balanced.
- The two lines for the tax cut cross at a mobility of 0.5. Practice problem 2 asks you to explain that number.
- More money with a fixed rate is not in the figure. It gives zero at every degree of mobility, since all of it leaves as reserves in the end.

The words *in the end* are important on the left side of the figure. With open borders the money leaves at once. With closed borders it can leave only through the trade deficit, a little each year. On the first day the tax cut raises output by 2.3 percent, and 4 percent more money raises it by 1.1 percent. Both effects then fade over one to five years, depending on how much money the economy uses.

This time is the independence that the trilemma of Chapter 20 gives to a country with capital controls. A bank that sterilizes can make it longer, and it pays with reserves. A model of one or two years should therefore be read from both ends: the first day and the end point.

**Your turn.** China limited capital flows for decades and kept its exchange rate stable. Which part of the figure describes it, and what does the figure say about fiscal policy there?

**Hint.**

Look at the left side, on the line of the fixed rate. A fiscal expansion raises output less than with open borders, and it costs reserves. A country with a large trade surplus can afford that for a long time. Its controls also let the central bank keep its own interest rate for some time.

### Four shocks under three rules

A government does not choose its shocks, but it chooses its regime. The next table hits the same economy with four shocks. In the lending boom, the risk premium falls by 2 points. For the flexible rate it uses two versions: a bank that fixes money, and a bank that moves its interest rate to protect output.

The flexible columns use the rule of Chapter 20 for expectations: people expect the exchange rate to return to its normal value after three years. With this rule, $e^e = -e/n$, and the interest rate at home can differ from the foreign one for some time. Put it into equation (4) and solve for the exchange rate.

**[Key result: the exchange rate when people expect it to return]**

$$e = n\,(i - i^w - f) \tag{7}$$

A central bank that raises its interest rate above the foreign one makes the currency stronger. A higher premium makes it weaker.

**Islandia in numbers.** With $n = 3$, a cut of 2 points in the interest rate lowers $E$ by 6 percent.

Equation (7) is equation (8) of Chapter 20 in our notation. The new rule changes one result of Section K.8. There people expected the new exchange rate to last, the currency absorbed a fall in demand completely, and output did not move. Here they expect the currency to come back, so it moves less, and output takes a part of the shock. The rule fits shocks that last about as long as $n$.

The bank that protects output can now choose its rate. Set $\tilde{Y} = 0$ in equation (1), use (7) for $e$, and solve for $i$. After a fall in demand of 4 percent, the bank cuts by 2 points and the currency loses 6 percent.

```python
def steady_rate(demand=0.0, foreign_rate=0.0, premium=0.0):
    """The interest rate that keeps output constant, from equations (1) and (7)."""
    return (demand + B_E * N_YEARS * (foreign_rate + premium)) / (B_I + B_E * N_YEARS)

SHOCKS = {"demand -4": dict(demand=-4), "foreign rate +2": dict(foreign_rate=2),
          "lending boom": dict(premium=-2), "money demand +4": dict(panic=4)}
rows = []
for name, shock in SHOCKS.items():
    fixed = mundell_fleming("fixed", **shock)
    money = mundell_fleming("flexible", returns=True, **shock)
    known = {k: v for k, v in shock.items() if k != "panic"}       # a panic does not call for a new rate
    bank = mundell_fleming("flexible", returns=True, bank_rate=steady_rate(**known), **shock)
    rows.append([name, fixed["output"], money["output"], bank["output"], bank["E"]])
columns = ["shock", "fixed rate", "flexible, fixed money", "flexible, bank moves its rate", "E in the last case"]
regimes = pd.DataFrame(rows, columns=columns)
regimes.set_index("shock").round(1) + 0.0
```

### Fig. 8: Which regime protects output?

**Goal.** Compare the fall in output for the same shock under three rules.

```python
bars = regimes.drop(columns="E in the last case").melt("shock", var_name="rule", value_name="output")
bars["shock"] = bars["shock"].str.replace(" ", "<br>")              # one word on a line, so that phones can show them
fig = px.bar(bars, x="shock", y="output", color="rule", barmode="group",
             color_discrete_sequence=[BLUE, "#9cc7bf", TEAL],
             labels={"shock": "", "output": "Output, percent", "rule": ""},
             title="A flexible rate protects output if<br>the bank moves its interest rate")
fig.update_layout(legend=dict(orientation="h", y=-0.2))
fig.update_xaxes(tickangle=0)
fig
```

**Source.** The model of equations (1) to (3) and (7), with the numbers of Islandia.

**What to notice.**

- **Demand.** With a fixed rate, output falls by 3.2 percent. With a flexible rate and fixed money the currency absorbs part of the shock, and output falls by 1.8 percent. The zero of Section K.8 needed people who expect the new rate to last.
- **Money demand.** The fixed rate wins against fixed money, because the bank automatically supplies the money that people want.
- **The third rule.** A bank that moves its interest rate has zeros everywhere. The exchange rate takes the shock, and people keep their jobs.
- **The zeros are too good.** They need a bank that sees the shock at once, and an economy without debts in foreign money. Section K.15 removes the second condition.

**Your turn.** Which rule would you choose for a country in which the demand for money jumps often, for example because people change the way they pay? Which one for a country that exports oil?

**Hint.**

Jumps in money demand are harmless with a trusted fixed exchange rate or a fixed interest rate, and harmful with fixed money. The price of oil moves demand, so a flexible rate with an active bank is best.

A panic in the banks is a different case. People may run to foreign money, and a bank that defends a peg cannot create money to help. Section K.14 returns to this.

#### A result to doubt

One number in the table looks wrong. When the foreign interest rate rises by 2 points and money is fixed, output rises by 0.9 percent. The currency falls, exports grow, and the model sees no harm.

The direct reason is the fixed quantity of money. A higher interest rate makes people hold less of it, so the same money pays for more output. For the same reason the lending boom *lowers* output by 0.9 percent, which is also hard to find in real countries.

Countries that borrow abroad often suffer when foreign rates rise. De Gregorio (2007, chapter 20) gives three reasons. High foreign rates often come with a recession abroad, many central banks do not let the currency fall, and many borrowers owe foreign money. Keep the last reason in mind, since it is the door to the last crisis.

### The trilemma as a result, and back to the arguments

The trilemma of Chapter 20 gave a country two choices from a list of three: a fixed rate, free capital, and its own monetary policy. Here it is no longer a rule to remember. It follows from equation (4). If capital is free and people trust the peg, then $e^e = 0$ and $i = i^w + f$, so the bank has no choice.

Now return to the table of arguments in Section J.9. The model confirms four rows and adds a condition to each. It splits the row on demand and exports into two shocks, because a fall in exports also takes away foreign money. To see the difference, compare `mundell_fleming("fixed", demand=-4, mobility=0.5)` with `mundell_fleming("fixed", exports=-4, mobility=0.5)`. Output falls by 2.3 percent in the first case and by 6.9 percent in the second.

The other rows need the crises of Part C or evidence from outside the model. The model of Part B says nothing, for example, about inflation or about the end of a regime. The table keeps only what we have derived.

| Argument in Section J.9 | What the model says | Condition |
|----|-----------|------|
| Shocks to demand at home | a fixed rate passes them to output | free capital, fixed prices |
| Shocks to exports | a fixed rate passes them to output, and closed borders make them larger | fixed prices |
| Shocks to money demand | a fixed rate absorbs them | the flexible regime fixes money |
| Shocks to foreign lending | a fixed rate turns them into booms and slumps | a flexible rate does better only if debts in foreign money are small |
| Monetary policy | lost with a fixed rate | free capital; with controls it is lost only slowly |

The row on foreign lending deserves a second look. When foreign lenders become optimistic, a country with a peg gets a boom. Nobody complains about a boom, and few governments save for the day when the lenders leave. Many crises in Part D began with exactly this row.

**[Takeaway]**

With free capital, a fixed rate gives power to fiscal policy and a flexible rate gives power to monetary policy. The best regime depends on the shocks that a country expects.

## What people expect

Exchange rates move much more than the economy behind them. Dornbusch (1976) offered an explanation with the same model and one better assumption about expectations. The idea is called **overshooting**, and it needs only two lines of algebra.

#### Assumptions

1. **Output is at its normal level**, so $\tilde{Y} = 0$. We look only at money and the exchange rate. This is a simplification, and we return to it below.
2. **Prices stay fixed for $n$ years**, and then they rise by the same percentage as money.
3. **People understand this.** They know that in the end $E$ will be $m$ percent lower, as purchasing power parity says in Chapter 20.

#### Solving the model

**Step 1: the interest rate falls.** With more money and unchanged output, equation (2) gives $i = -m/\bar{\psi}$. The home rate is now below the foreign rate.

**Step 2: the currency must be expected to gain.** Nobody would hold bonds that pay less, unless the currency gains value during these years. Equation (4) says how much: $e^e = m/\bar{\psi}$ percent in each year.

**Step 3: it must first fall too far.** The currency ends $m$ percent lower, and on the way it gains $n\,m/\bar{\psi}$. It can only do both if it starts from a much lower point.

**[Key result: overshooting]**

$$e_{today} = -\,m\left(1 + \frac{n}{\bar{\psi}}\right) \tag{8}$$

The currency falls on the first day by more than it will fall in the end. The excess is larger when prices are slow and when people hardly react to the interest rate.

**Islandia in numbers.** Money rises by 4 percent, with $n = 3$ and $\bar{\psi} = 2$. The dollar falls by 10 percent at once. It then gains 2 percent in each of three years, and it ends 4 percent lower.

**[In words: bread and the currency]**

Money grows, and the price of bread does not move yet. So the interest rate falls. Nobody wants to keep a currency that pays less, unless it is about to gain value. It therefore falls at once below its final level. Then it climbs a little every year, while bread becomes dearer.

### Fig. 9: The exchange rate overshoots

**Goal.** Follow the exchange rate from the day of the announcement to the new normal.

```python
def overshoot(m=4.0, n=3, psi=2.0):
    """Equation (8): the change of E on the first day, when money rises by m percent."""
    return -m * (1 + n / psi)

def overshoot_figure(m=4.0, n=3):
    """Fig. 9: E before the news, on the day of the news, and until prices have adjusted."""
    first_day = overshoot(m, n)
    fig = go.Figure()
    fig.add_scatter(x=[-1, 0, 0, n, 6], y=[0, 0, first_day, -m, -m], mode="lines", name="exchange rate E",
                    line=dict(color=BLUE, width=3))
    fig.add_scatter(x=[-1, n, n, 6], y=[0, 0, m, m], mode="lines", name="prices at home",
                    line=dict(color=TEAL, width=3))
    fig.add_hline(y=-m, line=dict(color=GRAY, dash="dot"))
    fig.update_layout(
        title=f"E falls by {-first_day:.1f} percent at once,<br>and by {m:.0f} percent in the end",
        xaxis=dict(title="Years after the news", range=[-1, 6]),
        yaxis=dict(title="Change, percent", range=[-28, 10]),
        legend=dict(orientation="h", y=-0.2))
    return fig

overshoot_figure()
```

**Source.** Equation (8) with the numbers of Islandia. The idea is from Dornbusch (1976), who used a gradual change of prices.

**What to notice.**

- The slow price does nothing for three years, and the fast price does too much on the first day.
- If prices adjusted at once, there would be no overshooting. The noise in the exchange rate comes from the calm in the shops.
- A large fall on one day does not prove that the market is wrong. It may be the only path that is consistent with the future.
- In Section K.8, 4 percent more money lowered $E$ by 15 percent, and here by 10. There people expected the fall to last forever. Here they know that only 4 percent will remain.

**Your turn.** How much does the currency fall on the first day if people react twice as strongly to the interest rate, with $\bar{\psi} = 4$?

**Hint.**

Equation (8) gives $-4(1 + 3/4) = -7$ percent. A small change in the interest rate is now enough to clear the money market, so the currency needs a smaller return trip. Check with `overshoot(psi=4)`.

#### How good is this theory?

The assumption of constant output makes the overshooting too large. In truth output rises, because the interest rate and the currency both fall. People then need more money, so the interest rate falls less. With equation (1) in the model, output rises by 2.4 percent and $E$ falls by 6.4 percent on the first day, and not by 10. In some economies the overshooting disappears.

The data support the idea only in part. Rogoff (2002) looks back at twenty-five years of research. The model seems to capture major turning points in monetary policy, but not most other large swings, and interest parity does not hold exactly. Use the model for the direction after a clear change in policy, and not as a daily forecast.

#### Trade that reacts slowly

We assumed that exporters react to the currency within the year. In practice, contracts are signed months ahead, and ships need time. In the first months after a depreciation the country pays more for the same imports, so its trade balance can even become worse. It improves later, when buyers have changed their orders. Plotted over time the trade balance looks like the letter J.

Two short exercises show why this is important. First, set `B_E = 0` in your head and look at equation (1): a depreciation then does nothing for output. Second, return to Section K.8, where people expect the present rate to last. By equation (6), more money must raise output, so $E$ would have to fall without limit. In that case, the slower the trade, the wilder the currency.

**[Check your understanding]**

**1.** Why does the currency gain value after the first day, although money has increased?

**Answer.**

The home interest rate is lower than abroad for some years. Investors accept this only if the currency gains value in the same years. The gain is possible because the currency fell too far on the first day.

**2.** A central bank wants less volatility in the exchange rate. Can it get it by making prices more rigid?

**Answer.**

No, the opposite is true. In equation (8) a larger $n$ means a larger fall on the first day. More flexible prices would reduce the overshooting.

## One model, four changes

**Part C. Four crises.**

The model of Part B has no crises. A fixed rate lasts forever, lenders always lend, and nobody owes foreign money. Real economies differ from this picture in four ways, and each difference opens a door to a different crisis.

We start from the three equations and change as little as possible. Each crisis needs one main change, and we name the smaller ones in its list of assumptions. This has a practical advantage. When you meet a new crisis in the news, you can ask which part of the model has broken.

| Crisis | Change in the model | What breaks | Warning sign |
|---|----|----|----|
| **1. Reserves run out** | central bank credit grows without end | the stock of reserves | a deficit paid by the central bank |
| **2. Defend or quit** | people expect a devaluation, $e^e < 0$ in (4) | the will to defend the rate | a deep recession |
| **3. Lending stops** | foreign loans end, new term in (3) | the supply of loans | short debt above reserves |
| **4. Debts in foreign money** | a fall in $E$ raises debts, new term in (1) | firms and banks | loans in dollars, income at home |

The literature often speaks of generations of models, because the ideas came one after another. Krugman (1979) and Flood and Garber (1984) wrote the first, and Obstfeld (1986, 1996) the second. Calvo (1998) and Krugman (1999) stand behind the last two. The order is one of publication and not of importance. A real crisis can start in one row and end in another.

## Reserves run out

Reserves often fall slowly for years, and then the peg collapses in a single day. If everybody can see the reserves fall, why does the end come so suddenly? Krugman (1979) found the answer, and it needs nothing irrational.

#### Assumptions

1. **The central bank pays part of the budget.** Its domestic credit $DC$ grows at the constant rate $g_{DC}$, and the central bank does not sterilize.
2. **Prices are flexible here**, because the story lasts for years. Purchasing power parity holds and foreign prices are constant, so prices at home move one for one against $E$. The real interest rate and output do not change, and people want a constant quantity of money while the peg lasts.
3. **When the reserves are gone, the currency floats.** Money is then equal to credit, and it grows at $g_{DC}$. By the quantity theory of Chapter 8, prices grow at the same rate, and $E$ falls at that rate.
4. **People understand the first three points.**

#### Solving the model

**Step 1: the slow drain.** Equation (7) of Appendix J says that $M = DC + FX/E$. With constant $M$, each new dollar of credit pushes out a dollar of reserves. If nothing else happened, the reserves would last until credit equals money.

**Step 2: what changes on the day of the float.** Before the float the expected change in $E$ is zero. After it, people expect a loss of $g_{DC}$ percent a year. By equation (4) the interest rate jumps by $g_{DC}$, and by equation (2) people want $\bar{\psi}\,g_{DC}$ percent less money.

**Step 3: they all sell on the same day.** People do not need that extra money, and they bring it to the bank for euros. The bank must have enough reserves for this last sale. So the peg ends when the reserves are equal to the money that people are about to return, and not when they are zero.

**Step 4: the date.** At that moment credit equals the money that people will still want, $DC_T = M \exp(-\bar{\psi}\, g_{DC})$. Credit grows from $DC_0$ at the rate $g_{DC}$. Take logarithms and solve for $T$.

**[Key result: the date of the attack]**

$$T = \frac{1}{g_{DC}}\,\ln\!\left(\frac{M}{DC_0}\right) - \bar{\psi} \tag{9}$$

The first term is the time that reserves would last without an attack. The attack comes $\bar{\psi}$ years earlier. If the result is negative, the peg is already too weak, and it ends today.

**Islandia in numbers.** Money is 100, credit is 40, and it grows by 15 percent a year. The reserves of 60 would last $\ln(2.5)/0.15 = 6.1$ years. The attack comes after 4.1 years, and it takes the last 26 units in one day. (The growth rate is measured continuously, in logarithms.)

#### The shadow exchange rate

There is a second way to find the date, and it explains the timing better. Ask every day what the exchange rate would be if the peg ended now. This imaginary value is the **shadow exchange rate** $E^s$.

If the peg ended, money would fall to $DC$, and people would want $\bar{\psi}\,g_{DC}$ percent less of it. Prices and the exchange rate would adjust to both. In logarithms,

$$\ln E^s = \ln E_{fix} - \left[\ln\!\left(\frac{DC}{M}\right) + \bar{\psi}\,g_{DC}\right]. \tag{10}$$

At first credit is small, and the shadow rate is above the peg. A speculator who attacks would lose, because the currency would gain value. Each year credit grows and the shadow rate falls. When it touches the peg, an attack costs nothing.
One day later it would bring a sure profit, so everybody wants to be first. The race makes the attack happen exactly when the two rates are equal.

**[In words: the last tickets]**

A ferry company has a stock of 60 tickets, and it gives away a few of them every year. Everybody knows that 26 of the 100 islanders will want to leave on the day on which the ferry stops. If they wait until one ticket is left, 25 of them stay behind. So all 26 go to the harbor on the day on which exactly 26 tickets are left.

### Fig. 10: The attack comes before the reserves are gone

**Goal.** Find the day on which reserves jump to zero, and see that the exchange rate does not jump.

```python
def attack_date(credit_growth, credit=40.0, psi=2.0, money=100.0):
    """Equation (9): the date of the attack, and the date at which reserves would end without it."""
    without_attack = np.log(money / credit) / credit_growth
    return max(without_attack - psi, 0.0), without_attack

def shadow_rate(t, credit_growth, credit=40.0, psi=2.0, money=100.0):
    """Equation (10): the exchange rate if the peg ended at time t. The peg is 100."""
    log_credit = np.log(credit / money) + credit_growth * t
    return 100 * np.exp(-(log_credit + psi * credit_growth))

for growth in (0.10, 0.15, 0.25):
    attack, slow_end = attack_date(growth)
    lost = 100 - 40 * np.exp(growth * attack)
    print(f"credit +{growth:.0%}: attack after {attack:.1f} years instead of {slow_end:.1f}; "
          f"{lost:.0f} leave in a day")
```

**Source.** Equations (9) and (10) with the numbers of Islandia. The model follows Krugman (1979), in the simpler form of Flood and Garber (1984). De Gregorio (2007, chapter 20) presents a version in which credit grows by a fixed amount.

**What to notice.**

- Reserves fall slowly, then they jump. The exchange rate stays constant, then it slides. The sudden event is in the reserves and not in the price.
- If the exchange rate jumped, somebody would make a sure profit on that day. The race among investors removes the jump.
- With faster credit the attack comes much sooner. At 25 percent a year it comes after 1.7 years.
- In Colab, set $\bar{\psi}$ to zero. The attack disappears, and the peg ends quietly on the last day. The early attack needs people who care about expected inflation.

**Your turn.** The Bank of Islandia receives a loan that raises its reserves from 60 to 70, so that credit is only 30 of 100. How much time does the loan buy at a credit growth of 15 percent?

**Hint.**

`attack_date(0.15, credit=30)` gives 6.0 years instead of 4.1. The loan buys about two years. It does not change the end, because the credit continues to grow.

Even this is too optimistic. Growth of 15 percent on a smaller credit means a smaller deficit: 4.5 units in the first year instead of 6. If the central bank must still pay for the same deficit, the attack comes after about 4.8 years, and the loan buys only eight months.

#### What the model can and cannot explain

The model fits a country whose central bank finances the government. It predicts a long fall in reserves, a sudden end, and inflation afterward. The remedy is in the budget. Reserves, loans, and controls only buy time.

It has limits, too. The government watches the reserves fall and does nothing, which few governments would admit. Output never changes, so the model has no recession. The attack also needs a day on which everybody agrees. Obstfeld (1986) showed that a peg with healthy accounts can also fall, if people expect the central bank to print more money after an attack.
Agénor, Bhandari, and Flood (1992) review many extensions. The central lesson survived all of them: a peg and a budget paid by the central bank cannot live together for long.

**[Check your understanding]**

**1.** Newspapers blame speculators for the end of a peg. What does this model say about them?

**Answer.**

They choose the day and not the outcome. The peg was condemned by the growth of credit. Without speculators it would have ended $\bar{\psi}$ years later.

**2.** The government hides the fall of its reserves. Does this help?

**Answer.**

It can delay the attack for a while, since nobody can compute the date. It also makes the end more violent. When the truth appears, the shadow rate may already be far below the peg, and then the exchange rate jumps.

## Defend or quit

In September 1992 the United Kingdom left the exchange rate system of Europe. The printing press was not paying for its budget, so the first model cannot explain this case. The country had just come out of a recession, output was flat, and high interest rates made the recovery harder. In the second model a peg ends because the government decides that it is no longer worth its cost.

#### Assumptions

1. **People may expect a devaluation.** If they fear a loss of $\delta$ percent, then $e^e = -\delta$. They expect it within a year, and the fear lasts for the year.
2. **The central bank can defend the peg**, but only with the interest rate of equation (4).
3. **The government compares two losses.** Defending costs output. If the government quits, it lets the currency fall until output is back to normal. Its only loss is then its reputation, which it values like a fall in output of $\bar{q}$ percent.

#### Solving the model

**Step 1: the cost of the defense.** With $e^e = -\delta$, equation (4) gives an interest rate that is $\delta$ points higher. Put it into equation (5):

$$\tilde{Y}_{defend} = \frac{\bar{a} - \bar{b}_i\,\delta}{1 + \bar{b}_y}.$$

Fear alone lowers output, because it raises the interest rate. A feared devaluation of 5 percent costs $5/1.25 = 4$ percent of output. Nothing else has to happen. This is the doubted peg of Chapter 20 with output added.

**Step 2: the decision.** The government quits if output would fall below $-\bar{q}$. Compare this limit with output when nobody is afraid ($\delta = 0$), and with output when everybody is.

**[Key result: three zones]**

$$\begin{array}{ll} \text{safe:} & \bar{a} > -(1+\bar{b}_y)\,\bar{q} + \bar{b}_i\,\delta \\ \text{fragile:} & \text{in between} \\ \text{doomed:} & \bar{a} < -(1+\bar{b}_y)\,\bar{q} \end{array} \tag{11}$$

In the fragile zone the government keeps the peg if people trust it, and gives it up if they do not. Both beliefs about the end of the peg are correct after the fact.

**Islandia in numbers.** With $\bar{q} = 5$ and $\delta = 5$, the peg is safe while demand is above −1.25 percent. It is doomed below −6.25. Between the two, everything depends on what people believe.

**Step 3: the belief comes true.** Take demand of −3 percent. If people trust the peg, output is −2.4 percent, and the government keeps its promise. If they fear a devaluation, output is −6.4 percent. The government quits, and the fear about the end of the peg was right. (We do not ask whether people were also right about the size of the fall.) The same economy has two outcomes, and no number in its accounts tells you which one will come.

**[In words: a rumor about a theater]**

The owner of a theater keeps it open as long as the losses are not too large. One day a rumor says that it will close. People stop buying season tickets, and the owner loses money every week. Without the rumor the theater would have stayed open. Now closing is the cheaper choice, and the rumor comes true. A rich theater survives any rumor, and a bankrupt one closes without it.

### Fig. 11: Safe, fragile, and doomed

**Goal.** Find the zone in which beliefs decide.

```python
def defend(demand, fear=5.0):
    """Output if the central bank defends the peg while people expect a loss of `fear` percent."""
    return mundell_fleming("fixed", demand=demand, expected=-fear)["output"]

def zone(demand, fear=5.0, cost=5.0):
    """Equation (11): the government quits when output would fall below -cost."""
    if defend(demand, 0.0) < -cost:
        return "doomed"
    if defend(demand, fear) < -cost:
        return "fragile"
    return "safe"

for demand in (0, -3, -7):
    print(f"demand {demand:+d}: output {defend(demand, 0):+.1f} with trust, {defend(demand):+.1f} with fear: {zone(demand)}")
```

```python
def zones_figure(fear=5.0, cost=5.0):
    """Fig. 11: output with and without fear, and the zones of equation (11)."""
    grid = np.linspace(-10, 4, 141)
    doomed_below = -(1 + B_Y) * cost
    safe_above = doomed_below + B_I * fear
    fig = go.Figure()
    for left, right, color, name in ((-10, doomed_below, RUST, "doomed"), (doomed_below, safe_above, "#e3b23c", "fragile"),
                                     (safe_above, 4, GREEN, "safe")):
        fig.add_vrect(x0=left, x1=right, fillcolor=color, opacity=0.18, line_width=0)
        if right - left > 0.5:
            fig.add_annotation(x=(left + right) / 2, y=4.4, text=name, showarrow=False)
    fig.add_scatter(x=grid, y=grid / (1 + B_Y), mode="lines", name="with trust", line=dict(color=TEAL, width=3))
    fig.add_scatter(x=grid, y=(grid - B_I * fear) / (1 + B_Y), mode="lines", name="with fear",
                    line=dict(color=BLUE, width=3))
    fig.add_hline(y=-cost, line=dict(color="black", dash="dot"))
    title = f"Beliefs decide when demand is between<br>{doomed_below:.2f} and {safe_above:.2f} percent"
    if fear == 0:
        title = "Without fear, beliefs do not matter"
    fig.update_layout(
        title=title,
        xaxis=dict(title="Demand, percent", range=[-10, 4]),
        yaxis=dict(title="Output if the bank defends, percent", range=[-13, 5]),
        legend=dict(orientation="h", y=-0.2))
    return fig

zones_figure()
```

**Source.** Equation (11) with the numbers of Islandia. The idea is from Obstfeld (1996), who works with wages. We use the interest rate.

**What to notice.**

- The dotted line is the deepest recession that the government accepts. The peg falls when output would be below it.
- With no fear the fragile zone disappears, because only bad fundamentals can end the peg.
- A larger feared loss makes the zone wider. Fear is therefore a cause of crises and not only their result.

**Your turn.** A new law makes it more costly to leave the peg, so that $\bar{q}$ rises from 5 to 7. What happens to the two limits, and what is the danger?

**Hint.**

Both limits move left by $1.25 \times 2 = 2.5$ percent. The peg survives in more situations. If it still falls, it does so after a deeper recession. Argentina had such a law.

#### Is it only a matter of beliefs?

The two models are less different than they seem. In both, the peg has a weakness before the attack: credit in the first and a recession in the second. Krugman (1996) argued that the fragile zone disappears when everybody can see that the economy is getting worse. If the peg must end one day, investors attack on the first day on which they can win. The argument needs an end that is certain. If the end is only possible, the zone becomes smaller and does not disappear.

The debate matters for policy. Obstfeld (1996) also describes a second kind of attack, in which speculators win if they are many and reserves are small. If beliefs alone decide, a loan or a promise of help can save the peg at no cost. The money will not be used. If the peg is doomed, the same loan only pays the investors who leave. In a real crisis nobody knows in which zone the country is, and this is the hardest judgment of all.

The United Kingdom in 1992 fits the second model well. Its economy had shrunk by 1.4 percent in 1991 and was flat in 1992. Germany had raised its interest rate after its unification, and by equation (4) the United Kingdom had to follow. It suspended its membership on September 16, 1992 (Bank of England 1992). Output grew by 2.3 percent in 1993 (Global Macro Database). For this country a weaker currency was a relief. The fourth crisis will show why other countries were less lucky.

**[Check your understanding]**

**1.** How can you tell a crisis of the first type from one of the second type in the data?

**Answer.**

Look at the years before the attack. In the first type, domestic credit grows and reserves fall for years. In the second, reserves may be stable until the last weeks, and the country has a recession or high unemployment.

**2.** Why does the interest rate rise when people expect a devaluation, although the central bank has done nothing?

**Answer.**

By equation (4), investors ask for compensation for the loss that they expect. If the bank refuses to pay it, they sell the currency and the bank loses reserves. The bank must choose between a high rate and a loss of reserves.

## Lending stops

In 1994 Mexico had a budget deficit of only about 2 percent of output, and a current account deficit of 5.4 percent. In the two years before, foreign loans had paid for such deficits. In 1994 they paid for about a third, and reserves paid for the rest. In 1995 the deficit was almost zero. Calvo (1998) made the name **sudden stop** famous for such an event.

This section asks two questions. What must change when the loans end? And why do all lenders leave at the same time?

#### Assumptions

1. **Foreign lending falls by $s$ percent of output and does not react to the interest rate.** In equation (3), $\bar{b}_k$ becomes zero.
2. **The central bank has no reserves to spare**, so $\Delta FX = 0$. This makes the case extreme, and we relax it in an exercise.

#### Solving the model

**Step 1: the arithmetic of a stop.** Before the stop, foreigners paid for a trade deficit of $s$. Now nobody pays, so net exports must rise by the same amount. Equation (3) leaves only two ways to do it.

**[Key result: two ways to close the gap]**

$$-\bar{b}_e\,e - \bar{b}_y\,\tilde{Y} = s \tag{12}$$

Either the currency loses value, or output falls until people can no longer afford imports.

**Islandia in numbers.** Lending of 3 percent of output ends. The currency alone would close the gap with a fall of 9 percent. Output alone would close it with a fall of 12 percent.

**Step 2: with a fixed rate, output does all the work.** Set $e = 0$ in equation (12):

$$\tilde{Y} = -\frac{s}{\bar{b}_y}. \tag{13}$$

A stop of 3 percent becomes a slump of 12 percent. To reach it, the interest rate must rise by 15 points, because investment has to fall enough to cut imports. The import share is small, so an enormous amount of spending must disappear. The central bank must also shrink money by 42 percent. Few governments would accept this, and most pegs end first.

Three choices make this number so large: no reserves, lenders who do not react at all to the interest rate, and a small import share. If lenders react a little, with $\bar{b}_k = 0.5$, the fall is 3.4 percent. If imports react twice as strongly to output, with $\bar{b}_y = 0.5$, it is 6 percent. Use the sign and the ranking of the regimes, and not the 12 percent.

**Step 3: with a flexible rate, the currency does the work.** The dollar loses about 11 percent and net exports rise. In this version of the model output even rises by 2 to 3 percent, because exporters find new buyers. This is a strange result, and we return to it below. It is also the reason why the currency falls by more than the 9 percent of the example: with higher output, imports grow as well.

**[In words: a family without a credit card]**

A family spends more than it earns and pays the difference with a credit card. One morning the card is refused. The family can earn more or buy less, and it must do it today. A country in the same position can sell more abroad, which needs a cheaper currency. Or it can buy less, which needs a recession.

### Fig. 12: The same stop under three rules

**Goal.** Compare how much output and the currency move when lending ends.

```python
def stop_table(stop=3.0):
    """Output, the interest rate and E after a sudden stop, for three rules of the central bank."""
    rules = {"fixed rate": mundell_fleming("fixed", stop=stop, mobility=0),
             "flexible, fixed money": mundell_fleming("flexible", stop=stop, mobility=0),
             "flexible, bank keeps its rate": mundell_fleming("flexible", stop=stop, mobility=0, bank_rate=0.0)}
    return pd.DataFrame(rules).T.round(2) + 0.0

stop_table()
```

```python
def stop_figure(stop=3.0):
    """Fig. 12: output and the exchange rate after foreign lending has ended."""
    table = stop_table(stop)
    names = ["fixed<br>rate", "flexible,<br>fixed<br>money", "flexible,<br>bank keeps<br>its rate"]
    fig = go.Figure()
    fig.add_bar(x=names, y=table["output"], name="output", marker_color=BLUE)
    fig.add_bar(x=names, y=table["E"], name="exchange rate E", marker_color=RUST)
    fig.update_layout(
        title=f"A stop of {stop:.0f} percent of output costs<br>{abs(table['output'].iloc[0]):.0f} percent with a fixed rate",
        yaxis=dict(title="Change, percent", range=[-22, 8]), xaxis=dict(tickangle=0),
        legend=dict(orientation="h", y=1.02, yanchor="bottom"), margin=dict(t=140), title_y=0.9)
    return fig

stop_figure()
```

**Source.** Equation (12) and the model of equations (1) and (2), with the numbers of Islandia.

**What to notice.**

- With a fixed rate the whole gap is closed by a recession. The regime that promised stability gives the largest fall in output.
- With a flexible rate the currency closes the gap, and a little more, because higher output brings more imports.
- The two flexible cases differ little. After a stop, the regime is more important than the rule for money.

**Your turn.** The country has reserves equal to 2 percent of output and uses all of them in the first year. How large is the fall in output with a fixed rate if the stop is 3 percent?

**Hint.**

Reserves pay for 2 percent, so only 1 percent must be closed. Equation (13) gives a fall of $1/0.25 = 4$ percent instead of 12. Reserves buy a milder first year, and next year the same problem returns.

### Why closed economies need larger falls

The currency has to close a gap in trade. If a country trades little, each percent of depreciation moves little trade, and the currency must fall further. Calvo, Izquierdo, and Talvi (2003) turned this idea into a formula and applied it to Latin America after 1998.

Some goods can be traded between countries, and others, such as homes and haircuts, cannot. Let $\omega$ be the share of its use of traded goods that a country can pay with its own income. The share $1 - \omega$ is paid by foreigners, and it disappears with the stop.

People who can buy fewer traded goods also want fewer home goods. The supply of home goods does not change, so they must become cheaper until people buy them again. If demand for home goods reacts to their relative price with the strength 0.4, then the relative price of traded goods must rise by $x = (1 - \omega)/0.4$. The authors use 0.4 because it is the lowest estimate that they found, so the true changes may be smaller.

In the direction of this book, the real exchange rate must fall. The paper gives $x$ and a table of results. The conversion $x/(1+x)$ is ours, and it reproduces the table.

**[Key result: the real depreciation that a stop requires]**

$$\begin{aligned} \text{fall in } RER &= \frac{x}{1 + x} \\[4pt] x &= \frac{1 - \omega}{0.4} \end{aligned} \tag{14}$$

A country that pays for few of its own traded goods needs a larger real depreciation. The share $\omega$ is high in a country that trades much, and also in one with a small deficit and small foreign debts.

**Argentina in numbers.** With $\omega = 0.66$, $x = 0.85$ and the real exchange rate must fall by 46 percent. Chile, with $\omega = 0.81$, needs 32 percent.

### Fig. 13: Five countries of Latin America after 1998

**Goal.** Rebuild a table of a famous paper with one line of code.

```python
# Calvo, Izquierdo and Talvi (2003): omega, and the fall in the real exchange rate that they publish, percent
countries = pd.DataFrame(
    {"country": ["Argentina", "Brazil", "Chile", "Colombia", "Ecuador"],
     "omega": [0.66, 0.56, 0.81, 0.70, 0.66],
     "published": [46.2, 52.5, 32.4, 43.0, 46.1]})

def required_fall(omega, strength=0.4):
    """Equation (14): the fall in the real exchange rate that closes the gap, percent."""
    x = (1 - omega) / strength
    return 100 * x / (1 + x)

countries["equation (14)"] = required_fall(countries["omega"]).round(1)
countries
```

```python
line = pd.DataFrame({"omega": np.linspace(0.4, 1, 61)})
line["fall"] = required_fall(line["omega"])
fig = px.line(line, x="omega", y="fall",
              labels={"omega": "Share of traded goods paid with own income, ω", "fall": "Required fall in RER, percent"},
              title="Countries that pay for less<br>need a larger depreciation")
fig.add_scatter(x=countries["omega"], y=countries["published"], mode="markers", marker=dict(color=RUST, size=11),
                showlegend=False, hovertext=countries["country"])
labels = {"Argentina": ("right", -8, -10), "Ecuador": ("left", 8, 10), "Brazil": ("left", 8, 10),
          "Chile": ("left", 8, 10), "Colombia": ("left", 8, 10)}
for name, omega, fall in zip(countries["country"], countries["omega"], countries["published"]):
    side, dx, dy = labels[name]
    fig.add_annotation(x=omega, y=fall, text=name, showarrow=False, xanchor=side, xshift=dx, yshift=dy)
fig
```

**Source.** Equation (14). The points are the published values of [Calvo, Izquierdo, and Talvi (2003)](https://doi.org/10.3386/w9828).

**What to notice.**

- The formula gives the published numbers with an error of at most 0.3 points, which comes from the rounding of $\omega$.
- Chile traded most of the five, and it needed the smallest change.
- The relation is strong. A country with $\omega = 0.56$ needs a fall of more than one half.

**Your turn.** Suppose that Argentina had been as open as Chile. How much smaller would the required fall have been?

**Hint.**

`required_fall(0.81)` gives 32.2 instead of 45.9 percent, so about 14 points less. In the price of foreign money the difference is larger: a rise of 48 percent instead of 85 percent.

### Why do all lenders leave at once?

We have treated the stop as an accident. Often it is a choice, made by many lenders who watch each other. Section J.5 showed that a country with short-term debt above its reserves needs their confidence. A small game shows what this means.

Many banks have each lent one dollar that falls due today. Each bank decides alone whether to renew the loan. If the country survives, a renewed loan pays 1.06 next year. If the country fails, a bank that renewed recovers only 0.10. Let the **cover** be the foreign money that the country can pay today, for each dollar of short-term debt.

| | Everybody else renews | Everybody else leaves |
|---|---|---|
| **You renew** | 1.06 | 0.10 if cover is below 1, and 1.06 if not |
| **You leave** | 1.00 | the cover, at most 1.00 |

Read the first column. If the others renew, you earn more by renewing, so nobody wants to leave. This is always one possible outcome. Now read the second column with a cover of 0.5. If the others leave, you get 0.50 by leaving and 0.10 by staying. You leave, and so does everybody. (Below a cover of 0.10 the example has no meaning, because almost nothing is left for anybody.) This is a second possible outcome.

**[Key result: when a run is possible]**

Two outcomes are possible if the cover is between these limits:

$$0.10 < \frac{FX + CA}{STD} < 1 \tag{15}$$

If the country can pay all its short-term debt, a run cannot start. If it cannot, calm and panic are both possible, and nothing in the accounts decides between them. The cover is the inverse of the ratio of Fig. 5 in Appendix J.

**East Asia in numbers.** We use the data of Corsetti, Pesenti, and Roubini (1998, Table 36). At the end of 1996, reserves covered 47 percent of the short-term bank debt of South Korea and 59 percent of that of Thailand. In Malaysia they covered all of it twice. If gold counts, the first two shares are 47 and 61 percent, so the measure hardly matters here. These numbers leave out the current account, which was negative in all three countries.

This is the logic of a bank run (Diamond and Dybvig 1983). Chang and Velasco (2001) applied it to the banks of a country that borrows abroad. In both cases the lenders are rational, and the result is bad for all of them. A bank panic under a peg is especially hard to stop, because the central bank cannot create foreign money.

The game also shows a cheap protection. A country can hold more reserves in money that it can use on the same day, borrow for longer periods, or arrange a credit line. If the cover is above one, the protection is never used.

**[Check your understanding]**

**1.** Why is "lenders are nervous" not a complete explanation of a sudden stop?

**Answer.**

Lenders are sometimes nervous about every country. A run succeeds only where the cover is below one. (A currency can also fall for other reasons, as Malaysia shows in Section K.18.) The debt structure decides who is vulnerable, and nervous lenders decide the date.

**2.** In this section a flexible rate raises output after a stop. Do you believe it?

**Answer.**

You should doubt it. Chari, Kehoe, and McGrattan (2005) find the same result in a modern model: a sudden stop alone does not lower output. Since real stops come with deep recessions, something is missing. The next section adds it.

## Debts in foreign money

A weaker currency should help a country that needs exports. In 1997 and 1998 the currencies of Thailand, South Korea, and Indonesia lost a third or more of their value, and all three economies shrank. The missing part of the model is on the balance sheets of firms.

#### Assumptions

1. **Firms and banks owe foreign money** equal to $d$, as a share of GDP. Their income is in home money.
2. **A fall in $E$ makes these debts larger.** If $E$ falls by $-e$ percent, the debt grows by about $-d\,e$ percent of GDP. Spending falls by $\bar{\beta}$ for each percent of loss.
3. **Large losses frighten lenders.** Losses up to $\bar{h}$ are absorbed. Beyond that, the premium rises by $\bar{\varphi}$ for each percent, up to a maximum $\bar{f}$.
4. **The premium now has two effects.** Foreign lenders ask for it, so $E$ falls by equation (7). Banks at home add it to the loans of firms as well, as in the financial friction of Chapter 14, so firms pay $i + f$. In Part B only the first effect was present.
5. **The central bank sets the interest rate**, and people expect $E$ to return, as in equation (7).

The last assumption needs a comment. With fixed money and perfect mobility, equation (6) says that the losses of firms do not lower output. A higher premium even raises it. We called this a result to doubt. A central bank that sets its interest rate lets every other shock reach output, and debts are one of them.

#### Solving the model

**Step 1: two effects of a depreciation.** Equation (1) had one effect of $e$ on demand: exports. Now there is a second one, the losses on debt. They have opposite signs, so we can join them. All other changes in demand are zero:

**[Key result: output when firms owe foreign money]**

$$\tilde{Y} = \frac{-\bar{b}_i\,(i + f) - (\bar{b}_e - \bar{\beta}\,d)\,e}{1 + \bar{b}_y} \tag{16}$$

A fall in $E$ raises output only if the gain of exporters is larger than the loss of debtors:

$$d < d^* = \frac{\bar{b}_e}{\bar{\beta}}. \tag{17}$$

**Islandia in numbers.** With $\bar{b}_e = 1/3$ and $\bar{\beta} = 0.75$, the critical debt is $0.333/0.75 = 44$ percent of GDP. Below it a fall in the home currency helps, and above it a fall hurts, **as long as the premium does not move**.

The condition at the end is important. When losses pass the cushion, the premium rises with every further fall in $E$. Put equation (18), below, into equation (16), and the limit drops to $\bar{b}_e/(\bar{\beta} + \bar{b}_i\bar{\varphi}) = 0.333/1.5 = 22$ percent of GDP. Between 22 and 44 percent, a small depreciation helps and a large one can hurt.

**Step 2: the premium.** Firms with losses are bad borrowers, so lenders ask for more:

$$f = \bar{\varphi}\,\max(0,\; -d\,e - \bar{h}) \leq \bar{f} \tag{18}$$

**Step 3: the circle closes.** A higher premium lowers $E$ through equation (7). A lower $E$ means larger losses, and larger losses mean a higher premium. The shock feeds itself. We write $z$ for an outside shock that lowers $E$ by $z$ percent, and we set the foreign rate at its starting value. Equation (7) becomes

$$e = n\,(i - f) - z.$$

How strong is the circle? A fall of 1 percent creates losses of $d$, a premium of $\bar{\varphi}\,d$, and a further fall of $n\,\bar{\varphi}\,d$ percent. If this number is below one, each round is weaker than the one before, and the process ends soon. If it is above one and the losses exceed the cushion, the fall ends only when the premium reaches its maximum. With $n = 3$ and $\bar{\varphi} = 0.75$ the limit is a debt of $1/2.25 = 44$ percent of GDP. It equals the critical debt of equation (17) only by an accident of our numbers.

**[In words: the café with a loan in euros]**

The cafés of Islandia borrowed euros to renovate, and their guests pay in dollars. When the dollar falls, the loan becomes larger in dollars, and the income of the cafés does not. They dismiss workers. On the same street, Harbor Boatworks sells more boats abroad and hires. Whether output rises or falls depends on how much the cafés owe.

### Fig. 14: When fear feeds itself

**Goal.** Find all the exchange rates that are consistent with the fear that they create.

Look for a value of $e$ that reproduces itself. Start from a fall in $E$, compute the losses and the premium, and ask which fall this premium causes. If the answer is the fall that we started from, it is an equilibrium. There are only three candidates. In the first nobody is afraid, in the last the premium is at its maximum, and in the middle one it is in between. The function `outcomes` computes the three and keeps the ones that fit.

```python
BETA, PHI = 0.75, 0.75       # spending lost, and points of premium, for each percent of GDP of losses
CUSHION, F_MAX = 3.0, 8.0    # losses that nobody notices, and the highest premium

def premium(e, debt):
    """Equation (18): the premium when E changes by e percent. debt is a share of GDP."""
    return np.clip(PHI * (-debt * e - CUSHION), 0, F_MAX)

def outcomes(shock=2.0, debt=0.6, rate=0.0):
    """All equilibria after an outside shock that lowers E by `shock` percent, with the bank rate at `rate`."""
    calm = N_YEARS * rate - shock                                 # equation (7) with a premium of zero
    crisis = calm - N_YEARS * F_MAX                               # with the highest premium
    circle = N_YEARS * PHI * debt                                 # further fall for each percent of fall
    middle = (calm + N_YEARS * PHI * CUSHION) / (1 - circle) if circle != 1 else calm
    candidates = np.array([calm, middle, crisis])
    fits = np.isclose(candidates, calm - N_YEARS * premium(candidates, debt))    # does e reproduce itself?
    e = np.unique(candidates[fits].round(6))[::-1]                # the smallest fall first
    table = pd.DataFrame({"E": e, "premium": premium(e, debt)})
    demand = -B_I * (rate + table["premium"]) - (B_E - BETA * debt) * table["E"]
    table["output"] = demand / (1 + B_Y)                          # equation (16)
    return table.round(1) + 0.0

print(outcomes(shock=2, debt=0.2))
print(outcomes(shock=2, debt=0.6))
```

```python
def feedback_figure(debt=0.6, shock=2.0, rate=0.0):
    """Fig. 14: the fall in E that people see, and the fall that their fear produces."""
    fall = np.linspace(-15, 50, 651)
    produced = shock + N_YEARS * (premium(-fall, debt) - rate)
    found = outcomes(shock, debt, rate)
    fig = go.Figure()
    fig.add_scatter(x=fall, y=fall, mode="lines", name="both are equal", line=dict(color=GRAY, dash="dash"))
    fig.add_scatter(x=fall, y=produced, mode="lines", name="fall that fear produces", line=dict(color=RUST, width=3))
    fig.add_scatter(x=-found["E"], y=-found["E"], mode="markers", name="equilibrium",
                    marker=dict(color="black", size=12))
    word = "outcome" if len(found) == 1 else "outcomes"
    fig.update_layout(
        title=f"Debt of {debt:.0%} of GDP, shock of {shock:.0f} percent:<br>{len(found)} possible {word}",
        xaxis=dict(title="Fall in E that people see, percent", range=[-15, 50]),
        yaxis=dict(title="Fall in E that follows, percent", range=[-15, 50]),
        legend=dict(x=0.01, y=0.99))
    return fig

feedback_figure()
```

**Source.** Equations (7), (16), and (18) with the numbers of Islandia. The parameters show how the mechanism works, and they do not describe a real country. Krugman (1999) and Aghion, Bacchetta, and Banerjee (2000) study related circles with firms that invest.

**What to notice.**

- With debt of 60 percent of GDP and a small shock, there are three outcomes. In the calm one $E$ falls by 2 percent and output by 0.2. In the crisis $E$ falls by 26 percent and output by 8.8.
- Two losses make the crisis. The larger debt lowers output by 9.4 percent, and the higher premium on loans lowers it by 6.4. Exporters gain from the weaker currency and give back 6.9. After rounding, output falls by 8.8 percent.
- Fear is behind both losses. The premium of 8 points explains 24 of the 26 percent that $E$ falls, and the outside shock explains only 2.
- The outcome in the middle is a border and not a resting point. If the fall is a little larger than 13.6 percent, fear pushes the economy to the crisis.
- With debt of 20 percent the orange line stays below the dashed one after the first crossing. No panic is possible.

**Your turn.** In Colab, keep the debt at 60 percent and raise the bank rate step by step. At which rate does the crisis disappear, and what does it cost?

**Hint.**

The crisis disappears just above 1 point. At 1.5 points only one outcome is left, and output is about 1 percent below normal. This is the case for a strong defense: a small and certain loss removes a large and possible one. Try `outcomes(2, 0.6, rate=1.5)`.

### Fig. 15: The same shock with little and with much debt

**Goal.** See how a depreciation changes from a help into a harm as debt grows.

```python
rows = []
for shock in (2, 10, 20):
    for debt in np.arange(0, 0.81, 0.02):
        worst = outcomes(shock, debt).iloc[-1]                # the last row has the largest fall in E
        rows.append([f"shock of {shock} percent", 100 * debt, worst["output"], worst["E"]])
debts = pd.DataFrame(rows, columns=["shock", "debt", "output", "E"])

fig = px.line(debts, x="debt", y="output", color="shock", hover_data=["E"],
              color_discrete_sequence=[GREEN, TEAL, BLUE],
              labels={"debt": "Debt in foreign money, percent of GDP", "output": "Output in the worst outcome, percent",
                      "shock": ""},
              title="With little debt a weaker currency helps;<br>with much debt it hurts")
fig.add_hline(y=0, line=dict(color="black", width=1))
fig.update_layout(legend=dict(orientation="h", y=-0.2))
fig
```

**Source.** The model of Fig. 14. When several outcomes are possible, the line shows the worst one.

**What to notice.**

- Without debt, a shock of 20 percent raises output by more than 5 percent. The classical model is right for that country.
- With debt of 60 percent of GDP, the same shock lowers output by 10.5 percent.
- The large shock begins to hurt at a debt of about 27 percent, well below the 44 percent of equation (17). The premium explains the difference.
- Follow the green line for the small shock. It is flat for a long time and then falls from a cliff near 53 percent of GDP. Below the cliff the country looks healthy, and nothing in its growth warns of the danger.

**Your turn.** A country has debt of 60 percent of GDP and a shock of 20 percent has arrived. Should the central bank raise its rate by 2 points? Compare it with a rise of 8 points.

**Hint.**

`outcomes(20, 0.6, rate=2)` gives −11.5, which is worse than −10.5 with no change. A rise of 8 points gives −6.0. How strong is strong enough depends on the shock. With this debt, a shock of 2 needs a little more than 1 point. A shock of 10 needs almost 4 points, and a shock of 20 a little more than 7.

#### How far can we trust these numbers?

Use the mechanism and the signs, and not the sizes. We chose $\bar{\beta}$, $\bar{\varphi}$, $\bar{h}$, and $\bar{f}$ ourselves, and the results depend on them. A value of $\bar{\beta} = 0.75$ means that firms cut 75 cents of spending for each dollar of loss within a year, which is a lot. With $\bar{\beta} = 0.25$ the critical debt of equation (17) is 133 percent of GDP.

The cliff is sensitive, too. It moves from 53 to 73 percent of GDP if $\bar{\varphi}$ is 0.5. It moves to 33 percent if people expect $E$ to return after five years and not three. A cliff also needs a small shock. After a shock of 10 or 20 percent there is one outcome at each debt, and output falls along a steep slope.

One technical note helps you to read the figures. The changes in $E$ are logarithms, so the fall of 44 in the worst case is an ordinary fall of 36 percent. The losses use the same shortcut. A fall of 44 raises a foreign debt by 55 percent and not by 44. The model is therefore a little too kind to large crises.

#### Does this reverse the case for a flexible rate?

In our small model it can. A shock $z$ to the currency is the same as a rise of the foreign rate by $z/3$ points. With a peg, a shock of 20 percent therefore lowers output by 5.3 percent at every level of debt, by equation (5). With a flexible rate output *rises* by 2.4 percent if the debt is 20 percent of GDP. It falls by 10.5 percent if the debt is 60. The debt decides which regime is better.

Our prices are fixed, and this favors the peg. Céspedes, Chang, and Velasco (2004) let prices move. In their model the real exchange rate must fall in both regimes. With a peg this happens through falling prices at home, so firms with foreign debts suffer there as well, and output falls more. They conclude that a flexible rate still absorbs foreign shocks better. An earlier paper uses the same three curves (Céspedes, Chang, and Velasco 2003). There a depreciation is contractionary only if foreign debts are large and foreign lending works badly.

Frankel (2005) looks at currency crashes in developing countries and at the recessions that follow. He names the balance sheet effect as the main reason, and he does not choose a regime. His advice is to adjust early, not to replace the money that leaves with short-term dollar debt, and to trade more with the world.

**[Takeaway]**

The same fall in the currency helps a country with little foreign debt and harms a country with much of it. Look at the balance sheet before you judge the exchange rate.

**[Check your understanding]**

**1.** A firm owes foreign money and also sells its product for foreign money. Is it part of $d$?

**Answer.**

No. Its income rises together with its debt when the home currency falls, so it has no loss. The dangerous debt belongs to firms with income in home money, such as builders, shops, and electric companies.

**2.** Why did a long and stable peg make this crisis more likely?

**Answer.**

While the peg lasts, a loan in foreign money looks cheap and safe. The foreign interest rate is lower, and the exchange rate does not move. Firms borrow abroad and buy no insurance. The debt $d$ grows exactly in the years of calm.

## Latin America in 1982

**Part D. Five cases.**

The rest of the appendix reads real crises with the four models. The method is always the same. We look at the data before the crisis and ask which part of the model was weak. Then we look at what happened after it, and we check whether the model predicted the right signs.

One figure serves all the cases. It shows the current account, the budget, the reserves, the growth of output, and the value of the currency $E$. In the panel of reserves, measured in billions of dollars, the green part is foreign money and the yellow part is gold at its market price, as in Section J.2. The last corner gives the short-term debt of the year before, in percent of each of the two measures. The vertical line marks the crisis. From here on the dollar is the money of the United States, so for all these countries it is foreign money.

```python
crises = pd.read_csv(DATA_URL + "crises.csv")                 # nine countries, 1979 to 2025
short_debt = pd.read_csv(DATA_URL + "short_term_debt.csv")    # percent of reserves, the year before a crisis

print(crises.groupby("country")["year"].agg(["min", "max", "count"]))
crises[(crises["country"] == "Mexico") & crises["year"].between(1980, 1984)]
```

### Fig. 16: Mexico and Chile in the debt crisis

**Goal.** Compare a country with a budget deficit and a country with a surplus in the same crisis.

```python
case_figure("Mexico 1982")
```

**Sources.** Data: World Bank ([current account](https://data.worldbank.org/indicator/BN.CAB.XOKA.GD.ZS), reserves [without gold](https://data.worldbank.org/indicator/FI.RES.XGLD.CD) and [with gold](https://data.worldbank.org/indicator/FI.RES.TOTL.CD), and short-term debt of Latin America); Corsetti, Pesenti, and Roubini (1998, Table 36, short-term debt to banks of East Asia in 1996); [Global Macro Database](https://www.globalmacrodata.com/) (growth, budget, and yearly average exchange rates). The World Bank does not report the gold of Chile from 1983 to 1985, so the yellow part is missing in those years. Prepared file: [`data/appK/crises.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appK/crises.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appK/README.md)).

**What to notice.**

- **Mexico.** The current account went from −6.2 percent of GDP in 1981 to +3.8 in 1983. In the same two years the peso lost 84 percent of its value.
- **Chile.** The current account deficit reached 13.4 percent of GDP in 1981, and output fell by 11.5 percent in the next year.
- In both countries the currency kept almost all of its value until the end. The peso of Chile stayed at 39 per dollar in 1980 and 1981.

**Your turn.** Compare the reserves of the two countries before 1982. Would they have warned you?

**Hint.**

No. Reserves without gold had grown every year, and in both countries they were at their highest level so far at the end of 1981. With gold, those of Chile fell a little in 1981. The amount of gold was the same, but its price had fallen by a third. The warning was in the debt. The short-term debt of Mexico was six times its reserves without gold, and five times with gold (Appendix J, Fig. 5).

#### Reading Mexico

On August 12, 1982, Mexico told its foreign banks that it could not repay the principal of its debts. On August 20 it asked them for a delay of 90 days (Boughton 2001, pp. 290 and 297). Banks had lent to Latin America for years, and they stopped lending to almost all of it. This is the third crisis.

Foreign money ended, so the current account had to improve at once. In Mexico it turned into a surplus within a year, and both output and the currency fell. The crisis did not come in one step. The peso had already lost more than 40 percent of its value in one week of February 1982.

The first model has a part too. The budget deficit rose to 11.4 percent of GDP in 1982, and reserves without gold fell by four fifths (by two thirds with gold). A deficit paid with new money makes it easier for people to move their savings abroad. The data of Section J.3 fit this story, but they do not prove it.

#### Why did the lending stop?

The usual account names the high interest rates of the United States, and De Gregorio (2007, p. 547) gives them a central role. A rise in $i^w$ in equation (5) lowers output on a peg, and it makes old debts more expensive. The price of oil, the main export of Mexico, was falling at the same time.

A recent paper tests the first idea in a standard model of default (Almeida, Esquivel, Kehoe, and Nicolini 2026). An unpublished draft of 2018 found that Mexico would have defaulted even with low rates. The final article adds the renegotiation of debts and reaches a different conclusion: the rise in rates made a default much more likely. The usual account is stronger after this test, although one model does not settle the question.

#### Chile: a crisis with a budget surplus

Chile is the case that the first model cannot explain. Its government had a surplus of 5.4 percent of GDP in 1980 and 2.6 percent in 1981. No central bank was printing money for a deficit. Yet its fall in output was one of the deepest in the region.

The deficit was private. Banks and firms borrowed abroad while the peg made foreign loans look safe. The crisis then became a banking crisis as well (De Gregorio 2007, pp. 571 and 573). The third and the fourth model fit: lending fell sharply, and the debts were in dollars.

Chile differs from Mexico in one point. Its current account deficit fell from 13 to 5 percent of GDP in two years, but it never became a surplus. East Asia would repeat the private borrowing fifteen years later.

#### And Bolivia?

Bolivia entered the same years with two weaknesses. In 1981 its short-term debt was three times its reserves without gold, so equation (15) gives a warning. With gold the debt was only 71 percent of reserves, and the warning disappears. The budget gives a warning that does not depend on the measure. The deficit was between 9 and 18 percent of GDP in every year from 1980 to 1983. When foreign loans ended, only the central bank was left to pay for it.

The result was the hyperinflation of 1984 and 1985, which [Chapter 8](https://quarcs-lab.github.io/macro102-site/notebooks/ch08-inflation.html) studies. The same external shock therefore produced different crises in different countries. The part of the model that was weak before the shock decided which one.

## Mexico in 1994

Twelve years later Mexico was a model student. Inflation was low, state firms had been sold, and a trade agreement with the United States and Canada had begun. Foreign money arrived in large amounts. In December 1994 the peso collapsed within a few days. What was still weak?

### Fig. 17: Mexico before and after December 1994

**Goal.** Find the weak point in a country with a small budget deficit.

```python
case_figure("Mexico 1994")
```

**Sources.** The same as in Fig. 16.

**What to notice.**

- The current account deficit was between 4 and 7 percent of GDP for three years. Foreign lenders paid for all of it in 1992 and 1993.
- In 1994 reserves fell from 25.1 to 6.3 billion dollars, and Mexico owned almost no gold. They paid for almost two thirds of the deficit of that year, so the stop had begun before December.
- The budget deficit was small. The weak point is in the last corner: short-term debt was 144 percent of reserves (143 with gold).
- In 1995 the deficit almost disappeared (−0.4 percent of GDP), and output fell by 5.9 percent. In 1996 output grew by 6 percent.

**Your turn.** By how many percent did the value of the peso fall between 1993 and 1995? By how many percent did the price of the dollar rise?

**Hint.**

The yearly averages are 3.11 and 6.45 pesos per dollar. The peso lost $1 - 3.11/6.45 = 52$ percent of its value, and the dollar became 107 percent more expensive. Both numbers describe the same event.

#### Two decisions in 1994

During 1994 a rebellion and the murder of a presidential candidate made investors nervous. After the murder in March the peso fell by about 10 percent inside its band. The interest rate on short bonds rose from 9 to 18 percent (GAO 1996). The government did not want to raise interest rates further or to devalue.

It made two decisions instead (Sachs, Tornell, and Velasco 1996a). It replaced the money that was leaving with new domestic credit. It also replaced debt in pesos with short-term debt linked to the dollar. The new bonds were called *tesobonos*.

By December almost 30 billion dollars of these bonds were due within the next year, against reserves of about 10 billion (GAO 1996). The cover of equation (15) was far below one. On December 20 the government widened the band of the peso by about 15 percent, and two days later it let the currency float.

#### Which model fits?

Two models fit together. The third one gives the arithmetic. The current account improved by 5 percent of GDP in one year, with a much weaker currency and a recession. The game of Section K.14 gives the timing. Sachs, Tornell, and Velasco (1996b) argue that a panic became possible only in 1994. By then the government had used its reserves and had taken on short-term dollar debt.

The end of the crisis also fits the game. In early 1995 the United States and the International Monetary Fund led a package of up to 49 billion dollars (GAO 1996). It allowed Mexico to pay the short-term bonds, so the run lost its reason. Exports grew quickly as well, helped by the cheap peso and by the open border to the north. A country with more trade also needs a smaller fall in its currency, as equation (14) says. Argentina would soon need a much larger one.

## East Asia in 1997

The economies of East Asia had grown quickly for a long time. In 1996 all five countries of this section had a budget surplus in our data, and most investors were calm. There were warnings. Speculators attacked the baht of Thailand from 1996, and the International Monetary Fund had told its government that a crisis was likely (Fischer 1997).

The crisis began on July 2, 1997, when Thailand let the baht float. Other lenders looked at the neighbors of Thailand and saw similar debts. Within months the crisis had reached Indonesia, Malaysia, the Philippines, and South Korea.

### Fig. 18: Five economies in one crisis

**Goal.** Look for what the five countries shared, and for what they did not.

```python
case_figure("Thailand 1997")
```

**Sources.** The same as in Fig. 16.

**What to notice.**

- **Thailand.** A current account deficit of 8.0 percent of GDP in 1996 became a surplus of 12.5 percent in 1998.
- **South Korea.** The current account deficit before the crisis was only 3.9 percent of GDP. A small deficit did not protect the country.
- **Indonesia.** The rupiah lost 77 percent of its value between 1996 and 1998, and output fell by 13.1 percent in 1998.
- **The Philippines.** Its currency fell as much as that of Malaysia, but its output fell by only 0.5 percent.

**Your turn.** Rank the five countries by the fall in output in 1998, and then by short-term debt relative to reserves. Do the two rankings agree?

**Hint.**

Only in part. The three countries with debt above reserves are South Korea (213 percent), Indonesia (181), and Thailand (169). With gold they are the same three, with 212, 170, and 165 percent. Malaysia had only 47 percent and still lost 7.4 percent of output. The test finds the danger of a run, and a crisis can also arrive from a neighbor.

#### Which model fits?

The first model in its simple form does not fit, because there was no budget deficit for the central bank to pay. Thailand is a partial exception. Its central bank lent about 18 billion dollars to weak finance companies, and this is also domestic credit. It had also sold most of its reserves in advance, as we saw in Section J.2 (Federal Reserve Bank of San Francisco 1997).

The third and the fourth model fit well. Banks and firms had borrowed dollars for short periods and had used the money at home. When lenders did not renew, the currencies fell. The debts then grew in home money, and firms with full order books could not pay.

Fig. 15 describes the result. With large debts in foreign money, a fall in $E$ lowers output before exports can help. The current accounts of the region did turn into surpluses. Part of the change was the bad kind, because people without income buy fewer imports.

#### Panic or weakness?

Economists still disagree about the first cause. Radelet and Sachs (1998) see a panic. For them the economies had real weaknesses, above all short-term debts and fragile banks, but these were too small to explain so deep a crisis. Corsetti, Pesenti, and Roubini (1999) see weak banks and bad investments as the cause, which the panic then made worse.

Burnside, Eichenbaum, and Rebelo (2001) bring back the first model in a new form. The budgets were in surplus, but investors could expect that the governments would have to save the banks. The deficits of the future were already visible, and investors acted before they arrived. In the language of Section K.12, credit was going to grow, and the attack did not wait.

The three views lead to different advice. A panic calls for a lender of last resort. Weak banks call for supervision. Hidden promises call for honest accounts.

Many countries also bought their own insurance. The reserves of South Korea grew from 20 billion dollars in 1997 to 199 billion in 2004, with almost no gold. Insurance is not the only possible motive, because buying dollars also keeps the home currency cheap for exporters.

## Argentina from 1991 to 2002

Argentina entered the 1990s with a history of very high inflation. In April 1991 a law fixed the exchange rate to the dollar, and from 1992 one new peso was one dollar. The central bank had to hold reserves for the money that it issued. Bonds of its own government could count for up to a third (Section J.8). This **currency board** was one of the strongest promises that a country can make without giving up its money. It worked for ten years, and then it ended in a very deep recession.

### Fig. 19: Ten years of one to one

**Goal.** Follow the success and the collapse of a very strong peg.

```python
case_figure("Argentina 2001")
```

**Sources.** The same as in Fig. 16.

**What to notice.**

- For ten years the currency did not move at all. Output grew quickly until 1998, except in 1995, the year after the crisis of Mexico.
- From 1999 output fell for four years in a row. The fall of 2002 alone was 10.9 percent.
- The peso lost 70 percent of its value in 2002, and the current account went from −1.4 to +9.0 percent of GDP.
- Growth returned in 2003, at 9 percent.

**Your turn.** The current account deficit of Argentina in 2000 was only 3.2 percent of GDP. Why was the required depreciation so large?

**Hint.**

Look at equation (14) and not at the size of the deficit. Argentina traded little and paid much interest abroad, so its $\omega$ was low. Fig. 13 shows a required fall in the real exchange rate of 46 percent.

#### A closed economy with debts in dollars

Three numbers explain why this country was so fragile. Exports were only about 10 percent of GDP. About 90 percent of the public debt was in foreign currency. In the banks, about 60 percent of assets and liabilities were in dollars (IMF 2003). In our model this is a small $\bar{b}_e$ and a large $d$. By equation (17) the critical debt is then very low.

The peg made it worse. While one peso was one dollar by law, many borrowers did not see a risk in a dollar loan. After 1998 lending to the region dried up, and the dollar and the prices of exports moved against Argentina. In early 1999 Brazil, its largest trade partner, let its own currency fall. The law did not allow a devaluation, so all the adjustment had to come through output, as equation (13) says.

The public debt grew under the peg, from 38 percent of GDP in 1997 to 62 percent at the end of 2001 (IEO 2004). The reasons were deficits, interest, and falling output. A real depreciation would add much more. Calvo, Izquierdo, and Talvi (2003) start from a debt of 36.5 percent of GDP. If the relative price of traded goods rises by 50 percent, the debt becomes 50.8 percent of GDP, without a single new loan. Investors could do this sum before the peg ended.

The end came as a run. In 2001 people took their deposits out of the banks, reserves fell from 25 to 15 billion dollars, and in December the government limited withdrawals. In the same month it stopped its payments, and in January 2002 the currency board ended (IEO 2004).

#### Three explanations

- **A sudden stop in a closed economy.** Calvo, Izquierdo, and Talvi (2003) put the external shock first.
- **Weak budgets.** The Independent Evaluation Office of the IMF (IEO 2004) stresses that fiscal policy was not consistent with a currency board.
- **A fragile combination.** Perry and Servén (2003) find that the shocks of Argentina were not larger than those of its neighbors. For them the sudden stop made the crisis larger, but it was not the first cause. The crisis reflects how vulnerable its policies had made the country.

The explanations differ on the first cause, and they can be combined for the rest. The board removed the exchange rate as a cushion, and dollar debts removed it as a cure. The budget had no space to help. Perry and Servén add that other countries had some of these problems, and that Argentina had all of them at once.

## Bolivia from 2014 to 2026, an open case

**This section describes the situation on December 30, 2026.** The case is still moving. The figure can be updated with new data, and the text will need a new reading.

Bolivia fixed its exchange rate in 2011, at 6.96 bolivianos per dollar for buyers. At that time it exported natural gas at high prices. In 2012 its reserves were equal to 43 percent of its yearly output, or 51 percent with gold. By early 2023 almost no foreign money was left, and in June 2026 the peg ended.

The first model explains why this peg could not last. It does not explain when it ended, or how. The difference between the two questions is the main lesson of the case.

### Fig. 20: Reserves and the end of the peg

**Goal.** Forecast the end of a peg with the data of its first years, and compare it with what happened. We make the forecast twice, without and with gold.

```python
bolivia = crises[(crises["country"] == "Bolivia") & (crises["year"] >= 2011)].copy()
rate = pd.read_csv(DATA_URL + "bolivia_rate.csv", parse_dates=["date"])    # official rate, monthly average

early = bolivia[bolivia["year"].between(2014, 2019)]                       # only the data known at the end of 2019
lines = {}
for column, name in [("reserves_bn", "without gold"), ("with_gold_bn", "with gold")]:
    slope, start = np.polyfit(early["year"], early[column], 1)             # a straight line through them
    lines[name] = slope, start
    print(f"Reserves {name} fell by {-slope:.1f} billion dollars a year from 2014 to 2019")
    # The data are measured on December 31, so the value of 2019 belongs to the date 2020.0: add one year
    print(f"  the line reaches zero in {-start / slope + 1:.1f}")
peg = rate.loc[rate["date"] == "2026-05-01", "E"].iloc[0]                  # the last month of the peg
print(f"The boliviano lost {1 - rate['E'].iloc[-1] / peg:.0%} of its value by {rate['date'].iloc[-1]:%B %Y}")
```

```python
fig = make_subplots(rows=2, cols=1, vertical_spacing=0.14, row_heights=[0.6, 0.4], shared_xaxes=False,
                    subplot_titles=("Reserves, billions of dollars (yellow: gold)", "One boliviano, in U.S. cents"))
fig.add_bar(x=bolivia["year"], y=bolivia["reserves_bn"], marker_color=TEAL, name="without gold", row=1, col=1)
gold = bolivia["with_gold_bn"] - bolivia["reserves_bn"]
fig.add_bar(x=bolivia["year"], y=gold, marker_color=GOLD, name="gold", row=1, col=1)
for name, dash in [("without gold", "dash"), ("with gold", "dot")]:
    slope, start = lines[name]
    years = np.array([2014, -start / slope])
    fig.add_scatter(x=years, y=start + slope * years, mode="lines", name=f"line {name}",
                    line=dict(color="black", dash=dash, width=2), row=1, col=1)
fig.add_scatter(x=rate["date"], y=100 * rate["E"], mode="lines", line=dict(color=BLUE, width=3), row=2, col=1)
fig.add_annotation(x=2019.6, y=10.5, text="lines fitted<br>to 2014-2019:<br>dashed without gold,<br>dotted with gold",
                   showarrow=False, xanchor="left", align="left", row=1, col=1)
fig.update_annotations(font_size=13)
fig.update_yaxes(range=[0, 16])
fig.update_xaxes(range=[2010, 2027], nticks=5)
fig.update_xaxes(range=["2010-01-01", "2027-01-01"], row=2, col=1)
fig.update_layout(showlegend=False, barmode="stack", height=640, title_y=0.93, margin=dict(t=125, r=25),
                  title="The reserves announced the shortage<br>of dollars, but not the date of the float")
fig
```

**Sources.** Data: World Bank (reserves [without gold](https://data.worldbank.org/indicator/FI.RES.XGLD.CD) and [with gold](https://data.worldbank.org/indicator/FI.RES.TOTL.CD), to 2025; the gold of 2025 is from the Central Bank of Bolivia 2026b); International Monetary Fund, Exchange Rates dataset (official rate, monthly average, to October 2026). Before June 2026 the file has the middle of the buying and selling rates, 6.91. Prepared files: [`data/appK/crises.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appK/crises.csv) and [`data/appK/bolivia_rate.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appK/bolivia_rate.csv).

**What to notice.**

- **Without gold,** reserves fell from 13.5 billion dollars in 2014 to 0.1 billion in 2024. At the end of 2025 they were 0.6 billion, 96 percent less than in 2014. The dashed line reaches zero late in 2022. (In the figure it ends just before the bar of 2022, because each bar shows the last day of its year.)
- **With gold,** reserves fell from 15.1 billion in 2014 to 1.8 billion in 2023. Then they rose to 3.7 billion in 2025, 75 percent less than in 2014. The dotted line reaches zero early in 2024, more than a year after the other.
- Early in 2023 the central bank stopped selling dollars to everybody. The line without gold was right about this shortage, and the line with gold was late. People ask the bank for dollars and not for gold.
- The official rate hardly moved until June 2026, more than three years later. Both lines were wrong about the end of the peg. By October 2026 the boliviano had lost 42 percent of its value.

The gold was not useless. A law of May 2023 allowed the central bank to change it into foreign money. By August the bank had turned 17 tonnes into 1.1 billion dollars (Central Bank of Bolivia 2023). The same law asks the bank to keep at least 22 tonnes (Bolivia 2023), and at the end of 2025 it had 22.3. The value of this gold rose with its price, but almost none of it could pay for imports. This is why the two measures tell such different stories.

**Your turn.** Repeat the forecast with the data of 2014 to 2017 only. How much does the date change, and what does this say about simple forecasts?

**Hint.**

Change the years in `between(2014, 2017)`. The line without gold is a little steeper, and it reaches zero in the first half of 2022. The line with gold does so in the first half of 2023. A straight line shows the direction with more certainty than the date. It also assumes that nothing changes, and nobody could know in 2019 that gas income and loans would not return.

#### What the first model explains

**The income that disappeared.** The first years of the drain came from gas and not from credit. Gas had paid for the imports and for the budget, and production fell by 54 percent between 2014 and 2025. The revenue of the state from hydrocarbons fell from 12.1 to 2.8 percent of GDP between 2014 and 2024 (Hausmann and others 2026, pp. 5–6). Spending did not fall as much, as if the loss were temporary.

**The budget.** The government had a deficit in every year from 2014 to 2025. It was about 6 percent of GDP from 2015 to 2019, and 11.6 percent in 2025 in our data. Other sources give between 11.4 and 12.2 percent.

**The credit.** The central bank paid a growing part of it, as in assumption 1 of the first model. In billions of bolivianos, its net credit to the public sector was 3 in 2017, 27 in 2019, and 131 in May 2025 (Visión 360 2025). From 2019 this is a growth rate $g_{DC}$ of almost 30 percent a year. No peg can live with it.

#### What the first model misses

In the model the peg ends when the reserves can no longer pay for the last attack. In Bolivia the official rate lasted three more years. How is this possible?

The answer is that the promise changed without an announcement. From early 2023 the central bank could no longer sell dollars to everybody at the official rate. People waited in lines for dollars (NPR 2023), and a **parallel market** grew. The peg was still in the law, and for most people it had already ended.

The parallel rate plays the role of the shadow rate of equation (10). At its peak, in June 2025, a dollar cost 136 percent more than the official price (Hausmann and others 2026, p. 5). In terms of $E$, the boliviano was worth 58 percent less on the street than in the law.

Prices also moved before the official rate, in contrast to the model. They rose by 20 percent in 2025, when many shops already used the parallel rate. A shop that must buy its goods with dollars from the street cannot sell them at the price of the law.

#### How the peg ended

The end was a decision and not an attack, which is closer to the second model. A new government took office in November 2025. In December it more than doubled the prices of fuel, and the central bank stopped its new credit to the government (International Monetary Fund 2026). The gap between the two rates fell to about 35 percent by March 2026.

On June 29, 2026, Bolivia gave up the fixed rate and let the rate move every day. The first official price of the dollar was 9.73 bolivianos, against 6.96 before. It was 11.89 on July 30 (Central Bank of Bolivia 2026a). It reached 12.26 in September and was near 11.7 at the end of December (El Deber 2026).

In October the International Monetary Fund approved a program of about 1.9 billion dollars, and two payments arrived before the end of the year. On December 21 total reserves were 4.1 billion dollars, of which 1.2 billion were in foreign currency (El Deber 2026). One year earlier the foreign currency had been less than half of that.

**[In words: a shop with an empty shelf]**

A shop announces that bread costs one coin, and the shelf is empty. Is the price of bread one coin? For the few who arrive early it is. For the others the price is what they pay to a neighbor who still has bread. A fixed exchange rate without reserves is a price tag on an empty shelf.

#### What is still unknown

Four questions are open at the end of 2026. The model tells us what to look for, but it does not contain the answers. An honest reader should say so.

- **Is the budget repaired?** Not yet. New credit from the central bank has stopped, and this is the most important step for equation (9). The deficit was still expected to be about 9 percent of GDP in 2026 (International Monetary Fund 2026).
- **How far will prices follow?** If prices rise as much as the dollar did, the real depreciation disappears and trade does not improve. In the twelve months to November 2026 prices rose by 8 percent (El Día 2026), much less than the dollar. Part of the rise had come before.
- **How large are the debts in dollars?** For banks the news is good. At the end of 2025 only 0.4 percent of bank loans were in foreign currency (ASFI 2026, p. 9), against about 60 percent in Argentina. The government is different. It owed about 22 percent of GDP abroad at the old exchange rate. A fall of 42 percent in $E$ alone lifts this to $22/0.58 = 38$ percent.
- **Will the float last?** The central bank says that it will continue in 2027 (El Deber 2026). The country exports a few goods with volatile prices, and it also remembers a hyperinflation. The table of Section J.9 shows that these two facts point in opposite directions.

**[Check your understanding]**

**1.** A newspaper writes that the end of the peg in June 2026 caused the crisis of Bolivia. Do you agree?

**Answer.**

No. The end of the peg was a late step. The causes are in the years before: less income from gas, a deficit paid by the central bank, and falling reserves. For most people the price of the dollar had already risen in the parallel market.

**2.** Why did reserves fall slowly for years, and why was there no attack as in Fig. 10?

**Answer.**

Until 2022 the fall looks like the slow drain of Fig. 10, with or without gold. At first gas brought in less foreign money, and later the credit of the central bank pushed reserves out. Dollars were still sold at the official rate. Early in 2023, when an attack would have taken the rest, the central bank limited its sales. Controls replaced the sudden loss with a long scarcity. The cost did not disappear: people paid it in waiting lines and in the parallel price.

## What do crises teach?

We have four models and many cases. This section puts them side by side. The aim is a method that you can use when the next crisis is in the news and nobody has written its history yet.

### One table for ten crises

The cell below computes the warning signs for each case in the year before the crisis, and what happened afterward. The columns come from the panels and the last corner of the figures of the cases. Empty cells are values that our sources do not have.

```python
rows = []
for case, (country, first, last, crisis) in CASES.items():
    d = crises[crises["country"] == country].set_index("year")
    before = d.loc[crisis - 1]
    debt = short_debt[(short_debt["iso3"] == before["iso3"]) & (short_debt["year"] == crisis - 1)]
    rows.append({
        "case": case,
        "current account": before["ca_gdp"],                               # percent of GDP
        "budget": before["balance_gdp"],                                   # percent of GDP
        "short debt / reserves": debt["debt_to_reserves"].max(),           # percent, without gold; empty when unknown
        "the same, with gold": debt["debt_to_with_gold"].max(),
        "worst growth": d["growth"].reindex([crisis, crisis + 1]).min(),   # the crisis year or the next one
        # Percent, from the average of the year before the crisis to that of the year after it
        "fall in E": 100 * (1 - before["per_usd"] / d["per_usd"].reindex([crisis + 1]).max()),
    })
signs = pd.DataFrame(rows).set_index("case").round(1)
signs
```

Read the columns from top to bottom. No single sign appears in every row. The current account deficit was large in Chile and Thailand and small in Bolivia. The budget had a deficit in Mexico, Argentina, and Bolivia, and a surplus in Chile and in East Asia.

Short-term debt above reserves comes closest to a common sign, and even this one misses Malaysia and the Philippines. We have no number for Chile. Bolivia is a special case. Its ratio is 131 percent without gold and only 20 percent with gold. The first number is high because the foreign money is almost gone, and not because the debt is large. In the other cases with data the two columns tell the same story, because both numbers are on the same side of 100 percent.

Two warnings are necessary. The debts of East Asia count only loans of foreign banks, and the debts of the other countries count all short-term foreign debt. Do not compare the two groups by size. And all ten rows are crises. To know whether a sign is useful, we would also need countries that showed it and had no crisis. This table cannot tell us how often a sign gives a false alarm.

The last two columns are not a simple function of the others. The Philippines and Malaysia lost the same share of the value of their currencies, and their recessions were very different. The fall in $E$ is nominal and compares yearly averages, so the largest fall within a year was deeper. For Bolivia the yearly data end in 2025, before the fall of 42 percent that Fig. 20 shows.

### Fig. 21: Ten crises in one figure

**Goal.** Practice the diagnosis. Choose a case, cover the title, and say which model fits before you read the table below.

```python
case_figure("Bolivia 2026")
```

**Sources.** The same as in Fig. 16. The exchange rate of Bolivia ends in 2025 in this file, so its line is still flat.

**What to notice.**

- Many reserve panels look calm until the year of the crisis. Bolivia is the exception, with a staircase that goes down from 2014. The green steps end in 2024. With the yellow part the lowest step is 2023, because the price of gold rose after that.
- Many growth panels look healthy until the year of the crisis. Growth is a poor warning sign.
- The current account improves afterward in every case that we can follow. In most of these cases lenders left, whatever started the crisis.

**Your turn.** Choose one case and write three sentences: the weak part before the crisis, the event that started it, and the model that fits best.

**Hint.**

For Thailand, for example: banks and firms had short-term debts in dollars above the reserves of the country. Lenders stopped renewing them in 1997, after the central bank had promised most of its reserves. The third model explains the stop, and the fourth explains why output fell by 7.6 percent.

### The diagnosis

A diagnosis needs a rule, or two readers will never agree. We call a crisis the **main** one if the case would hardly have happened without it, and if a number supports this reading. The last column names the crises that made the case worse or decided its date. The numbers are those of Section K.11: **1** reserves run out, **2** defend or quit, **3** lending stops, **4** debts in foreign money.

| Case | Main | The number behind it | Also |
|----|:--:|----------|:--:|
| Mexico 1982 | 3 | net borrowing fell from 23.6 to 1.0 billion dollars in one year | 1, 4 |
| Chile 1982 | 3, 4 | a current account deficit of 13 percent of GDP with a budget surplus | |
| United Kingdom 1992 | 2 | output fell by 1.4 percent in 1991 and was flat in 1992 | |
| Mexico 1994 | 3 | short-term debt of 144 percent of reserves (143 with gold) | 1, 2 |
| East Asia 1997 | 3, 4 | short-term bank debt of 169 to 213 percent of reserves in three of the five (165 to 212 with gold) | 1, in Thailand |
| Argentina 2001 | 3, 4 | 90 percent of the public debt in foreign currency | 1, 2 |
| Bolivia 2026 | 1 | reserves fell by 96 percent without gold, and by 75 percent with gold | 2, 4 for the government |

The table is a judgment and not a measurement. You may disagree with some cells, and the literature does too. Its purpose is to make the disagreement precise. Instead of saying that a crisis was "complex", you can say which cell you would change and which number would convince you.

#### What governments can do

Each model comes with its own prevention. The list is short, and none of the items is free. A country does not need all of them with the same urgency, which is another reason to begin with the diagnosis.

1. **Against the first crisis: keep the central bank out of the budget.** With a fixed rate this is the basic protection. Large credit to weak banks has the same effect. A peg does not create discipline by itself, as Argentina and Bolivia showed.
2. **Against the second: do not defend a rate that the economy cannot bear.** A peg that is adjusted early, before a recession, is harder to attack. So is one in a country with low unemployment and a trusted government.
3. **Against the third: hold reserves above short-term debt, and borrow for long periods.** Equation (15) gives the target, and it is safer to meet it without counting gold. The cost is the interest that the country loses, because reserves earn less than the debt costs.
4. **Against the fourth: borrow in home money.** This makes $d$ small. It needs investors who trust the currency, which takes years. An exchange rate that moves a little every year also helps, because it teaches firms that a loan in foreign money has a risk.
5. **Against the last two: supervise banks in good times.** A lending boom under a peg looks like success. The table in Section K.9 told us what it is.

#### What governments can do after the crisis has started

Here the models disagree with each other, and this is why advice in a crisis is so difficult. A higher interest rate defends the currency in the second model, but it deepens the recession that ends the peg. In the fourth model a rate that is high enough stops the circle of fear, and a lower one only adds pain. How high it must be depends on the shock.

A cut in public spending is right if the budget caused the crisis. It is harmful if lending has stopped in a country with healthy accounts, because output is already falling. The first task is therefore the diagnosis. The same policy helps in one crisis and does harm in another.

Controls on capital flows are the most debated tool. In our model they lower $\bar{b}_k$ and give the central bank some power over its interest rate. They also protect bad policies, as the long scarcity of dollars in Bolivia shows. They buy time, and the question is always what the time is used for.

#### Where economists disagree

| Question | One view | Another view |
|----|------|------|
| Are crises self-fulfilling? | yes, in a fragile zone (Obstfeld 1996) | not if the end of the peg is certain (Krugman 1996) |
| Panic or weakness in East Asia? | a panic, much deeper than the weaknesses justified (Radelet and Sachs 1998) | weak banks and policies (Corsetti, Pesenti, and Roubini 1999) |
| What broke Argentina? | a sudden stop with dollar debts (Calvo, Izquierdo, and Talvi 2003) | weak policies, which the stop made worse (Perry and Servén 2003; IEO 2004) |
| Do debts in foreign money end the case for a float? | no, a float still absorbs shocks better (Céspedes, Chang, and Velasco 2004) | a crash often lowers output, so such debts are a reason to act early (Frankel 2005) |

A disagreement among experts is not a reason to give up. In the last two rows both sides mostly agree on the mechanisms and differ on their size, and a size can be measured. In the first two rows they differ on the cause itself, and the same data can fit both stories. It is useful to know which kind of disagreement you are reading about.

**[Takeaway]**

There is no single cause of crises, and no single cure. First ask what broke: the reserves, the will, the lending, or the balance sheets. Then choose the policy.

## Go further

- **The textbook behind both appendices.** De Gregorio (2007) builds the closed economy in chapter 19 and the open economy in chapter 20. He adds imperfect capital mobility, the dynamics of overshooting, and the choice of a regime. The book is in Spanish and free on [the site of its author](https://docs.degregorio.cl/pdf/Macroeconomia.pdf).
- **The four models in their own words.** Krugman (1979), Obstfeld (1996), Calvo (1998), and Krugman (1999) are short and readable. Read the introduction of each and compare how they describe the same event.
- **History of Latin America.** Kehoe and Nicolini (2022) study the monetary and fiscal history of eleven countries since 1960 with one method.
- **Modern models.** [Chapter 15](https://quarcs-lab.github.io/macro102-site/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.html) shows how economists now build models from the decisions of households. Chari, Kehoe, and McGrattan (2005) apply that method to a sudden stop.

### Common errors and how to fix them

| Error or symptom | What it usually means | What to do |
|----|------|------|
| The sign of $e$ looks wrong | $E$ is the price of home money | a depreciation is a negative $e$ in both appendices |
| `TypeError: missing 1 required positional argument: 'regime'` | the function does not know which regime you want | write the regime first: `mundell_fleming("fixed", demand=4)` |
| `ValueError: regime must be "fixed" or "flexible"` | the name of the regime has a typing error | use small letters and the exact words |
| A result with `mobility=0` is very large | with closed borders all of the gap falls on one variable | check that the shock is in percent of output, not in dollars |
| `outcomes` returns one row and you expected three | the debt is below the cliff, the bank rate is high, or the shock is large | raise `debt`, lower `rate`, or use a shock of 6 percent or less |
| A rise in the foreign rate increases output | money is fixed and nobody owes foreign money | read the end of Section K.9, and use the model of Section K.15 |
| The attack date is 0 | reserves are too small on the first day | lower `credit_growth` or `credit` |

## Practice problems

These six problems use the models and the data of the appendix. Try each one before you open the hint and the solution. The widgets run in Colab, through the badge at the top.

**Problem 1 (Basic): A tax increase in two regimes.** The government of Islandia raises taxes, and demand falls by 3 percent of output. Capital is perfectly mobile and people expect the present exchange rate to last. (a) Compute output, the interest rate, the exchange rate, and money with a fixed rate. (b) Repeat with a flexible rate and fixed money. (c) Who loses in each case?

**Hint.**

Use equation (5) for (a) and equation (6) for (b). Then find $e$ from equation (1). For (c), look at net exports.

```python
# Your answer here
```

**Solution.**

(a) Output falls by $3/1.25 = 2.4$ percent. The interest rate and $E$ do not change, and money falls by 2.4 percent because people need less of it. (b) Output does not change, because money did not change. The currency falls until exports replace the lost demand: $-3 - e/3 = 0$, so $e = -9$ percent.

(c) With a fixed rate, everybody who works for the home market loses. With a flexible rate, exporters gain what the others lose, and imported goods become more expensive.

```python
table = pd.DataFrame({r: mundell_fleming(r, demand=-3) for r in ("fixed", "flexible")})
print(table.round(1) + 0.0)
```

**Problem 2 (Intermediate): Where the two regimes agree.** In Fig. 7 the two lines for the tax cut cross at a mobility of 0.5. (a) Find the exact value with the function. (b) What happens to the exchange rate of the flexible regime at this point? (c) Show that the crossing is at $\bar{b}_k = \bar{b}_y\,\bar{\psi}$ and explain why.

**Hint.**

If the two regimes give the same output, then the exchange rate of the flexible regime did not move. Compare the slopes of the curves of the money market and of external balance.

```python
# Your answer here
```

**Solution.**

(a) and (b) At a mobility of 0.5, output rises by 2.29 percent in both regimes, and $e = 0$ in the flexible one. (c) The money market curve has slope $1/\bar{\psi}$ and the external balance curve has slope $\bar{b}_y/\bar{b}_k$. If the slopes are equal, the boom raises the interest rate by exactly the amount that attracts the money for the extra imports.

There is no pressure on the currency, so the regime does not matter. The condition $1/\bar{\psi} = \bar{b}_y/\bar{b}_k$ gives $\bar{b}_k = \bar{b}_y\bar{\psi} = 0.25 \times 2 = 0.5$. With more mobility the boom attracts too much money and the currency gains value.

```python
for b_k in (0.4, 0.5, 0.6):
    fixed = mundell_fleming("fixed", demand=4, mobility=b_k)["output"]
    flexible = mundell_fleming("flexible", demand=4, mobility=b_k)
    print(b_k, round(fixed, 2), round(flexible["output"], 2), round(flexible["E"], 2))
```

**Problem 3 (Intermediate): Buying time.** A central bank has domestic credit of 40 and money of 100, with $\bar{\psi} = 2$. (a) Compute the date of the attack for credit growth of 10, 15, and 25 percent. (b) At 15 percent, how large must the reserves be to delay the attack by two years? (c) Compare this with a cut in credit growth that gives the same two years. What does each one change?

**Hint.**

Use `attack_date`. For (b), solve equation (9) for $DC_0$ with $T$ larger by 2. For (c), solve it for $g_{DC}$.

```python
# Your answer here
```

**Solution.**

(a) 7.2, 4.1, and 1.7 years. (b) The new date is 6.1, so $\ln(100/DC_0) = 0.15 \times 8.1 = 1.216$ and $DC_0 = 29.6$. Reserves must rise from 60 to 70.4. (c) With credit of 40, $g_{DC} = \ln(2.5)/8.1 = 11.3$ percent.

The loan is 10 percent of money, it must be paid back with interest, and the attack still comes. It works only if the deficit shrinks together with credit, as Section K.12 explained. The cut in credit growth is 3.7 points a year. It reduces the cause, and it also lowers inflation after the float.

```python
for growth in (0.10, 0.15, 0.25):
    print(growth, round(attack_date(growth)[0], 1))
target = attack_date(0.15)[0] + 2
print(round(100 * np.exp(-0.15 * (target + 2)), 1), round(np.log(2.5) / (target + 2), 3))
```

**Problem 4 (Intermediate): A forecast for Bolivia.** Use the table `bolivia`. (a) Fit a line to the reserves of 2014 to 2018 and find the year in which it reaches zero. Do it without gold and with gold. (b) The peg lasted until June 2026. Give two reasons that the lines cannot see. (c) In which years between 2015 and 2025 did each measure rise? Does one good year change the diagnosis?

**Hint.**

Copy the cell of Fig. 20 and change the years. Remember to add one year, because the data are measured on December 31. For (c), compute `bolivia["reserves_bn"].diff()`, and repeat it with `with_gold_bn`.

```python
# Your answer here
```

**Solution.**

(a) Without gold the line reaches zero in the first half of 2023, and with gold in the middle of 2024. (b) The central bank stopped selling dollars to everybody at the official rate, so the last reserves were rationed and not attacked. A parallel market also took over part of the trade, and it did not need reserves.

(c) Without gold they rose only in 2025, by 0.5 billion dollars. With gold they rose in 2017, 2024, and 2025, the last time by 1.7 billion. Most of these gains come from a higher price of gold and not from more dollars. One year is not enough to judge. The first model looks at the growth of credit and not at one year of reserves. As long as the central bank pays for the budget, a loan or a good harvest moves the date and not the end. If the credit stops, as in 2026, the diagnosis changes.

```python
part = bolivia[bolivia["year"].between(2014, 2018)]
for column in ["reserves_bn", "with_gold_bn"]:
    slope, start = np.polyfit(part["year"], part[column], 1)
    print(column, round(-start / slope + 1, 1))
print(bolivia.set_index("year")[["reserves_bn", "with_gold_bn"]].diff().round(2))
```

**Problem 5 (Intermediate): Your own sudden stop.** (a) Use `required_fall` for a country with $\omega = 0.9$ and for one with $\omega = 0.5$. (b) Convert both results into a rise in the price of foreign money. (c) Calvo, Izquierdo, and Talvi use a strength of 0.4. How do the results change with 0.8, and what kind of economy has a higher strength?

**Hint.**

If $E$ falls by a share $v$, the price of foreign money rises by $v/(1-v)$, as in Appendix J. Compare the answer of (b) with $x$ in equation (14).

```python
# Your answer here
```

**Solution.**

(a) The real exchange rate must fall by 20 percent and by 55.6 percent. (b) The relative price of foreign goods rises by 25 percent and by 125 percent, which is exactly $x$. (c) With a strength of 0.8, the falls are 11.1 and 38.5 percent.

A high strength means that people can easily replace traded goods with home goods when the relative price changes. It is higher when a country makes many different products, and when people have more time to change their habits.

```python
for omega in (0.9, 0.5):
    fall = required_fall(omega)
    print(omega, round(fall, 1), round(100 * fall / (100 - fall), 1), round(required_fall(omega, 0.8), 1))
```

**Problem 6 (Challenge): To raise or not to raise.** A shock lowers $E$ by 20 percent. You advise the central bank of two countries. Country A has debts in foreign money of 20 percent of GDP, and country B has 60 percent. (a) For each country, compute output in the worst outcome for a bank rate of 0, 2, 4, and 8 points. (b) Which rate would you choose in each country? (c) Your model has no banks. Name one reason why a rate of 8 points could be worse than the model says.

**Hint.**

Use a loop over `rate` and `outcomes(20, debt, rate).iloc[-1]`. The best rate is the one with the highest output, but look also at the exchange rate that comes with it.

```python
# Your answer here
```

**Solution.**

(a) Country A: +2.4, +0.5, −2.0, and −7.0. Country B: −10.5, −11.5, −12.6, and −6.0. (b) Country A should not raise its rate, because its exports pay for the losses and a higher rate only destroys demand.

In country B small increases make things worse, since they are not enough to stop the circle. Only a very strong defense helps. The choice is between two bad results, −6.0 and −10.5, and in this model both are certain. This is why the time to act is before the crisis.

(c) A rate of 8 points can break firms and banks that have debts in home money. The loss would then come through a door that the model does not have. A bank rescue also costs public money, and then the first model starts again.

```python
for debt in (0.2, 0.6):
    print(debt, [float(outcomes(20, debt, rate).iloc[-1]["output"]) for rate in (0, 2, 4, 8)])
```

## Concluding remarks

- Two markets decide output and the interest rate, equations (1) and (2). External balance, equation (3), adds the rest of the world.
- With free capital, equation (4) fixes the interest rate. A **fixed exchange rate** then gives power to fiscal policy, equation (5), and a **flexible rate** gives it to monetary policy, equation (6).
- The best regime depends on the shock. A flexible rate with an active central bank protects output best, as long as debts in foreign money are small.
- Exchange rates **overshoot** because prices are slow, equation (8).
- A peg can end in four ways. **Reserves run out** at a date that equation (9) gives. The government **quits** when the defense costs too much, equation (11). **Lending stops**, and the currency or output must close the gap, equation (12). **Debts in foreign money** turn a depreciation into a recession, equations (17) and (18).
- Real cases mix the four. In **East Asia** and **Argentina** lending stopped and dollar debts did the damage. In **Bolivia** the reserves first replaced the lost income from gas. Then the money printed for the budget pushed them out, until almost no foreign money was left. Its gold bought some time and not a solution.
- A good diagnosis names the part that broke, shows the number that proves it, and says what is still unknown.

### References

- Agénor, P.-R., Bhandari, J. S., and Flood, R. P. (1992). Speculative Attacks and Models of Balance of Payments Crises. *IMF Staff Papers* 39(2), 357–394. [NBER w3919](https://www.nber.org/papers/w3919).
- Aghion, P., Bacchetta, P., and Banerjee, A. (2000). A Simple Model of Monetary Policy and Currency Crises. *European Economic Review* 44(4–6), 728–738. [doi:10.1016/S0014-2921(99)00053-7](https://doi.org/10.1016/S0014-2921(99)00053-7).
- Almeida, V., Esquivel, C., Kehoe, T. J., and Nicolini, J. P. (2018). Did the 1980s in Latin America Need to Be a Lost Decade? Unpublished draft, Society for Economic Dynamics, [Meeting Paper 829](https://red-files-public.s3.amazonaws.com/meetpapers/2018/paper_829.pdf).
- Almeida, V., Esquivel, C., Kehoe, T. J., and Nicolini, J. P. (2026). Default and Interest Rate Shocks: Renegotiation Matters. *American Economic Review* 116(12), 4603–4634. [doi:10.1257/aer.20241072](https://doi.org/10.1257/aer.20241072).
- ASFI (2026). [Evaluación del Sistema Financiero a Diciembre de 2025](https://asfi.gob.bo/sites/default/files/2026-02/Evaluaci%C3%B3n%20del%20Sistema%20Financiero%20a%20Diciembre%20de%202025.pdf). Autoridad de Supervisión del Sistema Financiero, Bolivia (in Spanish).
- Bank of England (1992). Operation of Monetary Policy. *Quarterly Bulletin*, 1992 Q4.
- Bolivia (2023). [Law 1503 of May 5, 2023](https://www.lexivox.org/norms/BO-L-N1503.xhtml), on the purchase of gold and the use of gold reserves (in Spanish).
- Boughton, J. M. (2001). *Silent Revolution: The International Monetary Fund, 1979–1989*, [chapter 7](https://imf.org/external/pubs/Ft/history/2001/ch07.pdf). International Monetary Fund.
- Boughton, J. M. (2003). On the Origins of the Fleming-Mundell Model. *IMF Staff Papers* 50(1), 1–9. [Working paper version](https://doi.org/10.5089/9781451852998.001).
- Burnside, C., Eichenbaum, M., and Rebelo, S. (2001). Prospective Deficits and the Asian Currency Crisis. *Journal of Political Economy* 109(6), 1155–1197. [doi:10.1086/323271](https://doi.org/10.1086/323271).
- Calvo, G. A. (1998). Capital Flows and Capital-Market Crises: The Simple Economics of Sudden Stops. *Journal of Applied Economics* 1(1), 35–54. [doi:10.1080/15140326.1998.12040516](https://doi.org/10.1080/15140326.1998.12040516).
- Calvo, G. A., Izquierdo, A., and Talvi, E. (2003). Sudden Stops, the Real Exchange Rate, and Fiscal Sustainability: Argentina's Lessons. NBER Working Paper 9828. [doi:10.3386/w9828](https://doi.org/10.3386/w9828).
- Central Bank of Bolivia (2023). [Report on operations with gold reserves, May to August 2023](https://www.bcb.gob.bo/webdocs/rendimiento_ingresion_inversion/INFORME%20ORO%20may-ago%2023.pdf) (in Spanish).
- Central Bank of Bolivia (2026a). [Press conference of July 30, 2026](https://www.bcb.gob.bo/webdocs/conf-prensa/archivos/PP%20CONFERENCIA%2030%20JULIO.pdf) (in Spanish).
- Central Bank of Bolivia (2026b). [Press release 5 of 2026, on international reserves](https://www.bcb.gob.bo/webdocs/11_comunicados/5feb26%20CP%205%20RI%20%282%29.pdf) (in Spanish).
- Céspedes, L. F., Chang, R., and Velasco, A. (2003). IS-LM-BP in the Pampas. *IMF Staff Papers* 50 (Special Issue), 143–156. [doi:10.2307/4149919](https://doi.org/10.2307/4149919).
- Céspedes, L. F., Chang, R., and Velasco, A. (2004). Balance Sheets and Exchange Rate Policy. *American Economic Review* 94(4), 1183–1193. [doi:10.1257/0002828042002589](https://doi.org/10.1257/0002828042002589).
- Chang, R., and Velasco, A. (2001). A Model of Financial Crises in Emerging Markets. *Quarterly Journal of Economics* 116(2), 489–517. [doi:10.1162/00335530151144087](https://doi.org/10.1162/00335530151144087).
- Chari, V. V., Kehoe, P. J., and McGrattan, E. R. (2005). Sudden Stops and Output Drops. *American Economic Review* 95(2), 381–387. [doi:10.1257/000282805774670013](https://doi.org/10.1257/000282805774670013).
- Corsetti, G., Pesenti, P., and Roubini, N. (1998). [What Caused the Asian Currency and Financial Crisis?](https://ideas.repec.org/p/bdi/wptemi/td_343_98.html) Bank of Italy, Temi di discussione 343.
- Corsetti, G., Pesenti, P., and Roubini, N. (1999). What Caused the Asian Currency and Financial Crisis? *Japan and the World Economy* 11(3), 305–373. [doi:10.1016/S0922-1425(99)00019-5](https://doi.org/10.1016/S0922-1425(99)00019-5).
- De Gregorio, J. (2007). [*Macroeconomía: Teoría y políticas*](https://docs.degregorio.cl/pdf/Macroeconomia.pdf). Pearson Educación.
- Diamond, D. W., and Dybvig, P. H. (1983). Bank Runs, Deposit Insurance, and Liquidity. *Journal of Political Economy* 91(3), 401–419. [doi:10.1086/261155](https://doi.org/10.1086/261155).
- Dornbusch, R. (1976). Expectations and Exchange Rate Dynamics. *Journal of Political Economy* 84(6), 1161–1176. [doi:10.1086/260506](https://doi.org/10.1086/260506).
- El Deber (2026). [De los máximos de septiembre a la caída de diciembre: así se movió el dólar en 2026](https://eldeber.com.bo/economia/maximos-septiembre-caida-diciembre-asi-movio-dolar-2026_1798412183), December 27, 2026 (in Spanish).
- El Día (2026). [Bolivia registra inflación de 1,10 % en noviembre y la acumulada en 2026 llega a 7,20 %](https://www.eldia.com.bo/2026-12-03/economia/bolivia-registra-inflacion-de-110-en-noviembre-y-la-acumulada-en-2026-llega-a-720-.html), December 3, 2026 (in Spanish).
- Federal Reserve Bank of San Francisco (1997). [Lessons from Thailand](https://www.frbsf.org/research-and-insights/publications/economic-letter/1997/11/lessons-from-thailand/), by R. Moreno. *Economic Letter* 97-33.
- Fischer, S. (1997). [Speech of October 14, 1997](https://www.imf.org/external/np/speeches/1997/101497.htm). International Monetary Fund.
- Fleming, J. M. (1962). Domestic Financial Policies under Fixed and under Floating Exchange Rates. *IMF Staff Papers* 9(3), 369–380. [doi:10.2307/3866091](https://doi.org/10.2307/3866091).
- Flood, R. P., and Garber, P. M. (1984). Collapsing Exchange-Rate Regimes: Some Linear Examples. *Journal of International Economics* 17(1–2), 1–13. [doi:10.1016/0022-1996(84)90002-3](https://doi.org/10.1016/0022-1996(84)90002-3).
- Frankel, J. A. (2005). Mundell-Fleming Lecture: Contractionary Currency Crashes in Developing Countries. *IMF Staff Papers* 52(2), 149–192. [NBER w11508](https://www.nber.org/papers/w11508).
- GAO (1996). [Mexico's Financial Crisis: Origins, Awareness, Assistance, and Initial Efforts to Recover](https://www.govinfo.gov/content/pkg/GAOREPORTS-GGD-96-56/html/GAOREPORTS-GGD-96-56.htm), GGD-96-56. U.S. General Accounting Office.
- Hausmann, R., Venturi, L., Brenot, C., Abad, A., Arcay, G., Freeman, T., García, F., Lamby, L., and Shah, T. (2026). [Bolivia's Economic Pivot: Main Findings and Reform Priorities](https://growthlab.hks.harvard.edu/wp-content/uploads/2026/05/2026-04-glwp-260-bolivia-economic-pivot-summary-english.pdf). Growth Lab Working Paper 260, Harvard Kennedy School.
- Hicks, J. R. (1937). Mr. Keynes and the "Classics": A Suggested Interpretation. *Econometrica* 5(2), 147–159. [jstor.org/stable/1907242](https://www.jstor.org/stable/1907242).
- IEO (2004). *The IMF and Argentina, 1991–2001*. Independent Evaluation Office, International Monetary Fund. [doi:10.5089/9781589063808.017](https://doi.org/10.5089/9781589063808.017).
- IMF (2003). [Lessons from the Crisis in Argentina](https://www.imf.org/external/np/pdr/lessons/100803.pdf). International Monetary Fund.
- International Monetary Fund (2026). [Bolivia: Country Report 26/259](https://www.oxigeno.bo/wp-content/uploads/2026/10/1bolea2026001.pdf), and [Press Release 26/317](https://www.imf.org/en/news/articles/2026/10/02/pr26317-bolivia-imf-approves-36-month-eff-arrangement), October 2, 2026.
- Kehoe, T. J., and Nicolini, J. P. (eds.) (2022). *A Monetary and Fiscal History of Latin America, 1960–2017*. University of Minnesota Press.
- Krugman, P. (1979). A Model of Balance-of-Payments Crises. *Journal of Money, Credit and Banking* 11(3), 311–325. [doi:10.2307/1991793](https://doi.org/10.2307/1991793).
- Krugman, P. (1996). Are Currency Crises Self-Fulfilling? *NBER Macroeconomics Annual* 11, 345–378. [nber.org/chapters/c11032](https://www.nber.org/chapters/c11032).
- Krugman, P. (1999). Balance Sheets, the Transfer Problem, and Financial Crises. *International Tax and Public Finance* 6(4), 459–472. [doi:10.1023/A:1008741113074](https://doi.org/10.1023/A:1008741113074).
- Leigh, D., Lian, W., Poplawski-Ribeiro, M., and Tsyrennikov, V. (2015). [Exchange Rates Still Matter for Trade](https://cepr.org/voxeu/columns/exchange-rates-still-matter-trade). VoxEU, with results of the *World Economic Outlook*, October 2015, chapter 3.
- Müller, K., Xu, C., Lehbib, M., and Chen, Z. (2025). The Global Macro Database: A New International Macroeconomic Dataset. NBER Working Paper 33714. [doi:10.3386/w33714](https://doi.org/10.3386/w33714).
- Mundell, R. A. (1963). Capital Mobility and Stabilization Policy under Fixed and Flexible Exchange Rates. *Canadian Journal of Economics and Political Science* 29(4), 475–485. [doi:10.2307/139336](https://doi.org/10.2307/139336).
- NPR (2023). [Bolivia's banking issues are not tied to recent U.S. or Swiss turmoil](https://www.npr.org/2023/03/21/1164917054/bolivias-banking-issues-are-not-tied-to-recent-u-s-or-swiss-turmoil), March 21, 2023.
- Obstfeld, M. (1986). Rational and Self-Fulfilling Balance-of-Payments Crises. *American Economic Review* 76(1), 72–81. [NBER w1486](https://www.nber.org/papers/w1486).
- Obstfeld, M. (1996). Models of Currency Crises with Self-Fulfilling Features. *European Economic Review* 40(3–5), 1037–1047. [doi:10.1016/0014-2921(95)00111-5](https://doi.org/10.1016/0014-2921(95)00111-5).
- Obstfeld, M., and Rogoff, K. (1995). Exchange Rate Dynamics Redux. *Journal of Political Economy* 103(3), 624–660. [NBER w4693](https://www.nber.org/papers/w4693).
- Perry, G., and Servén, L. (2003). The Anatomy of a Multiple Crisis: Why Was Argentina Special and What Can We Learn from It? World Bank Policy Research Working Paper 3081. [doi:10.1596/1813-9450-3081](https://doi.org/10.1596/1813-9450-3081).
- Poole, W. (1970). [Optimal Choice of Monetary Policy Instruments in a Simple Stochastic Macro Model](https://www.bu.edu/econ/files/2011/01/PooleQJE.pdf). *Quarterly Journal of Economics* 84(2), 197–216.
- Radelet, S., and Sachs, J. D. (1998). The East Asian Financial Crisis: Diagnosis, Remedies, Prospects. *Brookings Papers on Economic Activity* 1998(1), 1–90.
- Rogoff, K. (2002). [Dornbusch's Overshooting Model After Twenty-Five Years](https://www.imf.org/external/np/speeches/2001/112901.htm). *IMF Staff Papers* 49 (Special Issue), 1–34.
- Sachs, J., Tornell, A., and Velasco, A. (1996a). The Collapse of the Mexican Peso: What Have We Learned? *Economic Policy* 11(22), 13–63. [doi:10.2307/1344521](https://doi.org/10.2307/1344521).
- Sachs, J., Tornell, A., and Velasco, A. (1996b). The Mexican Peso Crisis: Sudden Death or Death Foretold? *Journal of International Economics* 41(3–4), 265–283. [doi:10.1016/S0022-1996(96)01437-7](https://doi.org/10.1016/S0022-1996(96)01437-7).
- Visión 360 (2025), July 24, 2025, quoted in [eju.tv](https://eju.tv/?p=4700549): net credit of the Central Bank of Bolivia to the public sector (in Spanish).
