---
title: "The Sprint Delivery Report"
lab: 4
day: 1
module: "Module 4 · Turning Query Results into Useful Information"
duration: 50
class_minutes: 25
class_note: "Part 4 as your instructor's demo, then Part 5 hands-on"
class_parts: [4, 5]
sea_state: choppy
role: "Delivery Manager, Digital Banking"
summary: "Turn queries into charts leadership can read, catch the ones that mislead, and write a one-page Digital Banking status report."
one_thing: "A status color is only as good as the sentence next to it. Report what's left against the time left, and end with a decision you need."
next_title: "Lab 5 · Build HarborPoint's Management Command Center"
next_url: "day-2/lab-05-command-center/"
next_hook: "Priya liked the report, but she doesn't want to ask for one every Monday. Day 2 opens with you turning today's queries and charts into one dashboard that answers her questions at a glance, then cutting it down to a view Dana can read in thirty seconds."
---

!!! briefing "Mission briefing"
    Leadership wants a Digital Banking update: what was delivered, what's outstanding, what's at risk. The evidence already sits in the toolkit you just built, two teams' Velocity reports and your Lab 1 Features backlog. Now make it something a busy executive can read in two minutes and trust.

    Charts are the obvious tool and the most dangerous: a chart persuades before anyone checks it. So build the charts, learn how they mislead, then write a report that survives the CIO asking "how do you know?"

    **Done looks like**, one line per Part:

    1. The Digital portfolio charted, and your report's scope decided
    2. Each Digital team read against its own plan, and this sprint charted by team and state
    3. The bug trend read over five sprints, not one week
    4. One chart you built that lies with real data, two more you caught, each paired with the honest view
    5. The wiki page `/Training/P##/Sprint Delivery Report`: five bullets, a status color you can defend on the first one, and asks with names

    **In class** your instructor demos Part 4, five minutes of lie detection, then you write Part 5: the readout the whole day has been building toward. Parts 1 to 3 are Extra knots; their lessons are in the hints you'll use.

<div class="msg" data-initials="PR" data-tone="teal" markdown>
<p class="msg-head"><strong>Priya Raman</strong><span>Director, Digital Banking · 1:10 PM</span></p>

Dana wants her answer on mobile banking at her staff meeting: what we delivered last sprint, where this sprint stands, what's outstanding and what's at risk. **Five bullets, one page, a color on the first line.** Charts if they help, not if they decorate. Marcus will be in the room, so every number needs to survive "how do you know?" And don't hand me a green status unless it's actually green.
</div>

## What you'll walk away with

- Decide a report's scope out loud, and name each chart for its one question
- Read each team against its own plan, within what query charts can draw
- Treat the bug backlog as unfinished work, and read its trend
- Spot true data telling a false story: counts versus size, cherry-picked windows, mismatched scales, percentages without a deadline
- Write a one-page status report with a defensible RAG rating and asks that name a person

## Before you set sail

- **Access:** Basic. No **Charts** tab on a saved query means Stakeholder access: tell your instructor.
- **Charts work only on saved flat queries**, not tree or direct-link ones. Save every chart query in `Shared Queries/Training/P##` (from [Lab 3](lab-03-query-toolkit.md); create it now if you skipped it). Charts on **My Queries** are visible only to you and can't go on a dashboard.
- **Names for today:** `10 Digital Features (chart)`, `11 Digital stories this sprint (chart)`, `12 Open Digital bugs (chart)`.
- **Team views you'll read:** `Mobile Banking` and `Digital Accounts` (Velocity), and `Digital Portfolio` (Features backlog). Report settings and column options are per user, so adjust freely.
- **Time-box:** 25 minutes in class: your instructor's Part 4 demo (5 minutes), then Part 5 (20). The readout is the deliverable; the charts serve it. Parts 1 to 3 are Extra knots for after class, about 30 minutes.

## Part 1 — What does Digital Banking's portfolio look like?

Before you report on "Digital Banking", decide what it includes. Your first chart forces the choice.

!!! speedrun "Speed run · 8 minutes"
    Build `10 Digital Features (chart)`: every **Feature** owned by a team under `HarborPoint\Digital`, with a **pie chart by State**. Then answer: how many Features, and how many in each state?

<div class="timer" data-minutes="8" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    A flat query, saved to your shared folder first. Charts live on the query's **Charts** tab.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    `Work Item Type` `=` `Feature` and `Area Path` `Under` `HarborPoint\Digital`. Save it, then **Charts** › **New chart** › **Pie**, **Group by** `State`, **Aggregation** **Count** of work items.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    1. **Boards › Queries** › **New** › **New query**, **Flat list of work items**:

        | And/Or | Field | Operator | Value |
        |:--|:--|:--|:--|
        | | Work Item Type | = | `Feature` |
        | And | Area Path | Under | `HarborPoint\Digital` |

    2. **Column options**: `Title`, `State`, `Node Name`, `Target Date`, `Tags`. **Save** as `10 Digital Features (chart)` in `Shared Queries/Training/P##`.
    3. **Charts** › **New chart** (if greyed out, open **Results** once so the query runs). In **Configure chart**, pick **Pie** under **Chart type**, **Name** it `Digital Features by State`, set **Group by** to `State`, leave **Aggregation** at **Count** of work items, and select **Save chart**.

    **Expected:** **9** Features. **Active 5** (`Mobile Check Deposit 2.0`, `Biometric Login`, `Online Account Opening`, `Spending Insights`, `Real-Time Fraud Alerts`), **Closed 2** (`Mobile App Redesign`, `Paperless Statements & Documents`) and **New 2** (`Member-to-Member Transfers`, `Instant Card Controls`).

    **So what?** Lab 1 counted eight. Find out why before either number goes in your report.

<figure class="hp-shot" data-shot="lab04-features-pie" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › Shared Queries › Training › P## › 10 Digital Features (chart) › Charts</span></div>

![Nine Features by Area Path: five Active, two Closed, two New. Lab 1 counted eight under the Epic. The ninth is Real-Time Fraud Alerts, built by a Digital team but serving another Epic.](../assets/shots/lab04-features-pie.png){ loading=lazy }

<figcaption markdown>Nine Features by Area Path: five Active, two Closed, two New. Lab 1 counted *eight* under the Epic. The ninth is `Real-Time Fraud Alerts`, built by a Digital team but serving another Epic.</figcaption>
</figure>

**Wait: nine?** Lab 1 counted **8** under *Digital Banking Modernization*. The ninth, `Real-Time Fraud Alerts`, sits in a Digital area because Mobile Banking owns it, but it serves *Fraud Detection & Security*: Lab 1's owns/serves/builds split, now changing your headline count. Neither number is wrong:

| Scope | Answers | Count |
|---|---|---|
| **By Area Path** (who builds it) | "What are my teams delivering?" | 9 |
| **By Epic** (what it serves) | "How is the Digital Banking initiative doing?" | 8 |

Leadership asked about the *initiative*, so your report covers the 8. But the ninth is Mobile's, it's priority one, and it's in trouble: scope strictly to the Epic and you'd leave out the most important thing your teams are building. **Decide your scope out loud**, and put it on the page.

!!! insight "Lighthouse insight: every chart answers exactly one question"
    Write the question before you build the chart. "Digital Features by State" is a title. "Is the Digital Banking initiative on track?" is a question, and a pie by state can't answer it: it counts Features per state, not work left or due dates. If a chart can't answer its question, pick another chart.

!!! checkpoint "Checkpoint"
    - [ ] `10 Digital Features (chart)` has a pie showing 9 Features: Active 5, Closed 2, New 2
    - [ ] I can explain the 9 (area) versus the 8 (Epic), and I've chosen my report's scope

!!! takeaway "Takeaway"
    "Who builds it" and "what it serves" give different counts, and both are right, so choose your scope before you chart and say it on the page.

## Part 2 — What got done, against what was planned?

The first question in any status meeting: did each team deliver what it said it would, and is this sprint going the same way?

### Read the Velocity reports

You opened these in [Lab 2](lab-02-monday-morning-manager.md). For each Digital team:

1. **Boards › Backlogs**, the team, level **Stories**, **Analytics** tab.
2. **View full report** on the **Velocity** card, with **Velocity by** set to **Sum of Story Points**.
3. Hover over the bars and read the five-sprint trend, not just Sprint 13.

Fill in Sprint 13:

| Team | Planned (pts) | Completed (pts) | Completed ÷ Planned |
|---|---|---|---|
| Mobile Banking | | | |
| Digital Accounts | | | |

<figure class="hp-shot" data-shot="lab04-velocity-mobile" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Mobile Banking › Analytics › Velocity</span></div>

![Completed points climb from 33 to 45, then dip to 44 against 62 planned in Sprint 13. Planned grows faster than Completed every sprint.](../assets/shots/lab04-velocity-mobile.png){ loading=lazy }

<figcaption markdown>Completed points climb from 33 to 45, then dip to **44** against **62** planned in Sprint 13. Planned grows faster than Completed every sprint.</figcaption>
</figure>

!!! predict "Make a call"
    **Which team delivered more last sprint?** Commit to an answer before you open the hint.

??? pilot "Harbor Pilot · Hint: the numbers"
    | Team | Planned | Completed | Completed ÷ Planned |
    |---|---|---|---|
    | Mobile Banking | 62 | 44 | **71%** |
    | Digital Accounts | 26 | 26 | **100%** |

    **So what?** The trend matters as much as the sprint. Mobile's completion rate has fallen every sprint: 87%, 84%, 82%, 80%, then 71%. Digital Accounts has completed at least 89% of its plan in each of the last five sprints, and all of it in three.

    **Rising points, flat count.** Switch **Velocity by** to **Count of Work Items**: Mobile's bars flatten to roughly a dozen stories a sprint while its points climbed from 33 to 45. [Lab 6](../day-2/lab-06-which-team-needs-help.md) takes that apart.

!!! reef "Reef ahead: “Mobile delivered 44, Digital Accounts only 26”"
    If you answered "Mobile Banking", you treated two teams' Story Points as one currency. Each team sizes its own work, so 44 Mobile points and 26 Digital Accounts points compare no better than 44 euros and 26 dollars. The fair comparison is each team **against its own plan**: **Completed ÷ Planned**. Digital Accounts did everything it promised; Mobile missed by almost a third.

??? note "Three more things the Velocity chart won't tell you"
    - **Planned is a day-one snapshot.** The 5 unplanned points Mobile added mid-sprint (Lab 2's signal D) never appear as planned work.
    - **Resolved isn't Completed.** Mobile's 11 points in Resolved, waiting for its one tester, count as not done ([Lab 1's reef](lab-01-explore-the-program.md)).
    - **Bugs with no sprint are invisible.** Velocity counts only work planned into a sprint, and Mobile's bugs sit on the backlog with none, so fixes never show up here.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Judge each team against its own plan</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2e8b57" markdown="span">:material-check-all: **Completed** <em class="hp-big">44</em> <small>Mobile Banking, Sprint 13</small></div>
<div class="hp-op">÷</div>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-clipboard-list-outline: **Planned** <em class="hp-big">62</em> <small>its own plan, on day one</small></div>
<div class="hp-op">=</div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-target: **Completion rate** <em class="hp-big">71%</em> <small>Digital Accounts: 26 ÷ 26 = 100%</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">Read Completed ÷ Planned, and its trend, for each team on its own.</p>
</div>

### Chart this sprint, by team and state

1. Build `11 Digital stories this sprint (chart)` as a flat query:

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | | Work Item Type | = | `User Story` |
    | And | Area Path | Under | `HarborPoint\Digital` |
    | And | Iteration Path | = | `@CurrentIteration` · team `Mobile Banking` |

    Columns: `Title`, `State`, `Node Name`, `Story Points`, `Parent`. Save it.

2. **New chart** › **Stacked bar**: **Y-axis** `Node Name`, **Group by** `State`, **Count** of work items. **Name**: `This sprint: stories by team and state`.
3. **New chart** › **Pivot table**: **Rows** `Node Name`, **Columns** `State`, **Aggregation** **Sum** of `Story Points`. **Name**: `This sprint: points by team and state`.

**You should see:**

| Team | Closed | Resolved | Active | New | Total |
|---|---|---|---|---|---|
| Mobile Banking | 4 stories · 12 pts | 3 · 11 pts | 7 · 29 pts | 5 · 13 pts | **19 · 65 pts** |
| Digital Accounts | 4 · 10 pts | – | 3 · 10 pts | 2 · 6 pts | **9 · 26 pts** |

<figure class="hp-shot" data-shot="lab04-sprint-pivot" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › Shared Queries › Training › P## › 11 Digital stories this sprint (chart) › Charts</span></div>

![Two charts on one query. Mobile Banking has Closed 12 of its 65 points with 11 more sitting in Resolved; Digital Accounts has closed 10 of 26 with nothing queued for test.](../assets/shots/lab04-sprint-pivot.png){ loading=lazy }

<figcaption markdown>Two charts on one query. Mobile Banking has **Closed 12** of its 65 points with **11 more sitting in Resolved**; Digital Accounts has closed 10 of 26 with nothing queued for test.</figcaption>
</figure>

!!! why "Why chart the same stories twice"
    The bar counts stories, so a small story weighs the same as a large one: use it to see where stories wait. The pivot sums Story Points: use it to see how much is left.

**So what?** Six or seven days into a ten-day sprint, Digital Accounts has closed 38% of its points; Mobile Banking **18%**. Even if all three Resolved stories pass QA today, Mobile reaches 35%. This sprint is going the way the last one went.

??? info "What query charts can't do"
    Plan your report around these limits:

    | You want to… | Reality |
    |---|---|
    | Chart a tree or direct-links query | Not possible. **Flat** queries only |
    | Group by **Parent**, **Tags** or **Title** | Not offered on the Queries page, even when they're columns. (Dates are offered. The **Chart for Work Items** dashboard widget can group by Tags, Lab 5) |
    | Group by team | Use **Node Name**. Area Path and Iteration Path show only the last segment, so same-named nodes merge |
    | Show more than 8 categories | The rest roll up into *(other)* |
    | Trend a big query | Keep trend queries to 1,000 items or fewer |
    | Show progress % per Feature | Not a chart. Use the backlog's rollup columns |

<div class="quiz quick" markdown>

**A team completed 80% of its planned points last sprint. What do you need before you call that good or bad?**

- [ ] Another team's percentage for the same sprint
- [x] The same team's percentage over recent sprints
- [ ] The number of points it completed
- [ ] The number of stories it completed

<div class="quiz-why" markdown>
One sprint is a point, not a direction. Mobile's 80% looked fine on its own, but it was one step in a steady fall: 87%, 84%, 82%, 80%, then 71%.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I recorded Sprint 13 Planned vs Completed for both teams (62/44 and 26/26), and the trend
    - [ ] My pivot shows Mobile Banking at 12 of 65 points Closed and 11 in Resolved

!!! takeaway "Takeaway"
    Story Points are each team's private currency, so judge a team by Completed ÷ Planned and its trend, never by its points against another team's.

## Part 3 — What's outstanding: the quality trend

Unfinished stories are half of what's outstanding. The other half is the bug backlog, which quietly eats next sprint's capacity.

1. Build `12 Open Digital bugs (chart)`:

    | And/Or | Field | Operator | Value |
    |:--|:--|:--|:--|
    | | Work Item Type | = | `Bug` |
    | And | Area Path | Under | `HarborPoint\Digital` |
    | And | State | <> | `Closed` |

    Columns: `Title`, `State`, `Priority`, `Severity`, `Node Name`, `Assigned To`. (Bugs have no Removed state, so `<> Closed` is safe here.) Save it.

2. **New chart** › **Stacked bar**: **Y-axis** `Node Name`, **Group by** `Priority`, **Count** of work items. **Name** it `Open Digital bugs by priority` and select **Save chart**.

**You should see 46 open bugs today:** **42** in Mobile Banking (signal F in Lab 2) and **4** in Digital Accounts. Mobile's 42 break down as Priority 1: **4**, Priority 2: **14**, Priority 3: **18**, Priority 4: **6**. Three are Severity **1 - Critical**.

That's a snapshot. A manager needs to know *which way it's heading.*

!!! predict "Make a call"
    Mobile has 42 open bugs today. **How many did it have at the start of Sprint 9, five sprints ago?** And will Digital Accounts' trend tell the same story? Write down both guesses, then check them on the dashboard.

Open **Overview › Dashboards** › `HarborPoint Program Overview` and scroll to the bottom. The program office pinned two **Burndown** widgets there, one per Digital team, counting **open bugs week by week since the start of Sprint 9**. Blue bars are bugs still open at the end of each week; the orange **Total Scope** line is every bug filed in that window.

<figure class="hp-shot" data-shot="lab04-bug-trend" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › Burndown widget · Mobile Banking · Bugs · weekly since Sprint 9</span></div>

![Open Mobile Banking bugs, week by week: 9 at the start of Sprint 9, 42 today. The orange Total Scope line keeps pulling away from the bars, so bugs are being filed faster than they're fixed.](../assets/shots/lab04-bug-trend.png){ loading=lazy }

<figcaption markdown>Open Mobile Banking bugs, week by week: **9 at the start of Sprint 9, 42 today.** The orange Total Scope line keeps pulling away from the bars, so bugs are being filed faster than they're fixed.</figcaption>
</figure>

**You should see** Mobile Banking's bars climb from **9** to **42**, steepening in Sprint 13. Digital Accounts' widget stays low and flat, ending at **4**.

??? info "Why not a trend chart on your query?"
    The **Charts** tab offers trend types too (**Stacked area**, **Area**, **Line**, with a **Rolling period** of up to a year), but they replay the work-tracking change log, and HarborPoint's history was loaded in one go, so here they start the day the environment was built.

    **Burndown**, **Burnup**, **Velocity**, **CFD** and the cycle-time widgets read **Analytics**, which uses each change's business date. Prefer them for trends in your own projects too: they span sprints, filter by team, and show total scope beside the open count.

**So what?** In Sprint 13, Mobile opened 13 bugs and closed 2. It isn't finishing work; it's moving it from the sprint backlog to the bug backlog. A nearly fivefold rise in open bugs is "velocity going up" seen from the other side.

!!! checkpoint "Checkpoint"
    - [ ] I read the bug trend: Mobile Banking climbing from 9 to 42, Digital Accounts flat at about 4
    - [ ] I know how many of Mobile's open bugs are Priority 1 (4) and Critical (3)

!!! takeaway "Takeaway"
    Open bugs are unfinished work: a team that files them faster than it fixes them is moving work off the sprint, not finishing it.

## Part 4 — The lie detector

True data tells false stories easily, and you'll spot a misleading chart faster once you've built one. In class, your instructor builds one chart that lies and shows two more, in five minutes. Build the first one yourself after class.

!!! challenge "Challenge: Build the chart that lies · 4 minutes"
    Open `04 Features at risk` from [Lab 3](lab-03-query-toolkit.md), then the **Charts** tab › **New chart**. Pick **Pie**, **Group by** `Node Name`, **Aggregation** **Count** of work items, name it `Features at risk by team` and **Save chart**. (If **New chart** is greyed out, open **Results** once so the query runs.)

    Now write the headline a hurried executive would read off that pie, and the lie in it.

<div class="timer" data-minutes="4" data-label="Build the lie"></div>

??? pilot "Harbor Pilot · The lie in your own chart"
    **The headline:** *"Eight Features at risk, spread across all six teams. This is a program problem, and Mobile Banking and Member Support are equally exposed."*

    **The lie:** the pie counts **matches**, not risks, and weighs each the same. You triaged these eight in Lab 3: three are nearly done, Member Support's two are a data problem and an unknown, and the three real delivery risks include *both* of Mobile's. The honest view is your triage table: three rows, each with what's left against the time left. Day 2's [Lab 5](../day-2/lab-05-command-center.md) puts this same query on a dashboard tile, where it says **8** in red, and you'll fix it there.

!!! challenge "Challenge: Catch two more · 5 minutes"
    Your instructor shows two real HarborPoint views, each with a headline. For each, write **what makes it misleading** and **what you'd show instead**. Two lines each.

    1. **"The bug situation is under control."** The last two bars of Mobile Banking's bug Burndown widget at the bottom of **Overview › Dashboards › HarborPoint Program Overview**.
    2. **"Mobile Banking delivers 70% more than Digital Accounts."** The Sprint 13 **Completed** bars on the two teams' Velocity reports.

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    | Headline | The lie | The trap | Show this instead |
    |---|---|---|---|
    | "Eight at risk, every team exposed" | A pie of `04` by team: 8 equal slices | **Counting matches, not risks.** A nearly-done Feature and a 4% priority-one Feature weigh the same | The triaged list: 3 real risks, each with remaining points and Target Date |
    | "Bugs are under control" | The last week of the bug trend: 42, then 42. "Bugs have stabilized" | **A cherry-picked window.** Over five sprints it's 9 → 42, and in Sprint 13 Mobile opened 13 bugs and closed 2 | The full window since Sprint 9, plus opened versus closed per sprint |
    | "Mobile delivers 70% more" | Sprint 13 Completed: 44 vs 26 | **Mismatched scales.** Points are each team's private currency, and Mobile's are inflating while its story count stays flat | Each team against its own plan: 71% vs 100%, with the five-sprint trend |

    **So what?** The tell is always the same: the chart answers a narrower question than its headline claims. Before you forward any chart, including your own, ask what its headline would need to be true.

    **After class, build the fourth:** **Save as** a copy of `10 Digital Features (chart)` (Part 1) narrowed to Mobile Banking, and read its pie by State: *"four of five Features done or under way."* Equal slices hide that `Mobile Check Deposit 2.0` is due this sprint with 36 points left.

!!! reef "Reef ahead: “61% done”"
    The fourth trap hides in Feature tables: **a percentage without a deadline.** `Mobile Check Deposit 2.0` at 61% sounds like solid progress, but it's due at the **end of this sprint** with **36 points** left and a few working days to go: more than a full sprint of Mobile's work on it, as you proved in [Lab 2](lab-02-monday-morning-manager.md). A percentage without a deadline is a mood, not a status. Report **what's left against the time left**. Your readout's Feature table does exactly that.

!!! checkpoint "Checkpoint"
    - [ ] `04 Features at risk` has a pie chart, and I can say in one sentence why it misleads
    - [ ] For the two headlines on screen, I wrote what makes each misleading and what I'd show instead

!!! takeaway "Takeaway"
    A true chart can lie through what it counts, when it looks and what it compares: check all three, and report what's left against the time left.

## Part 5 — The readout: five bullets and a color

Now answer what Dana asked: what's true, what it means, and what you need from her. She has two minutes, and everything you need is already open: your Lab 1 rollup view, Lab 2's verdict on Check Deposit, and Lab 3's queries.

!!! challenge "Challenge: Digital Banking readout, Sprint 14 week 2 · 20 minutes"
    Write **exactly five** bullets, bottom line first. Every number comes from a view or query you can open in ten seconds.

    | Bullet | What it says | Your evidence |
    |:--|:--|:--|
    | 1 · Bottom line | A **color** (Red, Amber or Green) for Digital Banking, and the one sentence that earns it: Dana's answer | The pattern across the day |
    | 2 · Shipped | Sprint 13, each team against its own plan | Lab 2 Part 2: the Velocity reports, `Portfolio - Features by target date` |
    | 3 · Unfinished | A **three-row table** of Mobile's Features in flight: progress, **points left**, **Target sprint**, and a status word for each | Lab 1's rollup view, Lab 2 Part 3, the Program Plan's red badge |
    | 4 · Needs us | What won't fix itself | Lab 2 Part 3's evidence, `06b Last sprint's orphan points` |
    | 5 · Asks | Who must decide what, by when | Whoever can change bullets 3 and 4 |

    Open with one line of **scope** (the Epic's 8 Features, plus `Real-Time Fraud Alerts` because Mobile Banking owns it) and the **as-of** point (Sprint 14, week 2). No adjectives you can't back with a view.

<div class="timer" data-minutes="20" data-label="The readout"></div>

!!! why "Why state your scope and as-of point"
    Your numbers depend on both. Count Digital's Features by the teams that build them and you get 9; count them by the Epic they serve and you get 8, because `Real-Time Fraud Alerts` serves the fraud Epic. And every number moves as the sprint goes on. Say both up front, and Marcus checks your numbers instead of arguing about them.

!!! deliverable "Deliverable"
    A wiki page `/Training/P##/Sprint Delivery Report`.

    1. **Overview › Wiki**, find `Training`. If `P##` doesn't exist yet, hover over `Training`, open its **⋯** menu, **Add sub-page**, name it `P##` and save.
    2. Add `Sprint Delivery Report` beneath `P##` the same way. For a starting shape, `/Templates/Executive Briefing (BLUF)` is the five-bullet one; copy its Markdown from **Edit** and close without saving.
    3. **Two minutes left?** Embed a live table of `04 Features at risk`: copy the query's ID from its URL (the long code after `/query/`) and type these two lines, with your own ID:

        ```text
        :::query-table 851900e9-bdd6-4099-8b23-3e0ff3827cd8
        :::
        ```

        The page then shows the live rows every time someone opens it. The wiki can't embed a query chart: paste a screenshot labeled with the as-of sprint.

??? tip "Wiki tip: `#` plus a number is a link"
    In the wiki (and work item Discussion), `#1365` becomes a live link to work item 1365, with its title and state: link the Feature, don't just name it. The trap: "priority #1" links to whatever work item is number 1. Write "priority one".

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    BLUF means Dana can stop after any bullet and still have the most important thing. What will she repeat in one breath? That's bullet 1, and its color can't average a green team and a red team into a mood.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    Mobile isn't behind for lack of work: its points are high. Its effort is spread across orphan work, interrupted mid-sprint, and stuck waiting on one tester and one dependency. Say that, then say what you need to change it. Rate each Feature before you rate the whole.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    A model readout. Yours can differ on judgment calls, but not on facts.

    > **Digital Banking · Sprint 14, week 2.** Scope: the Digital Banking Modernization Epic's 8 Features, plus `Real-Time Fraud Alerts`, which Mobile Banking owns.
    >
    > 1. **Amber, trending Red.** Digital Accounts is delivering exactly to plan; Mobile Banking will miss a committed Feature this sprint, and the priority-one Feature it owns is blocked by another team. Mobile isn't short of effort, it's short of *focus*.
    > 2. **Shipped.** Sprint 13 delivered `Paperless Statements & Documents` (Digital Accounts, 26 of 26 points). Mobile completed 44 of 62 planned points (71%, down five sprints running) and carried six stories; **23 of those 44 points served no Feature**.
    > 3. **Unfinished.**
    >
    >     | Feature | Progress | Left | Target | Status |
    >     |---|---|---|---|---|
    >     | `Mobile Check Deposit 2.0` | 61% | 36 pts, 14 already in Sprint 15 | Sprint 14 | **Red**: will miss |
    >     | `Biometric Login` | 53% | 24 pts, 8 waiting on QA | Sprint 16 | Amber |
    >     | `Real-Time Fraud Alerts` *(serves Fraud Detection & Security)* | 4% | 49 pts, blocked on Security's API | Sprint 16 | **Red** |
    >
    > 4. **Needs us.** A Priority 1 escaped defect on Check Deposit with **no owner**; two of its stories untouched for over a week; **11 points** of finished work waiting on our one tester; **42** open bugs, up from 9 five sprints ago.
    > 5. **Asks.** (a) **Diego and Hannah, today:** assign the P1, freeze mid-sprint intake, swarm on testing. (b) **Priya, this week:** agree a new date or a reduced scope for Check Deposit before Dana hears it elsewhere. (c) **Simone Laurent:** a decision on the Fraud Alerts dependency; options to follow on Day 2.
    >
    > *Evidence: `Shared Queries/Training/P##` queries 01, 04, 06 and 06b; the Mobile Banking and Digital Accounts Velocity reports; the Digital Portfolio Features backlog.*

    **So what?** The model never says "the team needs to work harder." Every ask changes the system (focus, intake, testing, a dependency), because the evidence says effort isn't the problem. And the color has a sentence: nobody can read "Amber" off this page and wonder why.

<figure class="hp-shot" data-shot="lab04-status-report" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Wiki › Training › P## › Sprint Delivery Report</span></div>

![A model one-pager: a color with a sentence, scope and as-of up front, a Feature table, three evidenced risks and a live query table.](../assets/shots/lab04-status-report.png){ loading=lazy }

<figcaption markdown>A model one-pager: a color **with a sentence**, scope and as-of up front, a Feature table, three evidenced risks and a live query table.</figcaption>
</figure>

!!! reef "Reef ahead: the watermelon"
    The easiest status to write is **Green**: most Features are Active, one closed last sprint, one team is flawless. That's a **watermelon**: green outside, red inside. The second easiest is **Amber with no explanation**, averaging a red team and a green team into a color that describes neither. If you can't name the evidence for your color, you've chosen a mood.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>A status report is a request for decisions</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-traffic-light-outline: **What's true** <em class="hp-big">Color</em> <small>plus one sentence of evidence</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#d64545" markdown="span">:material-alert-outline: **What it means** <em class="hp-big">Risks</em> <small>three at most, each with evidence</small></div>
<div class="hp-arrow"></div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-account-arrow-right-outline: **What you need** <em class="hp-big">Asks</em> <small>who decides what, by when</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">From the first line and the asks alone, Dana should know what's wrong and what she has to decide.</p>
</div>

<div class="quiz quick" markdown>

**A risk in your report reads: "Fraud Alerts will slip; its dependency is red." What turns it into something Dana can act on?**

- [ ] A chart showing the red dependency
- [ ] A status color beside the risk
- [ ] A note that the team is on it
- [x] An ask: who must decide what, by when

<div class="quiz-why" markdown>
A report that asks for nothing hands all the risk back to you. The model report ends this risk with an ask of a named person: Simone Laurent, for a decision on the dependency.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] `/Training/P##/Sprint Delivery Report` exists, with exactly five bullets and a color on the first
    - [ ] Bullet 1 answers Dana's question in one sentence, and my Feature table shows points left and Target sprint, not only a percentage
    - [ ] Every number names the view or query it came from, and each ask names a person

!!! takeaway "Takeaway"
    A status color is only as good as the sentence next to it, and every risk on the page should end in an ask with a name on it.

## Knowledge check

<div class="quiz" markdown>

**Mobile Banking completed 44 points in Sprint 13 and Digital Accounts completed 26. What can you conclude?**

- [ ] Mobile Banking is about 70% more productive
- [ ] Digital Accounts needs help to catch up
- [x] Nothing about relative output. Compare each team with its own plan: 71% versus 100%
- [ ] The teams should agree on a common point scale so they can be compared

<div class="quiz-why" markdown>
Story Points are a team's private yardstick: comparing them across teams is like comparing prices in two currencies with no exchange rate. Normalizing points sounds tidy, but it invites gaming (Goodhart's law) and still says nothing about value. Commitment reliability and trends within a team are the fair comparisons.
</div>

</div>

<div class="quiz" markdown>

**`Mobile Check Deposit 2.0` is 61% complete and due at the end of this sprint. What's the most useful way to report it?**

- [ ] "61% complete, progressing well"
- [x] "36 points remain with a few days left in the sprint, so it will miss. A new date or a reduced scope is needed"
- [ ] "Amber"
- [ ] "8 stories in the sprint, 2 closed"

<div class="quiz-why" markdown>
A percentage without a deadline hides leadership's question: will it land? Remaining work against remaining time answers it, and naming the decision turns status into action.
</div>

</div>

<div class="quiz" markdown>

**Over the last week, Mobile Banking's open bugs held flat at 42. Over five sprints, they've gone from 9 to 42. Which view belongs in the status report?**

- [ ] The one-week view, because it's the most current
- [ ] Neither. Bug counts are a team-level concern, not a leadership one
- [x] The five-sprint view, because the trend is the message and a short window hides it
- [ ] Whichever one Mobile Banking prefers

<div class="quiz-why" markdown>
The time window is a choice that decides the story, so match it to the question: "is quality getting worse?" needs the long view. A nearly fivefold rise in open bugs, 3 Critical, threatens everything Mobile touches, so it belongs in front of leadership.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. In the last status report you sent, which number would struggle with "how do you know?"
    2. Which chart in your regular reporting compares things on different scales?
    3. What would happen if you reported Amber, with a clear sentence, where Green is expected?
    4. Who chooses the time windows on your team's charts? Was it a decision or a default?

!!! bonus "Extra knots"
    1. **The PI view.** **Save as** `11` as `11b Digital stories in PI 4 (chart)` and change the iteration clause to `Iteration Path` `Under` `HarborPoint\PI 4`. Build a **Stacked bar** of `Node Name` by `State`. Which team alone has a Resolved segment, and what does that say about where its work waits?
    2. **Who's carrying the load?** Build a flat query of Mobile Banking's **Active** user stories and bugs, then a **Bar** chart by `Assigned To`. How many does Ethan Brooks hold, and what does that suggest about context switching on Check Deposit?
    3. **Preview Lab 5.** On any of today's charts, open its menu and select **Add to dashboard**, offered only because the query is shared. Which of today's charts would earn a place on an executive dashboard?

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes in your own Azure DevOps:

    1. **Chart one question from a shared query.** Take a saved flat query in a shared folder (charts on **My Queries** are visible only to you), open **Charts** › **New chart**, and name the chart for the one question it answers.
    2. **Put each team next to its own plan.** Open each team's **Velocity** report, set **Velocity by** to **Sum of Story Points**, and note Completed ÷ Planned for recent sprints. Report that ratio and its trend, never one team's points against another's.
    3. **Give your last status color a sentence.** Write one line of evidence next to the RAG color on your last status report. For each Feature on it, replace the percentage with what's left against the time left: remaining points and Target Date.

## Key takeaways

- **Scope before charts.** "Who builds it" (area) and "what it serves" (Epic) give different counts, both right: pick one, say it on the page, and name each chart for its one question.
- **Each team against its own plan.** Story Points are a team's private currency, so report Completed ÷ Planned and its trend, never one team's points against another's.
- **Bugs are unfinished work.** A team that files bugs faster than it fixes them is moving work off the sprint, not finishing it.
- **True data, false story.** Charts lie through what they count, when they look and what they compare, so report what's left against the time left, over a window that fits the question.
- **A color needs a sentence.** A RAG status is only as good as its evidence, and a status report is a request for decisions, each with a name on it.
