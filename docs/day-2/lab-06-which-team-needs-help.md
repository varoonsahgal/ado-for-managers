---
title: "Which Team Needs Help?"
lab: 6
day: 2
module: "Module 6 · Understanding Delivery Metrics and Team Performance"
duration: 50
class_minutes: 35
class_parts: [1, 2, 3, 4, 5, 6]
class_note: "Every Part, in pairs"
sea_state: rough
role: "Delivery Manager, Digital Banking"
summary: "Two teams, two very different stories. Read velocity, throughput, cycle time and flow, then decide who actually needs help and what kind."
one_thing: "Never judge a team on one chart. Find three signals that agree across output, flow and outcomes, then change the system, not the number."
next_title: "Lab 7 · The Cross-Team Bottleneck"
next_url: "day-2/lab-07-cross-team-bottleneck/"
next_hook: "Real-Time Fraud Alerts, priority number one, is 4% done, and the Chief Risk Officer has heard secondhand that it's 'a bit behind'. She wants to know who's waiting on whom, how late it really is, and what her options cost, by four."
---

!!! briefing "Mission briefing"
    Your Command Center's legend says never compare velocity across teams. A steering slide just did: **Mobile Banking** completed 44 points last sprint, up a third in five sprints; **Digital Accounts** completed 26, as always. Someone asked whether Digital Accounts "needs help getting its numbers up". Diego Ramirez, Mobile's engineering manager, says his team is flat out. Only one of those points at the team that needs help.

    Treat it as a case: a gut call, then evidence in three families (**output**, **flow**, **outcomes**), then a verdict and a half-page help plan.

    **Done looks like:**

    1. A gut call on record before you open a chart (Part 1)
    2. An eight-row evidence table for both teams (Parts 2 to 5)
    3. A verdict backed by all three families, and a help plan at `/Training/P##/Mobile Banking Help Plan` (or named for the team that needs it) (Part 6)

<div class="msg" data-initials="PR" data-tone="teal" markdown>
<p class="msg-head"><strong>Priya Raman</strong><span>Director, Digital Banking · 9:12 AM</span></p>

Steering went sideways. Someone saw 44 against 26 and asked if Grace's team needs support. Diego tells me Mobile is drowning. I'd rather not guess. Which of my teams needs help, what kind of help, and what should I *not* do? Evidence, not adjectives. I see Dana at two.
</div>

## What you'll walk away with

- Put a gut call on record, then learn which number fooled you
- Apply the **three signals rule**: reach a verdict only when output, flow and outcomes agree
- Read velocity beside throughput to spot point inflation, and tell a capacity fact from a health problem
- Use the cumulative flow diagram and cycle time to find where work waits and what the wait costs
- Check what output is worth: the bugs it leaves, the share that serves no Feature, the Features that moved
- Turn a diagnosis into owned actions with a metric to watch, and name what you won't do

## Before you set sail

- **Teams you'll read (never change):** `Mobile Banking` and `Digital Accounts`. In-context Analytics report settings (**Velocity by**, rolling periods) are **per user**, so change them freely.
- **Your Command Center** from [Lab 5](lab-05-command-center.md) already holds Mobile's Velocity, CFD and Cycle Time widgets: your fastest route. Every signal also has an in-context route.
- **You'll create:** at most two extra widgets on your own Command Center, and the wiki page `/Training/P##/Mobile Banking Help Plan`.
- **Work in pairs if you can:** one takes each team, then you merge the case file. Half the clicking, twice the arguing.
- **Time-box:** 35 minutes in class, in pairs: each of you takes one team. Gut call 2, evidence 25 (Parts 3 to 5), verdict 8. Write the help plan as three bullets, not half a page.

## Part 1 — Make the gut call

**The question:** judged only on the steering slide, which team needs help? Answer before you see any evidence. Here is the whole slide, from each team's Velocity report:

| Sprint 13 | Mobile Banking | Digital Accounts |
|:--|--:|--:|
| Points completed | **44** | **26** |
| Stories completed | 12 | 10 |
| Velocity, Sprint 9 → Sprint 13 | 33 → 44 | 24 → 26 |

!!! predict "Make a call"
    In **Overview › Wiki**, create `/Training/P##/Mobile Banking Help Plan` as a sub-page of your `P##` page (rename it later if your verdict changes). Write three things at the top:

    1. **Gut call:** which team needs help? Mobile Banking, Digital Accounts, or neither.
    2. **Confidence:** 1 to 5.
    3. **The one number that drove it.**

Your instructor will take a show of hands. Don't edit your gut call afterwards: comparing it with your verdict is half the lesson.

<div class="quiz quick" markdown>

**Halfway through the evidence, your partner wants to rewrite the gut call at the top of your page "so the page tells one story". What do you say?**

- [ ] Rewrite it, and lower the confidence score to match
- [x] Leave it alone: comparing it with the verdict is the point
- [ ] Delete it, since only the evidence matters now
- [ ] Rewrite it after the verdict, so the two agree

<div class="quiz-why" markdown>
A gut call only teaches you something if it stays as you first wrote it. Next to the verdict, it shows which number fooled you, so you can distrust that kind of number next time. Rewrite it and the lesson is gone.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My gut call, confidence and deciding number are written at the top of my help plan page

!!! takeaway "Takeaway"
    Write your judgment down before you see the evidence: it's the only honest way to learn which numbers fool you.

## Part 2 — Open the case file

**The question:** what evidence would settle it? Copy this table below your gut call. Parts 3, 4 and 5 each fill one family.

| # | Family | Signal | Where it lives | Mobile Banking | Digital Accounts | What it means |
|:-:|:--|:--|:--|:--|:--|:--|
| 1 | Output | Velocity (Sum of Story Points), S9 → S13 | Velocity report | | | |
| 2 | Output | Throughput (stories completed), S9 → S13 | Velocity report, by count | | | |
| 3 | Output | Commitment reliability (completed ÷ planned) | Velocity report, Planned vs Completed | | | |
| 4 | Flow | Work waiting in the flow | Cumulative Flow Diagram | | | |
| 5 | Flow | Cycle time trend and spread | Cycle Time widget | | | |
| 6 | Outcomes | Open bug trend | Burndown widgets on the Program Overview | | | |
| 7 | Outcomes | Share of completed points with no parent Feature | Velocity report drill-down | | | |
| 8 | Outcomes | Feature progress | Features backlog rollup | | | |

!!! why "Why fill every row, for both teams"
    Whichever team you suspect, the other one is your baseline. It shows what normal looks like on the same charts, over the same sprints. And filling every row, not only the ones that fit your gut call, keeps you from collecting just the evidence that agrees with you.

!!! insight "Lighthouse insight: the three signals rule"
    Velocity can rise because a team got faster, or because its estimates grew. A burndown can flatten because the team is stuck, or because nobody moved the cards. Before you act, find **three independent signals**, one from each family:

    - **Output:** how much finished (velocity, throughput, reliability)
    - **Flow:** where work waits on the way (CFD, cycle time, work in progress)
    - **Outcomes:** what the output was worth (quality, alignment, Feature progress)

    When all three point the same way, act. When they disagree, go and ask the team, because the disagreement *is* the finding.

<div class="quiz quick" markdown>

**A team's velocity is up and its cycle time is steady, but its open bugs have doubled. What's your next move?**

- [ ] Call it healthy: two of the three signals look good
- [ ] Get it help now: the bug trend outweighs the rest
- [x] Ask the team what's going on: the signals disagree
- [ ] Wait a sprint and see which signal wins

<div class="quiz-why" markdown>
The rule needs all three families to agree before you act. Here output and flow look fine but outcomes don't, so you have no verdict either way. The disagreement is the finding: take it to the team and ask what's behind the bugs.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] The eight-row evidence table sits below my gut call

!!! takeaway "Takeaway"
    One chart is an anecdote: act when output, flow and outcomes agree, and take the question to the team when they don't.

## Part 3 — Exhibit A: output

**The question:** is Mobile Banking really faster? Start with output, the family the steering slide showed.

!!! challenge "Challenge: Is Mobile really faster?"
    Fill rows 1 to 3 for **both** teams, Sprints 9 to 13. For row 3, compute Completed ÷ Planned per sprint, as you did in [Lab 4](../day-1/lab-04-sprint-delivery-report.md). Then answer in one sentence: *is Mobile Banking's rising velocity good news?*

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    One report answers all three rows. It sums points or counts items, shows **Planned** beside **Completed**, and is already on your Command Center.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    **Boards › Backlogs**, team `Mobile Banking`, **Stories** level, **Analytics** tab, **Velocity** card › **View full report**. Toggle **Velocity by** between **Sum of Story Points** and **Count of Work Items**. Repeat for team `Digital Accounts`. Hover over any bar for its exact numbers.

    Velocity counts only work planned into a sprint, and these teams never put bugs in a sprint, so the count is a count of stories.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    | Sprint | 9 | 10 | 11 | 12 | 13 |
    |:--|--:|--:|--:|--:|--:|
    | **Mobile** planned / completed points | 38 / 33 | 44 / 37 | 50 / 41 | 56 / 45 | 62 / 44 |
    | **Mobile** stories completed | 12 | 12 | 13 | 12 | 12 |
    | **Mobile** points per story | 2.75 | 3.08 | 3.15 | 3.75 | 3.67 |
    | **Mobile** reliability | 87% | 84% | 82% | 80% | **71%** |
    | **Digital Accounts** planned / completed points | 26 / 24 | 26 / 26 | 25 / 25 | 27 / 24 | 26 / 26 |
    | **Digital Accounts** stories completed | 9 | 10 | 10 | 9 | 10 |
    | **Digital Accounts** reliability | 92% | 100% | 100% | 89% | 100% |

    **Reading:** Mobile's points rose by a third while its story count didn't move. Each story got bigger on paper: **point inflation**. Mobile also plans more every sprint (38 → 62) and delivers a smaller share; carry-over grew from 2 stories (5 points) in Sprint 9 to 6 stories (18 points) in Sprint 13. Digital Accounts plans about 26 and delivers about 26, every sprint.

    **So what?** *No. Mobile's velocity rose because its estimates grew, not its output, and the gap between what it promises and what it delivers is widening.*

<figure class="hp-shot" data-shot="lab06-velocity-points-vs-count" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Mobile Banking › Analytics › Velocity (points, then count)</span></div>

![The same five sprints, measured two ways. By Sum of Story Points (left), completed climbs 33 → 45. By Count of Work Items (right), it stays at 12 or 13 stories a sprint. The team isn't faster; the yardstick grew.](../assets/shots/lab06-velocity-points-vs-count.png){ loading=lazy }

<figcaption markdown>The same five sprints, measured two ways. By **Sum of Story Points** (left), completed climbs 33 → 45. By **Count of Work Items** (right), it stays at **12 or 13 stories** a sprint. The team isn't faster; the yardstick grew.</figcaption>
</figure>

!!! reef "Reef ahead: “Digital Accounts has the lowest throughput, so it needs help”"
    If your gut call was Digital Accounts, so was the steering group's. Digital Accounts does finish fewer stories (9 or 10 against Mobile's 12), but it finishes **what it plans**, at 89 to 100% every sprint. Lower throughput with steady delivery is a **capacity fact** ("this team finishes less") to plan around, not a **health problem** ("this team is getting worse"). "Help" aimed at a healthy team usually means pressure, and pressure buys inflated estimates and less predictability.

!!! insight "Lighthouse insight: velocity measures estimates, throughput measures finishing"
    **Velocity** sums a team's own estimates for what it finished: a planning input *for that team* only. **Throughput** counts items finished, and nobody can re-estimate a "1". When velocity climbs and throughput stays flat, the yardstick changed, not the speed. Watch both, and as [Lab 4](../day-1/lab-04-sprint-delivery-report.md) showed, never compare either across teams.

<div class="quiz quick" markdown>

**Another team's velocity climbs from 20 to 30 points over five sprints, but it finishes 8 stories every sprint. What do you ask the team?**

- [x] What changed in how it estimates
- [ ] How it got 50% faster
- [ ] Why it still finishes so few stories
- [ ] Whether it can keep growing this fast

<div class="quiz-why" markdown>
Same number of stories, more points: each story got bigger on paper. Mobile shows the same pattern: about 12 stories a sprint while its points rose from 33 to 44. Nothing finished faster, so ask about estimates, not speed.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] Rows 1 to 3 are filled for both teams
    - [ ] I can explain point inflation using Mobile's numbers in one sentence

!!! takeaway "Takeaway"
    Velocity measures estimates, so read it beside throughput, and judge each team against its own plan, never against another team's points.

Output says Mobile promises more and delivers less. It doesn't say why.

## Part 4 — Exhibit B: flow

**The question:** where does Mobile's work get stuck, and what does the wait cost? Mobile Banking moves stories New → Active → Resolved → Closed, and **Resolved** means *code complete, waiting for QA*. Hold that thought.

!!! predict "Make a call"
    In Sprint 9, a Mobile Banking story took about **3.5 days** from Active to Closed. Before you open a chart, guess: **how long by Sprint 13?** And has Digital Accounts' cycle time moved the same way?

!!! challenge "Challenge: Find the bottleneck"
    Fill rows 4 and 5 for both teams. Then name **where** in Mobile Banking's process work waits, **why**, and **what's waiting there right now**.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    In a CFD, each band is a board column, and a band that **thickens** is a queue. Cycle time shows whether the queue costs time.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    - **CFD:** **Boards › Backlogs**, team `Mobile Banking`, **Stories**, **Analytics** › **Cumulative Flow Diagram** › **View full report**. Set **Rolling period** to **Custom rolling period** and **Custom days** to `80`, which reaches back to the start of Sprint 9. (The presets are 14, 30, 60 and 180 days.) Repeat for `Digital Accounts`.
    - **Cycle time:** use `Cycle time · Mobile Banking` on your Command Center. Then add a second **Cycle Time** widget for **Team** `Digital Accounts` with the same settings (**Work item type** `User Story`, **Rolling period (days)** `80`).
    - **Right now:** **Boards › Sprints**, team `Mobile Banking`, `Sprint 14`. Look at what's in **Resolved** and who it's assigned to.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    | Signal | Mobile Banking | Digital Accounts |
    |:--|:--|:--|
    | **CFD** | The mid-blue **Resolved** band thickens: one or two items in early September, three to five through October, six now. Stories pile up between "code complete" and "tested" | Thin, parallel bands. Work arrives and leaves at about the same rate |
    | **Cycle time** | Average rises from about **3.5 days** (Sprint 9) to about **9 days** (Sprint 13), and the shaded spread widens | Steady at **4 to 5 days**, narrow spread |
    | **Right now** | 3 stories, 11 points, sit in Resolved waiting for **Ava Patel, the team's only tester**: 6 days, 5 days and 2 days | Nothing queued |

    **So what?** *Mobile has a testing bottleneck.* Four engineers produce work faster than one tester can verify it, so more waits in Resolved each sprint, cycle time stretches, and stories miss the sprint end: Exhibit A's carry-over. Velocity and rollups credit only Closed work, so 11 points of finished code show as *not delivered* while they wait.

<figure class="hp-shot" data-shot="lab06-cfd-mobile" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Mobile Banking › Analytics › Cumulative Flow Diagram (80 days)</span></div>

![Each band is a board column. The mid-blue Resolved band, finished code waiting for a tester, is a sliver in September and six items thick by November.](../assets/shots/lab06-cfd-mobile.png){ loading=lazy }

<figcaption markdown>Each band is a board column. The mid-blue **Resolved** band, finished code waiting for a tester, is a sliver in September and six items thick by November.</figcaption>
</figure>

<figure class="hp-shot" data-shot="lab06-cycle-time-pair" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - Digital Command Center › Cycle Time · two teams</span></div>

![Same widget, two teams. Mobile's moving average climbs from about 3 days to about 9, and its shaded spread widens. Digital Accounts holds at 4 to 5 days. (Watch the axes: they differ.)](../assets/shots/lab06-cycle-time-pair.png){ loading=lazy }

<figcaption markdown>Same widget, two teams. Mobile's moving average climbs from about 3 days to about 9, and its shaded spread widens. Digital Accounts holds at 4 to 5 days. (Watch the axes: they differ.)</figcaption>
</figure>

!!! insight "Lighthouse insight: more in progress means slower, not faster"
    Little's Law: **average time in progress ≈ work in progress ÷ finishing rate**. Mobile has about 10 stories in progress (7 Active, 3 Resolved) and finishes about 12 a sprint, so a story spends most of a sprint in flight. Digital Accounts has 3 in progress, finishes about 10, and moves stories through in days. Ethan Brooks alone has six active items.

<div class="quiz quick" markdown>

**Diego says, "We finish more than our velocity shows." Where do you look to check his claim?**

- [ ] The Velocity report, switched to count
- [ ] The scope line on Sprint 14's burndown
- [ ] The orphan tile on your Command Center
- [x] The stories sitting in **Resolved** right now

<div class="quiz-why" markdown>
Velocity credits only Closed work. On Mobile's board, **Resolved** means code complete, waiting for QA, and 3 stories worth 11 points sit there now. Diego is partly right: the code is written. It just isn't delivered until it's tested.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] Rows 4 and 5 are filled for both teams
    - [ ] I can name Mobile's bottleneck, its cause, and what's waiting there now

!!! takeaway "Takeaway"
    When a team says it's flat out, find where its work waits and count what it has started: more in progress means slower, not faster.

## Part 5 — Exhibit C: outcomes

**The question:** what is the output worth? A team can finish plenty, fast, and still fall behind if the work creates rework or isn't what the portfolio needs.

!!! challenge "Challenge: What is the output worth?"
    Fill rows 6 to 8 for both teams. For row 7, compute the orphan share for at least **Sprint 9 and Sprint 13**. For row 8, stay at Feature altitude: which Features moved, and which are due?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    You read row 6 in Lab 4. Row 7 hides behind the Velocity report's bars, which open the items behind them. Row 8 is a rollup column on a Features backlog (Lab 1).

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    - **Bugs:** **Overview › Dashboards** › `HarborPoint Program Overview`, the two **Open bugs since Sprint 9** widgets at the bottom. Read the first and last bars of each, and notice where the orange **Total Scope** line pulls away.
    - **Orphans:** in Mobile's Velocity report (**Velocity by** **Sum of Story Points**), select the Sprint 13 **Completed** bar. A new tab opens a query of exactly those items, *Mobile Banking Velocity - Sprint 13 - Completed*. Add the `Parent` and `Story Points` columns and add up the points with no parent. Repeat for Sprint 9, and for Digital Accounts.
    - **Features:** **Boards › Backlogs**, team `Digital Portfolio`, **Features**, with **Target Date** and the **Progress by Story Points** rollup column.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    | Signal | Mobile Banking | Digital Accounts |
    |:--|:--|:--|
    | **Open bugs** | **9 → 42** since the start of Sprint 9, nearly fivefold. 3 are Severity 1-Critical, and one Priority 1 bug on Mobile Check Deposit 2.0 has no owner | **7 → 4**, falling |
    | **Orphan share of completed points** | S9 27% · S10 30% · S11 29% · S12 36% · **S13 52%** (23 of 44 points, 6 of 12 stories) | **21%** in Sprint 9, then about a tenth or less every sprint since (S13: 2 of 26 points) |
    | **Feature progress** | `Mobile Check Deposit 2.0` due **this sprint** at 61%: it will miss. `Real-Time Fraud Alerts` 4% (blocked on Security, Lab 7). `Biometric Login` 53%, due Sprint 16 | `Paperless Statements & Documents` **closed** last sprint. `Spending Insights` 88%. `Online Account Opening` 59%, due Sprint 16 |

    **So what?** *Mobile's output is worth less than its velocity says.* More than half of last sprint's "record" points served no Feature while its most urgent Feature slipped, and its bugs are the debt it takes on to look fast. Digital Accounts' smaller output lands almost entirely on Features, and they're closing.

<figure class="hp-shot" data-shot="lab06-bug-trend" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › Burndown widget · Mobile Banking · Bugs · weekly since Sprint 9</span></div>

![The quality signal behind the rising velocity: open bugs more than quadrupled in five sprints, and the climb steepened in Sprint 13.](../assets/shots/lab06-bug-trend.png){ loading=lazy }

<figcaption markdown>The quality signal behind the rising velocity: open bugs more than quadrupled in five sprints, and the climb steepened in Sprint 13.</figcaption>
</figure>

<div class="quiz quick" markdown>

**A team's velocity has held at 40 for three sprints. Meanwhile its open bugs tripled, and half its points went to stories with no parent Feature. What's the fairest summary?**

- [ ] Healthy: steady velocity is what you want
- [x] Busy, but worth less than its velocity says
- [ ] Too slow: it should aim for more points
- [ ] Unclear until you compare it with another team

<div class="quiz-why" markdown>
Velocity counts what finished, not what it was worth. Tripled bugs are debt the team pays back later, and points with no parent Feature move no Feature forward. Another team's numbers wouldn't help: points are each team's own scale.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] Rows 6 to 8 are filled for both teams
    - [ ] I know what share of Mobile's Sprint 13 points served no Feature

!!! takeaway "Takeaway"
    Credit a team's output only after you've checked what it cost in bugs and how much of it reached a Feature.

## Part 6 — Deliver the verdict and the help plan

**The question:** which team needs help, and what help fixes the cause? Count how many of the three families point at each team, then look back at your gut call.

!!! challenge "Challenge: The help plan"
    Write the verdict and a half-page help plan on `/Training/P##/Mobile Banking Help Plan`:

    1. **Verdict** in two sentences, citing at least one signal from each family: output, flow and outcomes.
    2. **Three actions.** For each: what changes, **who owns it** (a real HarborPoint name), and **the metric you'll watch**, with the direction you expect it to move.
    3. **What we will not do**, in two or three bullets.
    4. **One sentence about the other team.**

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Attack a **cause** you found, not a number: the testing bottleneck, too much work started, mid-sprint intake, quality debt, drifting estimates. Owners must be able to change the cause: Diego Ramirez (engineering manager), Hannah Cole (Product Owner), and Priya when pressure comes from outside the team.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    Take metrics you can check on your Command Center every Monday: cycle time, the Resolved band, planned vs completed, the urgent-bug and orphan tiles, throughput by count. Mid-sprint intake shows in Sprint 14's burndown as **Total Scope Increase** (5 points, all orphan work).

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    **Verdict.** *Mobile Banking needs help with its system, not its effort. All three families agree: its **output** is inflated and less reliable (points up a third with stories flat, reliability 87% → 71%), its **flow** is stuck behind a single tester (cycle time more than doubled), and its **outcomes** are slipping (open bugs 9 → 42, 52% of last sprint's points on no Feature).*

    | # | Action | Owner | Metric to watch |
    |:-:|:--|:--|:--|
    | 1 | **Unblock testing.** Finish before starting: engineers pair with Ava Patel and test each other's stories before picking up new work, with a limit of three stories in Resolved. Make the case to Priya for a second tester or test automation in PI 5. | Diego Ramirez | **Cycle time** back toward 5 days within two sprints; the **Resolved band** in the CFD stops widening |
    | 2 | **Protect the sprint and limit WIP.** No new work after day 1 without swapping something of equal size out. Marketing and other requests go through Hannah, and Priya backs her when they push. Cap active items per person (Ethan has six). | Hannah Cole, backed by Priya | **Reliability** back above 85%; **Total Scope Increase** at 0 on the sprint burndown |
    | 3 | **Pay down quality debt and re-anchor the work.** Reserve about a fifth of each sprint for bugs, P1s first, starting with the unowned P1 on Mobile Check Deposit 2.0. Agree a Definition of Done that ends at Closed with no open Severity 1 or 2 bugs. Every story gets a parent Feature or an explicit reason it doesn't. | Diego and Hannah | **Urgent bugs** tile trending down; **orphan share** under 20%; **throughput by count** holds steady while points stop climbing |

    **What we will not do:**

    - Set a velocity target, or praise or blame either team by velocity
    - Compare Mobile's and Digital Accounts' velocity, or ask Digital Accounts to "go faster"
    - Move more work onto Mobile because "it has the highest velocity"

    **The other team:** *Digital Accounts is healthy and predictable; protect it by planning with its real velocity of about 25 and keeping unplanned work away from it.*

    Also strong: re-anchor estimates with a few reference stories, and tell Priya now, not at sprint review, that Mobile Check Deposit 2.0 will miss.

    **So what?** *Mobile gets help with its system, and Digital Accounts gets protection.*

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>When all three families agree, act</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-chart-bar: **Output** <em class="hp-big">87% → 71%</em> <small>share of plan delivered</small></div>
<div class="hp-op">+</div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-timer-sand: **Flow** <em class="hp-big">3.5 → 9 days</em> <small>average cycle time, roughly</small></div>
<div class="hp-op">+</div>
<div class="hp-node" style="--c:#7a4e9e" markdown="span">:material-bug-outline: **Outcomes** <em class="hp-big">9 → 42</em> <small>open bugs since Sprint 9</small></div>
<div class="hp-op">=</div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-gavel: **Verdict** <em class="hp-big">Help Mobile</em> <small>fix its system, not its effort</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">One chart is an anecdote. All three families point at Mobile, so you act on the causes behind them. When the families disagree, ask the team instead.</p>
</div>

!!! deliverable "Deliverable"
    `/Training/P##/Mobile Banking Help Plan`, in this order: gut call, completed evidence table, verdict, three owned actions with metrics, "will not do" list, and the sentence about the other team. [Lab 8](lab-08-executive-status-review.md) builds its second risk on it.

!!! reef "Reef ahead: fixing the number instead of the team"
    The fastest "fix" for Mobile's dashboard is to plan less, estimate higher and close stories before Ava tests them. Each moves a number and makes the team worse. If changing what people *type*, not what they *do*, would satisfy an action, rewrite it.

!!! insight "Lighthouse insight: Goodhart's law, and metrics as conversation starters"
    *When a measure becomes a target, it ceases to be a good measure.* Make velocity a target and estimates inflate until it's met, with nothing changed. Use metrics to **open** a conversation ("your cycle time doubled; what's happening in Resolved?"), never to close one ("velocity is up, well done"). Diego already knows Ava is swamped; the metric makes it visible enough for someone with authority to act.

<div class="quiz quick" markdown>

**Your partner drafts four actions for Mobile. Which one should you send back for a rewrite?**

- [ ] Cap how many items each person has active
- [ ] Engineers test each other's stories before starting new ones
- [x] Close stories when coding ends, so they count sooner
- [ ] Send mid-sprint requests through Hannah first

<div class="quiz-why" markdown>
Closing a story before Ava tests it moves a number, not the work. Velocity rises and cycle time drops on paper, but nothing gets tested sooner. The other three change what people do, so their metrics would move for real.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My verdict cites at least one signal from each of the three families
    - [ ] I have three actions, each with a named owner and a metric with an expected direction
    - [ ] My page has a "will not do" list and one sentence about the other team
    - [ ] I compared my verdict with my Part 1 gut call

!!! takeaway "Takeaway"
    Aim every action at a cause, give it an owner and a metric, and never set a target the team can hit by changing what it types.

## Knowledge check

<div class="quiz" markdown>

**Which pair of signals most strongly points to a testing bottleneck on Mobile Banking?**

- [ ] Rising velocity and a rising bug count
- [x] A widening Resolved band in the CFD and rising cycle time
- [ ] Falling commitment reliability and rising orphan share
- [ ] A sprint burndown that flattens mid-sprint

<div class="quiz-why" markdown>
The CFD shows *where* work queues (Resolved means "waiting for QA" here) and cycle time shows the queue costs time: two independent views of one cause. The other pairs are real problems, but none locates where work waits.
</div>

</div>

<div class="quiz" markdown>

**In steering, someone points out that Digital Accounts completed 26 points to Mobile Banking's 44. What can you conclude about the two teams?**

- [ ] Mobile Banking is about 70% more productive
- [ ] Digital Accounts needs coaching to raise its velocity
- [x] Nothing about relative productivity: each team's Story Points are its own scale
- [ ] Digital Accounts is estimating too low

<div class="quiz-why" markdown>
Velocity sums a team's own estimates, so compare each team only with itself: Digital Accounts delivers what it plans; Mobile delivers a shrinking share of a growing plan.
</div>

</div>

<div class="quiz" markdown>

**Dana suggests a stretch goal: Mobile Banking reaches 50 points a sprint next PI. What's the best response?**

- [ ] Agree, since the trend is already heading there
- [ ] Agree, but measure throughput by count instead
- [x] Push back: a velocity target will inflate estimates; propose targets on the causes, like cycle time and reliability
- [ ] Ask Digital Accounts to set a matching goal so the teams stay fair

<div class="quiz-why" markdown>
Goodhart's law. Mobile controls its own estimates, so a points target is met by re-estimating, and the last five sprints suggest that's already happening. Target what the team can't game by typing: time to finish, share of plan delivered, defects escaping.
</div>

</div>

<div class="quiz" markdown>

**Mobile wants to finish more stories per sprint. Which change most directly shortens its cycle time?**

- [ ] Start more stories at the beginning of each sprint
- [x] Limit how much work is in progress, and finish (test) before starting new work
- [ ] Re-estimate the backlog with larger points
- [ ] Move testing to the end of the sprint so engineers can keep building

<div class="quiz-why" markdown>
Time in progress grows with work in progress. With one tester, starting more only lengthens the Resolved queue. Finishing first shrinks the queue, and cycle time falls with it.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. Was your gut call right? What would have changed your mind sooner?
    2. Which of your teams has the "best" numbers right now? Which signal from each family would you check before believing them?
    3. Where in your own process does work wait for one person or role? How would you know if that queue were growing?
    4. Has anyone in your organization turned velocity, or a similar metric, into a target? What happened to the estimates?
    5. Think of a team that's predictable but "slow". What would you say to the leader who wants it to go faster?

!!! bonus "Extra knots"
    1. **Two burndowns, one sprint.** Open Sprint 14's burndown for both teams (**Boards › Sprints**, team, `Sprint 14`, **Analytics**, **Burndown on** Story Points). Mobile: a **Total Scope Increase** of 5 points (two `unplanned` stories added on days 3 and 4, neither on a Feature), 12 of 65 points done. Digital Accounts: 10 of 26, no scope added. What does each say about next sprint?
    2. **How old is the debt?** Add a **Lead Time** widget for `Mobile Banking`, **Work item type** `Bug`. Lead time runs from creation, so it shows how long fixed bugs waited. What would you expect for the 30 bugs still in **New**, and why can't the widget show them?
    3. **Pre-empt the next bad idea.** Write the two sentences you'd say if someone proposed giving Digital Accounts' biggest upcoming Feature to Mobile Banking "because it has the highest velocity". You'll need them in [Lab 9](../day-3/lab-09-meet-the-deadline.md).

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes in your own Azure DevOps:

    1. **Read one team's velocity two ways.** On a team's backlog, open **Analytics** › **Velocity** › **View full report** and toggle **Velocity by** between **Sum of Story Points** and **Count of Work Items**. If points climb while the count stays flat, ask the team what changed in its estimates. Report settings are per user, so nobody else's view changes.
    2. **Find where work waits.** Open the same team's **Cumulative Flow Diagram** with a **Custom rolling period** that covers the last five sprints, and look for a band that thickens. Then check its cycle time, and take what you find to the team as a question, not a verdict.
    3. **Measure the work that serves no Feature.** In the Velocity report, select last sprint's **Completed** bar, add the `Parent` and `Story Points` columns to the query that opens, and add up the points with no parent. Do the same for a sprint five back, and see which way the share is moving.

## Key takeaways

- **Commit before you look.** A gut call written down first shows which number fooled you: distrust it next time.
- **Three families, one verdict.** Never judge a team on one chart: act when output, flow and outcomes agree, and ask the team when they don't.
- **Velocity measures estimates.** Rising points over a flat story count is inflation, not speed, and a team that finishes less but delivers its plan has a capacity fact, not a problem.
- **Find where work waits.** The CFD shows where the queue forms, cycle time shows what it costs, and more work in progress makes everything slower.
- **Output is worth what it serves.** Points that leave bugs behind or serve no Feature don't move the portfolio, however good the velocity looks.
- **Change the system, not the number.** Help means owned actions on causes (testing, WIP, intake, quality), each with a metric to watch, and never a velocity target.
