<!-- J. Balance of Payments and Exchange Rates — from "Intermediate Macroeconomics: An Interactive Python Approach" by Carlos Mendez, https://quarcs-lab.github.io/macro102-site/ (CC BY-NC 4.0). Web page: https://quarcs-lab.github.io/macro102-site/notebooks/appJ-balance-of-payments-and-exchange-rates.html -->

# J. Balance of Payments and Exchange Rates

## Learning goals

Countries trade with each other, lend to each other, and sometimes run out of the money that they need to pay each other.
The **balance of payments** is the record of the transactions between the residents of a country and the rest of the world. This appendix teaches you to read that record and to judge whether a deficit is dangerous. It then compares the ways in which a country can manage its exchange rate.
It prepares the ground for Appendix K, which adds a model of output and explains currency crises.
By the end of this appendix you will be able to:

- record any international transaction with two entries, and read a real balance of payments table;
- **derive** the current account from saving and investment, and find the real exchange rate that goes with it;
- test whether foreign debt is sustainable and whether reserves can cover the debt that falls due;
- translate between the two ways of quoting an exchange rate without mistakes;
- explain how a central bank defends a fixed exchange rate, and why new credit drains its reserves;
- compare fixed and flexible exchange rates, and state the condition behind each argument;
- write short Python functions for each of these tools, and read reserves and exchange rate data.

### A map of the appendix

| Section | What you do | Builds on |
|-----|----------------------|----------|
| J.1 | Meet the question: why can a country run out of foreign money? | Chapter 20 |
| J.2 | Set up the libraries and look at reserves in four crises | Appendix A |
| J.3 | Learn the accounts and their signs | Chapters 2 and 19 |
| J.4 | Find what drives a current account deficit | Chapters 19 and 20 |
| J.5 | Test when a deficit is dangerous | Chapters 18 and 19 |
| J.6 | Read exchange rates in both directions | Chapter 20 |
| J.7 | Connect reserves, money, and the exchange rate | Chapters 8 and 12 |
| J.8 | Compare regimes, from a free float to a common currency | Chapter 20 |
| J.9 | Weigh the arguments for fixed and flexible rates | Chapters 12, 13, and 20 |
| J.10 | Go further, and avoid common errors | All |

The main reference for both appendices is the textbook of De Gregorio (2007). It treats these topics in more depth and with examples from Latin America. Our text, graphs, and numbers are our own.

## Why can a country run out of foreign money?

A government can always create its own money. It cannot create the money of other countries. Imports, foreign loans, and foreign interest must usually be paid in dollars or euros, so every central bank keeps a stock of foreign money.
This stock is called **international reserves**. A country that wants to defend a fixed exchange rate needs it, and the defense ends when the stock is gone or promised to others.

Reserves sometimes fall slowly and sometimes vanish within months. Fig. 1, in the next section, follows four countries before they gave up a fixed or tightly managed exchange rate. They are Mexico in 1994, Thailand in 1997, Argentina in January 2002, and Bolivia in 2026.
Mexico lost most of its reserves within one year. Bolivia lost them over more than a decade. The same end came at two very different speeds, and a good theory must explain both.

**[Which dollar?]**

Islandia calls its own money the dollar, as in Chapter 20, and its foreign money is the euro. In the real cases the dollar is the money of the United States, and it is **foreign** money. Ask in every example which money belongs to the country.

Four questions organize this appendix and the next one. The first two are about payments between countries, and the last two are about the exchange rate. Together they lead from accounting to policy.

1. **Where does foreign money come from, and where does it go?** Section J.3 answers with the accounts.
2. **Why does a country spend more abroad than it earns, and when is that dangerous?** Sections J.4 and J.5 answer with saving, investment, and debt.
3. **How does a central bank hold an exchange rate, and what can break it?** Sections J.6 to J.8 answer with its balance sheet.
4. **Which exchange rate regime is better?** Section J.9 collects the arguments, and Appendix K tests them in a model.

## Setup and a first look at reserves

The setup cells load the libraries, set the look of the charts, and store the address of the data. Run them once.
They are the same as in the chapters, so you do not need to study them again.

### Fig. 1: Reserves before four countries gave up their exchange rate

**Goal.** Compare how fast reserves disappeared before four famous changes of regime.

The table `CRISES` names the last year of each regime. Each line then shows reserves at the end of the year, in percent of their highest value. The highest value is the one of the same period, at most twelve years before the last one.
Year 0 is 1994 for Mexico, 1997 for Thailand, 2001 for Argentina, and 2025 for Bolivia, where the fixed rate ended in June 2026.

Two measures appear side by side, because they answer different questions.

- **Reserves without gold** are mostly deposits and bonds in foreign money. The central bank can use them on the same day to defend its exchange rate.
- **Reserves with gold** add the gold of the central bank at its market price on December 31. They show how much the bank owns. Gold can be sold too, but a large sale takes more time, and a law may limit it.

The second measure needs care. When the price of gold rises, reserves with gold rise too, although the bank has bought nothing.

```python
# Reserves at the end of each year, in billions of dollars
reserves = pd.read_csv(DATA_URL + "reserves.csv")
MEASURES = {"without gold": "reserves_bn", "with gold": "with_gold_bn"}

# The year-end that we call year 0 for each country
CRISES = {"Mexico": 1994, "Thailand": 1997, "Argentina": 2001, "Bolivia": 2025}

def before_the_end(country, last_year, measure, window=12):
    """Reserves in the years up to last_year, as a percent of their highest value."""
    d = reserves[reserves["country"] == country]
    d = d[(d["year"] >= last_year - window) & (d["year"] <= last_year)].copy()
    d["years_before"] = d["year"] - last_year                 # -12, ..., 0
    d["measure"], d["billions"] = measure, d[MEASURES[measure]]
    d["percent"] = 100 * d["billions"] / d["billions"].max()
    return d

paths = pd.concat([before_the_end(c, y, m) for m in MEASURES for c, y in CRISES.items()])
end = paths[paths["years_before"] == 0]
end.pivot(index="country", columns="measure", values=["billions", "percent"]).round(1)
```

```python
fig = px.line(
    paths, x="years_before", y="percent", color="country", facet_row="measure", markers=True,
    hover_name="country", hover_data={"year": True, "billions": ":.1f", "measure": False},
    labels={"years_before": "Years before the end of the regime", "country": "",
            "percent": "Percent of highest value"},
    title="Mexico lost most of its reserves in a year,<br>Bolivia over a decade",
)
for note in fig.layout.annotations:                  # "measure=with gold" becomes "Reserves with gold"
    note.text = note.text.replace("measure=", "Reserves ")
fig.update_yaxes(range=[0, 105])
fig.update_layout(height=640, legend=dict(orientation="h", y=-0.14))
fig
```

**Sources.** Data: World Bank, World Development Indicators, [total reserves minus gold (`FI.RES.XGLD.CD`)](https://data.worldbank.org/indicator/FI.RES.XGLD.CD) and [total reserves with gold (`FI.RES.TOTL.CD`)](https://data.worldbank.org/indicator/FI.RES.TOTL.CD), read on December 30, 2026. The World Bank series with gold misses the gold of Bolivia in 2025, so that value comes from the central bank ([Central Bank of Bolivia 2026b](https://www.bcb.gob.bo/webdocs/11_comunicados/5feb26%20CP%205%20RI%20%282%29.pdf)).
Prepared file: [`data/appJ/reserves.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appJ/reserves.csv) (see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appJ/README.md)).

**What to notice.**

- For Mexico, Thailand, and Argentina the two panels are almost the same, because their central banks owned little gold. Mexico held 25.1 billion dollars at the end of 1993 and 6.3 billion one year later, a fall of 75 percent. With gold the numbers are 25.3 and 6.4 billion.
- **For Bolivia the measure changes the picture.** Without gold, reserves fell from 13.5 billion in 2014 to 0.6 billion in 2025, or by 96 percent. With gold they fell from 15.1 to 3.7 billion, or by 75 percent, and in 2025 they rose by 1.7 billion.
- Most of that rise was a change in price. The central bank owned 22.5 tonnes of gold at the end of 2024 and 22.3 tonnes one year later, and the value went from 1.9 to 3.1 billion dollars ([Central Bank of Bolivia 2026c](https://www.bcb.gob.bo/webdocs/rendimiento_ingresion_inversion/INFORME%20RIN%20sep-dic%2025.pdf)).
- Thailand still showed 69 percent of its peak at the end of 1997, and this number hides the problem. Its central bank had promised to deliver 23.4 billion dollars in the future. The published number did not show it ([Federal Reserve Bank of San Francisco 1997](https://www.frbsf.org/research-and-insights/publications/economic-letter/1997/11/lessons-from-thailand/)). Ask for reserves **net** of such promises.

**Your turn.** Add Indonesia and South Korea to `CRISES`, with 1997 as the last year for both. Which one lost more reserves, and does gold change the answer?

**Hint.**

The file already holds both countries. At the end of 1997 South Korea kept 60 percent of its peak, against 91 percent in Indonesia. With gold the numbers are 60 and 90 percent, so the answer is the same.

## The accounts and their signs

Harbor Boatworks builds boats in Islandia and sells some of them in Mainland. Tourists cross the water, workers send money home, and banks lend in both directions. How can one table hold all of this?
The answer is an accounting rule that is more than five centuries old. Every transaction is written twice, once for what is given and once for what is received, so the table always balances.

**[The big idea]**

**The question.** How does a country pay for what it buys abroad?

**The answer in one sentence.** A country that spends more abroad than it earns must borrow, sell assets, or use its reserves. The balance of payments shows which of the three it does.

**What goes in and what comes out.** We record single transactions. The accounts give back the current account, the financial account, and the change in reserves.

**Road map.**

1. [The three accounts](https://quarcs-lab.github.io/macro102-site/notebooks/appJ-balance-of-payments-and-exchange-rates.html#the-three-accounts): what each account holds.
2. [The accounts always balance](https://quarcs-lab.github.io/macro102-site/notebooks/appJ-balance-of-payments-and-exchange-rates.html#the-accounts-always-balance): eight transactions of Islandia, each with two entries.
3. [A real table](https://quarcs-lab.github.io/macro102-site/notebooks/appJ-balance-of-payments-and-exchange-rates.html#a-real-table-mexico-in-1982): Mexico in the year of its debt crisis.

The symbols of the appendix are collected here. You do not need to learn them now. Come back when a letter is new.

| Symbol | Meaning | Section |
|----|--------------------|----|
| $CA$, $KA$, $FA$, $EO$ | current account, capital account, financial account, errors and omissions | J.3 |
| $FX$, $\Delta FX$ | reserves in foreign money, and their change; in the data, with or without gold | J.3, J.7 |
| $S$, $I$, $R$, $\bar{R}^w$ | national saving, investment, real interest rate at home and abroad | J.4 |
| $f$ | risk premium; in Chapter 19 the letter $f$ was a stock of foreign assets | J.4 |
| $RER$, $\bar{z}$, $\bar{c}$ | real exchange rate; position and slope of the trade line | J.4 |
| $D$, $d$, $tb$, $r$, $g$ | foreign debt, its ratio to GDP, trade balance to GDP, interest rate, growth rate | J.5 |
| $STD$, $x$ | short-term debt, and the share that lenders renew | J.5 |
| $E$, $E_{fix}$, $v$ | euros per dollar, its promised value on a peg, and a fall as a share | J.6, J.7 |
| $M$, $DC$, $g_{DC}$ | money, domestic credit, and the growth rate of credit | J.7 |

### The three accounts

The balance of payments of a country covers one period, usually a year or a quarter. It records transactions between **residents** and **nonresidents**. A resident is a person or a firm with its main economic interest in the country, whatever the passport says.

The record has three accounts. The names below follow the sixth manual of the International Monetary Fund (2009). The seventh manual of 2025 renames two items, and the table shows both names.

| Account | What it holds | Example in Islandia |
|---|---|---|
| **Current account**, $CA$ | | |
| Goods and services | exports minus imports, the $NX$ of Chapter 2 | boats sold to Mainland |
| Primary income (now *earned income*) | wages, interest, and profits received minus paid | interest paid on a Mainland loan |
| Secondary income (now *transfer income*) | gifts and transfers received minus paid | money sent home by a worker abroad |
| **Capital account**, $KA$ | transfers of capital, such as debt forgiveness, and sales of assets such as patents | Mainland forgives an old loan |
| **Financial account**, $FA$ | foreign assets acquired minus foreign liabilities incurred | a bank in Islandia opens a deposit in Mainland |
| Reserve assets | the part of $FA$ that belongs to the central bank | the Bank of Islandia buys euros |

The **current account** records income and spending. It is wider than net exports, because it also counts interest, profits, and transfers. For a country with large foreign debts, or with many workers abroad, the difference is important.

The **capital account** is small in most countries. It is not where capital flows appear, in spite of its name. Older books, and many newspapers, still say "capital account" when they mean the financial account.

The **financial account** records changes in assets and debts. Its sign is the part that students find hardest, so we state it carefully. The account counts assets acquired **minus** liabilities incurred.
A positive financial account therefore means that the country lends to the rest of the world. A negative one means that it borrows, or that it sells assets that it owned.

**[In words: a household]**

Think of a household. The current account is its income minus its spending. The financial account is what happens to its savings and its loans. If the household spends more than it earns, its savings fall or its loans rise, by exactly the same amount.

### The accounts always balance

#### Two entries for every transaction

Harbor Boatworks sells boats for 100 million dollars, and the buyer pays into its bank account in Mainland. Two things happened. Islandia earned 100 from exports, so $CA$ rises by 100. Islandia also owns 100 more in a foreign bank, so $FA$ rises by 100.
Each transaction changes both sides by the same amount, and so the sides stay equal.

The table lists eight transactions of one year. Read each row twice. First ask what Islandia earned or spent, and then ask what happened to its assets and debts.

| | Transaction (millions of dollars) | $CA$ | $KA$ | Assets | Liabilities | Reserves |
|--|----------------------|------|------|-------|--------|--------|
| 1 | Boats sold abroad, paid into a Mainland bank | +100 | | +100 | | |
| 2 | Food imported on credit from the seller | −60 | | | +60 | |
| 3 | A tourist from Mainland pays by card | +20 | | +20 | | |
| 4 | Interest paid on foreign debt from a Mainland account | −15 | | −15 | | |
| 5 | A worker abroad sends money home | +10 | | +10 | | |
| 6 | A Mainland firm pays 50 from a Mainland bank to own a factory in Islandia | | | +50 | +50 | |
| 7 | Mainland forgives part of a loan | | +5 | | −5 | |
| 8 | The Bank of Islandia buys euros from a bank at home | | | −40 | | +40 |

Three rows deserve a second look. Row 2 is a purchase on credit: imports lower $CA$, and the new debt lowers $FA$ because liabilities enter with a minus sign.
Row 6 does not touch the current account at all. Mainland now owns a factory in Islandia, which is a liability of 50. Islandia received 50 of money in a Mainland bank, and this money is the new foreign asset. The factory itself is not a foreign asset, because it stands at home.

Row 8 only moves a foreign asset from a private bank to the central bank. Both are residents, so strictly it is a change of owner and not a transaction with foreigners. We include it because it changes reserves.

Add the columns. The current account is $100 - 60 + 20 - 15 + 10 = 55$, and the capital account is 5. Assets rose by 125 and reserves by 40, while liabilities rose by 105, so the financial account is $125 + 40 - 105 = 60$. The two sides agree: $55 + 5 = 60$.

**[Key result: the balance of payments]**

$$CA + KA + EO = FA \tag{1}$$

Here $EO$ stands for **errors and omissions**, the gap that appears because no statistical office sees every transaction. In a perfect record $EO = 0$.

**Islandia in numbers.** $55 + 5 + 0 = 60$. Islandia earned 60 million more than it spent, counting transfers. Its foreign assets minus its foreign debts rose by 60 million.

**[In words: who pays for a deficit?]**

Read equation (1) from left to right for a country with a deficit. If $CA$ is negative and the other terms are zero, then $FA$ is negative by the same amount. The country has borrowed from foreigners, sold them assets, or used its reserves. A deficit cannot exist without one of these.

The equation also settles a common confusion. People often ask whether a "balance of payments deficit" is possible, since the accounts always balance. The phrase usually means a fall in reserves.
Separate the reserves from the rest of the financial account, and write $\Delta FX$ for the change in reserves. With $KA = EO = 0$, equation (1) says that $\Delta FX$ equals $CA$ plus all net borrowing outside reserves. When lenders stop, reserves must pay.

**[Takeaway]**

Every payment has two sides, so a current account deficit is always financed: by borrowing, by selling assets, or by losing reserves.

### Fig. 2: The ledger of Islandia, one transaction at a time

**Goal.** See that each transaction moves both sides of the balance of payments by the same amount.

The table of transactions becomes a small data set in Python. The function `ledger_figure` adds the first `t` transactions and draws the two sides of equation (1). Move the slider to add one transaction at a time.

```python
# The eight transactions of Islandia, in millions of dollars. The columns are the
# current account, the capital account, foreign assets, foreign liabilities, reserves
ledger = pd.DataFrame(
    [
        ["boats sold abroad", 100, 0, 100, 0, 0],
        ["food imported on credit", -60, 0, 0, 60, 0],
        ["a tourist pays by card", 20, 0, 20, 0, 0],
        ["interest paid on foreign debt", -15, 0, -15, 0, 0],
        ["a worker abroad sends money", 10, 0, 10, 0, 0],
        ["a Mainland firm buys a factory", 0, 0, 50, 50, 0],
        ["Mainland forgives part of a loan", 0, 5, 0, -5, 0],
        ["the central bank buys euros", 0, 0, -40, 0, 40],
    ],
    columns=["transaction", "CA", "KA", "assets", "liabilities", "reserves"],
)

def balances(entries):
    """The three accounts, equation (1): CA, KA and FA, with reserves inside FA."""
    CA = entries["CA"].sum()
    KA = entries["KA"].sum()
    dFX = entries["reserves"].sum()                          # change in reserves
    FA = entries["assets"].sum() - entries["liabilities"].sum() + dFX
    return CA, KA, FA, dFX

CA, KA, FA, dFX = balances(ledger)
print(f"CA {CA:+d}, KA {KA:+d}, FA {FA:+d}, of which reserves {dFX:+d}")
print("CA + KA = FA:", CA + KA == FA)
```

**Source.** The accounts of Islandia, an imaginary country. The numbers are our own.

**What to notice.**

- The two sides are equal after every transaction, not only at the end.
- Transactions 6 and 8 leave the total unchanged. The payment for the factory adds a foreign asset, and its new owner adds a foreign liability. The purchase of euros changes only the owner of the asset.
- Reserves rise in transaction 8 although the country as a whole earned nothing. The change in reserves and the current account are different things.

**Your turn.** Harbor Boatworks buys a crane from Mainland for 30 million dollars and pays from its account in Mainland. Write the row for this transaction, add it to the ledger, and check the balance.

**Hint.**

The import lowers $CA$ by 30, and the deposit in Mainland falls by 30. The row is `["a crane from Mainland", -30, 0, -30, 0, 0]`. Add it with `ledger.loc[8] = [...]`, then call `balances(ledger)`. The current account becomes 25 and the financial account 30.

### A real table: Mexico in 1982

Real tables use the same rules, but they need more care. On August 12, 1982, Mexico told its creditors that it could not pay the principal of its debts (Boughton 2001, p. 290). The debt crisis of Latin America had begun. What did its balance of payments look like in that year?
Fig. 3 draws the items of the World Bank, in billions of dollars.

### Fig. 3: The balance of payments of Mexico in 1982

**Goal.** Read a real balance of payments, item by item, in the year of a crisis.

```python
mexico = pd.read_csv(DATA_URL + "mexico_1982.csv")

CA_mex = mexico.loc[mexico["account"] == "Current account", "value_bn"].sum()
FA_mex = mexico.loc[mexico["account"] == "Financial account", "value_bn"].sum()
print(f"Current account   {CA_mex:6.1f}")
print(f"Financial account {FA_mex:6.1f}")
print(f"Errors needed in equation (1), FA - CA: {FA_mex - CA_mex:.1f}")
mexico[["account", "item", "value_bn"]]
```

```python
fig = px.bar(
    mexico, x="value_bn", y="item", color="account", orientation="h",
    hover_name="item", labels={"value_bn": "Billions of dollars", "item": "", "account": ""},
    title="Mexico 1982: a trade surplus, but large<br>interest payments and hidden outflows",
)
fig.update_layout(yaxis=dict(autorange="reversed"), legend=dict(orientation="h", y=-0.18))
fig
```

**Sources.** Data: [World Bank, World Development Indicators](https://data.worldbank.org/indicator/BN.CAB.XOKA.CD), series `BN.GSR.MRCH.CD`, `BN.GSR.GNFS.CD`, `BN.GSR.FCTY.CD`, `BN.TRF.CURR.CD`, `BN.KLT.DINV.CD`, `BN.FIN.TOTL.CD`, `BN.RES.INCL.CD`, and `BN.KAC.EOMS.CD`.
Prepared file: [`data/appJ/mexico_1982.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appJ/mexico_1982.csv). The World Bank reports no capital account for that year.

**What to notice.**

- **Mexico had a trade surplus.** Net exports of goods and services were +5.1 billion dollars. The current account was still −5.9 billion, because payments of interest and profits abroad took 12.0 billion.
- **Net borrowing was close to zero.** Apart from direct investment and reserves, it was only 1.0 billion dollars, against 23.6 billion in 1981. The item is net. Banks still lent 9.6 billion in the first half of the year (Boughton 2001, p. 286), and from August they refused to renew their loans. Assets that Mexicans bought abroad are subtracted.
- **Reserves and related items fell by 10.4 billion.** This item is wider than the stock of reserves of Fig. 1, which fell by 3.2 billion, with or without gold. It also counts emergency loans from the International Monetary Fund and other exceptional finance.
- **Errors of −7.5 billion are large.** Money left the country without a record. Economists read such errors as a sign of **capital flight**, though they also contain honest mistakes.

The last point shows why the accounts are useful even when they are imperfect. A deficit of 5.9 billion cannot explain a gap of 10.4 billion in reserves and emergency loans. Equation (1) forces us to ask where the rest went, and the answer points to residents who moved their savings abroad.

**Your turn.** Suppose that the errors had been zero in 1982, with the same current account and the same other flows. How much would reserves and related items have fallen?

**Hint.**

With $EO = 0$, equation (1) gives $FA = CA = -5.9$. Direct investment and net borrowing account for $-1.9 - 1.0 = -2.9$. Reserves and related items would therefore fall by 3.0 billion, less than a third of the actual 10.4.

**[Check your understanding]**

**1.** Islandia has a current account of −30 million dollars, no capital account, and no errors. Foreigners lend it 20 million. What happens to its reserves?

**Answer.**

By equation (1), $FA = -30$. New loans of 20 count as −20 in $FA$. The remaining −10 must be reserves, so the Bank of Islandia loses 10 million.

**2.** Can a country have a trade surplus and a current account deficit in the same year?

**Answer.**

Yes. Mexico did in 1982. The current account also counts interest, profits, and transfers, and large interest payments can exceed the surplus in trade.

The accounts tell us *how* a deficit is paid. They do not tell us *why* it appears. The next section turns to that question.

## What drives a current account deficit?

A deficit looks like a problem of trade. Newspapers blame imports, expensive exports, or unfair partners. Yet trade is only one side of the story.
[Chapter 19](https://quarcs-lab.github.io/macro102-site/notebooks/ch19-international-trade.html) showed that net exports equal saving minus investment. There income was GDP. Here we use national income, which adds income and transfers from abroad, and the same steps give the current account. This section uses the identity to find the causes of a deficit, and it then asks what happens to the real exchange rate.

### Saving, investment, and the world interest rate

#### Assumptions

1. **A small open economy.** Islandia is too small to change the interest rate of the world. Its firms and banks borrow at the foreign real rate $\bar{R}^w$ plus a **risk premium** $f$, the extra return that lenders ask from this country.
2. **Saving rises with the interest rate.** National saving $S$ includes the net income that Islandia receives from abroad, and it is measured in percent of GDP.
3. **Investment falls with the interest rate**, as in Chapter 11.
4. **A horizon of several years.** Output is at its potential, money flows freely between countries, and people expect no further change in the real exchange rate. In Appendix K, which looks at one or two years, output can fall.

#### Solving the model

National income is spent on consumption, investment, and government purchases, or it is lent abroad. What is left after domestic spending is the current account. Write $Y_n$ for national income, including net income and transfers from abroad. Then

$$CA = Y_n - C - I - G.$$

National saving is income that is neither consumed nor spent by the government, $S = Y_n - C - G$. Substitute it into the line above, and the current account becomes saving minus investment. The trade balance has disappeared from the formula, although nothing about trade has changed.

**[Key result: the current account is saving minus investment]**

$$CA = S(R) - I(R), \qquad R = \bar{R}^w + f \tag{2}$$

A country has a deficit when it invests more than it saves at the interest rate that the world asks from it.

**Islandia in numbers.** Let $S = 20 + R$ and $I = 26 - 1.5R$, in percent of GDP, with a world rate of 2 percent and no premium. These numbers are new and serve only this section. Then $S = 22$, $I = 23$, and the current account is −1 percent of GDP.

A larger budget deficit lowers national saving, unless households save all of the money that they receive. Suppose that the government of Islandia cuts taxes by 3 percent of GDP and households spend all of it. Saving falls from 22 to 19, investment does not change, and the current account goes from −1 to −4 percent.
This link between the two deficits is the **twin deficits** of Chapter 19. A boom in investment has the same effect on the current account, but it leaves a factory behind.

A higher risk premium works in the opposite direction. With $f = 2$, the interest rate is 4 percent, saving rises to 24, and investment falls to 20. The current account turns to +4 percent of GDP. The surplus is not good news here: it appears because foreigners lend less, and firms at home invest less.

This result needs care. In Chapter 20 a higher interest rate at home made the currency stronger. There the central bank raised the rate, and foreign lenders earned more than elsewhere. Here lenders ask for more because they are afraid, and the extra return only pays them for the risk. The cause of the higher rate decides the direction of the currency, as the next section shows.

**[In words: a deficit is a choice between now and later]**

A country with a deficit uses the savings of other countries. That can be wise, as when a young family borrows to buy a house. It can also be unwise, as when a household borrows to pay for a party. The current account alone does not tell us which one it is, so we must ask what the money buys.

**[Takeaway]**

Look for the cause of a deficit in saving and investment, not only at the port.

### The real exchange rate closes the gap

Saving and investment set the current account. But exports and imports are decided by millions of buyers who know nothing about national saving. What makes their decisions agree?
The answer is the relative price of goods, the real exchange rate.

Recall from [Chapter 20](https://quarcs-lab.github.io/macro102-site/notebooks/ch20-exchange-rates-and-international-finance.html) that $E$ is the price of one unit of home money in foreign money, here euros per dollar. The real exchange rate is $RER = EP/P^w$. A rise in $RER$ is a **real appreciation**: goods of Islandia become expensive compared with goods of Mainland, so exports fall and imports rise.
A fall in $RER$ is a **real depreciation**, which has the opposite effect.

We write the trade side as a straight line. Let the index of $RER$ be 100 in the base year. Then

$$CA = \bar{z} - \bar{c}\,(RER - 100),$$

where $\bar{z}$ is the current account at the base exchange rate and $\bar{c} > 0$ measures how strongly trade reacts to prices. Income and transfers from abroad are held constant inside $\bar{z}$. The current account that comes from (2) must equal the one that comes from trade. Solve for the real exchange rate that makes them equal.

**[Key result: the real exchange rate that agrees with saving and investment]**

$$RER = 100 + \frac{\bar{z} - \left[S(R) - I(R)\right]}{\bar{c}} \tag{3}$$

Anything that lowers saving minus investment raises the real exchange rate.

**Islandia in numbers.** With $\bar{z} = -1$ and $\bar{c} = 0.25$, the base case has $CA = -1$ and $RER = 100$. After the tax cut, $CA = -4$, so $RER = 100 + 3/0.25 = 112$: a real appreciation of 12 percent.

Notice the order of events. The tax cut raises spending in Islandia, part of the new spending falls on homes and services that cannot be imported, and their prices rise. Higher prices at home are a real appreciation. With a flexible exchange rate a rise in $E$ gives the same result faster. Exports then fall and imports grow until the trade side shows the deficit that saving and investment require.

#### Four shocks

The two equations handle the most common shocks. The last line of the table needs one more idea, the **terms of trade**. They are the price of exports divided by the price of imports.

| Shock | Saving minus investment | Current account | Real exchange rate |
|---|---|---|---|
| Budget deficit of 3 percent of GDP | falls by 3 | −1 to −4 | 100 to 112, appreciation |
| Investment boom of 2 percent of GDP | falls by 2 | −1 to −3 | 100 to 108, appreciation |
| Risk premium of 2 points | rises by 5 | −1 to +4 | 100 to 80, depreciation |
| Permanent loss in the terms of trade of 2 percent of GDP | no change | −1 | 100 to 92, depreciation |

Why does a permanent loss in the terms of trade leave the current account unchanged? People who know that their income is lower forever cut their consumption by the same amount, so saving does not move. The trade line shifts down, $\bar{z}$ falls from −1 to −3, and the currency must lose value in real terms.
If the loss is temporary, people keep their consumption steady and save less for a while. Then the current account worsens, as the permanent income idea of Chapter 11 and [Chapter 16](https://quarcs-lab.github.io/macro102-site/notebooks/ch16-consumption.html) predicts.

This difference is important for countries that export oil, gas, copper, or soybeans. A government that treats a temporary boom as permanent will spend too much. The bill arrives when prices fall.

**[Takeaway]**

Saving and investment set the size of the deficit. The real exchange rate then moves until trade agrees.

### Fig. 4: Saving, investment, and the real exchange rate

**Goal.** Follow one shock through both diagrams at once.

```python
# The economy of the examples: percent of GDP, interest rates in percent
R_WORLD = 2.0                              # foreign real interest rate
Z_BAR, C_BAR = -1.0, 0.25                  # the trade line of equation (3)

def saving(R, deficit=0.0):
    """National saving at the real rate R, after a rise of the budget deficit."""
    return 20 + R - deficit

def investment(R):
    """Investment at the real rate R."""
    return 26 - 1.5 * R

def external_balance(deficit=0.0, premium=0.0, terms=0.0):
    """Equations (2) and (3): the current account and the real exchange rate.

    deficit: rise of the budget deficit; premium: risk premium, in points;
    terms: permanent gain (+) or loss (-) in the terms of trade, percent of GDP.
    """
    R = R_WORLD + premium
    CA = saving(R, deficit) - investment(R)
    RER = 100 + (Z_BAR + terms - CA) / C_BAR
    return CA, RER

print("base case          ", external_balance())
print("budget deficit +3  ", external_balance(deficit=3))
print("risk premium +2    ", external_balance(premium=2))
print("terms of trade -2  ", external_balance(terms=-2))
```

**Source.** Model of equations (2) and (3), with our own numbers. The two diagrams are standard in international macroeconomics; De Gregorio (2007, chapters 7 and 8) develops both.

**What to notice.**

- The orange segment on the left is the deficit: the part of investment that foreign saving pays for.
- The vertical line on the right moves left by the same distance. The real exchange rate rises along the trade line until the two sides agree.
- In Colab, move the other two sliders. With a risk premium of 2 points the segment turns around, and saving exceeds investment. The currency loses 20 percent of its real value.
- The terms of trade shift the trade line and leave the vertical line in place.

**Your turn.** The government of Islandia raises its budget deficit by 2 percent of GDP in the same year in which the premium rises by 1 point. What happens to the current account and to the real exchange rate? Predict the signs first.

**Hint.**

The premium adds $1 + 1.5 = 2.5$ to saving minus investment, and the deficit subtracts 2. The current account goes from −1 to −0.5, and $RER = 100 + (-1 + 0.5)/0.25 = 98$. Check with `external_balance(deficit=2, premium=1)`.

**[Check your understanding]**

**1.** A country has a deficit of 5 percent of GDP. Its government proposes a tax on imports to close it. What does equation (2) say?

**Answer.**

The tax closes the deficit only if it changes saving or investment. If it does not, the real exchange rate rises until exports have fallen as much as imports, and the deficit stays at 5 percent. A tax also brings revenue. If the government saves it, the deficit becomes smaller, and the reason is the saving and not the tax.

**2.** A country exports gas, and gas prices double for one year. Should it expect a larger or a smaller current account?

**Answer.**

Larger. The gain is temporary, so people save most of it, and saving minus investment rises. If the gain were permanent, consumption would rise with it and the current account would change little.

## When is a deficit dangerous?

Some countries run deficits for decades without trouble, and others fall into a crisis after three years. The size of the deficit explains only part of the difference. Two other questions explain more. Can the country keep its debt from growing faster than its income? Can it pay the debts that fall due next month?
The first question is about **solvency**, and the second is about **liquidity**.

### Flows, stocks, and the surplus that debt requires

A deficit is a flow. It adds to a stock, the foreign debt of the country. Let $D_t$ be the net foreign debt, $TB_t$ the trade balance, and $r$ the interest rate on the debt. Debt grows with interest and falls with trade surpluses. We leave out transfers and changes in the value of assets:

$$D_{t+1} = (1 + r)\,D_t - TB_{t+1}.$$

Divide by GDP, which grows at the rate $g$, so $Y_{t+1} = (1+g)Y_t$. Lowercase letters are ratios to GDP, as in Chapter 19:

$$d_{t+1} = \frac{1+r}{1+g}\,d_t - tb_{t+1}.$$

This is the rule that comes just before equation (7) in Chapter 19, written for a debt instead of an asset. Both rates are nominal, or both are real, and both are measured in the same money. The formula then has the same form as the one that you know.

Now ask which trade surplus keeps the debt ratio constant. Set $d_{t+1} = d_t = d$ and solve for $tb$. The answer depends on the gap between interest and growth.

**[Key result: the trade surplus that keeps the debt ratio constant]**

$$tb = \frac{r - g}{1 + g}\,d \tag{4}$$

If the interest rate exceeds the growth rate, a country needs a trade surplus in every year to keep its debt ratio constant. The surplus grows with the debt and with the gap between the two rates. If growth is faster than interest, as in the example of Chapter 19, even a small trade deficit is possible.

**Islandia in numbers.** With $r = 7$ percent, $g = 2$ percent, and debt of 40 percent of GDP, the surplus is $0.05/1.02 \times 40 = 2.0$ percent of GDP. If the interest rate jumps to 12 percent, it is 3.9 percent.

Equation (4) is the external cousin of the debt equation of [Chapter 18](https://quarcs-lab.github.io/macro102-site/notebooks/ch18-the-government-and-the-macroeconomy.html), where a primary surplus plays the role of the trade surplus. It explains why lenders worry about growth as much as about debt.
It also contains a trap. When lenders become nervous they raise $r$, and the higher rate makes the debt harder to carry. The fear feeds on itself.

The exchange rate adds a second trap. The debt is usually in foreign money, and GDP is earned in home money. If the currency loses 28 percent of its value, a debt of 40 percent of GDP becomes a debt of $40/0.72 = 56$ percent at once. This jump is at the center of Section K.15.

```python
def required_surplus(debt, r, g):
    """Equation (4): the trade surplus (percent of GDP) that keeps the debt ratio constant."""
    return (r - g) / (1 + g) * debt

# Rows: foreign debt in percent of GDP. Columns: the interest rate on it. Growth is 2 percent
table = pd.DataFrame(
    {f"r = {r:.0%}": [required_surplus(d, r, 0.02) for d in (20, 40, 60, 80)] for r in (0.04, 0.07, 0.12)},
    index=[f"debt {d}% of GDP" for d in (20, 40, 60, 80)],
)
table.round(1)
```

The table shows how fast the burden rises. Take a debt of 80 percent of GDP and a rate of 12 percent. The country must then export 7.8 percent of GDP more than it imports, every year. A surplus of that size is hard to keep for many years. A high debt is therefore a promise that investors may doubt.

### Short-term debt and reserves

A solvent country can still fall into a crisis. Suppose that Islandia owes 30 billion euros within the next twelve months and holds 15 billion in reserves. Every year the lenders have renewed their loans, so nobody noticed. What happens if they stop?

Let $STD$ be the short-term foreign debt and $x$ the share of it that lenders renew. The country must pay $(1-x)\,STD$. It can use its reserves $FX$ and its current account $CA$. We assume for now that its residents keep their own money at home. The payment is possible if

$$FX + CA \geq (1 - x)\,STD.$$

The left side is the foreign money at hand, and the right side is the bill. Solve for the smallest share $x$ that keeps the country out of trouble. If the bill is already covered, no renewal is needed and the share is zero.

**[Key result: the share of short-term debt that must be renewed]**

$$x_{min} = \max\left\{0,\; 1 - \frac{FX + CA}{STD}\right\} \tag{5}$$

If reserves plus the current account cover the short-term debt, the country does not depend on the renewal of these loans. If they do not, it needs the confidence of its lenders. A result above 100 percent means that even full renewal is not enough, and the country needs new loans.

**Islandia in numbers.** In billions of euros, with $FX = 15$, $STD = 30$, and $CA = 0$, lenders must renew half of the debt. If the current account is also −3 billion, they must renew 60 percent.

**[In words: a bank and its depositors]**

A country with much short-term debt and few reserves resembles a bank. The bank is safe while depositors believe that it is safe. If many of them come on the same morning, even a sound bank cannot pay. Appendix K turns this comparison into a small game.

### Fig. 5: Short-term debt against reserves before two waves of crises

**Goal.** Apply equation (5) to nine countries, one year before Latin America (1982) and East Asia (1997) fell into crisis. We use both measures of reserves from Fig. 1.

```python
debt = pd.read_csv(DATA_URL + "short_term_debt.csv")
debt["case"] = debt["country"] + " " + debt["year"].astype(str)
RATIOS = {"debt_to_reserves": "without gold", "debt_to_with_gold": "with gold"}
ratios = debt.set_index("case")[list(RATIOS)].rename(columns=RATIOS).sort_values("without gold", ascending=False)
# Equation (5) with a current account of zero: 1 - 100 / ratio, never below zero
renew = (100 * (1 - 100 / ratios)).clip(lower=0)
print("Not covered:", (ratios > 100).sum().to_dict())
pd.concat({"debt, percent of reserves": ratios, "must renew if CA = 0, percent": renew}, axis=1).round(0)
```

```python
bars = ratios.reset_index().melt(id_vars="case", var_name="measure", value_name="ratio")
fig = px.bar(
    bars, x="ratio", y="case", color="measure", barmode="group", orientation="h",
    hover_name="case", hover_data={"ratio": ":.0f", "case": False},
    color_discrete_map={"without gold": TEAL, "with gold": GOLD},
    labels={"ratio": "Short-term foreign debt, percent of reserves", "case": "", "measure": "Reserves"},
    title="Debt above reserves: seven of nine<br>countries without gold, six with gold",
)
fig.update_layout(yaxis=dict(autorange="reversed"), height=560, legend=dict(orientation="h", y=-0.17))
fig.add_vline(x=100, line=dict(color="black", dash="dash"))
fig
```

**Sources.** Data for 1981: [World Bank, World Development Indicators](https://data.worldbank.org/indicator/DT.DOD.DSTC.CD), short-term external debt (`DT.DOD.DSTC.CD`) and total reserves without and with gold (`FI.RES.XGLD.CD`, `FI.RES.TOTL.CD`). Data for 1996: Corsetti, Pesenti, and Roubini (1998), [Table 36](https://ideas.repec.org/p/bdi/wptemi/td_343_98.html), short-term debt to foreign banks. We read their ratio as one without gold and add the gold ourselves, with the World Bank series.
Prepared file: [`data/appJ/short_term_debt.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appJ/short_term_debt.csv). The two years use different definitions of debt, so compare countries within a year.

**What to notice.**

- Mexico owed six times its reserves in 1981. With a current account of zero, lenders had to renew 84 percent of the debt. With the deficit of 5.9 billion dollars of 1982, equation (5) gives 107 percent. Full renewal was not enough, and the country needed new loans. With gold the ratio is five, and the result is 104 percent, so the conclusion is the same.
- **Bolivia is the one case in which gold changes the answer.** In 1981 its debt was 304 percent of reserves without gold and 71 percent of reserves with gold. Three quarters of its reserves were gold. It could pay its lenders only if it could sell this gold in time.
- South Korea, Indonesia, and Thailand all stood above 100 percent in 1996, with both measures. These three countries received the largest programs of the International Monetary Fund in 1997.
- The test is a warning sign and not a full explanation. All nine countries had a crisis, so this figure cannot show how often the sign gives a false alarm. Malaysia and the Philippines passed it, and their currencies still fell in 1997. In Bolivia the deeper cause was the budget and the printing of money, whatever the test says ([Chapter 8](https://quarcs-lab.github.io/macro102-site/notebooks/ch08-inflation.html)).

**Your turn.** A country has short-term debt equal to 150 percent of its reserves. How much must it add to its reserves, in percent, to pass the test?

**Hint.**

The debt is 1.5 times the reserves, so reserves must rise by 50 percent. Selling long-term bonds to repay short-term loans has the same effect on the ratio and may cost less.

**[Takeaway]**

A deficit is dangerous when the debt grows faster than income year after year. It is also dangerous when the debt that falls due exceeds the foreign money at hand.

**[Check your understanding]**

**1.** Two countries have the same foreign debt, 50 percent of GDP. One grows at 1 percent and the other at 5 percent. Both pay 6 percent. Which surplus does each one need?

**Answer.**

By equation (4), the first needs $0.05/1.01 \times 50 = 2.5$ percent of GDP and the second needs $0.01/1.05 \times 50 = 0.5$ percent. Growth does most of the work in the second country.

**2.** A finance minister says: "Our debt is only 30 percent of GDP, so we are safe." Which question would you ask?

**Answer.**

Ask how much of the debt falls due within a year, and how large reserves are. A small debt with a short maturity can be more dangerous than a large one that falls due over thirty years.

So far the central bank has only appeared as an owner of reserves. In practice it uses them to influence the exchange rate. To see how, we need to be precise about what an exchange rate is.

## Two ways to quote an exchange rate

An exchange rate is a price, and a price needs a direction. How many euros does a dollar buy? How many dollars does a euro cost? Both questions describe the same market, but one number rises when the other falls.
More mistakes come from this point than from any model in this book, so we settle it before we go on.

### The book quotes the price of home money

This book uses $E$, the number of units of **foreign** money that one unit of **home** money buys. It is the value of the home currency. When $E$ falls, the home currency loses value: a **depreciation**. When $E$ rises, it gains value: an **appreciation**.
In a crisis, $E$ falls.

Newspapers in many countries quote the other price, the cost of one dollar in home money. In La Paz the exchange rate was 6.96 bolivianos per dollar for many years. That number is $1/E$. It rises when the boliviano loses value.
Many textbooks also use it, among them De Gregorio (2007), so their graphs look like ours turned upside down.

The words also differ by regime. When the rate is fixed by the government, a cut in its value is a **devaluation** and a rise is a **revaluation**. When the market sets the rate, we speak of depreciation and appreciation.

#### Percentages do not carry over

Suppose that $E$ falls by a share $v$. The new value is $(1-v)E$, so the price of foreign money becomes $\dfrac{1}{(1-v)E}$. Compare it with the old price $1/E$. It rose by the factor $1/(1-v)$, which is a rise of $1/(1-v) - 1$.

**[Key result: one fall, two percentages]**

If $E$ falls by a share $v$, the price of foreign money rises by the share

$$\frac{v}{1-v} \tag{6}$$

The two percentages are close for small changes and far apart for large ones.

**Bolivia in numbers.** On June 29, 2026, Bolivia gave up its fixed rate. The official price of the dollar went from 6.96 to 9.73 bolivianos per dollar ([Central Bank of Bolivia 2026a](https://www.bcb.gob.bo/webdocs/conf-prensa/archivos/PP%20CONFERENCIA%2030%20JULIO.pdf)). The price of the dollar rose by 40 percent. The value of the boliviano fell from 14.4 to 10.3 cents, which is 28 percent.

| $E$ falls by | The price of foreign money rises by |
|---|---|
| 5 percent | 5.3 percent |
| 10 percent | 11 percent |
| 25 percent | 33 percent |
| 50 percent | 100 percent |
| 70 percent | 233 percent |

**[How to read other sources]**

- **Ask which money is being priced.** "The dollar rose to 9.73" and "the boliviano fell to 10.3 cents" are the same news.
- **A currency can never lose more than 100 percent of its value.** A newspaper that reports a "devaluation of 230 percent" means that the price of the dollar rose by 230 percent.
- **Small changes are almost symmetric.** Equation (6) shows that the two percentages differ little below 10 percent. In logarithms they are exactly equal with opposite signs, which is why models use logarithms ([Appendix C](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html)).
- **Turn the graph.** In a book that puts the price of foreign money on the vertical axis, a crisis is a jump up. In this book it is a fall.

```python
def other_quote(fall):
    """Equation (6): the rise of the price of foreign money when E falls by a share."""
    return fall / (1 - fall)

old, new = 6.96, 9.73                                   # bolivianos per dollar
E_old, E_new = 1 / old, 1 / new                         # dollars per boliviano
fall = 1 - E_new / E_old
print(f"E falls from {E_old:.4f} to {E_new:.4f} dollars per boliviano: {fall:.1%}")
print(f"The price of the dollar rises by {new / old - 1:.1%}; equation (6) gives {other_quote(fall):.1%}")
```

### The market for the home currency

What moves $E$ from day to day? Think of the market where dollars of Islandia are exchanged for euros. Buyers of dollars are Mainlanders who want boats, holidays, or bonds of Islandia. Sellers of dollars are islanders who want Mainland goods, trips, or deposits.
A high $E$ makes dollars expensive, so buyers want fewer of them. We assume that sellers offer more, which is true if imports react strongly enough to their price.

This picture fits a single day, or a country with few financial flows. When money flows freely between countries, buyers and sellers of bonds dominate the market. The result is then the interest parity of Chapter 20.

Suppose that Mainland falls into a recession and orders fewer boats. The demand for dollars falls. If the Bank of Islandia does nothing, $E$ falls until the market clears again. If the bank has promised a fixed rate, it must buy the dollars that nobody else wants, and it pays with euros from its reserves.
The market teaches the main lesson of this appendix in one picture: either the price adjusts, or the reserves do.

### Fig. 6: The market for the dollar of Islandia

**Goal.** Compare what a fall in foreign demand does to the exchange rate and to reserves.

```python
E_PEG = 0.92                    # euros per dollar: the starting rate, and the peg

def dollar_market(fall_in_demand=0.0):
    """The market for dollars, in millions of dollars a day.

    Demand: 50 - fall - 100 (E - 0.92). Supply: 50 + 100 (E - 0.92).
    Returns the rate that clears the market and the dollars the bank must buy at the peg.
    """
    E_float = E_PEG - fall_in_demand / 200               # demand = supply
    bank_buys = fall_in_demand                           # supply - demand at E = 0.92
    return E_float, bank_buys

E_float, bank_buys = dollar_market(20)
euros_a_day = bank_buys * E_PEG
print(f"Floating rate: {E_float:.2f} euros per dollar, a fall of {1 - E_float / E_PEG:.0%}")
print(f"Fixed rate: the bank buys {bank_buys:.0f} million dollars a day")
print(f"The bank pays {euros_a_day:.1f} million euros a day")
print(f"Reserves of 1,840 million euros last {1840 / euros_a_day:.0f} days")
```

**Source.** Demand and supply with our own numbers. The starting rate of 0.92 euros per dollar is the one that Chapter 20 uses for Islandia.

**What to notice.**

- The dashed line is the demand for dollars before the fall. With a floating rate the market clears at the black dot, and the central bank does nothing.
- With a fixed rate the orange segment is the gap between supply and demand. The bank fills it every day for as long as the shock lasts. We assume that interest rates and spending do not change. Section J.7 explains what the bank must do to keep them constant.
- The peg buys time. It is a good policy if foreign demand returns within a few weeks, and a costly one if it never does.

**Your turn.** Suppose that islanders lose confidence and the supply of dollars rises by 10 million a day, on top of the fall in demand of 20. How many days do reserves of 1,840 million euros last?

**Hint.**

The bank must now buy 30 million dollars a day, which cost $30 \times 0.92 = 27.6$ million euros. Reserves last $1{,}840 / 27.6 \approx 67$ days instead of 100.

**[Takeaway]**

The same event can appear as a fall in the exchange rate or as a fall in reserves. The regime decides which one we see.

## Reserves, money, and the exchange rate

A central bank that buys dollars with euros does more than hold a price. It takes dollars out of circulation. Money, credit, and reserves are tied together by one balance sheet. It explains why some pegs last for decades while others are doomed from the first day.

### The balance sheet of a central bank

The Bank of Islandia owns two kinds of assets. The first is **domestic credit**, $DC$: its loans to the government and to banks at home. The second is its reserves, $FX$, measured in euros. Their value in dollars is $FX/E$, because one dollar buys $E$ euros.
Its main liability is the money that it issued, $M$. Assets equal liabilities.

We simplify in two ways. This $M$ is the money that the central bank issues, and we do not distinguish it from the money that people hold in banks. We also leave out the capital of the central bank. When $E$ changes, the dollar value of its reserves changes too, but this gain or loss goes to its capital and creates no money. We therefore use the next equation with a constant $E$.

**[Key result: money has two sources]**

$$M = DC + \frac{FX}{E} \tag{7}$$

A central bank creates money when it lends at home, and when it buys foreign money.

**Islandia in numbers.** Domestic credit is 40 and reserves are worth 60, so money is 100. The reserves back 60 percent of the money.

#### Who decides how much money there is?

The answer depends on the regime. With a **floating rate** the bank chooses $M$, or the interest rate, and lets $E$ move. Reserves need not change.
With a **fixed rate** the bank must buy or sell dollars at $E = E_{fix}$ whenever somebody asks. People who hold too many dollars bring them to the bank and leave with euros. So the public decides how much money it wants to hold, and the bank accepts it.

Now let the bank give new credit to the government. Money would rise, but people already hold the amount that they want. They bring the extra dollars to the bank and ask for euros. With $M$ and $E_{fix}$ unchanged, equation (7) says

$$\Delta\left(\frac{FX}{E_{fix}}\right) = -\,\Delta DC.$$

On a peg, every dollar of new credit leaves as a dollar of reserves, as long as the demand for money does not change. This may be the most useful sentence in the appendix. It is also the seed of the first crisis in Appendix K.

**[In words: a bathtub that is always full]**

Think of money as the water in a full bathtub. The public decides the level. Part of the water is blue, because the bank created it when it bought reserves. The rest is gray, because the bank created it with credit. Pour in a cup of gray water, and a cup of blue water runs over the edge. The level does not change. One day there is no blue water left.

#### Sterilization

Central banks often try to avoid the link. Suppose that foreigners buy bonds of Islandia, and the Bank of Islandia buys their euros to keep $E$ from rising. Reserves and money both rise. To stop money from rising, the bank can sell government bonds to the public, which lowers $DC$ by the same amount.
This operation is called **sterilization**. It keeps money constant and changes only its backing.

Sterilization has limits. The first one is the trilemma of Chapter 20. If money flows freely, foreigners keep buying bonds as long as the interest rate at home is higher than abroad. The bank cannot sterilize forever. It works for longer when flows are limited or slow.

The second limit is cost. When reserves rise, the bank must keep selling bonds, and it may pay more interest on them than it earns on its euros. When reserves fall, it must keep adding credit, and that drains reserves even faster. The second case is dangerous. A central bank that lends to banks in trouble while it defends a peg pushes out its own reserves. The central bank of Thailand did both in 1997.

**[Takeaway]**

A peg is a promise about money. The central bank can keep it only if its new credit is not larger than the new money that people want to hold.

### Fig. 7: Domestic credit pushes reserves out

**Goal.** See how fast reserves disappear when credit grows and money does not.

Let domestic credit start at 40 and grow at a constant rate, while money stays at 100. Reserves are the difference. They reach zero when credit alone equals money, that is, after

$$\frac{1}{g_{DC}}\,\ln\!\left(\frac{M}{DC_0}\right)$$

years, where $g_{DC}$ is the growth rate of credit. With 15 percent a year this gives $\ln(2.5)/0.15 = 6.1$ years. Faster credit brings the date closer, and larger reserves at the start move it away.

```python
MONEY, CREDIT_0 = 100.0, 40.0              # money and initial domestic credit

def balance_sheet(growth=0.15, years=8):
    """Equation (7) on a peg: credit grows, money stays, reserves are the rest."""
    t = np.arange(years + 1)
    credit = np.minimum(CREDIT_0 * np.exp(growth * t), MONEY)
    return pd.DataFrame({"year": t, "credit": credit, "reserves": MONEY - credit})

def years_of_reserves(growth):
    """The date at which credit equals money."""
    return np.log(MONEY / CREDIT_0) / growth

for growth in (0.05, 0.10, 0.15, 0.25):
    print(f"credit growth {growth:.0%}: reserves last {years_of_reserves(growth):.1f} years")
```

**Source.** Equation (7) with our own numbers.

**What to notice.**

- The total height never changes. Only the backing of the money does.
- The loss of reserves accelerates, because credit grows by a constant percentage of a larger and larger amount.
- Nothing in this picture is sudden. Yet real pegs often end in a single day. Appendix K shows why investors do not wait until the last euro.

**Your turn.** The government of Islandia promises to reduce credit growth from 15 to 5 percent. How many more years does the peg last? Is the promise enough?

**Hint.**

`years_of_reserves(0.05)` gives 18.3 years, against 6.1. The promise buys twelve years. It is not enough, because reserves still reach zero as long as credit grows and the demand for money does not.

**[Check your understanding]**

**1.** Output of Islandia grows by 3 percent a year, and people want 3 percent more money each year. How fast can domestic credit grow without a loss of reserves?

**Answer.**

New money of 3 a year (out of 100) is demanded. If credit supplies all of it, credit may rise by 3 a year, which is $3/40 = 7.5$ percent in the first year. Any faster growth drains reserves.

**2.** Foreigners buy bonds of Islandia, and the bank buys euros worth 10 million dollars to hold the peg. On the same day it sells 10 million dollars of government bonds to the public. What happens to $M$, $DC$, and reserves?

**Answer.**

Reserves rise by 10, domestic credit falls by 10, and money does not change. The bank has sterilized the inflow: only the backing of the money is different.

## From a free float to a common currency

A fixed rate and a floating rate are the two ends of a long line. Most countries stand somewhere in between, and many have moved along the line more than once.
This section names the main stops, shows them in the data, and explains why the official label can mislead.

### The main regimes

The regimes below differ in one respect: who takes a shock. It can go to the exchange rate, to reserves, or to the economy at home. The list runs from the most flexible to the most rigid. Real countries often change place on it.

| Regime | How it works | What adjusts to a shock | Example |
|---|---|---|---|
| Free float | the market sets $E$; the central bank rarely buys or sells | the exchange rate | Japan |
| Managed float | the market sets $E$, and the bank smooths large movements | both | many emerging economies |
| Crawling peg | the bank moves $E$ by small announced or regular steps | mostly reserves | Bolivia until 2011 |
| Fixed rate (peg) | the bank promises one value of $E$ | reserves first, then output | Bolivia, 2011 to 2026 |
| Currency board | a law requires reserves behind the money that is issued | reserves, money, and interest rates | Hong Kong since 1983; Argentina, 1991 to 2001 |
| Dollarization | the country adopts a foreign currency | prices, wages, and output | Ecuador since 2000 |
| Monetary union | several countries share a currency and a central bank | prices, wages, and output | the euro area |

Two stops need a comment. A **currency board** is a peg with a law behind it. In a strict board the central bank may issue money only against reserves. Domestic credit cannot grow, and the slow drain of Fig. 7 cannot start. The board of Argentina was less strict. Up to a third of the backing could be bonds of its own government (Schuler 2005).

**Dollarization** goes one step further. The country has no currency of its own to attack. But it also gives up monetary policy and the profit from issuing money. It loses most of its power to lend to banks in a panic, too.

The trilemma of Chapter 20 runs through the whole list. With free financial flows, more rigidity in $E$ always means less freedom for the interest rate. A country cannot choose its place on the line without also choosing how much monetary policy it keeps. Controls on financial flows loosen this link, as Chapter 20 showed for China.

### Fig. 8: Four currencies under four regimes

**Goal.** See what each regime looks like in the data.

The chart uses the exchange rate $E$ of this book: dollars per unit of the national currency, with 1990 set to 100. The scale is logarithmic, so equal distances are equal percentage changes. A line that falls is a currency that loses value.

```python
regimes = pd.read_csv(DATA_URL + "regimes_fx.csv")
base = regimes[regimes["year"] == 1990].set_index("country")["E"]
regimes["index"] = 100 * regimes["E"] / regimes["country"].map(base)     # 1990 = 100

fig = px.line(
    regimes, x="year", y="index", color="country", log_y=True, hover_name="country",
    hover_data={"per_usd": ":.4g", "index": ":.1f"},
    labels={"year": "", "index": "Value of the currency in dollars, 1990 = 100", "country": "",
            "per_usd": "units per dollar"},
    title="A float moves every year, a peg hardly<br>at all, and a crawl slides",
)
fig.update_layout(legend=dict(orientation="h", y=-0.15),
                  yaxis=dict(tickvals=[3, 5, 10, 20, 50, 100, 200]))
fig
```

**Sources.** Data: [International Monetary Fund, Exchange Rates dataset](https://data.imf.org/), national currency per dollar at the end of the year, inverted. Ecuador adopted the dollar in 2000 at [25,000 sucres per dollar](https://www.imf.org/external/np/sec/pr/2000/pr0032.htm), and we keep that rate afterwards.
Prepared file: [`data/appJ/regimes_fx.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appJ/regimes_fx.csv).

**What to notice.**

- **Japan** floats. The yen lost about a third of its value twice, from 2011 to 2014 and from 2020 to 2024, and no currency crisis followed.
- **Hong Kong** has a currency board. Its line is flat through the Asian crisis of 1997 and the global crisis of 2008.
- **Bolivia** let its currency slide in small steps until 2004, let it gain some value, and then held it fixed from 2011. The data end in 2025, before the change of 2026.
- **Ecuador** lost more than 95 percent of the value of the sucre in ten years and then gave up its currency.

**Your turn.** Compute the largest yearly change of each currency, in percent. Which regime has the largest one?

**Hint.**

Write `regimes["change"] = 100 * regimes.groupby("country")["E"].pct_change()`, and then `regimes.sort_values("change").head()`. The largest fall is in Ecuador in 1999, about 66 percent, the year before dollarization.

### What governments say and what they do

A government may announce a float and still intervene every week. Another may announce a peg and change it every year. Calvo and Reinhart (2002) compared announcements with the behavior of exchange rates, reserves, and interest rates. They found that countries that say they allow their exchange rate to float mostly do not, and they called this pattern the **fear of floating**.

Why would a government fear a float? One reason is debt in foreign money. If firms and banks owe dollars, a fall in $E$ makes their debts larger in home money, and it can push them into bankruptcy. Another reason is inflation, because import prices rise when the currency falls.
The first reason is so important for the crises of Asia and Argentina that Appendix K gives it a section of its own.

The lesson for data work is simple. Do not trust the label of a regime. Look at how much the exchange rate moves, how much reserves move, and how often the central bank changes its interest rate.

### Who gains from a common currency?

A monetary union removes the exchange rate between its members forever. Trade becomes simpler, and prices are easier to compare. But a member that falls into recession alone can no longer cut its interest rate or let its currency fall. When is the exchange worth it?

Mundell (1961) gave the classic answer, the theory of **optimum currency areas**. A common currency costs little if workers can move from the region in recession to the region that grows. Later writers added three more conditions. The regions should trade a lot with each other, because then the gain from one currency is large (McKinnon 1963). They should be hit by similar shocks. And a common budget should send help to the region in trouble.
If none of these holds, the adjustment must come through wages and prices, which is slow and painful. The euro crisis of Chapter 20 is a hard example of such an adjustment.

**[Takeaway]**

Regimes differ in who takes the shock. A float gives it to the exchange rate. A peg gives it first to reserves, and then to output and jobs if the shock lasts. A common currency gives it to wages, prices, and jobs.

**[Check your understanding]**

**1.** A country announces a free float. Over five years its exchange rate moves by less than 1 percent a year, while its reserves rise and fall by a third. Which regime does it have?

**Answer.**

It has a peg in practice. On a true float the exchange rate would take the shocks and reserves would hardly move.

**2.** Why can a currency board not suffer the slow drain of Fig. 7?

**Answer.**

The drain needs growing domestic credit. The law of a strict board forbids it, since money can be issued only against reserves. The board can still fail for other reasons, as Argentina showed in 2001.

## Fixed or flexible?

No question in international macroeconomics is older, and none has a shorter honest answer: it depends. The useful question is *on what* it depends. Every argument below is true under a condition, and a good policy adviser checks the condition before using the argument.

### The arguments and their conditions

| Argument | Fixed rate | Flexible rate | Condition that decides | Shown in |
|---|---|---|---|---|
| **Inflation** | an anchor for prices | depends on the central bank at home | the budget must allow the peg to last | the anchor argument, below |
| **Shocks to demand and exports** | output takes the shock | the interest rate and the currency absorb it | wages and prices are slow to move | Appendix K |
| **Shocks to money demand** | no effect on output | output moves if money is fixed | no effect if the bank sets its interest rate | Appendix K |
| **Shocks to foreign lending** | a boom, then a slump | a smaller effect on output | debts in foreign money are small | Appendix K |
| **Monetary policy** | lost | available | financial flows are free | Chapter 20, Appendix K |
| **Trade and contracts** | less exchange rate risk | more risk, and more reason to insure against it | firms have no cheap insurance | this section |
| **Debts in foreign money** | the risk looks small, so debts grow | the risk is visible, but a fall in $E$ hurts | how large the debts are | Appendix K |
| **End of the regime** | often a crisis | no peg to attack, but large swings | reserves and credibility | Appendix K |

Read the table by rows. The case for a **fixed rate** is strongest in a small country that trades mostly with one partner. It is stronger still if the country has a history of inflation and now keeps its budget in order. The peg then imports the discipline of a foreign central bank, and firms gain a stable price for their contracts.

The case for a **flexible rate** is strongest in a country that exports a few goods with volatile prices. It helps if the country borrows mostly in its own money and has a central bank that people trust. The exchange rate then works as a cushion. When export prices fall, the currency falls too, and the rest of the economy becomes more competitive.

Some arguments change sides when we look twice. A peg protects firms from exchange rate risk, and for that very reason they may borrow in dollars without insurance. The peg then creates the debts that make its end so costly. This is why the order of events is important, and why one snapshot of a country can mislead.

#### What does the evidence say?

Large comparisons of countries support parts of both lists. Ghosh, Gulde, Ostry, and Wolf (1997) report that pegged regimes are associated with lower inflation and with more variable output. Bleaney and Francisco (2007) study developing countries. They find that hard pegs have lower inflation and slower growth. In most classifications floats grow about as fast as soft pegs, and their inflation is only slightly higher. So the gain in inflation seems to come mainly from hard pegs.

These results are correlations. A country with low inflation finds it easier to keep a peg. The peg may then be a result of low inflation and not its cause. The studies also use different definitions of each regime, for the reason that we saw in Section J.8. Treat the evidence as a guide and not as a verdict.

### The anchor argument

Why would a country with high inflation tie its hands? Because its promises are not believed, and a peg is a promise that everyone can check. The argument is from Kydland and Prescott (1977) and Barro and Gordon (1983), and De Gregorio (2007, section 25.6) applies it to exchange rates.

It uses the Phillips curve of [Chapter 12](https://quarcs-lab.github.io/macro102-site/notebooks/ch12-monetary-policy-and-the-phillips-curve.html) with one change. In Chapter 12 people expected the inflation of last year. Here they think ahead, as in the last part of [Chapter 13](https://quarcs-lab.github.io/macro102-site/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.html), where the same argument is called the time consistency problem. It goes in three steps.

**Step 1: the temptation.** Output is above its normal level only when inflation is higher than people expected, $\tilde{Y} = (\pi - \pi^e)/\bar{\nu}$. A central bank that would like output to be $k$ percent above normal is tempted to create a surprise.

**Step 2: people learn.** Everybody knows about the temptation, so everybody expects higher inflation. In the end inflation is high, the surprise is gone, and output is at its normal level. The country has the cost of inflation without any gain.

How high is it? Suppose that the bank dislikes $\pi^2 + \bar{w}\,(\tilde{Y} - k)^2$, where $\bar{w}$ is the weight that it gives to output. One more point of inflation raises output by $1/\bar{\nu}$. The bank stops when the extra cost of inflation, $\pi$, equals the extra gain, $\bar{w}\,(k - \tilde{Y})/\bar{\nu}$. With output at its normal level this gives $\pi = \bar{w}k/\bar{\nu}$. In our numbers it is $0.25 \times 4/0.5 = 2$ percent.

**Step 3: the anchor.** With a credible peg, inflation at home follows inflation abroad, as equation (4) of Chapter 20 showed. The temptation disappears. But the central bank also loses the power to respond to shocks at home, and it receives the shocks of the foreign country.

So the peg trades one loss for another. It wins if the temptation is large and shocks are small, and it loses if the central bank is trusted or shocks are large. The code measures both losses in an economy with our own numbers. The shocks are supply shocks, such as a bad harvest. They lower output at a given rate of inflation, and the bank cannot remove them without a cost.

```python
def average_loss(shock_size, regime, k=4.0, partner=1.0, weight=0.25, nu=0.5, years=200_000):
    """Average yearly loss, inflation^2 + weight * (output - k)^2, over many simulated years.

    shock_size: typical size (standard deviation) of shocks to output at home, percent
    regime: "float" (the bank reacts to shocks) or "peg" (inflation comes from abroad)
    k: the temptation; partner: typical size of the inflation shocks of the foreign country
    """
    if regime not in ("float", "peg"):
        raise ValueError('regime must be "float" or "peg"')
    rng = np.random.default_rng(0)                            # the same draws every time
    shock = rng.normal(0, shock_size, years)
    if regime == "float":
        expected = weight * k / nu                            # step 2: people expect this
        reaction = weight / nu / (1 + weight / nu**2)
        inflation = expected - reaction * shock               # the bank leans against shocks
    else:
        expected = 0.0
        inflation = rng.normal(0, partner, years)             # shocks of the foreign country
    output = (inflation - expected) / nu + shock
    return (inflation**2 + weight * (output - k) ** 2).mean()

rows = []
for size in (1, 2, 3, 4, 5, 6):
    rows.append([size, average_loss(size, "float"), average_loss(size, "peg")])
losses = pd.DataFrame(rows, columns=["size of home shocks", "loss, float", "loss, peg"])
gap = losses["loss, float"] - losses["loss, peg"]             # positive: the peg is better
losses["better"] = np.select([gap > 0.05, gap < -0.05], ["peg", "float"], default="equal")
losses.round(1)
```

In this economy the peg is better while a typical shock at home is below about 4 percent of output. Above that, the float is better. The turning point is not a law of nature. A more trusted central bank (a smaller $k$) moves it down, and a more stable partner moves it up.
Compare `average_loss(3, "float", k=2)` with `average_loss(3, "peg", k=2)` to see how much a better reputation is worth. With $k = 4$ the peg wins at a shock of 3, and with $k = 2$ the float wins, 3.1 against 5.3.

**[In words: Ulysses and the mast]**

Ulysses asked his crew to tie him to the mast so that he could hear the sirens and survive. A peg is the rope of a central bank that others do not trust. The rope saves the ship while the sirens sing. It becomes a problem if the ship hits a rock and the captain cannot move.

**[Takeaway]**

Every argument for a regime has a condition. Check the condition first, and then use the argument.

**[Check your understanding]**

**1.** A country has had inflation below 3 percent for twenty years and exports copper, whose price is very volatile. Which rows of the table are the most important for it?

**Answer.**

The first row matters little, since the country already has an anchor. The rows on demand and export shocks and on monetary policy matter a lot, and both favor a flexible rate.

**2.** A government says that a peg will end inflation, and it plans to finance a large deficit with credit from the central bank. What is missing in the argument?

**Answer.**

The condition in the first row. By equation (7), the credit drains reserves, so the peg cannot last and the anchor does not hold.

## Go further

- **The next step in this book.** [Appendix K](https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html) builds the Mundell-Fleming model, tests the table of Section J.9, and applies it to crises from Mexico in 1982 to Bolivia in 2026.
- **A deeper textbook.** De Gregorio (2007) covers the accounts in chapter 2 and saving and investment in an open economy in chapter 7. The real exchange rate is in chapters 8 and 9. The book is in Spanish and free on [the site of its author](https://docs.degregorio.cl/pdf/Macroeconomia.pdf).
- **The rules of the accounts.** The International Monetary Fund publishes the manual that every statistical office follows. The [sixth edition](https://doi.org/10.5089/9781589068124.069) defines the names of Section J.3, and the [seventh edition](https://www.imf.org/en/News/Articles/2025/03/20/pr25072-imf-and-statistical-community-release-new-global-standards-for-macroeconomic-stats) was announced in March 2025.
- **More data.** Appendix B shows how to download the current account, reserves, and debt of any country from the World Bank. Repeat Fig. 3 for a country and a year of your choice.

### Common errors and how to fix them

| Error or symptom | What it usually means | What to do |
|---|---|---|
| The accounts do not add up | the sign of the financial account follows an older convention | check that $FA$ counts assets minus liabilities, and look for errors and omissions |
| Reserves seem to fall twice | reserves were added to a financial account that already includes them | use the financial account *including* reserves in equation (1) |
| A currency "loses 230 percent" | the source reports the rise in the price of the dollar | convert it with equation (6) |
| The graph of another book looks upside down | the vertical axis is $1/E$ | turn the axis, or replace "rises" with "falls" |
| A deficit seems to appear out of nowhere | only trade was examined | look for the change in saving or investment, equation (2) |
| `KeyError: 'E'` | the notebook reads another file | run the cell that loads `regimes_fx.csv` again |

## Practice problems

These five problems use the tools of the appendix. Try each one before you open the hint and the solution. The widgets above run in Colab, through the badge at the top.

**Problem 1 (Basic): A week in the ledger.** Record these transactions of Islandia, in millions of dollars. (a) A hotel receives 40 from Mainland tourists, paid into its bank in Mainland. (b) The government pays 10 of interest to Mainland bondholders from a deposit in Mainland. (c) An islander buys shares of a Mainland firm for 25 with a deposit in Mainland. (d) The Bank of Islandia sells euros worth 15 to a bank at home. Compute $CA$, $KA$, $FA$, and the change in reserves.

**Hint.**

Ask for each line whether Islandia earned or spent something. If the answer is no, the transaction belongs only to the financial account, and it exchanges one asset for another.

```python
# Your answer here
```

**Solution.**

(a) $CA +40$, assets $+40$. (b) $CA -10$, assets $-10$. (c) one foreign asset replaces another, so nothing changes in total. (d) reserves $-15$, assets of the bank at home $+15$.

The current account is $40 - 10 = 30$ and the capital account is 0. The financial account is $40 - 10 + 15 - 15 = 30$, so equation (1) holds. Reserves fell by 15 although the country had a surplus. The central bank sold euros that private banks now own.

```python
week = pd.DataFrame(
    [["hotel", 40, 0, 40, 0, 0], ["interest", -10, 0, -10, 0, 0],
     ["shares", 0, 0, 0, 0, 0], ["euros sold at home", 0, 0, 15, 0, -15]],
    columns=ledger.columns)
print(*balances(week))
```

**Problem 2 (Intermediate): Reading the errors.** Use the accounts of Mexico in 1982. (a) What would the current account have been without the net payments of primary income? (b) Suppose that all errors were capital flight. How large are they, as a share of the fall in reserves and related items? (c) A journalist writes: "Mexico went bankrupt because it imported too much." Answer in three sentences.

**Hint.**

Add the items of the current account one by one. For (b), divide the errors by the change in reserves and related items.

```python
# Your answer here
```

**Solution.**

(a) Without primary income of −12.0 billion, the current account would have been $-5.89 + 12.05 = +6.2$ billion dollars. (b) The errors are −7.5 billion and the fall is 10.4 billion, so they equal $7.5/10.4 = 72$ percent of it.

(c) Mexico exported more goods and services than it imported in 1982. Its deficit came from interest and profits paid on past debts. The largest drain besides interest was money that left without a record, which points to capital flight.

**Problem 3 (Intermediate): A gas boom.** A small economy exports gas. The price of gas rises, and income increases by 3 percent of GDP. Use equations (2) and (3) with the numbers of Islandia. (a) The boom is permanent: what happens to the current account and to the real exchange rate? (b) The boom lasts two years, and people save two thirds of the gain: answer again. (c) The government believes that the boom is permanent, but it is temporary, and total spending rises by the full 3 percent. Where is the mistake visible when prices fall back?

**Hint.**

In (a) saving does not change, so only the trade line moves: `external_balance(terms=3)`. In (b) saving rises by 2 while the trade line moves by 3. Use a negative value of `deficit` for higher saving.

**Source.** The model of Fig. 4 above.

```python
# Your answer here
```

**Solution.**

(a) Saving is unchanged, so $CA = -1$. The trade line moves up by 3, and $RER = 100 + (2 + 1)/0.25 = 112$. The country keeps its deficit and becomes 12 percent more expensive.

(b) Saving rises by 2, so $CA = -1 + 2 = +1$. Then $RER = 100 + (2 - 1)/0.25 = 104$. The surplus stores part of the gain abroad, and the real appreciation is a third as large.

(c) When the price falls back, the trade line returns to its old place while spending stays high. Saving is now 3 percent of GDP lower than before the boom, so $CA = -4$ and $RER = 112$. The country has a large deficit and an expensive currency at the moment at which lenders become careful.

```python
print(external_balance(terms=3))
print(external_balance(deficit=-2, terms=3))
print(external_balance(deficit=3))
```

**Problem 4 (Basic): The price of fear.** A country has net foreign debt of 60 percent of GDP and grows at 2 percent. (a) Which trade surplus keeps the debt ratio constant at an interest rate of 4 percent, and which one at 9 percent? (b) The country can manage a surplus of 2 percent of GDP. Up to which interest rate is its debt sustainable? (c) Why can the fear of a default cause a default?

**Hint.**

Use `required_surplus(60, r, 0.02)`. For (b), set equation (4) equal to 2 and solve for $r$.

```python
# Your answer here
```

**Solution.**

(a) At 4 percent the surplus is $0.02/1.02 \times 60 = 1.2$ percent of GDP. At 9 percent it is $0.07/1.02 \times 60 = 4.1$ percent.

(b) $\frac{r - 0.02}{1.02}\times 60 = 2$ gives $r = 0.02 + 2 \times 1.02/60 = 0.054$, or 5.4 percent.

(c) If lenders fear a default they ask for a higher rate. Above 5.4 percent the debt grows faster than income, and the fear becomes justified. If they trust the country, the rate stays low and the debt is sustainable. Both beliefs can turn out to be right.

**Problem 5 (Challenge): Advice for a small exporter.** A country of 5 million people exports gas and soybeans. Its history includes a hyperinflation, and its reserves cover three months of imports. Half of its bank loans are in dollars, and its government has a deficit of 6 percent of GDP. The president asks you for an exchange rate regime. Write one paragraph that names the regime and the condition that must change first. Say which two rows of the table in Section J.9 decide your choice.

**Hint.**

Start from equation (7). Ask which regime can survive a deficit of 6 percent of GDP if the central bank finances it.

**Solution.**

There is no single correct answer, but a good one contains four elements.

The history of inflation speaks for an anchor, and the exports with volatile prices speak for a flexible rate. The dollar loans make a sudden fall in $E$ costly. The deficit decides what is possible: if the central bank finances it, credit grows, and equation (7) says that any peg will lose its reserves.

One defensible answer is a managed float with an inflation target, once the budget is under control. Rules should then discourage new loans in dollars. Another is a currency board, but only with a balanced budget and much larger reserves. An answer that recommends a peg and does not mention the deficit is incomplete.

## Concluding remarks

- The **balance of payments** records every transaction twice. The current account, the capital account, and the errors therefore add up to the financial account, equation (1). A deficit is always paid by borrowing, by selling assets, or by losing reserves.
- A deficit comes from **saving and investment**, equation (2), and the **real exchange rate** moves until trade agrees, equation (3). A budget deficit and an investment boom both cause a real appreciation. A rise in the risk premium does the opposite.
- A deficit is dangerous when debt grows faster than income year after year, equation (4). It is also dangerous when the debt that falls due exceeds reserves and the current account, equation (5). Seven of our nine countries failed the second test one year before a wave of crises, or six if gold counts as reserves.
- This book quotes the value of the home currency, $E$. If $E$ falls by half, the price of the dollar doubles, equation (6).
- **Money has two sources**, equation (7). On a peg, new domestic credit leaves as reserves, one for one, if the demand for money does not change.
- Every argument for a **fixed or flexible rate** has a condition. Appendix K puts these arguments into a model and shows what happens when a condition fails.

### References

- Barro, R. J., and Gordon, D. B. (1983). A Positive Theory of Monetary Policy in a Natural Rate Model. *Journal of Political Economy* 91(4), 589–610. [doi:10.1086/261167](https://doi.org/10.1086/261167).
- Bleaney, M., and Francisco, M. (2007). Exchange Rate Regimes, Inflation and Growth in Developing Countries: An Assessment. *The B.E. Journal of Macroeconomics* 7(1), article 18. [doi:10.2202/1935-1690.1546](https://doi.org/10.2202/1935-1690.1546).
- Boughton, J. M. (2001). [*Silent Revolution: The International Monetary Fund, 1979–1989*](https://imf.org/external/pubs/Ft/history/2001/ch07.pdf), chapter 7. International Monetary Fund.
- Calvo, G. A., and Reinhart, C. M. (2002). Fear of Floating. *Quarterly Journal of Economics* 117(2), 379–408. [doi:10.1162/003355302753650274](https://doi.org/10.1162/003355302753650274).
- Central Bank of Bolivia (2026a). [Press conference of July 30, 2026](https://www.bcb.gob.bo/webdocs/conf-prensa/archivos/PP%20CONFERENCIA%2030%20JULIO.pdf) (in Spanish).
- Central Bank of Bolivia (2026b). [Press release 5 of 2026, on international reserves](https://www.bcb.gob.bo/webdocs/11_comunicados/5feb26%20CP%205%20RI%20%282%29.pdf) (in Spanish).
- Central Bank of Bolivia (2026c). [Report on operations with gold reserves, September to December 2025](https://www.bcb.gob.bo/webdocs/rendimiento_ingresion_inversion/INFORME%20RIN%20sep-dic%2025.pdf) (in Spanish).
- Corsetti, G., Pesenti, P., and Roubini, N. (1998). [What Caused the Asian Currency and Financial Crisis?](https://ideas.repec.org/p/bdi/wptemi/td_343_98.html) Bank of Italy, Temi di discussione 343.
- De Gregorio, J. (2007). [*Macroeconomía: Teoría y políticas*](https://docs.degregorio.cl/pdf/Macroeconomia.pdf). Pearson Educación.
- Ghosh, A. R., Gulde, A.-M., Ostry, J. D., and Wolf, H. C. (1997). Does the Nominal Exchange Rate Regime Matter? NBER Working Paper 5874. [doi:10.3386/w5874](https://doi.org/10.3386/w5874).
- Federal Reserve Bank of San Francisco (1997). [Lessons from Thailand](https://www.frbsf.org/research-and-insights/publications/economic-letter/1997/11/lessons-from-thailand/), by R. Moreno. *Economic Letter* 97-33.
- International Monetary Fund (2009). *Balance of Payments and International Investment Position Manual*, sixth edition. [doi:10.5089/9781589068124.069](https://doi.org/10.5089/9781589068124.069).
- Kydland, F. E., and Prescott, E. C. (1977). Rules Rather than Discretion: The Inconsistency of Optimal Plans. *Journal of Political Economy* 85(3), 473–491. [doi:10.1086/260580](https://doi.org/10.1086/260580).
- McKinnon, R. I. (1963). Optimum Currency Areas. *American Economic Review* 53(4), 717–725.
- Mundell, R. A. (1961). [A Theory of Optimum Currency Areas](https://www.aeaweb.org/aer/top20/51.4.657-665.pdf). *American Economic Review* 51(4), 657–665.
- Schuler, K. (2005). [Ignorance and Influence: U.S. Economists on Argentina's Depression of 1998–2002](https://econjwatch.org/file_download/373/ejw_ap2_aug05_schuler.pdf). *Econ Journal Watch*, August 2005, appendix 2.
- World Bank (2026). [World Development Indicators](https://databank.worldbank.org/source/world-development-indicators), updated December 16, 2026.
