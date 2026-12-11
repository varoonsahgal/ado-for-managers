---
title: "The Executive Status Review"
lab: 8
day: 2
module: "Module 8 · Using Dashboards to Drive Decisions"
duration: 45
class_minutes: 30
class_parts: [1, 2, 3, 4]
class_note: "Parts 1 to 3 hands-on, then Part 4 as the briefing round at the end of the session"
sea_state: choppy
role: "Delivery Manager, Digital Banking"
summary: "Leadership is worried. Build a six-widget executive dashboard from an empty page, name the two risks that matter, and brief bottom line up front."
one_thing: "Executives don't need everything you know. Give them the answer first, the two risks that matter, and a decision one named person can say yes or no to."
next_title: "Lab 9 · Can HarborPoint Meet the Deadline?"
next_url: "day-3/lab-09-meet-the-deadline/"
next_hook: "Day 3 opens with a promotion: Ruth retires at the end of PI 4, and you're acting Program Manager. Dana's first ask: all of Instant Card Controls, whose card-lock API you found unscheduled in Lab 7, by the end of Sprint 17. She'd like a yes. She'll take a true answer."
---

!!! briefing "Mission briefing"
    Thursday's Executive Committee has Project Lighthouse on its agenda for the wrong reasons. Everyone has a chart and a worry, and none of it is a briefing yet. You'll turn the noise into one screen and one page.

    **Done looks like:** two risks you can defend (Part 1), a six-widget executive dashboard built from an empty page (Part 2), and a one-page briefing with owned asks (Part 3).

<div class="msg" data-initials="DW" data-tone="navy" markdown>
<p class="msg-head"><strong>Dana Whitfield</strong><span>EVP, Member Experience · 7:41 AM</span></p>

"Delays" is all I hear about Lighthouse, and nobody can tell me which ones matter. I have ten minutes with the Executive Committee on Thursday. One page: are we going to make it, what worries you most, and **what do you need me to decide?**
</div>

## What you'll walk away with

- Separate the risks that threaten portfolio priorities from the noise
- Build an executive dashboard from an empty page, where every widget points at a decision
- Write a one-page briefing in members' terms, with asks one person can say yes or no to

## Before you set sail

- **Bring nothing.** You build every query and widget here, so you don't need Lab 5's Command Center or any earlier query. If you did Labs 6 and 7, their pages make good links in Part 3; the hints carry what they found.
- **Time-box:** 30 minutes: Part 1 (6 minutes), Part 2 (15), Part 3 (9), with the catch-up after it to finish your page. Part 4 is the briefing round at the end of the session; Part 5 is an Extra knot.

## Part 1 — Choose your two risks

**The question:** which two risks deserve Dana's ten minutes? Triage like an emergency-room nurse: not who's shouting loudest, but who's in danger. Choose before you build anything, or your dashboard turns into a wall of widgets.

!!! challenge "Challenge: Triage the candidates"
    Seven things someone has called "a delay" this week. Pick the **two** that most threaten the **portfolio priorities**. A good risk has a priority at stake, **evidence** you can show, and a **decision** someone senior can make. For each one you drop, write one line on why: Dana may ask "what about that one?"

    | Candidate | What people are saying |
    |---|---|
    | **Real-Time Fraud Alerts** | "A bit behind." 4% done, due at the PI 4 System Demo |
    | **Mobile Check Deposit 2.0** | Due at the end of this sprint, 61% done |
    | **Mobile Banking's open bugs** | "The bug count is getting silly" |
    | **Audit Evidence Automation** | Mandatory exam work, Risk `1 - High`, about half done |
    | **In-Branch Digital Onboarding** | Only 15% done |
    | **Member Support velocity** | "Their chart fell off a cliff: 18, 17, 19, then 13, then 8" |
    | **Fraud Scoring Engine v2** | Target Date moved back two sprints |

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Group symptoms of one cause first. Fraud Scoring Engine v2's slip *is* the Fraud Alerts problem; Check Deposit and the bug count live in Mobile Banking, which also owns Fraud Alerts. For In-Branch Onboarding, compare what's left with Branch Experience's velocity. Before you believe a velocity cliff, ask what Azure DevOps counts as "completed".

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    **Risk 1: Real-Time Fraud Alerts will miss PI 4.** Priority number one, 4% done, due at the end of Sprint 16. Mobile's confirm/deny story is `blocked` on a Security API not due until Sprint 16. Fraud Scoring Engine v2's slip is the cause ([Lab 7](lab-07-cross-team-bottleneck.md) traces it). The decision is Simone's.

    **Risk 2: Mobile Banking's delivery health.** It threatens priority number two and Fraud Alerts, which Mobile owns. Check Deposit misses at 61%; Mobile delivered 71% of plan, down from 87%; open bugs rose from 9 to 42 ([Lab 6](lab-06-which-team-needs-help.md) weighs the evidence). Those are symptoms; the team's health is the risk.

    **Why not the others?**

    - **Audit Evidence Automation** is real but protected: Security spends 58% of its sprint on exam work. Its cost shows up in Risk 1.
    - **In-Branch Digital Onboarding** has 28 points left until Sprint 17, and its team delivers 16 to 18 a sprint. It's early, not late.
    - **Member Support's cliff** is a data problem: finished stories were left in **Resolved**, and one has no Story Points. You'll prove it in [Lab 11](../day-3/lab-11-dashboard-wrong.md).

<div class="quiz quick" markdown>

**Member Support's velocity chart reads 18, 17, 19, 13, 8. What does it get in your briefing?**

- [ ] Risk 2: delivery has collapsed and needs intervention
- [x] At most a line: it's being checked as a data issue, so no action yet
- [ ] Nothing at all: it's Carmen's problem, not the program's

<div class="quiz-why" markdown>
The loudest chart in the room is a bathroom scale on a thick rug: the reading is off because of how it's measured. Velocity counts only **Closed** stories, and Member Support left finished work in **Resolved**, so real delivery has held at about 18 points. A line still helps, because Dana may have seen the chart. **Try it:** open **Boards › Sprints**, team `Member Support`, `Sprint 13`. Three finished stories still sit in **Resolved**.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] Two risks, each with a priority, evidence and a decision owner, plus one line for each candidate I dropped

!!! takeaway "Takeaway"
    A risk earns executive time only when a priority is at stake, the evidence holds up and someone senior can decide; a chart you can't explain is a question.

## Part 2 — Build the executive view

**The question:** what does Dana need to see to believe your two risks? Test every widget: *if this number changed tomorrow, would Dana decide anything differently?* If not, it's decoration.

### Dashboards in two minutes

A car's dashboard doesn't show you the engine. It shows a few gauges wired to it, and a light that comes on when something needs you. An Azure DevOps dashboard works the same way.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>A dashboard is gauges, not the engine</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#0f8b8d" markdown="span">:material-engine-outline: **Work items** <em class="hp-big">Engine</em> <small>where the real state lives</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-filter-outline: **Query** <em class="hp-big">Wiring</em> <small>a saved question, asked again on every visit</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-gauge: **Widget** <em class="hp-big">Gauge</em> <small>shows one answer</small></div>
<div class="hp-arrow"></div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-view-dashboard-outline: **Dashboard** <em class="hp-big">Cockpit</em> <small>what Dana sees first</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">**A widget stores nothing.** Each time the page opens, every widget asks its query again: fix a query and its widgets are fixed; break it and they're all wrong together.</p>
</div>

You'll use five kinds of widget:

| Widget | Think of it as | Answers | On your dashboard |
|---|---|---|---|
| **Markdown** | The note on the windscreen | "So what?", in your words | The bottom line and the asks |
| **Query Tile** | A warning light | "How many?", with a color | Blocked work · Mobile P1 bugs |
| **Chart for Work Items** | A scoreboard | "How is it split?" | PI 4 commitments by team |
| **Burndown** | The trip computer | "Which way is it heading?" | Mobile's open bugs since Sprint 9 |
| **Query Results** | The mechanic's printout | "Which ones, exactly?" | Fraud Alerts: who waits on whom |

### Your six widgets

| # | Widget | Decision it informs |
|:-:|---|---|
| 1 | **Markdown**: the bottom line | Everything below |
| 2 | **Query Tile**: Blocked work | Who needs unblocking this week (Risk 1) |
| 3 | **Query Tile**: Mobile P1 bugs | Mobile stabilization (Risk 2) |
| 4 | **Chart**: PI 4 commitments by team | Which team needs a conversation |
| 5 | **Burndown**: Mobile open bugs since Sprint 9 | Mobile stabilization (Risk 2) |
| 6 | **Query Results**: Fraud Alerts: who waits on whom | Simone's trade (Risk 1) |

!!! predict "Make a call"
    Before you build widget 4, guess: **of the 13 Features tagged `PI4-Committed`, how many are Closed today?**

!!! speedrun "Speed run · 15 minutes"
    First save four flat queries in `Shared Queries/Training/P##/`: `Exec - Blocked work`, `Exec - Mobile open P1 bugs`, `Exec - PI 4 committed Features` and `Exec - Fraud Alerts stories`. Then create the project dashboard `P## - METP Executive Status` with the six widgets. Tiles 2 and 3 start red and turn green only at 0. The panel's words wait for Part 3. **Short on time?** Build widgets 1, 2, 3 and 6 first: they carry both risks.

<div class="timer" data-minutes="15" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    **Queries first, dashboard second:** a widget can only show a query that already exists.

    - **Your folder.** **Boards › Queries**, **All** tab, expand `Shared Queries/Training`. No `P##` folder? Select **New folder**, name it `P##`, location `Shared Queries/Training`. Not **My Queries**: Dana can open your dashboard but not your private queries.
    - **What each query finds** (all flat lists): open items tagged `blocked`, outside Training · Mobile Banking's open Priority 1 bugs · Features tagged `PI4-Committed` · the user stories under `Real-Time Fraud Alerts` (ID `2123`).
    - **Three traps.** The **New Dashboard** dialog starts on **Team Dashboard**: pick **Project Dashboard**. A chart can group only by columns its query shows, so add `Node Name` to the query *before* you build the chart. A new tile rule starts as green at `<=` `10`; change it to `0`, or a tile reading 4 shows green.

??? pilot "Harbor Pilot · Hint 2: Set the heading (the four queries)"
    For each: **Boards › Queries** › **+ New query**, type **Flat list of work items**, set the clauses below (delete any default row you don't need), **Run query** to check the count, then **Save query** into `Shared Queries/Training/P##/` with the name shown.

    **1. `Exec - Blocked work`.** **Expected: 1**, Mobile's confirm/deny story.

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | | Area Path | Not Under | `HarborPoint\Training` |
    | And | Tags | Contains | `blocked` |
    | And | State | Not In | `Closed,Removed` |

    **2. `Exec - Mobile open P1 bugs`.** **Expected: 4.**

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | | Work Item Type | = | `Bug` |
    | And | Area Path | Under | `HarborPoint\Digital\Mobile Banking` |
    | And | State | <> | `Closed` |
    | And | Priority | = | `1` |

    **3. `Exec - PI 4 committed Features`.** **Expected: 13.** Then **Column options** › **Add a column** › `Node Name` › **OK**, and **Save** again: the chart groups by it.

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | | Work Item Type | = | `Feature` |
    | And | Area Path | Not Under | `HarborPoint\Training` |
    | And | Tags | Contains | `PI4-Committed` |

    **4. `Exec - Fraud Alerts stories`.** **Expected: 11.** Then **Column options**: add `Node Name`, `Iteration Path` and `Tags`; on **Sorting**, sort by `Iteration Path`, ascending. **Save** again.

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | | Parent | = | `2123` |
    | And | Work Item Type | = | `User Story` |

    `2123` is `Real-Time Fraud Alerts`. A flat list can filter on **Parent** directly, so you don't need a tree query.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (the six widgets)"
    1. **Overview › Dashboards** › **+ New Dashboard**. **Name** `P## - METP Executive Status` (under 32 characters), **Dashboard Type** **Project Dashboard**, **Create**. No **Edit** button? Reload the page.
    2. **Edit** › **Add Widget**, search the widget's name, **Add**. Hover the new widget, select **Configure** (the gear), fill it in from the table, **Save**. Repeat, then **Done Editing**.

    | # | Widget | Configuration |
    |:-:|---|---|
    | 1 | **Markdown** | **Width** `6`, **Height** `2`, any placeholder text for now |
    | 2 | **Query Tile** | **Title** `Blocked work`, **Query** `Exec - Blocked work` (expand **Shared Queries** › `Training` › `P##`). **Default background color** red. **+ Add rule**: green, `<=` `0` |
    | 3 | **Query Tile** | **Title** `Mobile P1 bugs`, **Query** `Exec - Mobile open P1 bugs`, colors as tile 2 |
    | 4 | **Chart for Work Items** | **Title** `PI 4 commitments by team`, **Query** `Exec - PI 4 committed Features`, **Chart type** **Stacked bar**, **Y-axis** `Node Name`, **Group by** `State`, **Width** `3` |
    | 5 | **Burndown** | **Title** `Mobile open bugs since Sprint 9`. **Teams** `HarborPoint`, `Mobile Banking`. **Work item type** `Bug`, **Count of work items**. **Start date** `9/21/2026` (Sprint 9's first day), **Plot interval** **Weeks**, **Width** `4` |
    | 6 | **Query Results** | **Title** `Fraud Alerts: who waits on whom`, **Query** `Exec - Fraud Alerts stories`, **Width** `8`, **Height** `3`. **Display Columns**: `Title`, `Node Name`, `Iteration Path`, `State`, `Tags`; move `ID` back to **Available** so the sprint isn't cut off |

    Drag them into the order Dana reads: the panel across the top with the tiles beside it, the chart and the trend under them, the list at the bottom. A newspaper front page works the same way: headline, then pictures, then the story.

    **Chart won't offer `Node Name`?** The widget remembers the columns it saw when you picked the query. Close the panel without saving, reload, and configure it again.

    **Expected result:** tiles **1** and **4**, both red; the chart shows **13** Features across six teams, none Closed; the trend climbs from **9** to **42** open bugs; the list shows **11** stories, one tagged `blocked`.

    <figure class="hp-shot" data-shot="lab08-exec-dashboard" markdown>
    <div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - METP Executive Status</span></div>

    ![Six widgets, each tied to a decision: the bottom-line panel with two red tiles beside it, the PI 4 commitments chart and the Mobile bug trend, and the Fraud Alerts list, where the blocked Mobile story sits in Sprint 14 and the Security API it needs in Sprint 16.](../assets/shots/lab08-exec-dashboard.png){ loading=lazy }

    <figcaption markdown>The panel says the answer in words (you write it in Part 3). The list shows the problem in two rows: Mobile's `blocked` story is in **Sprint 14**, the Security API it needs is in **Sprint 16**.</figcaption>
    </figure>

**Check your call.** None of the 13 is Closed, and that's fine. Week 2 of the PI's second sprint is mile 3 of a marathon: nobody has finished, so the question is pace. Features close near their Target Dates, and only Check Deposit is due now. It won't close, and that's the red.

!!! why "Why red is the default"
    A check-engine light stays on until the engine is fixed, not until the driver feels better. Make the bad news the tile's **default** color and let only the fix (`0`) turn it green. Set it the other way and any count you didn't plan for shows a reassuring color nobody earned.

<figure class="hp-shot" data-shot="lab08-tile-rules" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - METP Executive Status › Query Tile › Configuration</span></div>

![Query Tile configuration: default background color red, and one conditional formatting rule that turns the tile green when the number of work items is 0 or fewer. Both tiles read red: 1 blocked item, 4 Mobile P1 bugs.](../assets/shots/lab08-tile-rules.png){ loading=lazy }

<figcaption markdown>Default **red**, one rule for the good case: **green at `<=` `0`**. A new rule starts at `10`; change it.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Widget 6 shows Mobile's `blocked` story, *Member confirms or denies a flagged transaction*, in Sprint 14. Security's *Real-time fraud risk score API* is in Sprint 16. What should Dana take from those two rows?**

- [ ] Mobile started too early and should pause the story
- [x] The plan has the customer two sprints ahead of its supplier, so someone senior has to move one of them
- [ ] Nothing yet: Sprint 16 is still inside PI 4

<div class="quiz-why" markdown>
It's a builder booked to hang the doors two weeks before the walls go up: no effort on the doors helps. Only a decision fixes it: pull the API into Sprint 15, or move Fraud Alerts. That's Simone's trade, and now it's visible on one widget. "Inside PI 4" isn't enough: the screen still needs testing after the API lands, and the System Demo is at the end of Sprint 16.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My dashboard has six widgets; its tiles read 1 and 4 in red, and turn green only at 0

!!! takeaway "Takeaway"
    Every widget on an executive view answers a question and points at a decision, and every number sits next to a threshold or a baseline.

## Part 3 — Write the BLUF

**The question:** what's the answer, and what do you need? **Bottom line up front** (BLUF) works like a GPS: the arrival time first, the route only if you ask. An executive who stops after two sentences should still know what to do. First, translate: the Executive Committee doesn't think in Story Points.

!!! challenge "Challenge: From widget to member"
    Read three of your widgets the way Dana will. For each, write what it means for members and the business, and the decision it supports.

    | Your widget shows | Member and business meaning | Decision |
    |---|---|---|
    | **Who waits on whom:** the `blocked` confirm/deny story in Sprint 14, Security's API in Sprint 16 | | |
    | **Mobile bugs:** 9 open at Sprint 9, 42 now, 4 of them Priority 1 | | |
    | **PI 4 commitments:** 13 Features, none Closed | | |

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    | Your widget shows | Member and business meaning | Decision |
    |---|---|---|
    | Who waits on whom | Fraud Alerts, priority one, can't finish in PI 4: members keep learning about fraud from their statement, not their phone | Simone: pull the API into Sprint 15, or move Fraud Alerts to Sprint 17 |
    | Mobile bugs 9 → 42 | Members are hitting defects in production, including a deposit failure nobody owns yet. Bugs arrive faster than they're fixed: the tap runs faster than the drain | Dana: two sprints of Mobile stabilization |
    | 13 committed, none Closed | No alarm yet; Check Deposit, the one due now, misses at 61% | No red light; re-plan Check Deposit honestly |

    About 45% of Mobile's bugs since Sprint 11 are tagged `escaped-defect`: members found them in production.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Turn every number into what members feel</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-chart-box-outline: **Widget** <em class="hp-big">9 → 42</em> <small>Mobile's open bugs since Sprint 9</small></div>
<div class="hp-arrow"></div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-account-heart-outline: **Member meaning** <small>members hit defects in production</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-gavel: **Decision** <small>Dana: two sprints of stabilization</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">**The middle step is your briefing.** Executives act on what members will feel, not on counts.</p>
</div>

!!! deliverable "Deliverable"
    Copy the wiki template `Templates` › `Executive Briefing (BLUF)` to `/Training/P##/Executive Briefing` (open it, **Edit**, copy the Markdown, close without saving, paste into your new page) and fill in one page:

    1. **Bottom line** in two sentences: are we going to make it, and what do you need? Write it last, then move it to the top.
    2. **Decisions needed**, each with one decider and a yes-or-no choice. "Support for Mobile" is not one; "No mid-sprint intake for Mobile for two sprints" is.
    3. **The two risks**, each with three lines of evidence and its member impact, and **options** (link your Lab 6 and Lab 7 pages if you have them)
    4. **What I'll watch next week**

    Then put the bottom line, the decisions and how to read the tiles in the dashboard's **Markdown** panel, dated "Updated: Sprint 14, week 2". The date works like the one on a milk carton: it tells Dana how far to trust what's inside.

??? pilot "Harbor Pilot · Bring it into port (model briefing)"
    > **Bottom line.** PI 4 will not deliver Real-Time Fraud Alerts, our number one priority, unless Simone makes one trade this week. Mobile Banking, which owns it, is overloaded and losing ground on quality, and I need Dana's backing for two sprints of stabilization.
    >
    > **Decisions needed.**
    > 1. **Simone, this week:** pull the risk-score API into Sprint 15 and hold Sprint 16 for the MVP, *or* move Fraud Alerts to Sprint 17 now.
    > 2. **Dana:** approve two sprints of Mobile stabilization: no mid-sprint intake, and temporary test capacity.
    > 3. **Simone, with the Executive Committee:** rank the Compliance Epic where reality has it.
    >
    > **Risk 1: Fraud Alerts will miss PI 4.** 4% done, due at the System Demo. To protect exam work, Security's risk-score API lands in Sprint 16; Mobile's confirm/deny screen is built but `blocked`. The Compliance Epic ranks last of six. *Member impact:* members learn about fraud from their statement, not their phone.
    >
    > **Risk 2: Mobile Banking's delivery health.** Check Deposit misses its date at 61%. Mobile delivered 71% of plan, down from 87%; open bugs rose from 9 to 42; finished stories wait for the only tester. *Member impact:* defects reach members, and every Mobile date is about 30% optimistic.
    >
    > **Options:** link *Fraud Alerts Options* (Lab 7) and *Team Help Plan* (Lab 6) if you have them. **I'll watch next week:** the API's sprint, confirm/deny's `blocked` tag, Mobile's Critical bugs and Resolved queue.

??? pilot "Harbor Pilot · Bring it into port (Markdown panel)"
    Most people read only the panel, so it carries the answer and the asks. Paste this into widget 1 (**Configure** › **Custom markdown**). It renders Markdown only, so no HTML.

    ```markdown
    ## METP Executive Status · Updated: Sprint 14, week 2
    **Bottom line:** Fraud Alerts (priority 1) misses PI 4 unless Simone makes one trade this week. Mobile Banking needs two sprints of stabilization.

    **Decisions needed:** (1) **Simone:** risk-score API into Sprint 15, or Fraud Alerts to Sprint 17. (2) **Dana:** no mid-sprint intake for Mobile, plus temporary test capacity.

    **Reading the tiles:** red until fixed, green only at 0 · PI 4 commitments: read against Target Dates, not against zero

    [Full briefing](<paste your Executive Briefing page URL>)
    ```

<figure class="hp-shot" data-shot="lab08-bluf-page" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Wiki › Training › P## › Executive Briefing</span></div>

![Dana reads the highlighted blocks: two sentences that answer are we going to make it? and what do you need?, and decisions that each name one decider.](../assets/shots/lab08-bluf-page.png){ loading=lazy }

<figcaption markdown>Dana reads the highlighted blocks: the two-sentence bottom line and the decisions.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Dana reads your first two sentences, then decides whether to read on. Which opening does the job?**

- [ ] "Overall status: Amber. Mobile Banking and Security are both under real pressure this PI."
- [ ] "Mobile's open bugs rose from 9 to 42 since Sprint 9, and 3 of them are Critical."
- [x] "Fraud Alerts misses PI 4 unless Simone makes one trade this week. I need your backing to stabilize Mobile."

<div class="quiz-why" markdown>
Only the Fraud Alerts opening answers both questions. The bug count leaves Dana guessing what to do, and "Amber" picked by feel is [Lab 4](../day-1/lab-04-sprint-delivery-report.md)'s watermelon: if you use a color, attach the rule that set it.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My first two sentences answer "are we going to make it?" and "what do you need?", and each decision names one decider
    - [ ] The dashboard's Markdown panel carries the bottom line, the decisions and how to read the tiles

!!! takeaway "Takeaway"
    Lead with the answer and the ask, in members' words, and give every decision one named person who can say yes or no.

## Part 4 — Survive Dana's questions

**Will your briefing hold up when Dana pushes?** Brief out loud in three minutes, then answer two cards in under 30 seconds each. In the session, two volunteers brief the room and your instructor plays Dana.

!!! challenge "Challenge: Dana's question cards"
    Dana picks any two. Answer each from your dashboard or one click from it.

    1. **"Are we going to make it?"**
    2. **"How do you know?"**
    3. **"What happens if we do nothing?"**
    4. **"Why didn't we know sooner?"**
    5. **"If I give you one more engineer, what changes?"**
    6. **"I saw Member Support's chart. Aren't they the real problem?"**

??? pilot "Harbor Pilot · Bring it into port (model answers)"
    1. "Not as planned. Fraud Alerts makes PI 4 only if the risk-score API moves into Sprint 15. That's Simone's call this week."
    2. "It's on the dashboard: the blocked confirm/deny story is in Sprint 14, and the API it needs is in Sprint 16. Security has 21 of its 36 points this sprint on exam work, and Fraud Scoring Engine v2's Target Date moved back two sprints."
    3. "The API lands in Sprint 16, Mobile tests it after that with one tester, and we find out at the System Demo that priority number one slipped into PI 5."
    4. "The re-plan was recorded on one work item and nothing downstream moved. Nobody had to decide, because the Compliance Epic was never ranked. That's decision 3."
    5. "In Security, not much this PI: a new engineer slows the team at first. In Mobile, a tester helps faster than a developer, because finished work is queuing for QA."
    6. "No. Their delivery is steady at about 18 points a sprint; the drop is finished work left in Resolved. I wouldn't act on that chart yet."

    **So what?** If an answer needed more than a click to support, put that evidence on the dashboard.

<div class="quiz quick" markdown>

**Dana asks something your page can't answer: "What would a one-PI slip on Fraud Alerts cost us in fraud losses?" Which reply keeps her trust?**

- [ ] "Not much: a sprint or two of exposure, at most."
- [x] "I don't have that number yet. I'll bring it, with its source, before Thursday's committee."
- [ ] "That's really a question for Simone's team."

<div class="quiz-why" markdown>
A confident guess is the fastest way to lose an executive: once one of your numbers turns out wrong, she discounts all the others. Say what you know, what you don't, and when you'll have it. Passing the question on leaves Dana with nothing to take to the committee.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I briefed in three minutes or less, answered two cards from the dashboard, and changed at least one line because of a question

!!! takeaway "Takeaway"
    Answer every executive question the way you wrote the page: the answer first, then the evidence, then the decision.

## Part 5 — Set the review rhythm

**How will this picture still be true next week?** A briefing is a snapshot. A cadence on a wiki page doesn't keep a dashboard honest; a review with an owner, a time-box and a fixed agenda does.

!!! challenge "Challenge: Design two reviews, 30 minutes each"
    Design a **weekly delivery review** ("what changed and what's stuck?") and a **monthly steering review** ("are we still working on the right things?"). For each: who attends, which views, the agenda, and the output.

??? pilot "Harbor Pilot · Bring it into port (a model design)"
    | | Weekly delivery review | Monthly steering review |
    |---|---|---|
    | **Who** | You, Ruth, the Product Owners; Aisha and Hannah for cross-team items | Dana, Simone, Priya, the directors, Ruth |
    | **Looks at** | `Exec - Blocked work`, `Exec - Fraud Alerts stories`, the team boards, the HarborPoint Program Plan | `P## - METP Executive Status`, PI Objectives, the Epic rank |
    | **Agenda** | 5 min: what changed. 15 min: red items and blocked dependencies, each leaving with an owner. 10 min: escalations | 5 min: BLUF. 15 min: the decisions, with options. 10 min: rank and capacity across Epics |
    | **Output** | Updated dates and tags, a refreshed, dated BLUF panel, an escalation list | Recorded decisions, an updated Epic rank |
    | **Rule** | If a date moved, the dates that depend on it move in the same meeting | No decision without options and a named owner |

    **So what?** A panel still saying "Sprint 14" in Sprint 16 is milk past its date: the Executive Committee reads something false in your name. Its refresh belongs to the weekly review.

<div class="quiz quick" markdown>

**Which review rule would have caught Aisha's re-plan of Fraud Scoring Engine v2 within a week?**

- [x] If a date moves, the dates that depend on it move in the same meeting
- [ ] Every team refreshes its dashboard before the weekly review
- [ ] Any red dependency line goes to the monthly steering review

<div class="quiz-why" markdown>
The re-plan sat in plain view on one work item while nothing downstream moved. A fresh dashboard helps only if someone reads it for changes, and a monthly review sees it up to a month late.
</div>

</div>

!!! takeaway "Takeaway"
    A dashboard stays honest only when someone owns it and a recurring review is built to notice when a date moves.

## Knowledge check

<div class="quiz" markdown>

**Which "decision needed" is written best?**

- [ ] "Leadership support for Fraud Alerts"
- [ ] "Security to prioritize Fraud Alerts"
- [x] "Simone: pull the risk-score API into Sprint 15 by deferring 8 to 10 points of Adaptive MFA work, or move Fraud Alerts to Sprint 17 now"
- [ ] "Approval to escalate the Fraud Alerts dependency"

<div class="quiz-why" markdown>
A good ask names one decider, offers a yes-or-no choice, and states its cost. The others are requests for sympathy that leave the decision with a team that doesn't own both priorities.
</div>

</div>

<div class="quiz" markdown>

**You find a mistake in `Exec - Mobile open P1 bugs`: it said Priority `2`, not `1`. You fix it and save the query. What happens to the tile on Dana's dashboard?**

- [ ] Nothing, until you delete the tile and add it again
- [ ] Nothing, until you open the tile's configuration and save it
- [x] It shows the corrected count the next time the dashboard loads or refreshes
- [ ] Only new dashboards that use the query pick up the fix

<div class="quiz-why" markdown>
A widget stores no numbers: it asks its query again on every load. That's the strength (fix a query once and every widget on it is fixed) and the risk (break it once and every widget is wrong, with no warning). One exception: a **chart** remembers the query's columns from when you configured it, so a new column means reconfiguring the chart.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. In your last status report upward, could the reader find your ask in the first two sentences?
    2. Which chart gets the most attention in your leadership meetings? How is its number made?
    3. Which decision is your sponsor not making because nobody framed it as a choice with costs?

!!! bonus "Extra knots"
    1. **The 30-second test.** Can someone who hasn't seen your dashboard tell you the bottom line and the two decisions in 30 seconds, unaided? If not, what would you cut?
    2. **Trend the right thing.** Add a Velocity widget for `Mobile Banking` with **Display planned work for iterations** on. Is Planned versus Completed a better early warning than the bug count? Would you swap it in?

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes:

    1. **Put the bottom line on the page.** Add a dated **Markdown** panel to the dashboard your sponsor opens: bottom line, decisions needed, how to read the colors. Refresh it weekly.
    2. **Make bad news the default color** on a Query Tile that tracks a problem, with one rule that turns it green at 0.
    3. **Check how your loudest chart is made.** Look in a recent sprint for finished items not **Closed**, or with no Story Points.

## Key takeaways

- **Choose the argument first.** Escalate a risk only when a priority is at stake, the evidence holds up and someone senior must decide.
- **Every widget points at a decision.** A widget is a live window on a query: keep the view small, and give every number a threshold or a baseline.
- **Answer first, in members' words.** "Members are finding defects in production" moves an Executive Committee; "42 open bugs" doesn't.
- **One decision, one name.** Every ask names one person who can say yes or no.
- **Someone owns the picture.** A dashboard decays unless a weekly review refreshes it and moves dependent dates when one date moves.
