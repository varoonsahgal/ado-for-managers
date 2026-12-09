---
title: "The Monday Morning Manager Challenge"
lab: 2
day: 1
module: "Module 2 · Understanding What Teams Are Working On"
duration: 50
class_minutes: 10
class_parts: [1, 2, 3]
class_demo: [1, 2, 3]
class_note: "Parts 1 to 3 as your instructor's demo: follow along on the page"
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

    Priya needs an answer by ten: a Feature-level picture she can repeat to Dana, not a story-by-story tour. Lab 1 gave you the portfolio's shape and a healthy distrust of unexamined bars; now put both to work. Every claim needs evidence you can open when Marcus Reed, the CIO, asks "how do you know?"

    **Done looks like:**

    - **In class, as your instructor's demo:** one line per team on what it's working on (Part 1), what shipped (Part 2), and a yes or no on `Mobile Check Deposit 2.0` with three pieces of evidence (Part 3). Try them yourself after class.
    - **By the end of the day:** five bottom-line-up-front (BLUF) bullets for Priya, each backed by a view or query you can open in ten seconds. You write them in [Lab 4](lab-04-sprint-delivery-report.md) Part 5, once Lab 3 has given you the queries to back them.

<div class="msg" data-initials="PR" data-tone="teal" markdown>
<p class="msg-head"><strong>Priya Raman</strong><span>Director, Digital Banking · 7:41 AM</span></p>

Welcome back. Bad timing, sorry. Dana stopped me last night: "Why has mobile banking fallen behind?" I need a readout at **10:00**: what each team is working on, what we shipped last sprint, what's unfinished, and what needs us. Feature level please, not story-by-story. Five bullets. If something's on fire, lead with it.
</div>

## What you'll walk away with

- See every team's current work at **Feature** level in minutes, orphans included
- Judge a sprint against the team's own plan, and find the carry-over the chart doesn't label
- Forecast a Feature from where its remaining work sits, not from its progress bar
- Hunt six signals for what needs a manager, and test velocity against Feature progress

## Before you set sail

- **You'll read:** `Mobile Banking` and `Digital Accounts` closely, the other four teams briefly. All read-only.
- **You'll create:** scratch queries in **My Queries**, your private folder. The shared `P##` folder comes in Lab 3.
- **Shared queries are shared.** You'll add columns to queries in `Shared Queries/HarborPoint Reports`. Don't **Save** them; use **Save as** into **My Queries** to keep your version.
- **Team context matters today.** Sprint views, Velocity and `@CurrentIteration` belong to one team. When a step names a team, check the team selector before you read a number.
- **Time-box:** 10 minutes in class, all of it your instructor's demo of Parts 1 to 3. Doing them yourself takes about 20 minutes; Parts 4 and 5 are Extra knots.

## Part 1 — Who's on what, right now

**The question:** what is each team working on, at Feature level?

!!! speedrun "Speed run · 6 minutes"
    For each delivery team, list the **Features** its Sprint 14 stories serve, and how much of the sprint serves **no Feature at all**. Ignore bugs. One line per team.

    1. Open **Boards › Queries** › **All** › `Shared Queries/HarborPoint Reports/Program - Current sprint (all teams)`. One query covers all six teams, so you don't need six sprint boards.
    2. **Column options**: add `Parent` and `Node Name` (the Area Path's last segment: the team). Don't **Save** over the shared query.
    3. Read down. Rows are sorted by **Area Path**, so each team's stories sit together. A blank **Parent** is a story that serves no Feature.

<div class="timer" data-minutes="6" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    | Team | Features this sprint (stories, points) | Serving no Feature |
    |:--|:--|:--|
    | Mobile Banking | Mobile Check Deposit 2.0 (8, 29) · Biometric Login (3, 11) · Real-Time Fraud Alerts (3, 13) | **5 stories, 12 points** |
    | Digital Accounts | Online Account Opening (5, 17) · Spending Insights (3, 7) | 1 story, 2 points |
    | Security | Audit Evidence Automation (4, 14) · Access Review Automation (2, 7) · Fraud Scoring Engine v2 (2, 7) · Adaptive Multi-Factor Authentication (2, 8) | none |
    | Core Platform | Unified Notification Service (3, 6) · Member API Gateway (2, 8) · Real-Time Fraud Alerts (1, 5) | 1 story, 3 points |
    | Branch Experience | In-Branch Digital Onboarding (3, 10) · Lobby Check-In & Queue Management (3, 7) | 1 story, 2 points |
    | Member Support | Omnichannel Service Requests (5, 13) · Secure Messaging & Chat (3, 10) | none |

    **So what?** Mobile's 12 unaligned points, the most of any team, are your first clue. Outside Mobile, three things deserve a question later:

    - **Security has four Features in flight** with six people, and 21 of its 36 points go to the two Compliance Features.
    - **Real-Time Fraud Alerts appears twice**, in Mobile Banking and Core Platform, but has no Security story this sprint, though Security builds part of it. Keep it in mind for Part 3.
    - **Member Support has `Service request status tracker` twice**, one Active, one New and unassigned: a duplicate that double-counts scope.

<figure class="hp-shot" data-shot="lab02-current-sprint-by-feature" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › Shared Queries › HarborPoint Reports › Program - Current sprint (all teams)</span></div>

![Mobile Banking's Sprint 14, with Parent added. Five stories (12 points) have no Feature at all: two unplanned asks, two tech-debt upgrades and a polish task.](../assets/shots/lab02-current-sprint-by-feature.png){ loading=lazy }

<figcaption markdown>Mobile Banking's Sprint 14, with **Parent** added. Five stories (12 points) have no Feature at all: two `unplanned` asks, two `tech-debt` upgrades and a polish task.</figcaption>
</figure>

<div class="quiz quick" markdown>

**One of Mobile's stories has a blank `Parent`. When the team closes it, what do its points count toward?**

- [ ] Nothing at all, until someone links it
- [ ] The Epic directly, skipping the Feature
- [x] The team's velocity, but no Feature's progress

<div class="quiz-why" markdown>
Velocity adds up every story a team closes, linked or not. A progress bar counts only stories linked beneath it, as Lab 1's orphan showed. So Mobile's 12 unlinked points will make the team look busy without moving anything Dana asked about. Part 4 measures how much of that happened last sprint.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I have one line per team: its Sprint 14 Features and its unaligned work
    - [ ] I noted at least one question outside Mobile Banking

!!! takeaway "Takeaway"
    Start wide: see every team's work by Feature, including the work that serves no Feature, before you explain any one team.

## Part 2 — What shipped in Sprint 13

**The question:** what did each team deliver last sprint, against its plan? "Fallen behind" is a claim about the past, so start with Sprint 13.

!!! note "In class: watch, then make the call"
    Your instructor runs this Part on screen in four minutes. Make the call below before the numbers appear, and build the views yourself after class: the steps are all here.

!!! predict "Make a call"
    Mobile Banking completed **44** points in Sprint 13 and Digital Accounts **26**. **Which team delivered more?** Commit to an answer.

**Planned against completed.**

1. **Boards › Backlogs**, team `Mobile Banking`, level **Stories**, then the **Analytics** tab.
2. On the **Velocity** card, select **View full report**. Set **Velocity by** to **Sum of Story Points** and keep **Last 6 iterations** (saved for you only).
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

!!! reef "Reef ahead: “Mobile delivered 44, Digital Accounts only 26”"
    If you answered "Mobile Banking", you treated two teams' Story Points as one currency. Each team sizes its own work, so 44 Mobile points and 26 Digital Accounts points compare no better than 44 euros and 26 dollars. The fair comparison is each team **against its own plan**: Digital Accounts did everything it promised; Mobile missed by almost a third, and its completion rate has fallen five sprints running (87%, 84%, 82%, 80%, 71%).

**Where the missing 18 points went.** Mobile's gap is six stories that didn't finish. They moved into Sprint 14 as Sprint 13 closed, so the chart never shows them as **Incomplete**: carry-over shows only as the gap between the **Planned** and **Completed** bars. Read the gap, not the green.

To see one, open `Auto-capture check edges with on-device ML` › **History**. Its **Iteration Path** moved from Sprint 12 to 13, then 13 to 14: "nearly done" for three sprints.

??? note "Why not just query for carry-over?"
    The query editor's **Was Ever** operator doesn't support **Iteration Path**. Use the **Velocity** report for the size of the gap and each item's **History** for the evidence.

<div class="quiz quick" markdown>

**A team lead says Sprint 13 went fine: the Velocity chart shows almost no Incomplete work. What do you check before you agree?**

- [x] The gap between the Planned and Completed bars
- [ ] The height of the green Completed bar
- [ ] Nothing: no Incomplete work means nothing carried over

<div class="quiz-why" markdown>
Unfinished stories move into the next sprint on its first day, so the chart rarely labels them Incomplete. Carry-over shows only as the gap: Mobile planned 62 and completed 44.
</div>

</div>

**And the Features?** Points measure effort; a closed Feature is delivery. Open `Shared Queries/HarborPoint Reports/Portfolio - Features by target date` and add `Closed Date` and `Node Name` columns (don't save). Only **`Paperless Statements & Documents`** (Digital Accounts) closed in Sprint 13. Mobile Banking last delivered a Feature, `Mobile App Redesign`, at the end of Sprint 11.

!!! checkpoint "Checkpoint"
    - [ ] I have both teams' Sprint 13 planned and completed points, and I judged each against its own plan
    - [ ] I found the story that carried over twice, and the History that proves it
    - [ ] I can name the Feature that closed in Sprint 13

!!! takeaway "Takeaway"
    Judge a sprint against the team's own plan, and read the gap between Planned and Completed: that's where carry-over hides.

## Part 3 — What's unfinished, Feature by Feature

**The question:** which Features are unfinished, and will they make their dates? This is what Dana actually asked.

1. **Boards › Backlogs**, team `Mobile Banking`, level **Features**. **View options**: **In Progress Items** On, **Completed Child Items** On.
2. **Column Options**: add `Target Date` and `Tags`, then **+ Add a rollup column** for **Progress by Story Points** and **Sum of Story Points** if they're missing. (Columns are saved per backlog, not carried over from Lab 1.)

**You should see** three Features in flight and one not started (**Left** is the points not yet Closed):

| Feature | Due | Progress (points) | Left | Tags |
|:--|:--|:-:|:-:|:--|
| `Mobile Check Deposit 2.0` | end of **Sprint 14** | 61% | 36 points | `PI4-Committed` `at-risk` |
| `Biometric Login` | end of Sprint 16 | 53% | 24 points | `PI4-Committed` `cross-team` |
| `Real-Time Fraud Alerts` | end of Sprint 16 | **4%** | 49 points | `PI4-Committed` `cross-team` |
| `Member-to-Member Transfers` | end of Sprint 20 | *(no children)* | | `PI5-Candidate` |

`Mobile Check Deposit 2.0` is due in a few working days, so start there.

!!! challenge "Challenge: Will Mobile Check Deposit 2.0 make it?"
    Give a yes or no, and three pieces of evidence that would convince Marcus. Answer at Feature level; open stories only as evidence. Ten minutes; the hints are there if you stall.

<div class="timer" data-minutes="10" data-label="Investigation"></div>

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

<div class="quiz quick" markdown>

**Another Feature reads 80% done and is due next sprint. What tells you most about whether it will make its date?**

- [ ] Its progress bar: 80% is well past halfway
- [ ] The team's velocity last sprint
- [x] Where its remaining stories are scheduled

<div class="quiz-why" markdown>
The bar shows how much is done; it says nothing about time. `Mobile Check Deposit 2.0` read 61%, yet 14 of its 36 remaining points were already planned for Sprint 15, after its due date.
</div>

</div>

**`Biometric Login` is roughly on track.** 24 points are left with two and a half sprints to go, and 8 of them are built and waiting in **Resolved** for Ava Patel, Mobile's only QA engineer. The risk is the test queue, not the build: finished code nobody can test is inventory, not progress.

**`Real-Time Fraud Alerts` should worry you most.** It serves priority number one, and it's 4% done. To see why:

1. Open **Boards › Delivery Plans** › `HarborPoint Program Plan` (all six teams' Features on one calendar) and find its card in the Mobile Banking row. Its chain-link badge is **red**.
2. Select the badge. Its **predecessor**, the item it waits on, `Fraud Scoring Engine v2` (Security), now ends in Sprint 17, a sprint after Fraud Alerts is due.
3. In Mobile's sprint, `Member confirms or denies a flagged transaction` is tagged `blocked`. Its Discussion says *"UI done; can't integrate until Security's risk-score API exists."*

Note it and move on: Day 2's [Lab 7](../day-2/lab-07-cross-team-bottleneck.md) takes it apart.

<figure class="hp-shot" data-shot="lab02-program-plan-f9-badge" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Delivery Plans › HarborPoint Program Plan › Dependencies (red badge on Real-Time Fraud Alerts)</span></div>

![The predecessor, Fraud Scoring Engine v2, now targets the end of Sprint 17. That's two weeks after Fraud Alerts is due, so the row is flagged red.](../assets/shots/lab02-program-plan-f9-badge.png){ loading=lazy }

<figcaption markdown>The predecessor, `Fraud Scoring Engine v2`, now targets the end of **Sprint 17**. That's two weeks after Fraud Alerts is due, so the row is flagged red.</figcaption>
</figure>

!!! checkpoint "Checkpoint"
    - [ ] I have a yes/no on `Mobile Check Deposit 2.0` with three pieces of evidence
    - [ ] I saw the red dependency badge on `Real-Time Fraud Alerts` and know which Feature it waits on

!!! takeaway "Takeaway"
    A progress bar isn't a forecast: whether a Feature makes its date depends on where its remaining work is scheduled, what state it's in and who has it.

## Part 4 — What needs you

**The question:** what won't fix itself unless a manager steps in? You've already tripped over an unowned P1, stale stories and a test queue; six signals find them on purpose. After class, build them all: they take about fifteen minutes once you've done Lab 3, and signal E is Lab 3's `06b` query.

!!! challenge "Challenge: The signals hunt"
    For **Mobile Banking**, build each signal as a quick query in **My Queries**, named `Scratch - <signal>`. Write one line per signal: the count, the item or person that matters, and the Feature at risk. Naming the Feature says why the count matters, and shows when several signals point at the same place.

    | # | Signal | What you're looking for |
    |:-:|:--|:--|
    | A | Urgency nobody owns | Open Priority 1 bugs with no one assigned |
    | B | One person holding too much | Who has the most Active items |
    | C | Work nobody has touched | Active items unchanged for over a week |
    | D | Work that arrived after planning | This sprint's items tagged `unplanned` |
    | E | Effort that serves no Feature | Last sprint's completed stories with no parent Feature (**orphans**) |
    | F | Quality debt | Open bugs in total, and how bad |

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

    **2** stories, both on `Mobile Check Deposit 2.0`, both Ethan's, both untouched for well over a week: `Auto-capture check edges with on-device ML` and `Retry flow for failed check uploads`.

    Without the last clause you also get **three Features**: `Mobile Check Deposit 2.0`, `Biometric Login` and `Real-Time Fraud Alerts`. That's not neglect: nobody edits a Feature while its stories move, so judge a Feature by its children and rollup, not its own **Changed Date**.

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

    Columns: `Parent`, `Story Points`. **12** stories, **44** points, matching Sprint 13's velocity. **6** of them, **23 points**, have an empty Parent: **52%** of last sprint's completed effort served no Feature.

    **F · Quality debt**

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | And | Work Item Type | = | `Bug` |
    | And | State | <> | `Closed` |

    Columns: `Severity`, `Priority`, `State`. **42** open bugs: 3 Critical, 11 High, **30** still New. At the start of Sprint 9, five sprints ago, there were 9. You'll read that climb in [Lab 4](lab-04-sprint-delivery-report.md).

    **So what?** Five of the six signals land on `Mobile Check Deposit 2.0` or on orphan work. That isn't six problems but one, and it's your bottom line: Mobile's effort is leaking away from the Feature due this week.

<figure class="hp-shot" data-shot="lab02-stale-query" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › My Queries › Scratch - stale work</span></div>

![Four clauses, two answers. Both stories belong to Ethan Brooks, both serve the Feature due this sprint, and neither has been touched in over a week.](../assets/shots/lab02-stale-query.png){ loading=lazy }

<figcaption markdown>Four clauses, two answers. Both stories belong to Ethan Brooks, both serve the Feature due this sprint, and neither has been touched in over a week.</figcaption>
</figure>

!!! reef "Reef ahead: “Their velocity is near its highest ever, so they're fine”"
    Sprint 13's 44 points were second only to Sprint 12. Yet signal E says only **21 of them moved any Feature**, and just 11 moved `Mobile Check Deposit 2.0`, the Feature due this sprint.

<div class="quiz quick" markdown>

**Signals B and C both point at Ethan Brooks: six Active items, including the two stories nobody has touched in over a week. What's the most useful first move?**

- [ ] Reassign his two stale stories to whoever has room
- [x] Ask which items he can finish this week, and route new requests away from him until he does
- [ ] Nothing yet: six active items show he's carrying the team

<div class="quiz-why" markdown>
Six things in progress means each one waits while he works on the others, and both stale stories sit on the Feature due this week. Reassigning two of them treats the symptom: new requests keep landing on him, like the `unplanned` promo banner added on day 3. Finish first, and send the next request somewhere else.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I have six scratch queries in **My Queries**, each with a count and the Feature at risk
    - [ ] I can explain why high velocity and a Feature that's behind aren't a contradiction

!!! takeaway "Takeaway"
    Six quick signals find what won't fix itself, each tied to a Feature, and when velocity looks fine but the Features aren't moving, believe the Features.

Your signal lines already tell one story. [Lab 4](lab-04-sprint-delivery-report.md) Part 5 writes it down.

## Part 5 — The 10:00 readout

**The question:** what do you tell Priya? The readout is Parts 1–4 cut to five bullets, bottom line first. You write it once, in [Lab 4](lab-04-sprint-delivery-report.md) Part 5, with a status color on bullet 1 and your Lab 3 queries as evidence. Here, just pick the opening line.

<div class="quiz quick" markdown>

**Which of these is a bottom line Priya can repeat to Dana in one breath?**

- [x] "`Mobile Check Deposit 2.0` will miss its Sprint 14 date: 14 of its 36 remaining points are already planned for Sprint 15."
- [ ] "Mobile has a lot in flight this sprint, and there are some risks we're watching."
- [ ] "Mobile completed 44 points in Sprint 13, close to its best ever."

<div class="quiz-why" markdown>
A bottom line names the thing, the verdict and the number that proves it. "Some risks" can't be checked. The 44 points are true, but they answer a question Dana didn't ask and hide the miss: Part 4 showed that over half of them served no Feature.
</div>

</div>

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

**Three of Mobile's stories have sat in Resolved for two days to a week, all waiting for the only tester. What's the most useful first move?**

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
- **Bottom line first, named ask last.** Open with the thing, the verdict and the number that proves it; end by asking a named person for something specific.
