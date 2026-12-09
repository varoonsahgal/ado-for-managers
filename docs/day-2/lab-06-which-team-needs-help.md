---
title: "Which Team Needs Help?"
lab: 6
day: 2
module: "Module 6 · Understanding Delivery Metrics and Team Performance"
duration: 50
class_minutes: 35
class_parts: [1, 2, 3, 4, 5]
class_note: "Every Part"
sea_state: rough
role: "Delivery Manager, Digital Banking"
summary: "Two teams, two very different stories. Read velocity, throughput, cycle time and flow, then decide who actually needs help and what kind."
one_thing: "Never judge a team on one chart. Find three signals that agree across output, flow and outcomes, then change the system, not the number."
next_title: "Lab 7 · The Cross-Team Bottleneck"
next_url: "day-2/lab-07-cross-team-bottleneck/"
next_hook: "Real-Time Fraud Alerts, priority number one, is 4% done, and the Chief Risk Officer has heard secondhand that it's 'a bit behind'. She wants to know who's waiting on whom, how late it really is, and what her options cost, by four."
---

!!! briefing "Mission briefing"
    A steering slide just compared velocity across teams: **Mobile Banking** 44 points, up a third in five sprints; **Digital Accounts** 26, as always. Someone asked if Digital Accounts "needs help getting its numbers up". Mobile's engineering manager, Diego Ramirez, says his team is flat out.

    **Done looks like:** a gut call on record, evidence in three families (**output**, **flow**, **outcomes**) for both teams, and a verdict with a help plan at `/Training/P##/Team Help Plan`.

<div class="msg" data-initials="PR" data-tone="teal" markdown>
<p class="msg-head"><strong>Priya Raman</strong><span>Director, Digital Banking · 9:12 AM</span></p>

Someone at steering saw 44 against 26 and asked if Grace's team needs support. Diego tells me Mobile is drowning. Which team needs help, what kind, and what should I *not* do? Evidence, not adjectives: I see Dana at two.
</div>

## What you'll walk away with

- Put a gut call on record, then learn which number fooled you
- Reach a verdict only when output, flow and outcomes agree
- Read velocity beside throughput, and find where work waits with the CFD and cycle time
- Turn a diagnosis into owned actions, each with a metric to watch

## Before you set sail

- **Read, never change** the two teams' work. Report settings such as **Velocity by** are per user, so change them freely.
- **Time-box:** 35 minutes: gut call 2, evidence 25, verdict 8.

## Part 1 — Gut call, then the case file

**The question:** judged only on the steering slide, which team needs help? Here is the whole slide:

| Sprint 13 | Mobile Banking | Digital Accounts |
|:--|--:|--:|
| Points completed | **44** | **26** |
| Stories completed | 12 | 10 |
| Velocity, Sprint 9 → Sprint 13 | 33 → 44 | 24 → 26 |

!!! predict "Make a call"
    In **Overview › Wiki**, create `/Training/P##/Team Help Plan` under your `P##` page. At the top, write your **gut call** (Mobile Banking, Digital Accounts, or neither), your **confidence** from 1 to 5, and **the one number that drove it**. Don't edit it afterwards: next to your verdict, it shows which number fooled you.

Now copy this evidence table below your gut call. Parts 2, 3 and 4 each fill one family. Fill every row for Mobile Banking. Digital Accounts is your **baseline**: in class, rows 1, 3, 4 and 7 are enough.

| # | Family | Signal | Mobile Banking | Digital Accounts | What it means |
|:-:|:--|:--|:--|:--|:--|
| 1 | Output | Velocity (points), S9 → S13 | | | |
| 2 | Output | Throughput (stories), S9 → S13 | | | |
| 3 | Output | Reliability (completed ÷ planned) | | | |
| 4 | Flow | Where work waits (CFD) | | | |
| 5 | Flow | Cycle time trend | | | |
| 6 | Outcomes | Open bug trend | | | |
| 7 | Outcomes | Share of points with no parent Feature | | | |
| 8 | Outcomes | Feature progress | | | |

!!! insight "Lighthouse insight: the three signals rule"
    Any one chart can fool you: velocity rises when estimates grow. Act only when **output** (how much finished), **flow** (where work waits) and **outcomes** (what the output was worth) point the same way.

<div class="quiz quick" markdown>

**A team's velocity is up and its cycle time is steady, but its open bugs have doubled. What do you do?**

- [x] Ask the team about it: the disagreement is the finding
- [ ] Call it healthy: two of the three families look fine
- [ ] Trust velocity: it's the number steering reads

<div class="quiz-why" markdown>
A two-to-one vote is still an anecdote. When the families disagree, something is going on that no single chart explains: take it to the team as a question, not a verdict.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My gut call, confidence and deciding number are on my help plan page, with the evidence table below

!!! takeaway "Takeaway"
    Write your gut call down before you see the evidence, and act only when output, flow and outcomes agree.

## Part 2 — Exhibit A: output

**The question:** is Mobile Banking really faster? Start with output, the family the steering slide showed.

!!! challenge "Challenge: Is Mobile really faster?"
    Fill rows 1 to 3, Sprints 9 to 13; row 3 is Completed ÷ Planned per sprint. Then answer in one sentence: *is Mobile's rising velocity good news?*

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    One report answers all three rows. **Boards › Backlogs**, team `Mobile Banking`, **Stories**, **Analytics** › **Velocity** › **View full report**. Toggle **Velocity by** between **Sum of Story Points** and **Count of Work Items**, and hover over a bar for its numbers. Repeat for `Digital Accounts`. (These teams never put bugs in a sprint, so the count is a count of stories.)

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | Sprint | 9 | 10 | 11 | 12 | 13 |
    |:--|--:|--:|--:|--:|--:|
    | **Mobile** planned / completed points | 38 / 33 | 44 / 37 | 50 / 41 | 56 / 45 | 62 / 44 |
    | **Mobile** stories completed | 12 | 12 | 13 | 12 | 12 |
    | **Mobile** reliability | 87% | 84% | 82% | 80% | **71%** |
    | **Digital Accounts** planned / completed points | 26 / 24 | 26 / 26 | 25 / 25 | 27 / 24 | 26 / 26 |
    | **Digital Accounts** stories completed | 9 | 10 | 10 | 9 | 10 |
    | **Digital Accounts** reliability | 92% | 100% | 100% | 89% | 100% |

    Mobile's points rose by a third while its story count stayed flat: each story got bigger on paper, which is **point inflation**. It also plans more every sprint and delivers a smaller share. Digital Accounts finishes fewer stories but delivers what it plans.

    **So what?** *No. Mobile's velocity rose because its estimates grew, not its output.*

<figure class="hp-shot" data-shot="lab06-velocity-points-vs-count" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Mobile Banking › Analytics › Velocity (points, then count)</span></div>

![Mobile Banking's Velocity report twice: by Sum of Story Points, completed climbs 33 to 44; by Count of Work Items, it stays at 12 or 13 stories.](../assets/shots/lab06-velocity-points-vs-count.png){ loading=lazy }

<figcaption markdown>By points, 33 → 44. By count, 12 or 13 stories a sprint. The yardstick grew, not the team.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Another team's velocity climbs from 20 to 30 points over five sprints, but it finishes 8 stories every sprint. What do you ask the team?**

- [ ] How it got 50% faster
- [x] What changed in how it estimates
- [ ] Why it still finishes so few stories

<div class="quiz-why" markdown>
**Velocity** sums the team's own estimates; **throughput** counts items, and nobody can re-estimate a "1". Same count, more points: the stories got bigger on paper, as Mobile's did.
</div>

</div>

!!! why "Predictable isn't slow"
    Digital Accounts plans about 26 points and delivers about 25, sprint after sprint. That isn't a team that needs its numbers up: it's a team whose plan you can bank on. A low, steady velocity is a capacity fact to plan around, and [Lab 9](../day-3/lab-09-meet-the-deadline.md) plans around it.

!!! checkpoint "Checkpoint"
    - [ ] Rows 1 to 3 are filled, and I can explain point inflation with Mobile's numbers

!!! takeaway "Takeaway"
    Velocity measures estimates, so read it beside throughput, and judge each team against its own plan, never against another team's points.

## Part 3 — Exhibit B: flow

**The question:** where does Mobile's work get stuck, and what does the wait cost? Mobile moves stories New → Active → Resolved → Closed, and **Resolved** means *code complete, waiting for QA*.

!!! predict "Make a call"
    In Sprint 9, a Mobile Banking story took about **3.5 days** from Active to Closed. How long by Sprint 13?

!!! challenge "Challenge: Find the bottleneck"
    Fill rows 4 and 5. Then name **where** Mobile's work waits, **why**, and **what's waiting there now**.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    - **CFD:** team `Mobile Banking`, **Stories**, **Analytics** › **Cumulative Flow Diagram** › **View full report**, with a **Custom rolling period** of `80` days (back to the start of Sprint 9). Each band is a board column; a band that **thickens** is a queue.
    - **Cycle time:** add two **Cycle Time** widgets to your Command Center with Lab 5 Part 4's settings, one per team, team in each title.
    - **Right now:** **Boards › Sprints**, `Mobile Banking`, `Sprint 14`, with a `State Change Date` column. What's in **Resolved**, since when, and who must test it? The wiki's `Program` › `Team Directory` lists the testers.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | Signal | Mobile Banking | Digital Accounts |
    |:--|:--|:--|
    | **CFD** | The **Resolved** band thickens from one or two items in September to six now (3 stories, 3 bugs) | Thin, parallel bands: work leaves as fast as it arrives |
    | **Cycle time** | Up from about **3.5 days** (Sprint 9) to about **9** (Sprint 13), none under 7 | Steady at **4 to 5 days** |
    | **Right now** | 3 stories, 11 points, wait for **Ava Patel, the only tester**: 6, 5 and 3 working days | Nothing queued |

    **So what?** *Mobile has a testing bottleneck.* Four engineers produce work faster than one tester can verify it, so stories wait in Resolved, cycle time stretches, and work misses the sprint end: Exhibit A's carry-over.

<figure class="hp-shot" data-shot="lab06-cfd-mobile" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Mobile Banking › Analytics › Cumulative Flow Diagram (80 days)</span></div>

![Mobile Banking's cumulative flow over 80 days. The mid-blue Resolved band grows from a sliver to six items thick.](../assets/shots/lab06-cfd-mobile.png){ loading=lazy }

<figcaption markdown>**Resolved** (finished code waiting for a tester): a sliver in September, six items now.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Diego says, "We finish more than our velocity shows." Where do you look to check his claim?**

- [ ] The Velocity report, switched to count
- [ ] The scope line on Sprint 14's burndown
- [x] The stories sitting in **Resolved** right now

<div class="quiz-why" markdown>
Velocity credits only Closed work, and 3 stories worth 11 points sit in Resolved now. Diego is partly right: the code is written. It just isn't delivered until it's tested.
</div>

</div>

<figure class="hp-shot" data-shot="lab06-cycle-time-pair" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - Digital Command Center › Cycle Time · two teams</span></div>

![Cycle Time widgets for both teams: Mobile Banking's average climbs from about 3.5 to about 9 days; Digital Accounts holds at 4 to 5.](../assets/shots/lab06-cycle-time-pair.png){ loading=lazy }

<figcaption markdown>Mobile climbs from about 3.5 days to 9; Digital Accounts holds at 4 to 5. (The axes differ.)</figcaption>
</figure>

<div class="quiz quick" markdown>

**Mobile has about 10 stories in progress and finishes about 12 a sprint. Digital Accounts has 3 in progress and finishes about 10. Which team gets a story from Active to Closed faster?**

- [ ] Mobile: it finishes more stories per sprint
- [x] Digital Accounts: it has far less in progress
- [ ] About the same: their finishing rates are close

<div class="quiz-why" markdown>
Little's Law: **time in progress ≈ work in progress ÷ finishing rate**. Mobile's 10 ÷ 12 is most of a sprint per story; Digital Accounts' 3 ÷ 10 is a few days. Starting more work makes every item wait longer, and Ethan Brooks alone has six active: four stories, two bugs.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] Rows 4 and 5 are filled, and I can name Mobile's bottleneck, its cause, and what's waiting there now

!!! takeaway "Takeaway"
    When a team says it's flat out, find where its work waits and count what it has started: more in progress means slower, not faster.

## Part 4 — Exhibit C: outcomes

**The question:** what is the output worth? Finished work that creates rework or serves no Feature doesn't move the portfolio.

!!! challenge "Challenge: What is the output worth?"
    Fill rows 6 to 8. For row 7, compare Sprint 9 with Sprint 13. For row 8, stay at Feature altitude: which Features moved, and which are due?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    - **Bugs:** **Overview › Dashboards** › `HarborPoint Program Overview`, the two **Open bugs since Sprint 9** widgets: first and last bars.
    - **Orphans:** Mobile's Sprint 13 is your Lab 3 `06b` (23 of 44 points). For the rest, select a sprint's **Completed** bar in the Velocity report (by points), add `Parent` and `Story Points` to the query that opens, and total the points with no parent.
    - **Features:** team `Digital Portfolio`, **Features** backlog, with **Target Date** and **Progress by Story Points**.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | Signal | Mobile Banking | Digital Accounts |
    |:--|:--|:--|
    | **Open bugs** | **9 → 42** since Sprint 9; 3 Critical, and an unowned P1 on Mobile Check Deposit 2.0 | **7 → 4**, falling |
    | **Orphan share of completed points** | 27% in Sprint 9, rising to **52%** in Sprint 13 (23 of 44 points) | 21% in Sprint 9, about a tenth or less since (2 of 26 in Sprint 13) |
    | **Feature progress** | `Mobile Check Deposit 2.0` due **this sprint** at 61%: it will miss. `Real-Time Fraud Alerts` 4%. `Biometric Login` 53%, due Sprint 16 | `Paperless Statements & Documents` **closed** last sprint. `Spending Insights` 88%. `Online Account Opening` 59%, due Sprint 16 |

    **So what?** *Mobile's output is worth less than its velocity says.* Over half of last sprint's near-record points served no Feature while its most urgent Feature slipped. Digital Accounts' smaller output lands almost entirely on Features, and they're closing.

<figure class="hp-shot" data-shot="lab06-bug-trend" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › Burndown widget · Mobile Banking · Bugs · weekly since Sprint 9</span></div>

![Mobile Banking's open bugs, weekly since Sprint 9, climbing from 9 to 42.](../assets/shots/lab06-bug-trend.png){ loading=lazy }

<figcaption markdown>Behind the rising velocity, open bugs more than quadrupled in five sprints.</figcaption>
</figure>

<div class="quiz quick" markdown>

**A team's velocity has held at 40 for three sprints. Meanwhile its open bugs tripled, and half its points went to stories with no parent Feature. What's the fairest summary?**

- [ ] Healthy: steady velocity is what you want
- [ ] Unclear until you compare it with another team
- [x] Busy, but worth less than its velocity says

<div class="quiz-why" markdown>
Velocity counts what finished, not what it was worth. Tripled bugs are debt paid back later, and orphan points move no Feature.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] Rows 6 to 8 are filled, and I know what share of Mobile's Sprint 13 points served no Feature

!!! takeaway "Takeaway"
    Credit a team's output only after you've checked what it cost in bugs and how much of it reached a Feature.

## Part 5 — Deliver the verdict and the help plan

**The question:** which team needs help, and what help fixes the cause? Count how many families point at each team, then look back at your gut call.

!!! challenge "Challenge: The help plan"
    Below your evidence table on `/Training/P##/Team Help Plan`, a line or two each:

    1. **Verdict** in two sentences, citing a signal from each family.
    2. **Three actions**, each with **what changes**, **who owns it** (a real HarborPoint name) and **the metric you'll watch**, with the direction you expect.
    3. **What we will not do**, in two or three bullets.
    4. **One sentence about the other team.**

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Attack a **cause**, not a number: the test queue, too much work started, mid-sprint intake, quality debt. Owners must be able to change the cause: Diego Ramirez (engineering manager), Hannah Cole (Product Owner), and Priya for pressure from outside. Pick metrics your Command Center shows every Monday.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    **Verdict.** *Mobile Banking needs help with its system, not its effort. Its **output** is inflated and less reliable (points up a third with stories flat, reliability 87% → 71%), its **flow** is stuck behind a single tester (cycle time more than doubled), and its **outcomes** are slipping (open bugs 9 → 42, 52% of last sprint's points on no Feature).*

    | # | Action | Owner | Metric to watch |
    |:-:|:--|:--|:--|
    | 1 | **Unblock testing.** Finish before starting: engineers test each other's stories with Ava before picking up new work, with at most three stories in Resolved. Make the case for a second tester or test automation in PI 5. | Diego Ramirez | **Cycle time** back toward 5 days within two sprints; the **Resolved band** stops widening |
    | 2 | **Protect the sprint.** No new work after day 1 without swapping something out; requests go through Hannah, and Priya backs her. Cap active items per person (Ethan has six). | Hannah Cole, backed by Priya | **Reliability** back above 85%; no scope added on the burndown |
    | 3 | **Pay down quality debt.** Reserve about a fifth of each sprint for bugs, starting with the unowned P1. Every story gets a parent Feature or a stated reason. | Diego and Hannah | **Urgent bugs** trending down; **orphan share** under 20% |

    **What we will not do:** set a velocity target; compare the teams' velocity; give Mobile more work because "it has the highest velocity".

    **The other team:** *Digital Accounts is healthy and predictable; protect it by planning with its real velocity of about 25.*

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
</div>

<div class="quiz quick" markdown>

**A colleague drafts three actions for Mobile. Which one should you send back for a rewrite?**

- [x] Close stories when coding ends, so they count sooner
- [ ] Cap how many items each person has active
- [ ] Engineers test each other's stories before starting new ones

<div class="quiz-why" markdown>
It changes what people *type*, not what they *do*: the numbers improve on paper, but nothing gets tested sooner. That's Goodhart's law: *when a measure becomes a target, it ceases to be a good measure.* Use metrics to open a conversation, never to close one.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My verdict cites all three families, and I compared it with my gut call
    - [ ] I have three owned actions, each with a metric, plus a "will not do" list. [Lab 8](lab-08-executive-status-review.md) builds on this page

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
The CFD shows *where* work queues (Resolved means "waiting for QA") and cycle time shows what the queue costs: two independent views of one cause. The other pairs are real problems, but none locates the wait.
</div>

</div>

<div class="quiz" markdown>

**Dana suggests a stretch goal: Mobile Banking reaches 50 points a sprint next PI. What's the best response?**

- [ ] Agree, since the trend is already heading there
- [ ] Agree, but measure throughput by count instead
- [x] Push back: a velocity target will inflate estimates; propose targets on the causes, like cycle time and reliability
- [ ] Ask Digital Accounts to set a matching goal so the teams stay fair

<div class="quiz-why" markdown>
Goodhart's law: Mobile controls its own estimates, so a points target is met by re-estimating, and that already seems to be happening. Target what typing can't change: time to finish, share of plan delivered.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. Was your gut call right? Which number fooled you, or nearly did?
    2. Where in your own process does work wait for one person or role?
    3. Has anyone turned velocity into a target where you work? What happened to the estimates?

!!! bonus "Extra knots"
    1. **Two burndowns, one sprint.** Compare Sprint 14's burndown for both teams (**Boards › Sprints**, **Analytics**). Mobile: 5 points added mid-sprint, 12 of 65 done. Digital Accounts: 10 of 26, nothing added. What does each say about next sprint?
    2. **Pre-empt the next bad idea.** Write two sentences against giving Digital Accounts' biggest Feature to Mobile "because it has the highest velocity". You'll need them in [Lab 9](../day-3/lab-09-meet-the-deadline.md).

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes:

    1. **Read one team's velocity two ways.** Toggle the **Velocity** report between **Sum of Story Points** and **Count of Work Items**. Points climbing over a flat count means ask about estimates.
    2. **Find where work waits.** Look for a band that thickens in the team's **Cumulative Flow Diagram** over five sprints, and take it to the team as a question.
    3. **Measure work that serves no Feature.** Select last sprint's **Completed** bar, add `Parent` and `Story Points` to the query, and total the points with no parent.

## Key takeaways

- **Three families, one verdict.** Act when output, flow and outcomes agree; when they don't, ask the team.
- **Velocity measures estimates.** Rising points over a flat story count is inflation, not speed.
- **Find where work waits.** The CFD shows where the queue forms, cycle time shows what it costs, and more work in progress makes everything slower.
- **Output is worth what it serves.** Points that leave bugs behind or serve no Feature don't move the portfolio.
- **Change the system, not the number.** Owned actions on causes, each with a metric to watch, and never a velocity target.
