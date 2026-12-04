---
title: "The Monday Morning Manager Challenge"
lab: 2
day: 1
module: "Module 2 · Understanding What Teams Are Working On"
duration: 50
class_minutes: 35
class_parts: [1, 2, 3, 4]
sea_state: choppy
role: "Delivery Manager, Digital Banking"
summary: "You're back from leave and mobile banking is behind. Build a Feature-level readout of what each team is doing, what shipped, and what needs you, before 10 a.m."
one_thing: "Velocity tells you how busy a team was, not what it delivered. For every velocity number, ask which Features the points moved."
next_title: "Lab 3 · Build Your Manager's Query Toolkit"
next_url: "day-1/lab-03-query-toolkit/"
next_hook: "Your scratch queries answered Priya once, and only you can see them. Ruth has been asked the same five questions every Monday for thirty years: you build them once, as shared queries named like the questions they answer, then write the two queries most managers never think of."
---

!!! briefing "Mission briefing"
    You took a week of leave you'd booked before accepting the job. Now it's Sprint 14, week 2, and one of your 140 unread messages matters: Dana, the EVP, asked Priya why mobile banking has fallen behind.

    Priya needs an answer by ten: a Feature-level picture she can repeat to Dana, not a story-by-story tour. Lab 1 gave you the portfolio's shape; now put it to work. Every claim needs evidence you can open when Marcus asks "how do you know?"

    **Done looks like:** five bottom-line-up-front (BLUF) bullets on a wiki page, each backed by a view or query you can open in ten seconds. Parts 1–4 answer Priya's four questions (what each team is on, what shipped, what's unfinished, what needs us); Part 5 turns them into bullets.

<div class="msg" data-initials="PR" data-tone="teal" markdown>
<p class="msg-head"><strong>Priya Raman</strong><span>Director, Digital Banking · 7:41 AM</span></p>

Welcome back. Bad timing, sorry. Dana stopped me last night: "Why has mobile banking fallen behind?" I need a readout at **10:00**: what each team is working on, what we shipped last sprint, what's unfinished, and what needs us. Feature level please, not story-by-story. Five bullets. If something's on fire, lead with it.
</div>

## What you'll walk away with

- See every team's current work at **Feature** level in minutes, orphans included
- Judge a sprint against the team's own plan, and find the carry-over the chart doesn't label
- Forecast a Feature from where its remaining work sits, not from its progress bar
- Hunt six signals for what needs a manager, and test velocity against Feature progress
- Write a five-bullet readout that leads with the bottom line and ends with a named ask

## Before you set sail

- **You'll read:** `Mobile Banking` and `Digital Accounts` closely, the other four teams briefly. All read-only.
- **You'll create:** scratch queries in **My Queries** (your private folder; the shared `P##` folder comes in Lab 3), and one wiki page, `/Training/P##/Monday Readout`.
- **Shared queries are shared.** You'll add columns to queries in `Shared Queries/HarborPoint Reports`. Don't **Save** them; use **Save as** into **My Queries** to keep your version.
- **Team context matters today.** Sprint views, Velocity and `@CurrentIteration` belong to one team. When a step names a team, check the team selector before you read a number.
- **Time-box:** 35 minutes in class: Parts 1 to 4. In Part 4, build three of the six signals, including E. The 10:00 readout (Part 5) is an Extra knot; give your bottom line out loud in the session debrief instead.

## Part 1 — Who's on what, right now

**The question:** what is each team working on, at Feature level? Answer for all six before you explain one, so you know whether Mobile's problem is Mobile's alone.

!!! speedrun "Speed run · 8 minutes"
    For each delivery team, list the **Features** its Sprint 14 stories serve, and how much of the sprint serves **no Feature at all**. Ignore bugs. One line per team.

<div class="timer" data-minutes="8" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    You don't need six sprint boards. A shared query already lists every team's current sprint; it just lacks the one column you need.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    Open **Boards › Queries** › **All** › `Shared Queries/HarborPoint Reports/Program - Current sprint (all teams)`. **Column options**: add `Parent` and `Node Name` (`Story Points` is already there). It returns user stories only, sorted by **Area Path**, so each team's rows sit together. Don't **Save** over the shared query.

    The slower route: **Boards › Sprints**, pick each team, `Sprint 14`, **Backlog** tab, **Column Options** › add `Parent`.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    | Team | Features this sprint (stories, points) | Serving no Feature |
    |:--|:--|:--|
    | Mobile Banking | Mobile Check Deposit 2.0 (8, 29) · Biometric Login (3, 11) · Real-Time Fraud Alerts (3, 13) | **5 stories, 12 points** |
    | Digital Accounts | Online Account Opening (5, 17) · Spending Insights (3, 7) | 1 story, 2 points |
    | Security | Audit Evidence Automation (4, 14) · Access Review Automation (2, 7) · Fraud Scoring Engine v2 (2, 7) · Adaptive Multi-Factor Authentication (2, 8) | none |
    | Core Platform | Unified Notification Service (3, 6) · Member API Gateway (2, 8) · Real-Time Fraud Alerts (1, 5) | 1 story, 3 points |
    | Branch Experience | In-Branch Digital Onboarding (3, 10) · Lobby Check-In & Queue Management (3, 7) | 1 story, 2 points |
    | Member Support | Omnichannel Service Requests (5, 13) · Secure Messaging & Chat (3, 10) | none |

    Outside Mobile, three things deserve a question:

    - **Security has four Features in flight** with six people, and 21 of its 36 points go to the two Compliance Features.
    - **Real-Time Fraud Alerts appears twice**, in Mobile Banking and Core Platform, but has no Security story this sprint, though Security builds part of it.
    - **Member Support has `Service request status tracker` twice**, one Active, one New and unassigned: a duplicate that double-counts scope. (Day 3 has a lab on Member Support's data.)

    **So what?** Mobile's 12 unaligned points, the most of any team, are your first clue. Keep Fraud Alerts in mind for Part 3. The other two can wait until after 10:00.

<figure class="hp-shot" data-shot="lab02-current-sprint-by-feature" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › Shared Queries › HarborPoint Reports › Program - Current sprint (all teams)</span></div>

![Mobile Banking's Sprint 14, with Parent added. Five stories (12 points) have no Feature at all: two unplanned asks, two tech-debt upgrades and a polish task.](../assets/shots/lab02-current-sprint-by-feature.png){ loading=lazy }

<figcaption markdown>Mobile Banking's Sprint 14, with **Parent** added. Five stories (12 points) have no Feature at all: two `unplanned` asks, two `tech-debt` upgrades and a polish task.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Dana asked why mobile banking has fallen behind. Before you explain Mobile's slip, what do you look at first?**

- [ ] Mobile's sprint board, story by story
- [ ] Mobile's velocity over the last six sprints
- [x] Every team's current sprint, grouped by Feature
- [ ] The Features with the nearest Target Dates

<div class="quiz-why" markdown>
You can't call a problem Mobile's alone until you've seen the other five teams. One shared query with **Parent** added shows all six by Feature, and Mobile had the most work serving no Feature: 12 points.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I have one line per team: its Sprint 14 Features and its unaligned work
    - [ ] I noted at least one question outside Mobile Banking

!!! takeaway "Takeaway"
    Start wide: see every team's work by Feature, including the work that serves no Feature, before you explain any one team.

## Part 2 — What shipped in Sprint 13

**The question:** what did each team deliver last sprint, against what it planned? "Fallen behind" is a claim about the past, so check Sprint 13 first.

**Features delivered.** Open `Shared Queries/HarborPoint Reports/Portfolio - Features by target date` and add `Closed Date` and `Node Name` columns (don't save). One Feature closed in Sprint 13: **`Paperless Statements & Documents`**, Digital Accounts. Mobile Banking's last delivered Feature was `Mobile App Redesign`, at the end of Sprint 11.

**Planned against completed.** Now compare each team with its own plan.

1. **Boards › Backlogs**, team `Mobile Banking`, level **Stories**, then the **Analytics** tab.
2. On the **Velocity** card, select **View full report**. It opens on **Count of Work Items**: set **Velocity by** to **Sum of Story Points** and keep **Last 6 iterations** (saved for you only).
3. Hover over the Sprint 13 bars. Then switch the team selector to `Digital Accounts` and repeat.

<figure class="hp-shot" data-shot="lab02-mobile-velocity" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Mobile Banking › Analytics › Velocity</span></div>

![Mobile Banking, Sum of Story Points. Sprint 13 was planned at 62 and completed 44. Sprint 14 is still in flight, so most of its bar is Incomplete.](../assets/shots/lab02-mobile-velocity.png){ loading=lazy }

<figcaption markdown>Mobile Banking, Sum of Story Points. Sprint 13 was planned at **62** and completed **44**. Sprint 14 is still in flight, so most of its bar is Incomplete.</figcaption>
</figure>

**You should see:**

| Team | Sprint 13 planned | Sprint 13 completed | Completed ÷ Planned |
|:--|:-:|:-:|:-:|
| Mobile Banking | 62 | 44 | **71%** |
| Digital Accounts | 26 | 26 | 100% |

Mobile's 18-point gap is six stories that didn't finish and moved into Sprint 14 on its first day. They no longer belong to Sprint 13, so the chart doesn't show them as **Incomplete**: carry-over appears only as the gap between the light **Planned** bar and the green **Completed** bar. Read the gap, not the green.

For one carried story's journey, open `Auto-capture check edges with on-device ML` › **History**. Its **Iteration Path** moved from Sprint 12 to 13, then 13 to 14: "nearly done" for three sprints.

!!! note "Why not just query for carry-over?"
    The query editor's **Was Ever** operator doesn't support **Iteration Path**. Use the **Velocity** report for the size of the gap and each item's **History** for the evidence.

**Resist one comparison.** Mobile completed 44 points and Digital Accounts 26, but that doesn't make Mobile the stronger team: on its own plan, Digital Accounts delivered everything. Judge each team only against its own Planned bar; [Lab 4](lab-04-sprint-delivery-report.md) takes the cross-team velocity trap apart.

<div class="quiz quick" markdown>

**A team lead says Sprint 13 went fine: the Velocity chart shows almost no Incomplete work. What do you check before you agree?**

- [x] The gap between the Planned and Completed bars
- [ ] The height of the green Completed bar
- [ ] How its Completed bar compares with another team's
- [ ] Nothing: no Incomplete work means nothing carried over

<div class="quiz-why" markdown>
Mobile's unfinished stories moved into Sprint 14 on its first day, so the chart no longer shows them as Incomplete. Carry-over shows only as the gap: Mobile planned 62 and completed 44. Another team's bar can't help, because each team is judged against its own plan.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I can name the Feature that closed in Sprint 13, and Mobile's last delivered Feature
    - [ ] I have both teams' Sprint 13 planned and completed points
    - [ ] I found the story that carried over twice, and the History that proves it

!!! takeaway "Takeaway"
    Judge a sprint against the team's own plan, and read the gap between Planned and Completed: that's where carry-over hides.

Mobile was busy last sprint: 44 points. Part 3 asks what that busyness bought.

## Part 3 — What's unfinished, Feature by Feature

**The question:** which Features are unfinished, and will they make their dates? This is what Dana actually asked. Read Mobile Banking through its Features, and drop to stories only for evidence.

1. **Boards › Backlogs**, team `Mobile Banking`, level **Features**. **View options**: **In Progress Items** On, **Completed Child Items** On.
2. **Column Options**: make sure you have `Target Date`, `Tags`, **Progress by Story Points** and **Sum of Story Points**. Column choices are per backlog, so your Lab 1 `Digital Portfolio` columns may not be here.

**You should see** three Features in flight and one not started:

| Feature | Due | Progress (points) | Left | Tags |
|:--|:--|:-:|:-:|:--|
| `Mobile Check Deposit 2.0` | end of **Sprint 14** | 61% | 36 points | `PI4-Committed` `at-risk` |
| `Biometric Login` | end of Sprint 16 | 53% | 24 points | `PI4-Committed` `cross-team` |
| `Real-Time Fraud Alerts` | end of Sprint 16 | **4%** | 49 points | `PI4-Committed` `cross-team` |
| `Member-to-Member Transfers` | end of Sprint 20 | *(no children)* | | `PI5-Candidate` |

`Mobile Check Deposit 2.0` is due in a few working days, so start there.

!!! why "Why stay at Feature level"
    Dana asked about mobile banking, not about stories. Features are what the portfolio promised, and a Feature-level answer is one Priya can repeat. Stories are your evidence: open them when Marcus asks "how do you know?", but don't make them the message.

!!! challenge "Challenge: Will Mobile Check Deposit 2.0 make it?"
    Give a yes or no, and three pieces of evidence that would convince Marcus. Stay at Feature level; drop to stories only for evidence.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    61% says nothing about time. Where are the remaining 36 points: which sprint, what state, and who has them?

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    Expand `Mobile Check Deposit 2.0` on the Features backlog and add `Iteration Path`, `State`, `Assigned To` and `Story Points` columns. Compare the remaining points with what Mobile has completed so far this sprint (the Sprint 14 bar on the Velocity report).

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    **No.** The evidence:

    1. **The team's own plan already says no.** Of the 36 points left, **14 are scheduled for Sprint 15**, after the Target Date: `Endorsement guidance animation`, `Deposit hold explanations` and `Multiple checks in one deposit session`. Nobody moved the date.
    2. **What's left in Sprint 14 isn't moving.** The other 22 points sit in six stories: two Active but untouched for over a week (both Ethan Brooks's), one Active, one Resolved and waiting for the only tester, and two not started, one unassigned. Mobile has closed 12 points across *all* its work this sprint.
    3. **A Priority 1 bug on it has no owner.** `Check deposit fails for images larger than 5 MB`, filed this sprint, is its child. A Feature with an open P1 escaped defect isn't done, whatever the bar says.

    **So what?** The miss is news to the portfolio, not the team: the Feature is still due this sprint and `PI4-Committed`, and the only warning is a tag. Re-forecast **now**, and offer Priya a choice: move the Target Date, or ship what's done and split the Sprint 15 stories into a follow-up.

<figure class="hp-shot" data-shot="lab02-f2-children-iterations" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Mobile Banking › Features › Mobile Check Deposit 2.0 expanded</span></div>

![The team's own plan already says no: 14 points sit in Sprint 15, after the Feature's due date. In Sprint 14, one story has no owner, two haven't started, and the Priority 1 bug at the bottom has no one assigned.](../assets/shots/lab02-f2-children-iterations.png){ loading=lazy }

<figcaption markdown>The team's own plan already says *no*: **14 points sit in Sprint 15**, after the Feature's due date. In Sprint 14, one story has no owner, two haven't started, and the Priority 1 bug at the bottom has no one assigned.</figcaption>
</figure>

**`Biometric Login` is roughly on track.** 24 points are left with two and a half sprints to go, 8 of them built and waiting in **Resolved**. One story is Security's, in Sprint 15. The risk is the test queue, not the build.

**`Real-Time Fraud Alerts` should worry you most.** It serves priority number one, and it's 4% done. To see why:

1. Open **Boards › Delivery Plans** › `HarborPoint Program Plan` and find its card in the Mobile Banking row. Its chain-link badge is **red**.
2. Select the badge. Its predecessor, `Fraud Scoring Engine v2` (Security), now ends in Sprint 17, a sprint after Fraud Alerts is due.
3. In Mobile's sprint, `Member confirms or denies a flagged transaction` is tagged `blocked`. Its Discussion says *"UI done; can't integrate until Security's risk-score API exists."*

Note it and move on: you'll take it apart on Day 2 in [Lab 7](../day-2/lab-07-cross-team-bottleneck.md).

<figure class="hp-shot" data-shot="lab02-program-plan-f9-badge" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Delivery Plans › HarborPoint Program Plan › Dependencies (red badge on Real-Time Fraud Alerts)</span></div>

![The predecessor, Fraud Scoring Engine v2, now targets 1/1/2027, the end of Sprint 17. That's two weeks after Fraud Alerts is due, so the row is flagged red.](../assets/shots/lab02-program-plan-f9-badge.png){ loading=lazy }

<figcaption markdown>The predecessor, `Fraud Scoring Engine v2`, now targets **1/1/2027**, the end of Sprint 17. That's two weeks after Fraud Alerts is due, so the row is flagged red.</figcaption>
</figure>

**One level down: where the work is waiting.** Back on Mobile's Stories board (**Boards › Boards**, team `Mobile Banking`, level **Stories**), the three Resolved stories you met in [Lab 1's reef](lab-01-explore-the-program.md) (11 points) are all waiting for Ava Patel, the team's only QA engineer: `Deposit limit messaging by member tier` (6 days), `Face ID and fingerprint enrollment` (5 days) and `Biometric step-up for high-risk actions` (2 days). Finished code nobody can test is inventory, not progress.

<div class="quiz quick" markdown>

**Another Feature reads 80% done and is due next sprint. What tells you most about whether it will make its date?**

- [ ] Its progress bar: 80% is well past halfway
- [ ] Whether it's tagged `PI4-Committed`
- [ ] The team's velocity last sprint
- [x] Where its remaining stories are scheduled

<div class="quiz-why" markdown>
The bar shows how much is done; it says nothing about time. `Mobile Check Deposit 2.0` read 61%, yet 14 of its 36 remaining points were already planned for Sprint 15, after its due date. Where the remaining work sits, what state it's in and who has it: that's the forecast.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I have a yes/no on `Mobile Check Deposit 2.0` with three pieces of evidence
    - [ ] I saw the red dependency badge on `Real-Time Fraud Alerts` and know which Feature it waits on
    - [ ] I know how many finished stories wait for testing, and for whom

!!! takeaway "Takeaway"
    A progress bar isn't a forecast: whether a Feature makes its date depends on where its remaining work is scheduled, what state it's in and who has it.

You've already tripped over an unowned P1, stale stories and a test queue. Part 4 hunts for them on purpose.

## Part 4 — What needs you

**The question:** what won't fix itself unless a manager steps in? Six signals usually find that handful of items.

!!! predict "Make a call"
    Before you build a query, write down one number. Mobile closed 44 points in Sprint 13, close to its best ever. **What share of those 44 points moved a Feature?** Signal E checks your guess.

!!! challenge "Challenge: The signals hunt"
    For **Mobile Banking**, build each signal as a quick query saved in **My Queries** as `Scratch - <signal>`, so you can open it in front of Priya. Write one line per signal: the count, the item or person that matters, and the Feature at risk. Most lines go straight into your readout.

    | # | Signal | What you're looking for |
    |:-:|:--|:--|
    | A | Urgency nobody owns | Open Priority 1 bugs with no one assigned |
    | B | One person holding too much | Who has the most Active items |
    | C | Work nobody has touched | Active items unchanged for over a week |
    | D | Work that arrived after planning | This sprint's items tagged `unplanned` |
    | E | Effort that serves no Feature | Last sprint's completed stories with no parent |
    | F | Quality debt | Open bugs in total, and how bad |

!!! why "Why end every signal at a Feature"
    A count tells you something is wrong, but not why it matters. Naming the Feature at risk tells Priya what the problem threatens. It also shows you when several signals point at the same place.

??? pilot "Harbor Pilot · Hint 1: Set the heading"
    Every query starts with **Area Path** **Under** `HarborPoint\Digital\Mobile Banking`. Each signal adds one or two clauses:

    - **A:** Bug, Priority 1, not Closed; look for blanks in `Assigned To`.
    - **B:** State Active, sorted by `Assigned To`.
    - **C:** State Active, **Changed Date** `<` `@Today - 7`. Run it, then add **Work Item Type** **In** `User Story,Bug` and compare.
    - **D:** **Iteration Path** `=` `@CurrentIteration` (team `Mobile Banking`), **Tags** **Contains** `unplanned`.
    - **E:** User Story, State Closed, **Iteration Path** `=` `@CurrentIteration - 1` (team `Mobile Banking`); show `Parent` and `Story Points`.
    - **F:** Bug, not Closed; show `Severity` and `State`.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    **Boards › Queries** › **New** › **New query**, **Query type** **Flat list of work items** for all six. Each starts with:

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | | Area Path | Under | `HarborPoint\Digital\Mobile Banking` |

    Then add the clauses below, run, and save to **My Queries**.

    **A · Urgency nobody owns**

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | And | Work Item Type | = | `Bug` |
    | And | Priority | = | `1` |
    | And | State | <> | `Closed` |

    Columns: `Assigned To`, `Parent`, `Severity`, `Tags`. **4** open P1 bugs. One has no owner: `Check deposit fails for images larger than 5 MB`, parent `Mobile Check Deposit 2.0`, tagged `escaped-defect`, filed on day 2 of the sprint.

    **B · One person holding too much**

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | And | State | = | `Active` |

    **Column options** › **Sorting**: `Assigned To`. **Ethan Brooks** has **6** Active items, against 4 for the next busiest: four stories (both stale ones and the `unplanned` promo banner) and two bugs (including the Critical deposit crash), split between `Mobile Check Deposit 2.0` and work with no Feature.

    **C · Work nobody has touched**

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | And | State | = | `Active` |
    | And | Changed Date | < | `@Today - 7` |
    | And | Work Item Type | In | `User Story,Bug` |

    **2** stories, both on `Mobile Check Deposit 2.0`, both Ethan's: `Auto-capture check edges with on-device ML` (last changed 9 days ago) and `Retry flow for failed check uploads` (10 days).

    Without the last clause you also get **two Features**, `Mobile Check Deposit 2.0` and `Biometric Login`, untouched for one and three weeks. That's not neglect: nobody edits a Feature while its stories move. A Feature's health lives in its children and its rollup, not its own **Changed Date**.

    **D · Work that arrived after planning**

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | And | Iteration Path | = | `@CurrentIteration` (team `Mobile Banking`) |
    | And | Tags | Contains | `unplanned` |

    **2** stories, **5 points**: `Holiday promo banner (marketing request)` (3, added day 3, Ethan) and `App Store listing refresh` (2, added day 4). Neither serves a Feature. The sprint started at 60 points; it's now 65.

    **E · Effort that serves no Feature**

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | And | Work Item Type | = | `User Story` |
    | And | State | = | `Closed` |
    | And | Iteration Path | = | `@CurrentIteration - 1` (team `Mobile Banking`) |

    Columns: `Parent`, `Story Points`. **12** stories, **44** points, matching Sprint 13's velocity. **6** of them, **23 points**, have an empty Parent: **52%** of last sprint's completed effort served no Feature. Stories with no parent Feature are **orphans**; the rest of the course uses that word.

    **F · Quality debt**

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | And | Work Item Type | = | `Bug` |
    | And | State | <> | `Closed` |

    Columns: `Severity`, `Priority`, `State`. **42** open bugs: 3 Critical, 11 High, **30** still New. At the end of Sprint 9, five sprints ago, there were 9. You'll read that climb in [Lab 4](lab-04-sprint-delivery-report.md).

    **So what?** Five of the six signals land on `Mobile Check Deposit 2.0` or on orphan work. That isn't six problems but one, and it's your bottom line: Mobile's effort is leaking away from the Feature due this week.

<figure class="hp-shot" data-shot="lab02-stale-query" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › My Queries › Scratch - stale work</span></div>

![Four clauses, two answers. Both stories belong to Ethan Brooks, both serve the Feature due this sprint, and neither has been touched in over a week.](../assets/shots/lab02-stale-query.png){ loading=lazy }

<figcaption markdown>Four clauses, two answers. Both stories belong to Ethan Brooks, both serve the Feature due this sprint, and neither has been touched in over a week.</figcaption>
</figure>

!!! reef "Reef ahead: “Their velocity is near its highest ever, so they're fine”"
    Sprint 13's 44 points were second only to Sprint 12, and up from 33 in Sprint 9. Yet signal E says **23 of them served no Feature**, and only 11 moved `Mobile Check Deposit 2.0`, the Feature due this sprint. Check your call: 21 of 44, under half, moved any Feature.

!!! insight "Lighthouse insight: Feature progress is the truth serum for velocity"
    Velocity measures **estimates completed**, not value delivered. Feature progress rises only when work someone *decided* was valuable gets finished. A busy team behind on everything that matters looks exactly like a high-velocity team, until you ask which Features moved.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Velocity counts points, not what they moved</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-speedometer: **Velocity** <em class="hp-big">44 pts</em> <small>Mobile Banking, Sprint 13</small></div>
<div class="hp-op">=</div>
<div class="hp-node hp-node--key" style="--c:#2e8b57" markdown="span">:material-flag-outline: **Moved a Feature** <em class="hp-big">21 pts</em> <small>only 11 on Check Deposit 2.0</small></div>
<div class="hp-op">+</div>
<div class="hp-node" style="--c:#d64545" markdown="span">:material-link-variant-off: **Served no Feature** <em class="hp-big">23 pts</em> <small>orphan work: 52% of the points</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">A busy team and a delivering team look the same on a Velocity chart. To tell them apart, ask which Features the points moved.</p>
</div>

<div class="quiz quick" markdown>

**Signal E shows that half of a team's points last sprint served no Feature. What's your most useful next step?**

- [ ] Ban any work that has no parent Feature
- [x] Ask the team lead what that work was
- [ ] Link each orphan story to the closest Feature
- [ ] Nothing: its velocity was high, so all is well

<div class="quiz-why" markdown>
An orphan count is a question, not a verdict. Mobile's orphans this sprint include two `unplanned` asks and two `tech-debt` upgrades: some may be worth doing, but none moves a Feature. Find out what the work was before you ban it or link it to a Feature.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I have six scratch queries in **My Queries**, each with a count
    - [ ] For each signal I can name the item or person that matters, and the Feature at risk
    - [ ] I can explain why high velocity and a Feature that's behind aren't a contradiction

!!! takeaway "Takeaway"
    Six quick signals find what won't fix itself, each tied to a Feature, and when velocity looks fine but the Features aren't moving, believe the Features.

Your six lines already tell one story. Part 5 writes it down.

## Part 5 — The 10:00 readout

**The question:** what do you tell Priya? It's 9:40 and you have every number you need. The readout is Parts 1–4, cut to five bullets.

!!! challenge "Challenge: The 10:00 readout"
    Write **exactly five** bullets for Priya, bottom line first, each drawing on work you've done:

    | Bullet | What it says | Your evidence |
    |:--|:--|:--|
    | 1 · Bottom line | Dana's answer, in one sentence | The pattern across Parts 1–4 |
    | 2 · Shipped | Sprint 13, against plan | Part 2: Velocity report, `Portfolio - Features by target date` |
    | 3 · Unfinished | Which Features will miss, and why | Part 3: Mobile Banking Features backlog, `HarborPoint Program Plan` |
    | 4 · Needs us | What won't fix itself | Part 4: your six scratch queries |
    | 5 · Asks | Something specific, from a named person | Whoever can fix bullets 3 and 4 |

    Every claim in bullets 2–4 carries a number. No story titles unless one is the evidence, and no adjectives you can't back with a view.

!!! deliverable "Deliverable"
    A wiki page `/Training/P##/Monday Readout`: your five bullets, with links to the evidence (the table's last column) beneath.

    1. Open **Overview › Wiki** and find `Training`.
    2. Create your `P##` page: hover over `Training`, open its **⋯** menu, choose **Add sub-page**, name it `P##` and save.
    3. Add `Monday Readout` beneath `P##` the same way.

    For a starting shape, see `/Templates/Executive Briefing (BLUF)`.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    BLUF means the reader can stop after any bullet and still have the most important thing. What will Priya repeat to Dana in one breath? That's bullet 1.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    Mobile isn't behind for lack of work: its points are high. Its effort is spread across orphan work, interrupted mid-sprint, and stuck waiting on one tester and one dependency. Say that, then say what you need to change it.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    A model readout. Yours can differ, but keep it this short and specific.

    > 1. **Bottom line:** Mobile Banking isn't short of effort, it's short of *focus*. `Mobile Check Deposit 2.0` will miss its end-of-Sprint-14 date (61% done, 36 points left, 14 already scheduled for Sprint 15); we should re-forecast it today, not at sprint review.
    > 2. **Shipped:** Sprint 13 delivered `Paperless Statements & Documents` (Digital Accounts, 26 of 26 points). Mobile completed 44 of 62 planned points (71%) and carried six stories; **52% of its completed points served no Feature**.
    > 3. **Unfinished:** `Biometric Login` is roughly on track for Sprint 16 if testing keeps pace. `Real-Time Fraud Alerts`, priority number one, is 4% done and blocked on a Security API that now lands after its Sprint 16 date: a cross-team decision, not more effort from Mobile.
    > 4. **Needs us:** a Priority 1 escaped defect on Check Deposit with **no owner**; Ethan Brooks holding **6** active items, two stale for over a week; **11 points** of finished work waiting on our one tester; **5 points** of unplanned work added mid-sprint; **42** open bugs, up from 9 five sprints ago.
    > 5. **Asks:** (a) Diego and Hannah assign the P1 today, freeze mid-sprint intake, and swarm on testing; (b) your agreement to move or split Check Deposit before Dana hears it elsewhere; (c) 30 minutes with Aisha Karimi this week on the Fraud Alerts dependency.

    **So what?** The model never says "the team needs to work harder." Every ask changes the system (focus, intake, testing, a dependency), because the evidence says effort isn't the problem.

!!! checkpoint "Checkpoint"
    - [ ] `/Training/P##/Monday Readout` exists with exactly five bullets
    - [ ] Bullet 1 answers Dana's question in one sentence
    - [ ] Every number on the page links to, or names, the view or query it came from
    - [ ] Bullet 5 asks a named person for something specific

!!! takeaway "Takeaway"
    A readout is a request for decisions: lead with the bottom line, keep every number a click from its evidence, and end with a named ask.

## Knowledge check

<div class="quiz" markdown>

**Mobile Banking's Sprint 13 velocity was 44 points, near its highest ever, yet its Feature due this sprint is 61% done. What best explains both?**

- [ ] The velocity chart is double-counting carried-over stories
- [x] Much of the completed effort was orphan work, so points rose without moving the Features that matter
- [ ] Rollup progress lags velocity by one sprint
- [ ] The Feature's estimate is wrong and should be lowered

<div class="quiz-why" markdown>
Velocity sums the estimates of everything closed, aligned or not, and 23 of Mobile's 44 points last sprint were orphans. Feature progress rises only when Feature work finishes, so it's the better test of whether a team delivers what the portfolio needs.
</div>

</div>

<div class="quiz" markdown>

**Three of Mobile's stories have sat in Resolved for two to six days, all waiting for the only tester. What's the most useful first move?**

- [ ] Ask the developers to close the stories so progress reflects reality
- [ ] Ask the developers to pick up new stories while they wait
- [x] Treat testing as the constraint: swarm on testing, or find test capacity, before starting anything new
- [ ] Nothing. Resolved means the work is basically done

<div class="quiz-why" markdown>
Closing untested work makes the bars look better and the product worse; starting more grows the tester's queue. When finished work waits, help the bottleneck instead of feeding it.
</div>

</div>

<div class="quiz" markdown>

**Your stale-work query (`State = Active` and `Changed Date < @Today - 7`) found two stories. What can it miss?**

- [ ] Stories assigned to people who left the company
- [ ] Bugs, because Changed Date doesn't exist on bugs
- [x] Items that someone touched trivially, such as a comment or a tag, without any real progress
- [ ] Nothing. Changed Date is updated only when the State changes

<div class="quiz-why" markdown>
Changed Date moves on **every** save, including a "still working on it" comment, so the query finds items nobody touched, not items nobody progressed. Pair it with the board: an item in the same column for days is stuck, whatever its Changed Date says.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. Back from a week away, how long does it take you to know what your teams are working on at Feature level? What would get that under 15 minutes?
    2. Which of the six signals would light up first in your teams right now? Which would you not have thought to look for?
    3. What share of your teams' effort last sprint served no Feature or Epic? How would you find out?
    4. When a Feature is going to miss, who knows first, and how long until the portfolio knows?
    5. Reread your five bullets. Which would Marcus challenge with "how do you know?", and can you open the evidence in ten seconds?

!!! bonus "Extra knots"
    1. **The last PI scorecard.** Open `Portfolio - Features by target date`, add `Closed Date` and `Iteration Path`, and list what PI 3 delivered. Two Features closed. A third finished all its work in PI 3 but was never closed. Which, and how would it distort a "PI 3 delivered" slide?
    2. **The quiet team.** Run all six signals for `Digital Accounts` in five minutes: **Save as** each scratch query, then change the area to `HarborPoint\Digital\Digital Accounts` and the team on `@CurrentIteration`. What does a healthy team's hunt look like? (Hint: 4 open bugs.)
    3. **Keep watch.** **Follow** `Mobile Check Deposit 2.0` and `Real-Time Fraud Alerts` from their work item forms, so changes reach your inbox. What's the risk of following too many?

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes in your own Azure DevOps:

    1. **Run two signals on the team you worry about most.** In **My Queries**, build open Priority 1 bugs with a blank `Assigned To`, and Active items with **Changed Date** `<` `@Today - 7`. My Queries is private, so nobody sees your scratch work until you share it.
    2. **Read the gap, not the green.** Open that team's **Velocity** report from the **Analytics** tab, set **Velocity by** to **Sum of Story Points** (saved for you only), and compare **Planned** with **Completed** for recent sprints. Compare the team with its own plan, never with another team.
    3. **Ask which Features the points moved.** Query last sprint's Closed user stories with **Iteration Path** `=` `@CurrentIteration - 1` for that team, and add `Parent` and `Story Points` columns. Total the orphan points and take that number to the team lead as a question, not a verdict.

## Key takeaways

- **Start wide, at Feature level.** See every team's work by Feature, orphans included, before you explain any one team.
- **Read the gap, not the green.** Judge each team against its own plan, never another team's velocity: carry-over hides in the gap between the Planned bar and the green Completed bar.
- **A progress bar isn't a forecast.** Whether a Feature makes its date depends on where its remaining work is scheduled, what state it's in and who has it.
- **Ask which Features the points moved.** Six quick signals find what won't fix itself, and when velocity looks fine but the Features aren't moving, believe the Features.
- **Bottom line first, named ask last.** Write five bullets, keep every number a click from its evidence, and ask a named person for something specific.
