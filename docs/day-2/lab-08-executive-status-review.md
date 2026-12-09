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
summary: "Leadership is worried. Sharpen your dashboard to the indicators that matter, name the two biggest risks, and brief bottom line up front."
one_thing: "Executives don't need everything you know. Give them the answer first, the two risks that matter, and a decision one named person can say yes or no to."
next_title: "Lab 9 · Can HarborPoint Meet the Deadline?"
next_url: "day-3/lab-09-meet-the-deadline/"
next_hook: "Day 3 opens with a promotion: Ruth retires at the end of PI 4, and you're acting Program Manager. Dana's first ask: all of Instant Card Controls, whose card-lock API you found unscheduled in Lab 7, by the end of Sprint 17. She'd like a yes. She'll take a true answer."
---

!!! briefing "Mission briefing"
    Thursday's Executive Committee has Project Lighthouse on its agenda for the wrong reasons. You have Lab 5's Command Center, Lab 6's verdict on Mobile and Lab 7's options for Fraud Alerts. None of it is a briefing yet.

    **Done looks like:** two risks you can defend (Part 1), a seven-widget executive dashboard (Part 2), and a one-page briefing with owned asks (Part 3).

<div class="msg" data-initials="DW" data-tone="navy" markdown>
<p class="msg-head"><strong>Dana Whitfield</strong><span>EVP, Member Experience · 7:41 AM</span></p>

"Delays" is all I hear about Lighthouse, and nobody can tell me which ones matter. I have ten minutes with the Executive Committee on Thursday. One page: are we going to make it, what worries you most, and **what do you need me to decide?**
</div>

## What you'll walk away with

- Separate the risks that threaten portfolio priorities from the noise
- Build an executive dashboard where every widget points at a decision
- Write a one-page briefing in members' terms, with asks one person can say yes or no to

## Before you set sail

- **From earlier labs** (each has a fallback in the hints): `04 Features at risk` ([Lab 3](../day-1/lab-03-query-toolkit.md)), `/Training/P##/Team Help Plan` ([Lab 6](lab-06-which-team-needs-help.md)), and `/Training/P##/Fraud Alerts Options` and the `Fraud Alerts dependencies` query ([Lab 7](lab-07-cross-team-bottleneck.md)).
- **Time-box:** 30 minutes: Part 1 (8 minutes), Part 2 (12), Part 3 (10), with the catch-up after it to finish your page. Part 4 is the briefing round at the end of the session; Part 5 is an Extra knot.

## Part 1 — Choose your two risks

**The question:** which two risks deserve Dana's ten minutes? Choose before you build anything, or your dashboard turns into a wall of widgets.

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
    Group symptoms of one cause first. Fraud Scoring Engine v2's slip *is* Lab 7's Fraud Alerts problem; Check Deposit and the bug count live in Mobile Banking, which also owns Fraud Alerts. For In-Branch Onboarding, compare what's left with Branch Experience's velocity. Before you believe a velocity cliff, ask what Azure DevOps counts as "completed".

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    **Risk 1: Real-Time Fraud Alerts will miss PI 4.** Your [Lab 7](lab-07-cross-team-bottleneck.md) finding. Priority number one, 4% done, due at the end of Sprint 16, with Mobile's confirm/deny story `blocked` on a Security API not due until Sprint 16. Fraud Scoring Engine v2's slip is the cause. The decision is Simone's.

    **Risk 2: Mobile Banking's delivery health.** Your [Lab 6](lab-06-which-team-needs-help.md) verdict. It threatens priority number two and Fraud Alerts, which Mobile owns. Check Deposit misses at 61%; Mobile delivered 71% of plan, down from 87%; open bugs rose from 9 to 42. Those are symptoms; the team's health is the risk.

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
The loudest chart in the room. Velocity counts only **Closed** stories, and Member Support left finished work in **Resolved**, so real delivery has held at about 18 points. A line still helps, because Dana may have seen the chart. Before you escalate a trend, ask how the number is made. **Try it:** open **Boards › Sprints**, team `Member Support`, `Sprint 13`. Three finished stories still sit in **Resolved**.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] Two risks, each with a priority, evidence and a decision owner, plus one line for each candidate I dropped

!!! takeaway "Takeaway"
    A risk earns executive time only when a priority is at stake, the evidence holds up and someone senior can decide; a chart you can't explain is a question.

## Part 2 — Build the executive view

**The question:** what does Dana need to see to believe your two risks? Test every widget: *if this number changed tomorrow, would Dana decide anything differently?*

| # | Widget | Decision it informs |
|:-:|---|---|
| 1 | **Markdown**: the bottom line | Everything below |
| 2 | **Query Tile**: Features at risk | Where to look first |
| 3 | **Query Tile**: Mobile open P1 bugs | Mobile stabilization (Risk 2) |
| 4 | **Query Tile**: PI 4 committed Features closed | PI 4 re-planning |
| 5 | **Chart**: PI 4 committed Features by team and State | Which team needs a conversation |
| 6 | **Burndown**: Mobile open bugs | Mobile stabilization (Risk 2) |
| 7 | **Query Results**: Fraud Alerts dependencies | Simone's trade (Risk 1) |

!!! predict "Make a call"
    Before you build tile 4, guess: **how many Features tagged `PI4-Committed` are Closed today?**

!!! speedrun "Speed run · 12 minutes"
    Create the project dashboard `P## - METP Executive Status` with these widgets, in this order, saving queries in `Shared Queries/Training/P##/`. Give tiles 2 and 3 a color that turns at a threshold you write down. The panel's text waits for Part 3.

<div class="timer" data-minutes="12" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Start empty and bring over Lab 5 widgets with **⋯** › **Copy to Dashboard** (not **+ Copy Dashboard**, which duplicates every query). You need flat queries for Mobile's open bugs (with and without `Priority = 1`) and for Features tagged `PI4-Committed` (with and without `State = Closed`). Point the at-risk tile at `04 Features at risk` (the whole program), not Lab 5's Digital-only tile. On a Query Tile, make the **Default background color** the bad news and **+ Add rule** for the good case.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    **The queries** (flat lists, in `Shared Queries/Training/P##/`):

    - `Exec - Mobile open P1 bugs`: `Work Item Type` = `Bug`, `Area Path` Under `HarborPoint\Digital\Mobile Banking`, `State` <> `Closed`, `Priority` = `1`. **4.** Without the Priority clause, **Save as** `Exec - Mobile open bugs`: **42.**
    - `Exec - PI 4 committed Features`: `Work Item Type` = `Feature`, `Area Path` Not Under `HarborPoint\Training`, `Tags` Contains `PI4-Committed`. **13.** Add `State` = `Closed` and **Save as** `Exec - PI 4 committed Features closed`: **0.**

    **No `04 Features at risk` from Lab 3?** Build it, flat list, sorted by Target Date. **Expected result: 8.**

    | Group | And/Or | Field | Operator | Value |
    |:-:|:--|:--|:--|:--|
    | | | Work Item Type | = | `Feature` |
    | | And | Area Path | Not Under | `HarborPoint\Training` |
    | | And | State | Not In | `Closed,Removed` |
    | ┌ | And | Target Date | <= | `@Today + 21` |
    | │ | Or | Risk | = | `1 - High` |
    | └ | Or | Tags | Contains | `at-risk` |

    **No Lab 7 query?** A flat list with `Parent` = the ID of `Real-Time Fraud Alerts` and `Work Item Type` = `User Story` returns its 11 stories, without the predecessor rows.

    **The widgets** (**+ New Dashboard**, **Project Dashboard**, **Edit**):

    | Widget | Configuration |
    |---|---|
    | **Markdown** | Width 6 or wider, placeholder text |
    | **Query Tile** `Features at risk` | Query `04 Features at risk`. Default amber. Rule: `<=` `3`, green |
    | **Query Tile** `Mobile open P1 bugs` | Default red. Rule: `<=` `0`, green |
    | **Query Tile** `PI 4 Features closed` | Default neutral grey, no rule |
    | **Chart for Work Items** | `Exec - PI 4 committed Features`, **Stacked bar**, **Y-axis** `Node Name`, **Group by** `State` |
    | **Burndown** | Team `Mobile Banking`, **Work item type** `Bug`, **Count**, **Start date** the first day of Sprint 9, **Plot interval** **Weeks** |
    | **Query Results** | `Fraud Alerts dependencies` |

    **Expected result:** tiles read **8**, **4** and **0**; the stacked bar shows **13** committed Features across six teams; the bug trend climbs from **9** to **42**. When several tile rules match, the **last** one wins, so list them from mild to severe.

<figure class="hp-shot" data-shot="lab08-tile-rules" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - METP Executive Status › Query Tile › Configuration</span></div>

![Make the default color the bad news (red) and write one rule for the good case (green at 0). Operators on offer: <, >, <=, >=, <> and =.](../assets/shots/lab08-tile-rules.png){ loading=lazy }

<figcaption markdown>Make the **default** color the bad news and write one rule for the good case (**green at 0**): the tile stays red until the problem is gone.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Tile 4 reads "PI 4 committed Features closed: 0 of 13". You're in week 2 of the PI's second sprint. Should the tile turn red?**

- [x] No: show it against when those Features are due
- [ ] Yes: nothing promised for PI 4 has been delivered
- [ ] Yes, unless the teams' velocity is holding up

<div class="quiz-why" markdown>
Features close near their Target Dates, and only Check Deposit is due now. A number with no baseline creates a false alarm or false comfort. The honest signal: "one committed Feature is due this sprint and won't close."
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My dashboard has at most seven widgets, its tiles read 8, 4 and 0, and two change color at a threshold I wrote down

!!! takeaway "Takeaway"
    Every widget on an executive view answers a question and points at a decision, and every number sits next to a threshold or a baseline.

## Part 3 — Write the BLUF

**The question:** what's the answer, and what do you need? **Bottom line up front** (BLUF): an executive who stops after two sentences should still know what to do. First, translate: the Executive Committee doesn't think in Story Points.

!!! challenge "Challenge: From metric to member"
    For each indicator, write what it means for members and the business, and the decision it supports.

    | Indicator | Member and business meaning | Decision |
    |---|---|---|
    | Fraud Alerts 4% done, API in Sprint 16 | | |
    | Mobile open bugs 42, 3 Critical | | |
    | Mobile delivered 71% of plan | | |

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    About 45% of Mobile's bugs since Sprint 11 are tagged `escaped-defect`: members found them in production.

    | Indicator | Member and business meaning | Decision |
    |---|---|---|
    | Fraud Alerts 4% done | Every sprint without it, members find out about fraud from their statement, not their phone | Simone's trade, or a formal date move |
    | 42 open Mobile bugs | Members are hitting defects in production, including a deposit failure nobody owns yet | Mobile stabilization |
    | 71% of plan delivered | Every Mobile date, including Fraud Alerts' integration, is about 30% optimistic | Stop mid-sprint intake, re-plan honestly |

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Turn every number into what members feel</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-chart-box-outline: **Indicator** <em class="hp-big">4%</em> <small>Fraud Alerts done, API in Sprint 16</small></div>
<div class="hp-arrow"></div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-account-heart-outline: **Member meaning** <small>members find fraud on statements, not phones</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-gavel: **Decision** <small>Simone's trade, or a formal date move</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">**The middle step is your briefing.** Executives act on what members will feel, not on percentages.</p>
</div>

!!! deliverable "Deliverable"
    Copy the wiki template `Templates` › `Executive Briefing (BLUF)` to `/Training/P##/Executive Briefing` (open it, **Edit**, copy the Markdown, close without saving, paste into your new page) and fill in one page:

    1. **Bottom line** in two sentences: are we going to make it, and what do you need? Write it last, then move it to the top.
    2. **Decisions needed**, each with one decider and a yes-or-no choice. "Support for Mobile" is not one; "No mid-sprint intake for Mobile for two sprints" is.
    3. **The two risks**, each with three lines of evidence and its member impact, and **options** (link your Lab 6 and Lab 7 pages)
    4. **What I'll watch next week**

    Then put the bottom line, decisions and thresholds in the dashboard's **Markdown** panel, dated "Updated: Sprint 14, week 2".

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
    > **Options** and **I'll watch next week:** see *Fraud Alerts Options* and *Team Help Plan*; the API's sprint, confirm/deny's `blocked` tag, Mobile's Critical bugs and Resolved queue.

??? pilot "Harbor Pilot · Bring it into port (Markdown panel)"
    Most people read only the panel, so it carries the answer and the asks. The widget renders CommonMark only, so no HTML.

    ```markdown
    ## METP Executive Status · Updated: Sprint 14, week 2
    **Bottom line:** Fraud Alerts (priority 1) misses PI 4 unless Simone makes one trade this week.
    Mobile Banking needs two sprints of stabilization.

    **Decisions needed:** (1) Simone: API into Sprint 15 or Fraud Alerts to Sprint 17.
    (2) Dana: no mid-sprint intake for Mobile, plus temporary test capacity.

    **Thresholds:** at-risk Features green at 3 or fewer · Mobile P1 bugs green at 0 ·
    PI 4 closed: read against Target Dates

    [Full briefing](<paste your Executive Briefing page URL>) · [Fraud Alerts options](<paste URL>)
    ```

<figure class="hp-shot" data-shot="lab08-exec-dashboard" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - METP Executive Status</span></div>

![Seven widgets, each tied to a decision. The panel up top says the bottom line and the asks in words; the tiles carry written thresholds (amber 8, red 4, neutral 0); the bug trend and dependency list are the evidence.](../assets/shots/lab08-exec-dashboard.png){ loading=lazy }

<figcaption markdown>The panel says the bottom line and the asks in words; the tiles, trend and dependency list are the evidence.</figcaption>
</figure>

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
    - [ ] The dashboard's Markdown panel carries the bottom line, the decisions and the thresholds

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
    2. "Aisha's Target Date change and comment on Fraud Scoring Engine v2, the blocked confirm/deny story, and Security's sprint: 21 of 36 points on exam work."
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
    | **Looks at** | Your Command Center, `04 Features at risk`, `Fraud Alerts dependencies`, your Delivery Plan | `P## - METP Executive Status`, PI Objectives, the Epic rank |
    | **Agenda** | 5 min: what changed. 15 min: red items and blocked dependencies, each leaving with an owner. 10 min: escalations | 5 min: BLUF. 15 min: the decisions, with options. 10 min: rank and capacity across Epics |
    | **Output** | Updated dates and tags, a refreshed, dated BLUF panel, an escalation list | Recorded decisions, an updated Epic rank |
    | **Rule** | If a date moved, the dates that depend on it move in the same meeting | No decision without options and a named owner |

    **So what?** A BLUF panel still saying "Sprint 14" in Sprint 16 tells the Executive Committee something false in your name, so its refresh belongs to the weekly review.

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

**Your dashboard shows Mobile's 42 open bugs, 3 of them Critical. How should your briefing say it?**

- [ ] "Open bugs rose from 9 to 42 in five sprints, 3 of them Critical"
- [x] "Members are hitting defects in production, including a deposit failure nobody owns yet"
- [ ] "Mobile quality is Amber and trending down"
- [ ] "Mobile Banking will prioritize bug fixing next sprint"

<div class="quiz-why" markdown>
An Executive Committee acts on what members feel; the count is the evidence behind that sentence. "Amber" gives no reason, and bug-fixing priority is the team's call, not the committee's.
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

    1. **Put the bottom line on the page.** Add a dated **Markdown** panel to the dashboard your sponsor opens: bottom line, decisions needed, thresholds. Refresh it weekly.
    2. **Make bad news the default color** on a Query Tile that tracks a problem, with one rule that turns it green at 0.
    3. **Check how your loudest chart is made.** Look in a recent sprint for finished items not **Closed**, or with no Story Points.

## Key takeaways

- **Choose the argument first.** Escalate a risk only when a priority is at stake, the evidence holds up and someone senior must decide.
- **Every widget points at a decision.** Keep the executive view small, and give every number a threshold or a baseline.
- **Answer first, in members' words.** "Members are finding defects in production" moves an Executive Committee; "42 open bugs" doesn't.
- **One decision, one name.** Every ask names one person who can say yes or no.
- **Someone owns the picture.** A dashboard decays unless a weekly review refreshes it and moves dependent dates when one date moves.
