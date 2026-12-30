# Lecture slides: 19. International Trade

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch19/

## The United States has bought more from the world than it sold for 50 years in a row

[50 years]
[of U.S. trade deficits, every single year from 1976 to 2025]

[Is that a sign of weakness, a sign of strength, or neither? And if the rest of the world keeps sending more goods than it gets back, what does it receive in return?]

Ask the room: is a trade deficit bad news for a country? Take a show of hands: bad, good, or "it depends". Then ask one person of each group for a reason, and write the three reasons on the board. The class comes back to them before the end.

The number comes from Fig. 2 of the book chapter: from 1950 to 1975 the United States ran a surplus in 23 of 26 years; after 1975 there is not a single surplus year. The website version of Fig. 2 reports "deficits in 50 of 50 years" for 1976–2025.

The answer of the chapter is "it depends", and by the end we will know on what. Do not give it yet.

Then the second question on the slide is the key to the whole chapter: nobody gives away goods for free. When the world sends the U.S. more than it receives, it gets financial claims in return: bonds, shares, dollars. A trade deficit is borrowing.

## Today: three questions

- **What are the facts of trade?** How much countries trade, 50 years of U.S. deficits, and who is on the other side.
- **Why do countries trade, and why do some borrow?** Saving and investment, a bad harvest, and two countries that make apples and computers.
- **Are deficits and foreign debt a problem?** Twin deficits, the foreign debt, tariffs, and the people who lose from trade.

These are the three acts of the deck and the three branches of the mind map on the title slide.

Do not give the results yet. Students find most of them in the notebook.

The deck has no live figure of a model. The models are in the class notebook. The tools of the chapter are identities (true by definition) and small worked economies that we solve with pencil and paper, so Act II is a set of equations and tables. Acts I and III are data.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch19/ch19-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch19-international-trade.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch19/ch19-class-notebook.ipynb", "sections": {"trade": ["The trade balance and national income", "the-trade-balance-and-the-national-income-identity"], "saving": ["Saving, investment and the trade balance", "saving-investment-and-the-trade-balance"], "assets": ["Net foreign assets and the budget constraint", "net-foreign-assets-and-the-intertemporal-budget-constraint"], "exchange": ["Gains from exchange", "gains-from-exchange-two-islands-two-goods"], "time": ["Trade across time", "trade-across-time-oddtopia-and-eventopia"], "north": ["Comparative advantage: the North and the South", "comparative-advantage-the-north-and-the-south"], "migration": ["Free migration", "free-migration-moving-workers-instead-of-goods"], "shares": ["Exports and imports of the United States", "fig.-1-u.s.-import-and-export-shares-of-gdp"], "open": ["How open is each economy?", "beyond-the-united-states-how-open-is-each-economy"], "balance": ["The trade balance of the United States", "fig.-2-the-u.s.-trade-balance-as-a-share-of-gdp"], "world": ["The trade balance around the world", "fig.-3-the-trade-balance-around-the-world"], "map": ["The whole world on a map", "the-whole-world-on-a-map"], "growers": ["The trade balance in rapidly growing countries", "fig.-4-the-trade-balance-in-rapidly-growing-countries"], "borrow": ["Do fast-growing economies borrow?", "beyond-the-textbooks-five-do-fast-growing-economies-borrow"], "twins": ["The twin deficits", "fig.-5-u.s.-investment-budget-deficit-and-trade-deficit"], "abroad": ["Twin deficits in other countries", "beyond-the-united-states-twin-deficits-in-other-countries"], "debt": ["The foreign debt of the United States", "fig.-6-net-international-investment-position-of-the-united-states"], "creditors": ["Creditors and debtors around the world", "beyond-the-united-states-creditors-and-debtors-around-the-world"], "end": ["Concluding remarks", "concluding-remarks"]}};

# The facts of trade

[Act I]

## How much does the United States trade?

[What share of U.S. GDP is sold abroad, and what share is bought from abroad? How does that compare with 1950?]

Ask the room first and collect two or three guesses for each number. Many students think the U.S. is a very open economy, because imported goods are everywhere in their daily life. Ask them to guess before the chart: 5 percent? 20? 40?

## U.S. exports and imports have both roughly tripled as a share of GDP since 1950

[Data: U.S. Bureau of Economic Analysis, National Income and Product Accounts, via FRED ([`EXPGSA`](https://fred.stlouisfed.org/series/EXPGSA), [`IMPGSA`](https://fred.stlouisfed.org/series/IMPGSA), [`GDPA`](https://fred.stlouisfed.org/series/GDPA)). Chart inspired by Fig. 19.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: U.S. exports and imports of goods and services, each as a percent of GDP, every year from 1950 to 2025. Labels at the right end name the lines. The title reports the first and the last year.

Point at three things:

1. The level: in the 1950s each line sits at about 4 to 5 percent of GDP.
2. The two lines move together until the early 1970s; then imports pull above exports and stay there. The gap is the trade deficit, the topic of Fig. 2.
3. The dips: trade falls in world recessions (2009, 2020) and in the strong-dollar years of the mid-1980s, when exports fell to about 7 percent of GDP.

Hover over 2011 to show the peak of openness.

## The U.S. trades much more than in 1950, yet it is one of the least open economies

- 1950 to 2025: exports [4.1% → 10.8%] of GDP, imports [3.9% → 13.8%].
- Why? Ships, planes, and phone calls became cheaper, and tariffs fell.
- In 2024, exports plus imports were 25% of GDP in the U.S., 79% in Germany, and 313% in Singapore. Only 4 of 172 economies traded less than the U.S.

[Imports have been above exports in every year since 1976.]

A tariff is a tax on imports. Exports plus imports in percent of GDP is called the openness of an economy.

Do not say yet why large economies trade a smaller share: the first question of the notebook leads to it. The peak of the U.S. was 30.8 percent in 2011.

Numbers: the book chapter's Fig. 1 key numbers and its WDI openness ranking for 2024 (the U.S. is number 5 of 172, counting from the least open; U.S. 25.0, Brazil 35.6, China 38.0, Japan 44.8, India 45.9, Germany 79.1, Ireland 246.2, Singapore 313.3 percent of GDP).

A teaching moment from the book chapter: the textbook says the two shares rose to "around 12 and 15 percent, respectively", but it lists them the wrong way round. Exports were 11.65 percent of GDP in 2022 and imports 15.18 percent. And "under 5 percent in the 1950s" holds only after rounding: exports reached 5.07 percent in 1957.

Why so much more trade? The textbook's two reasons: transport and communication costs fell (shipping, air freight, phone calls), and tariffs fell through trade negotiations.

How can Singapore trade 313 percent of its GDP? A trading hub imports goods and re-exports them, so exports and imports can each exceed GDP, which counts only the value added at home.

The book chapter's many-country version of this figure (left out here) lets you pick any economy from the World Bank data.

## The exports of China

[Notebook question 1 · 3.5 minutes]

[In 2000, China sold 21 percent of its GDP to other countries. Only six years later, it sold 36 percent.]

1. **Predict.** Which part of its GDP did China sell abroad in 2025: 21, 36, or 50 percent?
2. **Test.** Run the cell. Compare 2006 with the last year.
3. **Explain.** Did China sell fewer goods to the world in 2025 than in 2006? What do you need to know to answer?

[**Finished early?** Write **"Vietnam"** in the place of **"China"**. What is different?]

The graph shows exports and imports. The question is about exports. A share has two parts, the sales abroad and GDP: give this hint only if the room is quiet.

The next slides give the answer. Collect predictions first.

## China sold more to the world, but its own economy grew faster

| China | 2006 | 2023 |
|:----------------------------------|:------:|:------:|
| Real GDP, 2006 = 1 | 1 | [3.4] |
| Exports, % of GDP | 35.5% | [19.4%] |
| Exports, 2006 = 1 | 1 | 1.9 |

- In 2025 the share was [21%], as in 2000.
- Sales abroad almost doubled. Sales at home grew far more.

[Large economies trade less as a share of GDP, because much of their trade happens inside their own borders.]

Start with the predictions of the room. A share falls when the lower part, GDP, grows faster than the upper part.

The numbers: exports were 20.7 percent of GDP in 2000, 35.5 in 2006, 24.3 in 2009, 19.4 in 2023, and 21.1 in 2025. Real GDP in the graph of the library goes from 9.0 to 31.0 thousand billion dollars of 2021 from 2006 to 2023, so it became 3.45 times as large. Exports in the last row are the share times real GDP: 0.546 times 3.45 is 1.88. This measures exports with the prices of GDP.

A part of the fall came suddenly, in the world recession of 2009.

Exports plus imports of China were 38 percent of GDP in 2024. In the ranking of the book chapter, Brazil had 36, Japan 45, and India 46.

The fast student with Vietnam: exports went from 54 percent of GDP in 2000 to 98 percent in 2025. Practice problem 5 asks which large country is the exception to the rule of this slide.

## The U.S. ran small surpluses until 1975, and a deficit in every year since

[Data: U.S. Bureau of Economic Analysis, National Income and Product Accounts, via FRED ([`EXPGSA`](https://fred.stlouisfed.org/series/EXPGSA), [`IMPGSA`](https://fred.stlouisfed.org/series/IMPGSA), [`GDPA`](https://fred.stlouisfed.org/series/GDPA), [`A019RC1A027NBEA`](https://fred.stlouisfed.org/series/A019RC1A027NBEA)). Chart inspired by Fig. 19.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Remind the room of the definition: the trade balance, or net exports, is exports minus imports. Positive is a surplus, negative a deficit.

How to read it: the U.S. trade balance as a percent of GDP. Above the dashed zero line exports exceed imports; below it imports exceed exports. The slider picks the first year of a window that ends in 2025; the window is shaded, the dotted line is the average trade balance over the window, and the title reports that average and the number of deficit years.

Do live:

1. Start at 1976: an average of −2.55 percent of GDP, deficits in 50 of 50 years.
2. Move the slider to 1950: the average over 1950–2025 is still negative, about −1.5 percent. Trade has not balanced over 75 years.
3. Move to 2000 and 2010: the deficits of the 2000s were the largest.

Point at the two waves: about 3 percent of GDP in 1987 and 5.7 percent in 2006, and close to 3 percent since 2009.

## The deficit grew in two waves and has stayed near 3% of GDP since 2009

- The **trade balance** is exports minus imports. Below zero, it is a deficit.
- 1950 to 1975: a surplus in [23 of 26] years. After 1975: none.
- The largest deficit was [5.7%] of GDP, in 2006. In that year Americans used 105.7% of what they produced.

[A deficit means that a country uses more goods than it makes. The rest comes from abroad, on credit.]

In 2023 to 2025 the average balance was −2.91 percent of GDP.

Numbers: the book chapter's Fig. 2 key numbers. The textbook says 5.6 percent for 2006; the data have been revised since, and the current figure is 5.69 percent. The three deficit years before 1976 were 1953, 1972 and 1974.

The 105.7 percent comes straight from the national income identity of Act II: NX = Y − (C + I + G), so with a deficit of 5.7 percent of GDP, domestic uses C + I + G were 105.7 percent of GDP.

Beyond the U.S. (fig. 2b in the book chapter, left out here): among the G7, only the U.S. and the U.K. ran deficits on average from 1976 to 2024. The U.S. average, −2.55 percent, is by far the largest; Germany's surplus, +1.95 percent, is the largest.

Ask: if the U.S. borrows every year, who is lending? The next question of the notebook looks for them.

## The other side of a deficit

[Notebook question 2 · 3.5 minutes]

[In 2005, Germany had a trade surplus of 9.1 percent of its own GDP, and China one of 4.4 percent. All numbers use international prices, the same for every country.]

1. **Predict.** As a part of U.S. GDP, which surplus was larger? With Japan, did they cover a quarter, three quarters, or all of the U.S. deficit?
2. **Test.** Compare the two bars of each country. Then write 2023 in the place of 2005.
3. **Explain.** Why do the two bars of one country tell different stories?

[**Finished early?** Write 2000. Which country had the largest surplus then?]

The bars in percent of the GDP of the United States have one common unit, so students can add them. The Penn World Table uses international prices. Its deficit for the United States in 2005, 8.0 percent, is larger than the one in national prices.

The next slides give the answer. Collect predictions first.

## The surplus of China was smaller for China, and larger for the world

| 2005, international prices | % of own GDP | % of U.S. GDP |
|:-----------------------------|:------------------:|:------------------:|
| Germany | +9.1% | +1.9% |
| China | +4.4% | [+2.6%] |
| Japan | +4.0% | +1.3% |
| United States | −8.0% | [−8.0%] |

- At these prices, China has almost three times the GDP of Germany.
- The three covered 5.8 of the 8.0 points, almost three quarters.

[Every import is the export of another country, so the balances of the world add up to zero: $NX_{US} = -NX_{RoW}$.]

Start with the predictions of the room. RoW is the rest of the world, and NX is net exports.

The row of the United States says 8.0 percent, and Fig. 2 says 5.7 percent. Fig. 2 uses national prices, and this table uses international prices.

The exact numbers: 1.91, 2.56, and 1.29 percent of the GDP of the United States, together 5.76 of 8.02, which is 72 percent.

In 2023 the deficit was 5.4 percent of GDP. China covered 4.4, Germany 0.9, and Japan 0.1. Together this is 5.5, a little more than all of it, because other countries, such as France, had deficits too.

The fast student with 2000: Japan had the largest surplus, 1.6 percent of the GDP of the United States. China had 0.6, and Germany 0.3.

These numbers use the international prices of the Penn World Table: the same price for the same good in every country. These prices make the economy of China larger than market exchange rates do. So do not say that China had the larger surplus in dollars. In national prices, the surplus was 5.4 percent of GDP in China and 5.0 in Germany, and the deficit of the United States was 5.7 percent, as in Fig. 2.

## In 2023, China covered the largest part of the U.S. deficit

[Data: Groningen Growth and Development Centre, [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`csh_c`, `csh_i`, `csh_g`, `cgdpo`; Feenstra, Inklaar and Timmer 2015). Chart inspired by Fig. 19.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same two bars as in question 2, for every year.

How to read it: for each country, two bars. The blue bar is the trade balance as a share of the country's own GDP. The green bar rescales it to a share of U.S. GDP, so that the green bars can be added up and compared with the U.S. deficit. The U.S. bars are equal by construction. The Penn World Table does not report net exports directly; the book chapter computes them as 1 − c − i − g from the GDP shares of consumption, investment and government purchases. The slider picks the year.

Do live:

1. Start at 2023: the U.S. deficit is 5.4 percent of GDP in this source, and China's surplus is the largest, 4.42 percent of U.S. GDP.
2. Move to 2005 and 2000: before 2005, Japan's or Germany's green bar was the largest.
3. Point at Germany: its blue bar is tall (a large surplus for its own size) but its green bar is short, because Germany is much smaller than the U.S.

Since 2017 China's economy at PPP is larger than the U.S. economy in PWT 11.0, so China's green bar is now taller than its blue bar.

## The balances of five large countries almost add up to zero

- 2023: the U.S. had a deficit of [5.4%] of its GDP. China, Germany, and Japan had surpluses of [5.5%] together, and France a deficit of 0.4%.
- The rule behind it: world trade balances add up to zero.
- A data lesson: the bars of the textbook have the title 2019, but they match the data of [2017].

[Always check which year, and which version of a dataset, a figure really shows.]

The four other countries together, France included, had +5.08 percent of the GDP of the United States in 2023, against −5.38.

Numbers: the book chapter's Fig. 3 key numbers. In 2017 (PWT 10.01) the U.S. deficit was 3.96 percent of U.S. GDP and the balances of the four others together +4.62 percent.

The detective story: the textbook's figure says 2019, but its bars (U.S. −4.0, Japan 1.8, China 3.0, France −2.9, Germany 7.0) match the 2017 values of PWT 10.01 within 0.05 points. The 2019 values do not: Germany 5.3, not 7.0; China 2.1, not 3.0. Probably a figure left over from an earlier edition. And a newer version of the same table changes the numbers again: in PWT 11.0, Japan's 2019 surplus is almost zero (0.14).

Ask the policy students: when you quote a number in a memo, how often do you check the vintage of the data?

## Most countries buy more than they sell

[Only a few countries, such as the United States, buy more from the world than they sell.]

[In 2023, [123 of 185] economies had a trade deficit. The surpluses belong to a few large sellers: China, Germany, the Netherlands, and the oil exporters. Deficits are the rule, not the exception.]

Ask first: which part of the economies of the world has a trade deficit in a typical year? A quarter, half, or two thirds?

In 1990 it was 113 of 182 economies. The numbers come from the Penn World Table, and the map after this slide shows all of them, for home.

If most countries have deficits, a deficit alone cannot be the sign of a weak economy. What matters is how it is financed, and what it pays for. This is Act II.

## About two in three economies run trade deficits

[Data: Groningen Growth and Development Centre, [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`csh_c`, `csh_i`, `csh_g`; Feenstra, Inklaar and Timmer 2015). Map inspired by Fig. 19.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the map of the numbers on the slide before.

How to read it: every economy in PWT 11.0, colored by its trade balance as a percent of its own GDP. Blue is a surplus, red a deficit. The color scale stops at ±20 percent, so that a few extreme values do not wash out the rest. The play button runs the years from 1990 to 2023; the slider below the map picks one year.

Do live:

1. Press play and watch China, Germany and the oil exporters turn blue.
2. Stop at 2023 and hover over a few countries: the U.S., China, Germany, Saudi Arabia.
3. Hover over a small island economy: some PWT balances are beyond −60 percent of GDP, because their consumption and investment shares are large and poorly measured.

## Many small deficits are offset by a few large surpluses

- Deficits: [113 of 182] economies in 1990, [123 of 185] in 2023.
- The surplus economies are few but large: China, Germany, the Netherlands, the oil exporters.
- In the data, the balances of all countries do not add up to zero. In 2023 they sum to [+3.9%] of U.S. GDP.

[World trade must balance; world trade statistics do not. Measured trade has errors.]

Numbers: the map's title in the book chapter (113 of 182 in 1990, 123 of 185 in 2023) and its "What to notice" (+3.9 percent of U.S. GDP in 2023).

Why the sum is not zero: exports and imports are measured by different agencies in different countries, goods in transit are counted at different dates, and the PWT balances are computed as a residual, 1 − c − i − g, so any error in the three shares ends up in the trade balance. The IMF's world current account has the same problem.

Ask: does it matter that most countries run deficits? Not by itself: what matters is how each deficit is financed and what it pays for. That is Act II.

# Why countries trade

[Act II]

## A trade deficit means a country uses more than it produces

$$Y = C + I + G + NX, \qquad NX \equiv EX - IM$$

$$NX = Y - (C + I + G) \qquad\Longrightarrow\qquad NX  Y$$

[Production $Y$ minus the use at home, consumption, investment, and government, is what is left for the world. When a loan is repaid, the sign must flip.]

EX is exports, IM is imports, and NX is net exports, the trade balance. When the borrowing is repaid, a country makes more than it uses for a while: C + I + G < Y.

Start from the national income identity. Why net exports and not exports? C + I + G includes goods made abroad, which are not part of domestic production, so imports are subtracted; goods made at home and sold abroad are production that appears in no domestic spending, so exports are added.

Subtract C + I + G from both sides. The sum C + I + G is domestic absorption: everything households, firms and the government use at home. A deficit means absorption exceeds production; the extra goods come from abroad.

Example from the book chapter's Check 1: Y = 100, C = 70, I = 20, G = 15. Then C + I + G = 105 > 100, and NX = −5, a deficit of 5 percent of GDP. The U.S. in 2006: 105.7 percent.

In shares of GDP: nx = 1 − c − i − g. That is how the book chapter computes the trade balances of the Penn World Table in Figs. 3 and 4.

## The trade deficit and foreign borrowing are the same thing, seen from two sides

$$I = \underset{\text{private saving } (T\text{: taxes})}{(Y - T - C)} + \underset{\text{government saving}}{(T - G)} + \underset{\text{foreign saving}}{(IM - EX)}$$

$$S \equiv (Y - T - C) + (T - G) \qquad\Longrightarrow\qquad \underset{\text{trade balance}}{NX} = \underset{\text{lending to the world}}{S - I}$$

[Goods flow in, and promises to pay flow out. A country with $NX < 0$ invests more than it saves, and foreigners lend it the difference.]

T is taxes, and S is the saving of the whole country, of households and of the government. The usual name of S − I is net capital outflow.

Derivation, in three steps (the book chapter has them in full):

1. Solve the identity for investment: I = Y − C − G − NX.
2. Subtract and add taxes T: I = (Y − T − C) + (T − G) − NX. Write −NX as IM − EX.
3. The taxes cancel inside domestic saving, S = Y − C − G, so I = S − NX, that is NX = S − I.

Every unit of investment is paid for by one of three savers: households, the government or foreigners. Net capital outflow, S − I, is what the country lends to the rest of the world, net. A deficit country receives more goods than it ships, and in exchange it sends bonds, shares or dollars. Even dollars are a claim on future U.S. goods.

The identity does not say what causes what. A spending boom at home can open a deficit; cheap credit from abroad can also feed a spending boom. The data in Act III look at which story fits.

## Islandia in numbers: foreigners pay for 5 of the 20 units of investment

| Islandia produces $Y = 100$ | value |
|----------------------------------------------|:------------------:|
| Consumption $C$, investment $I$, government purchases $G$, taxes $T$ | 70, 20, 15, 12 |
| Trade balance $NX = Y - (C + I + G)$ | [−5] |
| Private saving $Y - T - C$ | 18 |
| Government saving $T - G$ | −3 |
| Foreign saving $-NX$ | 5 |
| Investment = 18 − 3 + 5 | [20] |

[Three savers pay for investment: households, the government, and foreigners.]

The next question of the notebook uses this economy. Islandia is the imaginary country of the book.

Domestic saving S is 18 − 3 = 15, and S − I = 15 − 20 = −5: the same trade balance.

This is the book chapter's Check 1, a made-up economy. Go row by row and ask the room to compute each line before you reveal it.

The government runs a budget deficit of 3 (T − G = 12 − 15), so it absorbs 3 of the households' 18 units of saving. Domestic saving is 15, investment 20, and the gap of 5 is filled by foreigners: the trade deficit.

If a student asks: with purchases of 12 and nothing else changed, the budget is balanced and NX rises by 3, to −2. But "nothing else changed" is a strong assumption, and the question tests another one.

## A tax cut that nobody spends

[Notebook question 3 · 3 minutes]

[The government of Islandia lowers taxes by 5, from 12 to 7. Its own purchases stay the same. Households do not change their consumption.]

1. **Predict.** The trade deficit is 5 today. Does it grow to 10, stay at 5, or fall to 0?
2. **Test.** Move the slider **T** from 12 to 7.
3. **Explain.** The government has a larger deficit now. Who lends the money?

[**Finished early?** Now households spend the tax cut: move **C** from 70 to 75. What happens to the trade deficit?]

This is the economy of the table on the slide before. Hint: what do households do with 5 more, if they do not spend them?

The next slides give the answer. Collect predictions first.

## The trade deficit stays at 5, because households lend to their own government

| Islandia | Private saving | Government saving | Investment | Trade balance |
|:----------------------------|:------:|:------:|:------:|:------:|
| Taxes of 12 | 18 | −3 | 20 | −5 |
| Taxes of 7, saved | [23] | [−8] | 20 | [−5] |
| Taxes of 7, spent | 18 | −8 | 20 | [−10] |

- If households save the tax cut, they can lend it to the government.
- If they spend it, foreigners lend the 5.

[A budget deficit is paid with private saving, less investment, or borrowing abroad.]

Start with the predictions of the room. Many students say 10, because they have heard that a budget deficit and a trade deficit go together. This is true only in the last row.

The identity NX = S − I holds in every row. It does not tell what households do. The fast student finds the last row with C = 75.

There is a third case: investment falls by 5. Then the trade deficit also stays at 5, and the country has fewer machines later.

Name the case of the last row now: twin deficits. Act III looks for them in the data.

## The identity holds every year, but it does not say which term adjusts

| A change of 1 point of GDP in … | holding fixed … | effect |
|--------------------------------------------------|----------------------------|-----------------------------|
| budget deficit $G - T$ up | private saving and $I$ | $NX$ down 1: **twin deficits** |
| budget deficit $G - T$ up | private saving and $NX$ | $I$ down 1: crowding out at home |
| investment $I$ up | $S$ | $NX$ down 1: foreigners finance it |
| private saving up | $I$ and $T - G$ | $NX$ up 1: the country lends abroad |

[Each row says what the identity allows. None of them says what people will do.]

This is the book chapter's comparative-statics table for NX = S − I. For home: the same idea as in question 3, for all terms.

Each row is a statement about what the identity allows, under a "holding fixed" assumption. None of them is a prediction of behavior.

Split domestic saving into its parts: NX = (Y − T − C − I) + (T − G). If private saving minus investment stays roughly constant, the trade balance moves with the budget balance: the twin deficits of Fig. 5.

Two cases we test in Act III: China invests a lot and still runs a surplus, because it saves even more (Fig. 4); and the large U.S. budget deficits of the 1980s and 2000s came mostly with larger trade deficits, not with lower investment (Fig. 5).

## Deficits add up to a foreign debt, and in present value trade must balance

$$F_t = (1 + \bar{r})\,F_{t-1} + NX_t \qquad\Longrightarrow\qquad \sum_{t=1}^{\text{last year}}\frac{NX_t}{(1 + \bar{r})^t} = -F_0$$

- $F_t$: **net foreign assets**, what a country owns abroad minus what it owes. Below zero, it is a foreign debt.
- $\bar{r}$: the return on these assets, or the interest on the debt.
- Each deficit makes $F$ smaller, and each surplus makes it larger.

[A country that starts with nothing must match a deficit today with surpluses later, of the same present value.]

F_t is net foreign assets at the end of year t: what residents own abroad minus what foreigners own at home. The data call it the net international investment position (Fig. 6). When F is negative, −F is the net foreign debt. The return on foreign assets is r̄.

The first equation: the current account, NX plus the income on foreign assets, is new lending to the world, so it adds to the stock. With r̄ = 0, the stock is just the starting stock plus the sum of all trade balances since: the dotted line of Fig. 6.

The second equation: divide the first one by (1 + r̄)^t, add up from t = 1 to T, and almost every term cancels. No lender lets a debt grow forever without repayment, and no country gives goods away forever, so the present value of the final stock is zero. What is left is the country's intertemporal budget constraint. The math is the same as the government's budget constraint in Chapter 18, applied to the whole country.

Check 3: borrow 50 in year 1, repay 52.5 in year 2 at 5 percent; the present value of the two trade balances is exactly zero.

## Gains from exchange: two islands swap fish for bananas, and both eat better

| Per person, each year | island 1 | island 2 |
|---|:---:|:---:|
| Endowment: bananas, fish | 200, 800 | 800, 200 |
| Meals without trade: $\min(\text{bananas}, \text{fish})$ | 200 | 200 |
| Swap one for one | 300 fish → 300 bananas | 300 bananas → 300 fish |
| Bananas and fish after the swap | 500, 500 | 500, 500 |
| Meals with trade | [500] | [500] |

[Nothing more is produced, yet both islands gain: each good moves to the people who value it more at the margin.]

The setup: two islands with the same population; people want bananas and fish in equal amounts (think of a meal as one banana with one fish); nothing is produced, each person simply receives an endowment. The numbers are the book chapter's (the textbook's version uses 250 and 750; the logic is identical).

Island 1 swaps q fish for q bananas: 200 + q = 800 − q, so q = 300. In general, with endowments (a, b) and (b, a), the swap is (b − a)/2.

Two points to make:

1. Trade between countries works like trade between people. Inside a country we specialize and buy almost everything we consume from others; nobody makes everything alone.
2. This trade is balanced: each island ships as much as it receives every year, so NX = 0. Deficits need trade across time: the next slide.

## Trade across time: Oddtopia lends in its good year, and gets the loan back in its bad year

| Year | 1 | 2 | 3 | 4 |
|----------------------------------------|:-----:|:-----:|:-----:|:-----:|
| Harvest of Oddtopia | 100 | 0 | 100 | 0 |
| Harvest of Eventopia | 0 | 100 | 0 | 100 |
| Each island eats | [50] | [50] | [50] | [50] |
| Trade balance of Oddtopia, $NX = Y - C$ | +50 | −50 | +50 | −50 |
| Foreign assets of Oddtopia, $F_t$ | 50 | 0 | 50 | 0 |

[Trade shares the risk of a bad harvest. Each island eats every year, and its trade balances add up to zero.]

Start with year 1. Eventopia has no harvest, so it borrows 50 bushels from Oddtopia. In year 2 it pays them back, and this repayment is the deficit of Oddtopia. So a deficit is a new loan, or an old one that comes back.

The setup: one good, wheat, which cannot be stored; Oddtopia harvests 100 bushels in odd years and nothing in even years, Eventopia the opposite. People prefer a smooth path of consumption (diminishing marginal utility, the consumption smoothing of Chapter 16). No investment, no government, and a loan is repaid with no interest, r̄ = 0.

With I = G = 0, the identity says NX = Y − C. The world harvest is 100 every year, so each island eats 50. In odd years Oddtopia ships 50 bushels to Eventopia and gets a promise to be repaid; in even years the promise is honored. Eventopia's row is the mirror image, so the two balances add to zero in every year.

The book chapter rebuilds this table (Table 19.1 in Jones 2024) with its accounting functions and checks it against the textbook.

The point for the data: a country should borrow, and run deficits, when its income is temporarily low, when it expects to grow faster than the rest of the world, or when it has good investment projects.

## A trade deficit is not a score of who is winning

[A trade deficit means that a country is losing.]

[A deficit is a loan, or a loan that comes back. Eventopia borrows in year 1, and with this loan its people can eat. Two questions decide if a deficit is good or bad: what does it pay for, and can the country repay it?]

The scoreboard view of trade, exports good, imports bad, is the most common error in public debate about trade. In the national accounts a deficit is borrowing, not a loss.

When can a deficit be a problem? When it finances consumption that is not backed by future income, when the lending can stop suddenly (the sudden stops of emerging markets, Chapter 20), or when the debt grows faster than the economy.

When is it fine, or even good? When it smooths a temporary shortfall (Eventopia in year 1), or finances investment that pays for itself, or a country expects to be much richer later.

Ask: is a student loan "losing"? Same logic, one person instead of a country.

## Trade with production: the North is better at making both goods

- Two countries, the **North** and the **South**. Two goods, apples and computers.
- Workers choose their job at home. They cannot cross the border.
- Everyone spends half of the income on each good.
- A worker in the North makes more apples *and* more computers than one in the South.

[Can trade make both countries better off?]

This is the model of the next two questions of the notebook, so take a minute for the rules.

Ask for a vote before the next slides: yes, no, only the South? Many students say only the South can gain, or that the North has nothing to gain from trading with a less productive country. Collect the reasons.

The model in one sentence: two countries, two goods (apples and computers), labor is the only input, workers can switch sectors at home but cannot cross the border, and everyone spends half of income on each good.

## A computer costs 10 apples in the North, and 50 in the South

| | North | South | North ÷ South |
|---|:---:|:---:|:---:|
| Workers $L$ | 100 | 400 | |
| Apples per worker $x$ | 160 | 100 | 1.6 |
| Computers per worker $z$ | 16 | 2 | [8] |
| Apples given up for one computer, $x/z$ | [10] | [50] | |

[What counts is the **opportunity cost**: what you give up. The North has a **comparative advantage** in computers, and the South has it in apples.]

The North has an absolute advantage in both goods: its workers make more of each. Comparative advantage looks at the last row only.

The textbook's numbers (Table 19.2 in Jones 2024), as in the book chapter.

The North leads in both goods, but by much more in computers (8 times) than in apples (1.6 times). Cross-multiply: z_n/z_s > x_n/x_s is the same as x_s/z_s > x_n/z_n. To make one more computer, the North gives up 10 apples and the South 50.

Under autarky (each country closed), both sectors must pay the same wage: a worker earns x apples in the apple sector and p z in the computer sector, so w = x and p = x/z. The price of a computer equals its opportunity cost: 10 apples in the North, 50 in the South. Each country puts half its workers in each sector.

Autarky consumption per person: the North 80 apples and 8 computers; the South 50 apples and 1 computer.

## With free trade, each country makes only the good of its comparative advantage

| Per person | North alone | North, with trade | South alone | South, with trade |
|------------------------------|:-------------:|:-------------:|:-------------:|:-------------:|
| Price of a computer (apples) | 10 | 25 | 50 | 25 |
| Wage (apples) | 160 | [400] | 100 | 100 |
| Apples | 80 | [200] | 50 | 50 |
| Computers | 8 | 8 | 1 | [2] |

[Each country has more of the good that it imports, and no less of the good that it makes. Both gain.]

World output rises from 28,000 to 40,000 apples and from 1,200 to 1,600 computers. "Alone" means without trade. The book calls it autarky.

Go back to the question of the setup: both countries gain, the North included.

Arbitrage: under autarky a computer costs 10 apples in the North and 50 in the South, so a trader could buy computers in the North and sell them in the South. With free trade there is one world price. Guess: the North makes only computers (1,600 of them) and the South only apples (40,000).

The world price: half of world spending goes to each good, so both goods have the same total value, and p = 40,000/1,600 = 25 apples. A northern worker makes 16 computers worth 25 apples each: a wage of 400 apples. A southern worker still makes 100 apples.

Both markets clear (checked in the book chapter): computers demanded 1,600 = supplied; apples 40,000 = 40,000.

The textbook makes a point worth repeating for the South: trade "pushes" its workers out of computers into farming. Is the South worse off? No: it is cheaper to buy computers from the North at 25 apples than to make them at 50.

## Three hundred new workers in the South

[Notebook question 4 · 4 minutes]

[The North has 100 workers and makes computers. The South has 400 workers and makes apples. Now 300 more workers join the South.]

1. **Predict.** Who has more to consume after this: each person in the North, each person in the South, or both?
2. **Test.** Move the slider **L_s**, the workers of the South, from 400 to 700.
3. **Explain.** What happens to the price of a computer? Who sells computers, and who buys them?

[**Finished early?** Move **L_s** to 800. What is left of the gain of the South?]

The question is about each person, not about the whole country. Hint: more workers in the South grow more apples. What happens to the value of one apple?

The next slides give the answer. Collect predictions first.

## More apples in the world make computers dearer: the North gains, and the South loses

$$p = \frac{\text{all apples}}{\text{all computers}} = \frac{L_s\,x_s}{L_n\,z_n} = \frac{700 \times 100}{100 \times 16} = 43.75$$

| Per person | 400 in the South | 700 in the South |
|:------------------------------|:------:|:------:|
| Price of a computer (apples) | 25 | [43.75] |
| Apples in the North | 200 | [350] |
| Computers in the South | 2 | [1.14] |

[What a country sells becomes cheaper when it sells more of it. The South is still better off than alone, with 1 computer.]

Start with the predictions of the room.

The rule for the price: everyone spends half of the income on each good, so all apples together are worth as much as all computers together. The price of a computer is the number of apples divided by the number of computers.

Each person in the South still makes 100 apples, but 100 apples buy fewer computers now. The South as a whole still gets 800 computers, for 700 people and not for 400.

The fast student with 800: the price is 50, the same as in the South alone. Its people have 1 computer each, and trade gives them nothing. With even more people, the South makes some computers too, and the price stays at 50. The small country gains the most.

The next slide, for home, has the condition for the price in general.

## The world price lies between the prices without trade

$$p = \frac{L_s\,x_s}{L_n\,z_n} = \frac{40{,}000}{1{,}600} = 25$$

$$\frac{x_s}{z_s} = 50 \;>\; p = 25 \;>\; \frac{x_n}{z_n} = 10$$

[Each country buys its import at a price below its own cost of making it. That is the source of the gains.]

Line 1: world income in apples is the value of everything produced, L_s x_s + p L_n z_n. Half is spent on computers, and computers bought equal computers made: p L_n z_n = ½(L_s x_s + p L_n z_n), so p = L_s x_s/(L_n z_n).

Line 2: check the guess. Northern workers stay in computers only if p z_n ≥ x_n, that is p ≥ x_n/z_n = 10. Southern workers stay in apples only if x_s ≥ p z_s, that is p ≤ x_s/z_s = 50. With 50 > 25 > 10, complete specialization is the outcome. If the South were so large that p rose above 50, southern workers would also make some computers and the South would keep its price without trade. The fast student of question 4 reaches this limit with 800 workers.

This is the textbook's hard exercise in algebraic form; the book chapter derives it step by step.

## Better computer factories in the North

[Notebook question 5 · 3 minutes]

[Each worker in the North now makes 24 computers a year, and not 16. In the South, nothing changes.]

1. **Predict.** Who has more computers after this: only the people of the North, both sides by the same percent, or mostly the North?
2. **Test.** Move the slider **z_n** from 16 to 24.
3. **Explain.** What happens to the price of a computer? Who makes computers, and who buys them?

[**Finished early?** Move **z_n** back to 16. Then the South learns to make computers: move **z_s** from 2 to 4. Why does its gain from trade disappear?]

Let students compare the bars of computers only. Apples do not change.

The next slides give the answer. Collect predictions first.

## Both sides have 50 percent more computers: the price carries the progress abroad

| Per person | 16 computers a worker | 24 computers a worker |
|:------------------------------|:------:|:------:|
| Price of a computer (apples) | 25 | [16.7] |
| Apples in the North, and in the South | 200, and 50 | 200, and 50 |
| Computers in the North | 8 | [12] |
| Computers in the South | 2 | [3] |

[Computers become cheaper everywhere. So the South gains by the same percent as the North.]

Start with the predictions of the room. Many students expect a gain only for the North.

The numbers: 40,000 apples divided by 2,400 computers is 16.7 apples. A worker in the North makes 24 computers of 16.7 apples each, so the wage stays at 400 apples.

The fast student: when the South makes 4 computers a worker, a computer costs it 25 apples at home, the same as on the world market. So it gains nothing from trade any more. Nobody in the South is poorer: each person has 50 apples and 2 computers, as before. Trade pays because countries are different.

The general rule: when z_n rises by 1 percent, the price falls by 1 percent, and computers per person rise by 1 percent in both countries. The wage of the North and all apples stay the same.

Take logs of the free-trade results: ln p = ln L_s + ln x_s − ln L_n − ln z_n, so each elasticity is a coefficient. They hold as long as the specialization condition holds.

Check in the book chapter: raising z_n by 1 percent lowers the price by 0.99 percent (an elasticity describes very small changes) and raises computers per person by 1.00 percent in both countries; the wage and apples are unchanged.

This is the textbook's exercise 5 (z_n from 16 to 20): the world price falls to 40,000/2,000 = 20 apples, and the condition still holds, 50 > 20 > 8.

The other rows of the book chapter's table: a rise in southern apple productivity x_s raises p, the northern wage and southern apples; more northern workers lower the northern wage; more southern workers raise it.

## Being better at everything does not remove the gains from trade

[A country that is better at everything has nothing to gain from trade.]

[The North is better at both goods, but with trade its people eat 200 apples and not 80. At home, an apple costs 1/10 of a computer. From the South, it costs only [1/25]. Trade follows comparative advantage.]

The textbook's review question 4 asks exactly this. Absolute advantage (who makes more per worker) decides where incomes are high. Comparative advantage (who gives up less of the other good) decides who exports what.

An everyday version: a lawyer who types faster than her assistant still hires the assistant, because an hour of her time is worth more in court.

The opposite mistake is just as common: "a poor country cannot compete with a rich one". The South also gains (2 computers instead of 1), because it has a comparative advantage in apples.

## Free migration follows absolute advantage, and the gains go to the migrants

| Apples and computers for one worker | alone | free trade | free migration |
|----------------------------------------|:-----------:|:-----------:|:--------------:|
| Born in the North | 80 and 8 | [200] and 8 | 80 and 8 |
| Born in the South | 50 and 1 | 50 and 2 | [80] and [8] |

[If workers can move, all 500 use the technology of the North. The world makes the same 40,000 apples, and 4,000 computers and not 1,600.]

Workers go where they can make more of everything. This is absolute advantage.

Now let workers move instead of goods. Technologies stay where they are, and production has constant returns, so output per worker does not depend on how many workers a country has.

The northern wage under free trade is 400 apples, four times the southern 100. Since the North is more productive in both goods, a worker makes more of either good there, and the South empties out. The world becomes the North under autarky with 500 workers: w = 160, p = 10, everybody eats 80 apples and has 8 computers (Table 19.5 in Jones 2024, recomputed in the book chapter).

Northerners are back at their autarky bundle: the newcomers do not change their productivity. So northerners prefer free trade (200 apples) to free migration (80 apples).

The link to growth chapters: poor countries are poor mostly because of low total factor productivity (Chapters 4 and 5). Moving capital to a low-productivity place leaves the problem in place; moving workers to where productivity is high attacks it directly.

## The winners from migration could compensate the losers and still gain

- From free trade to free migration, each of the 100 northerners loses 120 apples: [12,000] in all.
- Each of the 400 migrants gains 30 apples and 6 computers: 12,000 apples **and 2,400 computers** in all.
- A fee of [30 apples] per migrant gives each northerner back exactly 200 apples and 8 computers; each migrant still has 50 apples and 8 computers, four times the computers of free trade.

[When the gains are larger than the losses, a transfer can make everyone better off. In practice, the transfer is the hard part.]

Numbers: the book chapter's compensation check (apples eaten 40,000 = apples produced 40,000). This is the textbook's exercise on an entrance fee.

The same logic applies to trade in goods. In the model, apple growers in the North become computer makers overnight and nobody loses. In reality, switching jobs takes time and new skills, so trade creates winners and losers inside each country. The winners could, in principle, compensate the losers through retraining and a social safety net. Whether they actually do is a policy question: Act III.

# Deficits, debt and policy

[Act III]

## Test 1: do fast-growing countries borrow?

[Consumption smoothing says that a country expecting to be much richer tomorrow should borrow today. Do the fastest-growing economies run trade deficits?]

[Predict for China, India, Singapore, Ireland and South Korea, 2000–2023: how many of the five ran trade deficits on average? Write down a number from 0 to 5.]

The idea comes from the two islands and from the permanent-income view of consumption (Chapter 16): a student who expects a high income later borrows today. A country that expects rapid growth should do the same, and run trade deficits.

This slide and the next four are for home. The class version goes to the result for all countries.

Collect predictions by show of hands: how many say 4 or 5 deficits? How many say 0 or 1?

## Four of the five fast growers ran trade surpluses, not deficits

[Data: Groningen Growth and Development Centre, [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`csh_c`, `csh_i`, `csh_g`; Feenstra, Inklaar and Timmer 2015). Chart inspired by Fig. 19.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: each bar is the simple average of a country's yearly trade balance, as a percent of its own GDP, from 2000 to the last year chosen on the slider. The title counts the surplus countries.

Do live:

1. Start at 2023: 4 of 5 economies ran surpluses on average. Only India ran a deficit.
2. Move the last year to 2017: this is the window that reproduces the textbook's bars.
3. Point at Singapore and Ireland: very large averages, very sensitive to the window (next slide).

## The fast growers lent to the world, the opposite of what smoothing predicts

- 2000–2023: [4 of 5] ran surpluses; India is the only deficit country in every window.
- China invests a lot, and saves even more: $S > I$, so $NX > 0$.
- Perhaps causality runs the other way: countries that push their firms to export may grow faster.
- The average of Singapore falls from [19.3%] to 10.6% if the window starts in 1990.

[A single average can hide big swings. Before you trust it, look at the years behind it.]

Reveal the predictions: most rooms predict several deficits; the answer is one.

Numbers: the book chapter's Fig. 4 prose and key numbers. The textbook's title says 2000–2019 and its text 1990–2019, but only the window 2000–2017 reproduces its bars within 0.05 points (China 2.9, India −0.4, Singapore 16.1, Ireland 22.8, South Korea 3.5). The 1990–2019 window would give Singapore 7.6.

Why the swings (fig. 4b in the book chapter, left out here): Singapore's balance jumps from −33 percent of GDP in 1993 to +15 percent in 1998; it is a trading hub whose exports and imports were each two to three times its GDP, so its balance is a small difference between two huge numbers. Ireland's swings from 32 percent in 2018 to 7 percent in 2019 and 50 percent in 2022, because multinationals book much of their production and profits there.

The textbook's alternative story: export promotion, with subsidies to exporters, could produce both fast growth and a trade surplus. The data here cannot separate the two stories.

## Test 1, again: the textbook picked five countries

[If we look at every economy, not just five hand-picked ones, do faster growers run smaller or larger trade balances?]

A fair test uses all economies. Ask: will the fitted line slope up (fast growers lend) or down (fast growers borrow, as smoothing predicts)?

## Across 176 economies, faster growth goes with slightly smaller trade balances

[Data: Groningen Growth and Development Centre, [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`csh_c`, `csh_i`, `csh_g`, `rgdpna`, `pop`; Feenstra, Inklaar and Timmer 2015). Chart inspired by Fig. 19.4 and Chapter 19 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: one dot per economy. Horizontal axis: average annual growth of real GDP per person, 2000–2023. Vertical axis: the average trade balance over the same years, percent of GDP. The textbook's five are labeled in green; the line is an ordinary least squares fit over all economies.

Data choice to mention: six tiny island and financial economies (Bermuda, Anguilla, Barbados, Montserrat, St. Kitts and Nevis, Turks and Caicos) are set aside, because their PWT "balances" of −40 to −2,200 percent of GDP are measurement problems, not trade deficits.

Do live: hover over the textbook's five, then over the fast growers with deficits: Ethiopia, Cambodia, Armenia.

## Do fast growers have trade deficits? Most of them do

- The idea of the two islands: a country that will be richer tomorrow should borrow today.
- From 2000 to 2023, 28 economies grew faster than 4% a year. Only [5] had surpluses, one of them China.
- Singapore, South Korea, and Ireland lent too, but grew by only about 3%.
- Across 176 economies the link is weak: the correlation is [−0.22].

[Five famous countries can tell another story than all countries together.]

The fitted line of the figure slopes down: 1.5 points less trade balance for each point of faster growth. The five countries of the textbook are China, India, Singapore, Ireland, and South Korea. Among them, only India had a deficit on average. Growth here is growth of real GDP per person. Of the five, only China (7.4 percent a year) and India (4.7) are among the 28. Ireland grew by 3.4 percent, South Korea by 3.1, and Singapore by 2.8. The other four of the 28 with a surplus are Vietnam, Azerbaijan, Kazakhstan, and Turkmenistan. A trade deficit is not always a loan: some of these countries received aid.

Numbers: the scatter's title (176 economies, slope −1.5) and the book chapter's printed correlation (−0.22) and "What to notice" (28 fast growers, 5 surpluses).

Many of the fast growers with deficits are poor economies that borrowed or received aid: Ethiopia, Cambodia, Armenia. That fits the smoothing story better.

Caveat for the room: this is a correlation across countries, not a causal estimate. Growth and the trade balance both depend on saving, investment, aid, oil prices and policy.

## Test 2: the twin deficits

[When the U.S. budget deficit jumped in the 1980s, what paid for the extra government borrowing?]

[Predict: from 1979 to 1986, did U.S. investment fall by as much as the budget deficit rose, or did the trade deficit rise instead?]

Recall the identity table of Act II: a higher budget deficit must be matched by more private saving, less investment (crowding out at home) or more borrowing abroad (a larger trade deficit). Ask the room to pick one before the chart.

## Twice, a rising U.S. budget deficit came with a rising trade deficit

[Data: U.S. Bureau of Economic Analysis, National Income and Product Accounts, via FRED ([`GPDIA`](https://fred.stlouisfed.org/series/GPDIA), [`FGDEF`](https://fred.stlouisfed.org/series/FGDEF), [`GDP`](https://fred.stlouisfed.org/series/GDP), [`A019RC1A027NBEA`](https://fred.stlouisfed.org/series/A019RC1A027NBEA), [`GDPA`](https://fred.stlouisfed.org/series/GDPA)). Chart inspired by Fig. 19.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: four lines, each a percent of GDP. Private investment, the federal budget deficit, the trade deficit, and, dotted, domestic saving S = I + NX. The gap between saving and investment is exactly the trade deficit. The slider picks an episode, shaded; the title reports how much each line changed from its first to its last year.

Do live:

1. "1980s: 1979 to 1986": budget deficit +2.9, trade deficit +2.0, investment −2.0 points.
2. "2000s: 2000 to 2006": budget deficit +3.2, trade deficit +2.0, investment −0.3.
3. "Great Recession: 2007 to 2010": the twins split.
4. "Covid-19: 2019 to 2021": the budget deficit jumps by more than 7 points.

Click "Domestic saving" in the legend to hide it.

## Twice, foreigners financed much of a larger budget deficit

| Change in points of GDP | Budget deficit | Trade deficit | Investment |
|:---------------------|:------:|:------:|:------:|
| 1979 to 1986 | [+2.9] | [+2.0] | −2.0 |
| 2000 to 2006 | [+3.2] | [+2.0] | −0.3 |

- Two deficits that rise together are called **twin deficits**.
- From 2007 to 2010 they split. The budget deficit grew, investment collapsed, and the trade deficit fell.

[Twin deficits are a tendency, not a law. Private saving and investment decide.]

Recall question 3: a budget deficit is paid with private saving, less investment, or borrowing abroad. Here, a large part came from abroad.

Domestic saving drifted down from about 17 percent of GDP in the 1960s and 1970s to 13 to 15 percent since 2000. The trade deficit filled the gap.

The answer to the slide "Test 2" (for home): in both episodes investment fell by less than the budget deficit rose, and the trade deficit took up much of the gap.

Numbers: the plot titles for each episode and the book chapter's decade averages. Compared with the 1970s, the 1980s had higher budget deficits (4.0 against 3.5 percent of GDP) and much higher trade deficits (1.75 against 0.18), with no fall in investment (18.5 against 18.0).

Why the twins split in recessions: tax revenue falls and spending on unemployment insurance rises (the budget deficit grows), while investment and imports collapse together (the trade deficit shrinks). In the Covid-19 years the budget deficit rose by more than 7 points and the trade deficit by less than 1, because private saving soared.

## Spain before and after 2008

[Notebook question 6 · 3.5 minutes]

[In 2007, the government of Spain had no deficit. It had a surplus of 1.9 percent of GDP. In 2013, it had a deficit of 7.5 percent.]

1. **Predict.** If deficits are twins, what was the trade balance in 2007 and in 2013? Write surplus or deficit for each year.
2. **Test.** Run the cell. Read the lines in 2007 and in 2013.
3. **Explain.** Look at the third line. Who can lend or borrow abroad, apart from the government?

[**Finished early?** Write **"Greece"** in the place of **"Spain"**. Who borrowed there in 2007?]

In this graph a deficit is above zero, and a surplus is below zero. Say this before students start.

The next slides give the answer. Collect predictions first.

## In 2007, the families and firms of Spain borrowed abroad, not the government

| Spain, % of GDP | 2007 | 2013 |
|:------------------------------|:------:|:------:|
| Budget deficit | −1.9 (a surplus) | 7.5 |
| Trade deficit | [5.8] | [−3.8] (a surplus) |
| Investment, private and public | 30.5 | 17.4 |
| Private saving − private investment | [−7.7] | [+11.3] |

[The two deficits had opposite signs in both years. A rule for the budget alone does not see private borrowing.]

Start with the predictions of the room. A student who believes in twins says: surplus in 2007, deficit in 2013. Both are wrong.

The last row comes from the identity: private saving minus private investment is the budget deficit minus the trade deficit. In these data the budget deficit includes public investment, so the row is private saving minus private investment.

In 2007 investment was very high, 30.5 percent of GDP. By 2013 investment had collapsed. The government had a large deficit, but private saving was now far above private investment.

The fast student with Greece: in 2007 the budget deficit was 6.8 percent of GDP, and the trade deficit 11.0. So the government borrowed the larger part, 6.8 points, and the private sector 4.2.

Practice problem 6 of the book chapter does the same for three countries. Chapter 20 comes back to the euro crisis.

## In other countries the twins are sometimes close, sometimes opposites

[Data: World Bank, World Development Indicators ([`NE.GDI.TOTL.ZS`](https://data.worldbank.org/indicator/NE.GDI.TOTL.ZS), [`NE.RSB.GNFS.ZS`](https://data.worldbank.org/indicator/NE.RSB.GNFS.ZS)); IMF, World Economic Outlook, October 2026 ([`GGXCNL_NGDP`](https://www.imf.org/external/datamapper/GGXCNL_NGDP)). Chart inspired by Fig. 19.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same comparison for the economies of the G20.

How to read it: for one economy at a time (the menu has the G20 economies), three lines in percent of GDP: total investment (World Bank, including government investment), the general-government budget deficit (IMF, federal plus state and local), and the trade deficit (World Bank). The title reports the correlation of the two deficits, from −1 to +1.

Definitions differ from Fig. 5: total investment is about 4 points higher than private investment, and the general-government deficit about 1 point higher than the federal one. The trade deficits agree within 0.1 point.

Do live: start with the U.S., then Germany, Japan, the United Kingdom and Australia. (Greece is not in the G20 menu; its correlation is in the book chapter.)

## The twin-deficit link is clear in Germany and Greece, and reversed in the United States since 2001

- Correlation of the two deficits: Germany [+0.57], Greece +0.56, Japan +0.31.
- U.S. (general government, 2001–2024): [−0.36]; Australia −0.55.
- In the U.S. the largest budget deficits came in the recessions of 2009 and 2020, when the trade deficit shrank.

[Over long periods the "twins" are only loosely related. The identity always holds; the correlation does not.]

Numbers: the book chapter's twin-deficit correlations (U.S. −0.36, Germany 0.57, Japan 0.31, Greece 0.56, United Kingdom −0.17, Australia −0.55).

Greece and Germany: both deficits rose together before the euro crisis and fell together after it, in Greece through a painful adjustment.

Lesson for policy memos: "cutting the budget deficit will cut the trade deficit" is true only if private saving and investment do not move in the opposite direction. In a recession they usually do.

## Test 3: the foreign debt

[After 50 years of deficits, does the United States owe the rest of the world more than it owns abroad, and when did that start?]

[Predict the first year in which the U.S. became a net debtor, and its net foreign debt today, as a percent of GDP.]

For home. Recall the equation of Act II for net foreign assets: the deficit of each year is new borrowing, so the net position should fall by about the deficit every year. Ask for a year (1976? the 1980s? the 2000s?) and a number (10 percent of GDP? 50? 100?).

## The United States turned net debtor in 1989; its net foreign debt is now about 71% of GDP

[Data: U.S. Bureau of Economic Analysis, International Investment Position and NIPA, via FRED ([`IIPUSNETIA`](https://fred.stlouisfed.org/series/IIPUSNETIA), [`GDPA`](https://fred.stlouisfed.org/series/GDPA), [`A019RC1A027NBEA`](https://fred.stlouisfed.org/series/A019RC1A027NBEA)) and ALFRED (July 2023 vintages). Chart inspired by Fig. 19.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the U.S. net international investment position, what U.S. residents own abroad minus what foreigners own in the U.S., as a percent of GDP, at the end of each year. Three lines:

- solid: the current data;
- dashed: the same series as published in July 2023, the vintage the textbook used;
- dotted: the 1976 position plus the sum of all later trade balances, the accumulation equation with r̄ = 0.

Point at the zero line: above it the U.S. is a net creditor, below it a net debtor. Hover over 1988 and 1989, then over 2021 and 2025.

## Past deficits explain the trend of the foreign debt, but not every year

- The last year as a net creditor was [1988]. In 2025, the net foreign debt was [70.9%] of GDP.
- The sum of the deficits (dotted) follows the same trend, but the gap reached 37 points of GDP in 2010.
- Revisions matter. For 2022, the textbook had [−63.5%]. The data of today say −54.6%.

[The foreign debt is mostly the memory of past deficits, and partly the news of today.]

The textbook says that the debt was above 60 percent in 2022. This was true when it was written. In the data of today it is true for 2021 and for 2023 to 2025.

Reveal the predictions: the turn came in 1989, after more than a decade of deficits had used up the U.S. creditor position of the 1970s (+10.4 percent of GDP in 1980).

Numbers: the book chapter's Fig. 6 key numbers. BEA revised the 2021 position by +3.43 trillion dollars; the current data are 9 to 16 points of GDP less negative for 2020–2022, and the deepest point is now 2024 (−75.3 percent). Years below −60 percent in current data: 2021, 2023, 2024, 2025.

Why the solid and dotted lines differ: the position also changes when asset prices and the dollar move, and with the income earned on foreign assets. Until 2020 these effects kept the debt below the summed deficits; in 2021 and since 2023 it is above them.

Is 71 percent of GDP a lot? Question 7 and its answer give a measure: a deficit of 3 percent, with growth of 4 percent and no interest, leads to 78 percent. The Devil's advocate returns to this.

## The foreign debt is more than the sum of past deficits

[The foreign debt is just the sum of all past trade deficits.]

[From 1976 to 2025, the trade deficits of the U.S. added up to [\$18.0 trillion]. But its net foreign assets fell by [\$22.0 trillion]. The rest comes from the prices of shares, from the dollar, and from the income on assets.]

Numbers: the book chapter's last Fig. 6 key number ("1976 to 2025: position −22.0 trillion dollars; sum of trade balances −18.0 trillion").

The mechanism: U.S. residents hold many foreign shares and direct investments, often in foreign currencies; foreigners hold many U.S. bonds in dollars. When foreign stock markets rise or the dollar falls, U.S. assets abroad gain value and the debt shrinks; when U.S. stocks boom, as in the 2010s and 2020s, foreigners' holdings of U.S. shares gain value and the debt grows.

Gourinchas and Rey (2007) call the U.S. the world's venture capitalist: it borrows in safe dollar bonds and invests abroad in riskier, higher-return assets, which for decades earned it a positive return on a negative position. Whether that "exorbitant privilege" lasts is debated.

## Lenders ask for interest

[Notebook question 7 · 3.5 minutes]

[Islandia has a trade deficit of 3 percent of GDP every year, and GDP grows by 4 percent. Without interest, its foreign debt comes to rest at 78 percent of GDP.]

1. **Predict.** Now lenders ask for 2 percent interest. Where does the debt come to rest: at 80, 100, or 156 percent?
2. **Test.** Move the slider **r** from 0 to 0.02. Read the steady state above the graph.
3. **Explain.** Two percent looks small. Is its effect small too? Why, or why not?

[**Finished early?** Move **r** to 0.05, above the growth rate. What happens now?]

The graph shows net foreign assets, so a debt is below zero, and 1 means 100 percent of GDP. The steady state is the level at which the line comes to rest. The line shows 60 years, and it is not there yet at the end.

The next slides give the answer. Collect predictions first.

## Why the debt doubles, in four steps

| Step | Reason |
|:----------------------------------|:------------------------------------------|
| $f_t = \dfrac{1+\bar{r}}{1+\bar{g}}\,f_{t-1} + nx$ | Divide the debt equation by GDP, which grows at the rate $\bar{g}$ |
| $f^* - \dfrac{1+\bar{r}}{1+\bar{g}}\,f^* = nx$ | At rest, $f_t = f_{t-1} = f^*$ |
| $f^* = \dfrac{(1+\bar{g})\,nx}{\bar{g}-\bar{r}}$ | Solve for $f^*$ |
| $f^* = \dfrac{1.04 \times (-0.03)}{0.04 - 0.02} = -1.56$ | A debt of [156%] of GDP. Without interest, it is 78%. |

[Growth makes an old debt smaller, and interest makes it larger. Only the difference counts, and it fell from 4 to 2 points.]

Start with the predictions of the room. Eighty percent is the answer of someone who thinks that two percent of a debt is little. It is little in one year, and it returns every year.

The letters: f is net foreign assets divided by GDP, and nx is the trade balance divided by GDP. Below zero they are a debt and a deficit. The equation is the one of Act II, F_t = (1 + r̄)F_{t−1} + NX_t, with both sides divided by GDP.

Step 2 to step 3: 1 − (1 + r̄)/(1 + ḡ) is (ḡ − r̄)/(1 + ḡ).

The rule needs a growth rate above the interest rate. The fast student with r = 0.05: the debt never comes to rest. After 60 years it is 242 percent of GDP, and it still grows. The growth rate here is the one of GDP in money, with inflation in it.

## A steady deficit of 3 percent points to a debt like the one of the United States

| Deficit | Growth of GDP in money | Interest | Debt at rest, % of GDP |
|:---:|:---:|:---:|:---:|
| 3% of GDP | 4% | 0 | [78%] |
| 3% of GDP | 5% | 0 | 63% |
| 3% of GDP | 4% | 2% | [156%] |

[The U.S. has a deficit of about 3% and a foreign debt of 71% of GDP. This is of the same order as the first row.]

For home: three cases of the formula of the slide before.

Divide the accumulation equation by GDP, which grows at the nominal rate ḡ: f_t = [(1 + r̄)/(1 + ḡ)] f_{t−1} + nx_t. If ḡ > r̄ the coefficient is below one, so with a constant nx the ratio settles at f*. Set f_t = f_{t−1} = f* and solve.

Numbers: the book chapter's Check 4, which iterates the equation 1,000 years and matches the formula in all three cases: −78.0, −63.0 and −156.0 percent of GDP.

Comparative statics: a 1-point larger deficit adds (1 + ḡ)/(ḡ − r̄) = 26 points of debt in the first row; faster growth spreads the same deficit over a larger economy; a higher return adds interest to the borrowing. If r̄ ≥ ḡ, there is no stable ratio at all: the debt grows faster than the economy.

The U.S. net foreign debt in Fig. 6 is 70.9 percent of GDP in 2025, of the order of the first row.

## Creditors and debtors around the world

[Which countries own the most abroad, and is the United States the largest debtor of the world?]

Ask for guesses: who owns the most abroad relative to their economy? Students usually say China or Saudi Arabia. And is the U.S. debt large compared with other countries' debts, as a share of GDP?

## The great creditors ran surpluses for decades; the U.S. is the largest debtor only in dollars

[Data: Philip R. Lane and Gian Maria Milesi-Ferretti, [External Wealth of Nations database](https://www.brookings.edu/articles/the-external-wealth-of-nations-database/), Brookings, February 2026 release (Lane and Milesi-Ferretti 2018). Chart inspired by Fig. 19.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: net foreign assets as a percent of GDP, 1970–2024, for one group of economies at a time; the menu picks the group (the textbook's country, the G7, large emerging economies, the World Bank regions). Click a name in the legend to hide it; double-click the chart to show the extreme positions of a few financial centers and oil exporters, which the chosen range leaves out.

Do live: start with the G7 (Japan and Germany high above zero, the U.S. far below), then "Large emerging", then Europe.

Data caveat: up to 2019 this database copies the BEA's U.S. numbers; from 2020 it keeps BEA values from before the later revisions, so its U.S. position is 7 to 15 points of GDP more negative than the current BEA data (−90.6 against −75.3 percent in 2024).

## Most economies are net debtors; the creditors saved for decades

- 2024: [137 of 196] economies are net debtors.
- Creditors: Norway [+358%] of GDP (its oil fund), Switzerland +122%, Japan +84%, Germany +77%.
- Debtors: the U.S. owes the most in dollars, about \$27 trillion, but the debt of Greece is larger as a share of GDP: [−132%].

[The creditors of today are the surplus countries of the past. Foreign assets are the memory of old trade balances.]

Numbers: the book chapter's 2024 External Wealth of Nations table (Norway 357.8, Switzerland 122.3, Japan 84.4, Germany 76.6, China 17.6, United Kingdom −5.0, Ireland −73.9, U.S. −90.6, Greece −131.6 percent of GDP; 137 of 196 debtors; U.S. 27 trillion dollars).

The textbook's point: there is no magic level at which a foreign debt triggers a crisis. Australia's net foreign debt has been above 50 percent of GDP for decades without a crisis. Small financial centers such as Ireland have huge gross positions, so their net positions swing a lot.

China's net position, +17.6 percent of GDP, is smaller than its long surpluses suggest, partly because foreign firms own much direct investment in China and partly because of valuation changes.

## A tariff cannot close a trade deficit that saving and investment decide

[Governments often raise tariffs, taxes on imports, to cut a trade deficit. Will it work, and who pays?]

### What the identity says
- $NX = S - I$. A tariff helps only if it raises saving or lowers investment.
- Fewer imports often mean fewer exports.

### What the evidence shows
- U.S. buyers paid almost all of the U.S. tariffs of 2018 and 2019.
- Other countries answered with tariffs on U.S. farm goods.

Why fewer exports: the currency becomes stronger, and other countries retaliate. The net loss for the whole country was small, and the redistribution was large.

The identity first: NX = S − I holds whatever trade policy does. A tariff changes what is imported and who pays more, but the trade balance moves only if national saving or investment moves. Most economists expect a tariff to leave the overall balance roughly unchanged (bilateral balances can shift a lot: trade diverts to other suppliers). Chapter 20 adds the exchange rate, the main channel through which fewer imports become fewer exports.

Evidence on the 2018–19 U.S. tariffs: Amiti, Redding and Weinstein (2019, Journal of Economic Perspectives) and Fajgelbaum, Goldberg, Kennedy and Khandelwal (2020, Quarterly Journal of Economics) find near-complete pass-through of the tariffs to the prices paid by U.S. importers and consumers; foreign exporters did not absorb them. Fajgelbaum et al. estimate a small aggregate loss once tariff revenue and gains to protected producers are counted, with large transfers from buyers of imports to protected producers and the government, and losses for farm sectors hit by retaliation.

Present as contested: some argue tariffs can protect strategic industries or win concessions in negotiations; those are arguments about the composition of trade, not about the trade balance. The data of the book chapter do not identify the effect of any tariff.

## The gains from trade are spread thin; the losses are concentrated

[Trade raises the income of a country on average, but some workers and towns lose a lot. What should policy do for them?]

### What the model says
- The gains are larger than the losses, so the winners could pay the losers.
- Workers change jobs in one night, at no cost.

### What it leaves out
- Workers move slowly. Jobs and wages in some towns fall for years.
- The winners could pay, but they rarely do so in full.

The model's promise: the compensation logic of Act II (the slide on migration, for home) applies to trade too. If the winners' gains exceed the losers' losses, a transfer can leave everyone better off.

The evidence on the losses: Kletzer (2001, Institute for International Economics) estimates that millions of U.S. manufacturing workers lost jobs to import competition from 1979 to 2001, and that many earned less after re-employment. Autor, Dorn and Hanson (2013, American Economic Review) find that rising imports from China explain about a quarter of the decline in U.S. manufacturing employment from 1990 to 2007, with lasting falls in employment and wages in the most exposed local labor markets; Autor, Dorn and Hanson (2016, Annual Review of Economics) show that the adjustment was slow. (Chapter 7 discussed the same China shock from the labor-market side.)

The policy tools: Trade Adjustment Assistance in the U.S. (retraining, income support, wage insurance for older workers), unemployment insurance, place-based policies. Hyman (2018, working paper) finds that TAA training raised the earnings of displaced workers over the following decade, but the program is small and take-up low. How to design compensation well is, as the textbook says, not well understood. Ask the policy students: why is compensation so rarely paid even when the gains are large? (Losers are concentrated and visible; winners are dispersed; transfers cost money and political capital.)

## Free migration could raise world income more than free trade

[Wages for the same worker differ several-fold across borders. Should rich countries let more workers in, and how could natives share the gains?]

### What the model predicts
- Workers move to high productivity: world output rises.
- Migrants gain the most; natives can be compensated.

### What is debated
- Effects on native wages: small on average, debated for some groups.
- Fiscal, social and political costs the model ignores.

The model's prediction: migration follows absolute advantage, and in the North–South example world computer output rises from 1,600 to 4,000.

The evidence on the gains: Clemens (2011, Journal of Economic Perspectives) surveys estimates that removing barriers to migration could raise world GDP by very large amounts, far more than removing the remaining barriers to trade in goods: "trillion-dollar bills on the sidewalk". Clemens, Montenegro and Pritchett (2019, Review of Economics and Statistics) estimate the "place premium": the same worker, with the same skills, earns several times more in the U.S. than in his or her home country.

The contested part: the effect on native workers. Card (1990, Industrial and Labor Relations Review) found no measurable effect of the 1980 Mariel boatlift on wages in Miami; Borjas (2017, ILR Review) re-analyzed the same episode and found large wage losses for low-skilled native men; Peri and Yasenov (2019, Journal of Human Resources) used another method and found no significant effect. Most studies find small average effects, but the debate for specific groups is open.

The compensation idea of the textbook's exercise (an entrance fee) has real-world cousins: visa fees, points systems, temporary-worker programs. Ask: which costs does the model leave out that voters care about?

## "Fifty years of deficits prove that trade never has to balance"

[A skeptic says: "The U.S. has borrowed from the world every year since 1976, and nothing bad happened. The rule that trade must balance in present value is empty."]

[Reply: the rule is about present values, not about years. A deficit of 3% of GDP can go on while the debt stays near 78% of GDP. But this needs growth of 4% and no interest. With interest of 2%, the debt doubles.]

Take the objection seriously. Fifty years is a long time, the U.S. borrows in its own currency, and the dollar is the world's reserve asset, so foreigners want to hold dollar claims. The U.S. has even earned more on its foreign assets than it paid on its debts (the valuation effects of the myth slide).

But a steady deficit is not a free lunch. The budget constraint says the debt must not grow faster than the economy forever. The steady-state formula, f* = (1 + ḡ) nx/(ḡ − r̄), shows that a constant deficit is consistent with a stable debt ratio only when ḡ > r̄. The numbers are the book chapter's Check 4 (−78, −63 and −156 percent).

What would end it? A rise in the return foreigners demand, slower growth, or a loss of the dollar's special role. Economists are divided on whether the adjustment, when it comes, will be gradual or sudden: the textbook says a minority fears a sudden stop. Chapter 20 studies the adjustment with the exchange rate.

Ask the room: what would you watch to know whether the U.S. foreign debt is becoming a problem?

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of one country and its trade with the world, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: does it sell more than it buys, and does it own more abroad than it owes?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and what you do not know yet. Do the years with deficits fit the foreign debt?

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. Ask each of them for a country that is not on the slides.

This question has no answer in the slides. Every student brings a different one.

## Back to the fifty years: each part of this lecture explains a piece

- **The facts:** two of three countries have deficits. China, Germany, and Japan are on the other side.
- **The reason:** the U.S. invests more than it saves, by about [3%] of GDP. Foreigners lend the rest.
- **The bill:** a foreign debt of [71%] of GDP. It can come to rest if GDP grows faster than the interest.

[A deficit is neither weakness nor strength. Ask what it pays for, and compare growth with interest.]

Return to the number of the first slide, 50 years of deficits, and to the three reasons on the board: bad, good, or it depends. Ask one student to answer now with the three acts, in three sentences.

Act I: 123 of 185 economies had a deficit in 2023. The surpluses of China, Germany, and Japan were 5.5 percent of the GDP of the United States, and its deficit was 5.4 percent, at international prices.

Act II: NX = S − I. The deficit was 3.0 percent of GDP in 2025, in national prices. This is the second question of the first slide: for its goods, the world receives bonds, shares, and dollars. Eventopia shows that such a loan can be useful.

Act III: 70.9 percent of GDP in 2025. The deficit alone, with growth of 4 percent and no interest, leads to 78 percent.

What the class cannot explain yet: why the world lends to the United States at such a low return, and what happens to the dollar if it stops. The first is debated (Gourinchas and Rey 2007), and Chapter 20 studies the exchange rate.

## What to remember from this chapter

- A trade deficit is borrowing: $NX = S - I$. Most countries have one.
- Trade follows **comparative** advantage, and it can make every country better off. Migration follows **absolute** advantage.
- Twin deficits are a tendency, not a law. In Spain, the private sector borrowed.
- Deficits add up to a foreign debt. It comes to rest only if GDP grows faster than the interest.
- The gains from trade are larger than the losses, but few people carry the losses.

Ask each student to write one sentence they could say to a friend who thinks trade deficits mean a country is losing. Then one number from today they will remember.

##

Walk the three branches of the mind map in about a minute each: the facts of trade (cyan), why countries trade (lavender), and deficits, debt and policy (green). Click the image to zoom in.

## A trade deficit is a loan. Trade can make every country better off, but not every worker

[Next: Chapter 20, Exchange Rates and International Finance]

Chapter 20 brings trade into the short-run model: the exchange rate, how it moves net exports, and how a country adjusts when foreign lending stops.

## Sources: data and figures

- **Figs. 1 and 2, U.S. exports, imports and the trade balance.** BEA, National Income and Product Accounts, via FRED: [`EXPGSA`](https://fred.stlouisfed.org/series/EXPGSA), [`IMPGSA`](https://fred.stlouisfed.org/series/IMPGSA), [`GDPA`](https://fred.stlouisfed.org/series/GDPA), [`A019RC1A027NBEA`](https://fred.stlouisfed.org/series/A019RC1A027NBEA); openness ranking: World Bank WDI ([`NE.EXP.GNFS.ZS`](https://data.worldbank.org/indicator/NE.EXP.GNFS.ZS), [`NE.IMP.GNFS.ZS`](https://data.worldbank.org/indicator/NE.IMP.GNFS.ZS)). Inspired by Figs. 19.1 and 19.2 in Jones (2024).
- **Figs. 3 and 4, the trade balance around the world and in fast growers; the map and the scatter.** [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) ([doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR)) and [10.01](https://doi.org/10.34894/QT5BCC); Feenstra, R., R. Inklaar and M. Timmer (2015), *American Economic Review* 105(10). Inspired by Figs. 19.3 and 19.4 in Jones (2024).
- **Fig. 5, the twin deficits.** BEA via FRED: [`GPDIA`](https://fred.stlouisfed.org/series/GPDIA), [`FGDEF`](https://fred.stlouisfed.org/series/FGDEF), [`GDP`](https://fred.stlouisfed.org/series/GDP), [`A019RC1A027NBEA`](https://fred.stlouisfed.org/series/A019RC1A027NBEA); World Bank WDI ([`NE.GDI.TOTL.ZS`](https://data.worldbank.org/indicator/NE.GDI.TOTL.ZS), [`NE.RSB.GNFS.ZS`](https://data.worldbank.org/indicator/NE.RSB.GNFS.ZS)); IMF World Economic Outlook, October 2026 ([`GGXCNL_NGDP`](https://www.imf.org/external/datamapper/GGXCNL_NGDP)). Inspired by Fig. 19.5 in Jones (2024).
- **Fig. 6, net foreign assets.** BEA via FRED and ALFRED: [`IIPUSNETIA`](https://fred.stlouisfed.org/series/IIPUSNETIA), [`GDPA`](https://fred.stlouisfed.org/series/GDPA); Lane, P. and G. M. Milesi-Ferretti, [External Wealth of Nations database](https://www.brookings.edu/articles/the-external-wealth-of-nations-database/), February 2026 release (Lane and Milesi-Ferretti 2018, *IMF Economic Review* 66(1)). Inspired by Fig. 19.6 in Jones (2024).
- **Worked economies.** Islands, Oddtopia and Eventopia, North and South, and free migration: Sections 19.3–19.6 and Tables 19.1–19.5 in Jones (2024), recomputed in the book chapter.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton. **Book chapter**, with the data, code and every figure: [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 19](https://quarcs-lab.github.io/macro102-site/notebooks/ch19-international-trade.html).

## Sources: research cited

- **Tariffs.** Amiti, M., S. Redding and D. Weinstein (2019), *Journal of Economic Perspectives* 33(4); Fajgelbaum, P., P. Goldberg, P. Kennedy and A. Khandelwal (2020), *Quarterly Journal of Economics* 135(1).
- **The losers from trade.** Kletzer, L. (2001), *Job Loss from Imports: Measuring the Costs*, Institute for International Economics; Autor, D., D. Dorn and G. Hanson (2013), *American Economic Review* 103(6); Autor, D., D. Dorn and G. Hanson (2016), *Annual Review of Economics* 8; Hyman, B. (2018), "Can Displaced Labor Be Retrained? Evidence from Quasi-Random Assignment to Trade Adjustment Assistance", working paper.
- **Migration.** Clemens, M. (2011), *Journal of Economic Perspectives* 25(3); Clemens, M., C. Montenegro and L. Pritchett (2019), *Review of Economics and Statistics* 101(2); Card, D. (1990), *Industrial and Labor Relations Review* 43(2); Borjas, G. (2017), *ILR Review* 70(5); Peri, G. and V. Yasenov (2019), *Journal of Human Resources* 54(2).
- **The foreign debt.** Gourinchas, P.-O. and H. Rey (2007), "From World Banker to World Venture Capitalist", in R. Clarida (ed.), *G7 Current Account Imbalances*, University of Chicago Press.

## Three questions that the book answers

1. After 2011, Japan had trade deficits for five years. But it became a larger creditor of the world. How? (Practice problem 1)
2. In 2025, the United States put new tariffs on imports. Did the trade deficit fall? (Practice problem 3)
3. Which trade deficit keeps the foreign debt of the United States below 100 percent of GDP? (Practice problem 8)

[Read and run Chapter 19 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch19-international-trade.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
