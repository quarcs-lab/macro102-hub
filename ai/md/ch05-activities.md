# Class activities: 5. The Solow Growth Model

The interactive layer of the chapter's AhaSlides deck (polls, quizzes, categorise, match pairs, ...): each activity with its answer and the instructor's notes.

## Learning goals of the session

- I can explain why an economy moves toward a steady state
- I can solve for steady-state capital and output per person
- I can predict the effects of more saving, faster depreciation or population growth
- I can use transition dynamics to read growth data across countries

## Activities

### R1 · qr · core

**Notes for the instructor:** Students join at ahaslides.com with the code on screen or by scanning the QR code. Names are required, so the leaderboard and the spinner wheels show real names. Keep this slide up while the room settles and watch the participant count rise.
*Source: routine*

### R2 · wordcloud · core

**Prompt:** what makes a country rich?
**Notes for the instructor:** Warm-up, no right answer. Expect words such as saving, technology, education, institutions, trade, oil. Do not correct anyone. The same prompt returns at the end of class: by then the room should know why saving alone is not the answer.
*Source: routine*

### R3 · scale · core

**Prompt:** how confident are you before we start?
**Items:** I can explain why an economy moves toward a steady state; I can solve for steady-state capital and output per person; I can predict the effects of more saving, faster depreciation or population growth; I can use transition dynamics to read growth data across countries
**Notes for the instructor:** Baseline on the four learning goals of the chapter, 1 to 5. The same statements return after the exit ticket. Read the averages aloud without comment.
*Source: learning goals*

### R4 · qa · core

**Prompt:** ask them here at any time during class
**Notes for the instructor:** Q&A is open on every slide. Questions can be anonymous; upvotes push a question to the top. Check the Q&A at each leaderboard.
*Source: routine*

### A01 · poll · core

**Prompt:** what drove most of the faster growth of South Korea since 1960?
**Options:** Saving and building more machines; Better technology and productivity; More schooling; Exports and trade
**Notes for the instructor:** An opinion poll, no right answer. The notes ask: what changed in South Korea? The model of this class takes answer A seriously and asks how far it can go. Keep the bar chart in mind: Act III comes back to it with the data, and the exit ticket asks the question again.
*Source: slides.qmd p2 and notes (ask the room)*

### A03 · categorise · core

**Prompt:** is each variable of the model a stock or a flow?
**Categories:** Stock (an amount at a point in time): Capital stock K, Population L; Flow (an amount during a year): Investment I, Depreciation, Output Y
**Notes for the instructor:** Answer: capital and population are stocks; investment, depreciation and output are flows. The bathtub: capital is the water in the tub, investment the tap, depreciation the drain. A stock carries over from year to year; a flow happens during a year.
*Source: slides.qmd p5 notes (stocks and flows, the bathtub)*

### A04 · match · opt

**Prompt:** each symbol of the Solow model with its meaning
**Pairs:** s̄ → Share of output that is invested; d̄ → Share of capital that wears out each year; k → Capital per person; Δk → Change in capital per person in a year
**Notes for the instructor:** Answer: s̄ is the investment rate, d̄ the depreciation rate, k = K/L capital per person, and Δk the change in k, net investment per person. The capital equation in words: Δk = s̄y − d̄k.
*Source: slides.qmd p5-p6*

### A05 · poll · core

**Prompt:** k₀ = 2.7, s̄ = 0.4, d̄ = 0.1. What happens to capital per person over time?
**Options:** It rises and keeps rising forever; It rises, then levels off; It stays put; It falls
**Notes for the instructor:** A prediction poll: close it and do not reveal. Help with the notes: at k₀ = 2.7 output is about 1.39, investment 0.4 × 1.39 ≈ 0.56, depreciation 0.27. Investment is larger, so capital rises. The next slide shows whether it stops (answer B: it levels off at k* = 8).
*Source: slides.qmd p7 (predict) and notes*

### A06 · pin · core

**Prompt:** any capital level at which capital per person would shrink
**Labels:** falls: Right of k*: depreciation > investment
**Notes for the instructor:** Answer: anywhere to the right of k* = 8. There the depreciation line lies above the investment curve, so net investment is negative and capital falls back toward k*. This is step 4 of the notes. Zoom to the answer and point at the gap between the two lines.
*Source: slides.qmd p8 (Fig. 1) and notes, step 4*

### A07 · tf · opt

**Prompt:** An economy that starts with more capital than k* loses capital per person until it reaches k*.
**Answer:** True
**Notes for the instructor:** True. Above k*, depreciation exceeds investment, so net investment is negative and capital per person falls toward k*. Wherever it starts, the economy heads for the same steady state.
*Source: slides.qmd p8 notes, p9*

### A08 · number · opt

**Prompt:** Productivity Ā doubles to 2 (s̄ = 0.4, d̄ = 0.1). What is the new steady-state output per person y*?
**Accepted range:** 1.7 to 17
**Answer:** 5.66
**Notes for the instructor:** Answer: y* = 2^(3/2) × (0.4/0.1)^(1/2) = 2.83 × 2 = 5.66, against 2 with Ā = 1. Doubling productivity multiplies y* by 2^(3/2) ≈ 2.83: the elasticity of 3/2 that the next slides explain.
*Source: slides.qmd p10: y* = Ā^(3/2)(s̄/d̄)^(1/2)*

### A09 · poll · core

**Prompt:** A country invests a larger share of its output. In the steady state, consumption per person:
**Options:** Rises; Falls; It depends on how much it already invests
**Notes for the instructor:** A prediction poll. Let both sides argue: more saving means more capital and output, but a larger share goes to investment. Both effects are real. The figure shows which one wins, and when (C).
*Source: slides.qmd p11 (question) and notes*

### A10 · quiz · core

**Prompt:** As s̄ rises from 0.1 to 0.7 in steps of 0.1, c* is 0.90, 1.13, 1.21, 1.20, 1.12, 0.98, 0.79. Where is consumption largest?
**Options:** 0.1; About 1/3; 0.6; The highest rate, 0.7
**Answer:** B
**Notes for the instructor:** Answer B, about 1/3 (the golden rule): c* peaks at 1.21 near s̄ = 0.3 and the formula gives exactly 1/3, the exponent on capital. Above it, more machines need more maintenance and leave less to consume.
*Source: slides.qmd p12 notes (c* along the slider), p13*

### A11 · tf · opt

**Prompt:** In the steady state, raising the investment rate above 1/3 lowers consumption per person.
**Answer:** True
**Notes for the instructor:** True. Consumption per person is highest at s̄ = 1/3. Raising s̄ from 0.4 to 0.6 cuts c* from 1.20 to 0.98, even though output rises. The next slide turns this into the myth that more investment always means more consumption.
*Source: slides.qmd p14 (myth and fact)*

### A12 · quiz · core

**Prompt:** Which raises steady-state output per person y* more?
**Options:** A 1% rise in productivity Ā; A 1% rise in the investment rate s̄; Both the same; Neither, in the long run
**Answer:** A
**Notes for the instructor:** Answer A. A 1% rise in Ā raises y* by 1.5%; a 1% rise in s̄ by only 0.5%. Productivity raises output directly and through more capital; investment works only through capital, and diminishing returns shrink it. The next slide shows the table.
*Source: slides.qmd p15 (elasticities)*

### A14 · spinner · opt

**Prompt:** why can capital accumulation not sustain growth forever?
**Notes for the instructor:** Spin; the wheel fills itself with the names of joined students. Target answer: every new machine needs the same maintenance but adds less output than the last one, so eventually all investment only replaces worn-out capital. Follow-up from the notes: does saving then not matter? (It matters for the level of income and for growth during a transition.)
*Source: slides.qmd p16 notes*

### L1 · leaderboard · core

**Notes for the instructor:** End of Act I. Show the leaderboard, then check the Q&A.
*Source: routine*

### A15 · categorise · core

**Prompt:** which curve moves? (step 1 of every experiment)
**Categories:** Investment curve rotates: A tax that discourages investment, Better technology raises Ā; Depreciation line rotates: Storms wear machines out faster, Population grows faster; No curve moves: A war destroys half the factories
**Notes for the instructor:** Answer: s̄ and Ā sit in the investment curve, so a tax on investment and better technology rotate it. d̄ and n̄ sit in the depreciation line. Destroyed capital moves no curve: the economy jumps left along the axis. This is the recipe for every exercise of the chapter.
*Source: slides.qmd p18 (three steps) and notes*

### A16 · draw · core

**Prompt:** output per person from 2015 to 2115 on a ratio scale, when the investment rate rises from 0.4 to 0.6 in 2030
**Notes for the instructor:** Give 60 seconds. Common sketches from the notes: a straight line up forever (growth forever), a step up in 2030 (an immediate jump), or a smooth S-curve. Pick two or three drawings. Reminder: on a ratio scale the slope is the growth rate. Do not reveal yet: the poll comes first.
*Source: slides.qmd p19 (predict) and notes*

### A17 · poll · core

**Prompt:** When does output per person grow fastest after the 2030 reform?
**Options:** Right after 2030; Around 2070, once capital has built up; At the same rate every year after 2030; It never grows faster
**Notes for the instructor:** A prediction poll; the figure answers it: A. Growth is fastest right after 2030, when the gap between investment and depreciation is widest, and fades to zero.
*Source: slides.qmd p19 (predict)*

### A18 · pin · opt

**Prompt:** the stretch of panel (b) where output per person grows fastest
**Labels:** fast: Right after 2030
**Notes for the instructor:** Answer: just after 2030, where the path is steepest on the ratio scale (growth +1.6% in 2031). By 2100 the line is almost flat. Zoom to the answer.
*Source: slides.qmd p20 (Fig. 5) and notes, step 2*

### A20 · tf · core

**Prompt:** If a country permanently raises its saving rate, it grows faster permanently.
**Answer:** False
**Notes for the instructor:** False: the most common misreading of the Solow model. Raising s̄ from 0.4 to 0.6 lifts growth to 1.6% in the first year; then growth fades back to zero at a higher level of income. A level effect, not a growth effect.
*Source: slides.qmd p22 (myth and fact)*

### A21 · quiz · core

**Prompt:** Depreciation rises from 0.10 to 0.15. Which curve moves in the Solow diagram?
**Options:** The investment curve rotates down; Both curves move; The depreciation line rotates up; No curve moves; the economy jumps
**Answer:** C
**Notes for the instructor:** Answer C. Only the curve that contains d̄ moves. At the old k*, depreciation now exceeds investment, so capital and output fall toward a lower steady state (y** = 1.63 on the next slide).
*Source: slides.qmd p23 (question) and notes*

### A22 · quiz · opt

**Prompt:** Two economies share the same steady state. X has 50% of k*, Y has 95% of k*. Which grows faster?
**Options:** Y, because it is richer; They grow at the same rate; Not enough information; X, because it is farther below its steady state
**Answer:** D
**Notes for the instructor:** Answer D, economy X. Growth depends on the percentage gap to the steady state: capital grows 5.87% a year at 50% of k* and 0.35% at 95% (next slide). This principle of transition dynamics is the tool of Act III.
*Source: slides.qmd p25 (principle of transition dynamics)*

### A24 · poll · core

**Prompt:** Population growth rises from 2% to 3% a year. In the steady state, income per person:
**Options:** Rises; Falls; Does not change
**Notes for the instructor:** A vote, as the notes ask. Then ask the second question aloud: and total GDP? The figure answers both: y* falls (B), from 2.00 to 1.91, while total GDP grows at n̄, now 3%.
*Source: slides.qmd p27 (question) and notes (let students vote)*

### A26 · poll · opt

**Prompt:** should governments try to slow population growth to raise income per person?
**Options:** Yes, the model says it works; Only through voluntary means, such as education and health; No, the evidence is too weak; No, more people also means more ideas
**Notes for the instructor:** An opinion poll for the policy students. Points from the notes: causality runs both ways; simulated gains from lower fertility are real but modest; coercive policies have large human costs; most gains come from voluntary falls in fertility. Kremer (1993): more people, more ideas.
*Source: slides.qmd p30 (policy) and notes*

### A27 · number · core

**Prompt:** An earthquake destroys half of the capital; nothing else changes. By what percentage does output per person fall right away?
**Accepted range:** 6 to 60 %
**Answer:** 21
**Notes for the instructor:** Answer: about 21%, not 50%. Output is Āk^(1/3), so (1/2)^(1/3) ≈ 0.79. The most common guess is 50 (half the capital, half the output). Diminishing returns in reverse: the machines lost were the least productive ones. Points fall with distance from 21, so a guess of 50 scores nothing.
*Source: slides.qmd p31 (predict), p33: 1 − (1/2)^(1/3) = 21%*

### A29 · poll · core

**Prompt:** A disaster destroys twice as much capital. How long does the recovery take?
**Options:** Twice as long; More than twice as long; Less than twice as long
**Notes for the instructor:** A prediction poll. The answer comes two slides later: less than twice (C). A bigger shock leaves the economy farther below its steady state, so it starts its recovery with faster growth: 18 years after a 10% loss, 43 after 50%, 54 after 90%.
*Source: slides.qmd p34 (question), p36*

### A32 · tf · core

**Prompt:** After an earthquake the economy grows unusually fast, so in the end the disaster was good for the economy.
**Answer:** False
**Notes for the instructor:** False: the broken-window fallacy. The fast growth only makes up lost ground; the economy returns to the same steady state and produces less every year of the recovery. A disaster helps only if it changes a parameter, such as better technology or institutions.
*Source: slides.qmd p37 (myth and fact) and notes*

### L2 · leaderboard · core

**Notes for the instructor:** End of Act II. Show the leaderboard, then check the Q&A.
*Source: routine*

### A35 · quiz · core

**Prompt:** K/Y = s̄/d̄ in the steady state. If depreciation is similar everywhere, which countries should hold the most capital relative to output?
**Options:** The richest countries; Those that invest the largest share of output; The most productive countries; Those with the fastest population growth
**Answer:** B
**Notes for the instructor:** Answer B. Productivity does not enter s̄/d̄ at all. Ask for candidates before the figure: Singapore, China and South Korea usually come up, and the figure confirms them.
*Source: slides.qmd p40 (question) and notes*

### A36 · number · opt

**Prompt:** Investment rates of the five richest and five poorest countries differ by a factor of 2.7. By what factor can investment alone explain their income gap?
**Accepted range:** 0.5 to 5
**Answer:** 1.6
**Notes for the instructor:** Answer: 2.7^(1/2) ≈ 1.6, because y* depends on s̄^(1/2). The actual gap is 115, so productivity must explain a factor of about 70 (next slide): 115 ≈ 70 × 1.6.
*Source: slides.qmd p42: 2.7^(1/2) ≈ 1.6*

### A37 · poll · core

**Prompt:** Among 24 rich OECD countries, did the poorest in 1960 grow faster or slower to 2023?
**Options:** Faster; Slower; No clear pattern
**Notes for the instructor:** A prediction with the principle of transition dynamics: if the OECD countries share similar steady states, the poorer ones were farther below theirs and should grow faster (A). The figure agrees: Portugal, Japan and Ireland grew 3.2 to 4.7% a year, the United States 2.0%.
*Source: slides.qmd p43 (question) and notes*

### A38 · poll · core

**Prompt:** About 110 countries since 1960: did the poorer ones grow faster on average?
**Options:** Yes, as in the OECD; The line is about flat; No, poorer countries grew slower
**Notes for the instructor:** A prediction poll. Many expect a downward slope, as in the OECD. Ask what a flat line would mean for the model. The figure answers: the line is nearly flat (B).
*Source: slides.qmd p46 (predict) and notes*

### A40 · quiz · core

**Prompt:** Across the world the line is nearly flat. In the model, what would make it slope down, as in the OECD?
**Options:** All countries share similar steady states; Poor countries invest more; Rich countries have faster population growth; Depreciation is higher in poor countries
**Answer:** A
**Notes for the instructor:** Answer A. Transition dynamics predict catch-up only toward a common steady state. Most poor countries seem close to a low steady state of their own: convergence is conditional (next slide).
*Source: slides.qmd p47 notes, p48*

### A41 · blanks · opt

**Prompt:** the takeaway on convergence
**Passage:** Convergence is [blank]: countries approach [blank] steady states.
**Answers:** conditional; their own
**Notes for the instructor:** Answer: conditional; their own. Unconditional convergence (poor countries catch up, period) is rejected by the world data; conditional convergence is what the Solow model predicts.
*Source: slides.qmd p48 (takeaway)*

### A42 · quiz · opt

**Prompt:** South Korea grew more than twice as fast as the Philippines. What would the Solow model look for in the data?
**Options:** A larger population; Nothing: South Korea simply started below a common steady state; A rise in a parameter, such as the investment rate, that lifted its steady state; A fall in depreciation only
**Answer:** C
**Notes for the instructor:** Answer C: a parameter that raised the steady state, so the economy was far below its new steady state and grew fast during the transition. The investment rate is the parameter we can observe: the next figure.
*Source: slides.qmd p49 (question) and notes*

### A43 · number · core

**Prompt:** Since 1990 South Korea invested 37.1% of GDP, the United States 23.8%. On investment alone, how many times richer than the U.S. would South Korea be?
**Accepted range:** 0.4 to 3.8
**Answer:** 1.25
**Notes for the instructor:** Answer: (37.1/23.8)^(1/2) ≈ 1.25. On investment alone South Korea would be 25% richer than the United States; in 2023 it is 23% poorer (0.77). The rest is productivity, about 73% of the U.S. level.
*Source: slides.qmd p51: (37.1/23.8)^(1/2) = 1.25*

### A44 · poll · opt

**Prompt:** was the East Asian miracle mostly capital accumulation, or rising productivity?
**Options:** Mostly accumulation; Mostly productivity; Both about equally
**Notes for the instructor:** An opinion poll, then the debate: Young (1995) and Krugman (1994) for accumulation, Hsieh (2002) and the World Bank (1993) for productivity. The Solow link: with an elasticity of 3/2, even part of the story being productivity matters a lot.
*Source: slides.qmd p52 (policy) and notes*

### A45 · open · opt

**Prompt:** You manage an aid budget for a poor country. What would you fund to raise income in the long run, and why?
**Notes for the instructor:** Read a few answers aloud. The Solow lesson from the notes: financing investment can raise the level of income through a transition, but lasting growth needs rising productivity, and the steady state depends on productivity three times as much as on investment.
*Source: slides.qmd p53 (policy) and notes*

### A46 · spinner · opt

**Prompt:** defend the Solow model against the skeptic in one sentence
**Notes for the instructor:** Spin before revealing the reply on the slide. Good defenses from the notes: it explains capital holdings, level effects, fast transitions and quick recoveries; and its failure points to productivity, the subject of Chapter 6.
*Source: slides.qmd p54 (objection and reply) and notes*

### A47 · race · opt

**Prompt:** the first to 5 correct answers wins
**Questions:**
- What drains the capital stock every year? → Depreciation → Investment → Consumption → A
- In the steady state, growth of output per person is: → Positive → Zero → Negative → B
- Doubling productivity Ā multiplies y* by about: → 1.41 → 2 → 2.83 → C
- Steady-state consumption is largest at an investment rate of: → 1/3 → 1/2 → 2/3 → A
- Losing half the capital cuts output right away by about: → 50% → 21% → 79% → B
- Faster population growth lowers: → Growth of total GDP → The investment rate → Income per person → C
- An economy far below its steady state grows: → Fast → Slowly → Not at all → A
- Across the world since 1960, convergence is: → Unconditional → Conditional → Absent even in the OECD → B
- Raising s̄ from 0.4 to 0.6 changes long-run growth by: → 0 → +1.6 points → +50% → A
- Investment explains how much of the 115-fold income gap? → A factor of about 1.6 → A factor of about 70 → All of it → A
**Notes for the instructor:** A self-paced race on the phones: each player answers questions in random order; the first to 5 correct answers wins, and a wrong answer pauses the player for 3 seconds. Run it for about two minutes, then show the final standings.
*Source: slides.qmd p55 (what to remember) and the whole deck*

### C1 · wordcloud · core

**Prompt:** what makes a country rich?
**Notes for the instructor:** The opening prompt again. Compare with the first cloud: expect productivity, technology, ideas and institutions to grow, and saving to shrink. Ask what changed.
*Source: routine*

### C2 · scale · core

**Prompt:** how confident are you after class?
**Items:** I can explain why an economy moves toward a steady state; I can solve for steady-state capital and output per person; I can predict the effects of more saving, faster depreciation or population growth; I can use transition dynamics to read growth data across countries
**Notes for the instructor:** The same four statements as at the start. Compare the averages with the opening scale.
*Source: learning goals*

### C3 · open · core

**Prompt:** could saving and investment alone have made South Korea rich forever? Answer in one or two sentences.
**Notes for the instructor:** The opening question, now with the model. A good answer: no; higher investment raised the steady state of South Korea and gave it a fast transition, but diminishing returns end growth from capital, and most of the income gap is productivity. Responses stay in the report for review.
*Source: slides.qmd p55 notes (one-sentence answer to the opening question)*

### C4 · leaderboard · core

**Notes for the instructor:** Final leaderboard of the chapter.
*Source: routine*

### C5 · duck · core

**Notes for the instructor:** Duck race: a random prize draw among everyone who joined. Press Start.
*Source: routine*
