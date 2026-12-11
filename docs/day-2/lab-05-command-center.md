---
title: "Build HarborPoint's Management Command Center"
lab: 5
day: 2
module: "Module 5 · Building Management Dashboards"
duration: 60
class_minutes: 30
class_note: "Parts 1 to 3 hands-on, then Part 4 as your instructor's demo"
class_parts: [1, 2, 3, 4]
class_demo: [4]
sea_state: calm
role: "Delivery Manager, Digital Banking"
summary: "Build a Digital Banking dashboard that answers five management questions at a glance, then cut it down to an executive view a VP can read in thirty seconds."
one_thing: "A dashboard is a set of answers, not widgets. If you can't say which question a widget answers, or its scope doesn't match the page, take it off."
next_title: "Lab 6 · Which Team Needs Help?"
next_url: "day-2/lab-06-which-team-needs-help/"
next_hook: "A steering slide just did what your legend forbids: Mobile Banking's 44 points beside Digital Accounts' 26, and a question whether Digital Accounts needs help. Priya sees Dana at two. She wants evidence, not adjectives."
---

!!! briefing "Mission briefing"
    Yesterday you answered Priya one query at a time. Today you build the **Digital Command Center**: one project dashboard for both digital teams, made from your [Lab 3](../day-1/lab-03-query-toolkit.md) queries and a few Analytics widgets.

    **Done looks like:** five questions, and `P## - Digital Command Center` with every widget tied to one of them (Parts 1–4). Extra knots cut it to an executive view and test it cold.

<div class="msg" data-initials="PR" data-tone="teal" markdown>
<p class="msg-head"><strong>Priya Raman</strong><span>Director, Digital Banking · 8:05 AM</span></p>

Your queries yesterday were exactly right. Now I'd like to stop asking for them. Can you build me one page that tells me what's in flight, what landed, what's broken and what's at risk across both digital teams? If Dana could read a version of it, even better.
</div>

## What you'll walk away with

- Design a dashboard from its questions, not from the widget catalog
- Check every widget's scope, its query or its team, against the page it sits on
- Turn counts into signals with written thresholds, and put the names beside every count
- Cut a manager's page down to an executive view, and keep both honest

## Before you set sail

- **Everyone can view** project dashboards, so build as if Dana will open yours. Choose a team *inside each widget*; never change a team's own settings.
- **From Lab 3:** `04 Features at risk` and `06 Orphan work`. Skipped Lab 3? Part 3 has fallbacks.
- **Time-box:** 30 minutes: Parts 1–3 hands-on, then your instructor demos Part 4 (5 minutes); add its widgets after class. Parts 5 and 6 are Extra knots; Lab 8 builds its executive dashboard from an empty page, so skipping Part 5 costs you nothing there.

## Part 1 — Start with questions, not widgets

**The question:** what is this page *for*? Decide before you open the widget catalog, or you'll build a wall nobody can read.

!!! challenge "Challenge: Five questions"
    Write the **five questions** your Command Center must answer for Priya, in her words, each with **who acts on the answer** and **how often** they'd look. Make at least one about **Features** and one about what could go wrong **next** sprint.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Turn these five topics into questions: *current work, completed items, outstanding bugs, delivery progress, potential risks*. Give each a scope, a time window and an action. "How many bugs are there?" has no action. "Are there urgent bugs nobody is fixing?" does.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (a model list)"
    | # | Question | Who acts | How often |
    |:-:|:--|:--|:--|
    | Q1 | **What are both teams working on this sprint, and is the sprint on track?** | You, with Diego and Grace | Daily |
    | Q2 | **What have we delivered, and is delivery steady?** | You and Priya | Every sprint |
    | Q3 | **Are there urgent bugs, and are they growing?** | Engineering managers | Daily |
    | Q4 | **How are the Digital Features progressing toward their target dates?** | Priya, Product Owners | Weekly |
    | Q5 | **What's at risk or blocked, and is our effort going where the portfolio needs it?** | You, escalating to Priya | Twice a week |

    This list is your spec: Parts 3 and 4 build a widget for each question.

<div class="quiz quick" markdown>

**Grace finds a chart she likes and asks you to add it. What decides whether it goes on?**

- [ ] Whether there's still an empty slot on the page
- [ ] Whether it looks good beside the other charts
- [x] Whether it answers one of your five questions

<div class="quiz-why" markdown>
The five questions are your **removal test**. A widget that answers none of them is decoration, however good it looks; two that answer the same one are noise.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I have five questions, each with who acts and how often

!!! takeaway "Takeaway"
    Write the questions before you open the widget catalog: each one earns a widget its place, and a widget that answers none of them comes off.

## Part 2 — Create the dashboard and its header

**The question:** before reading a single number, can a stranger tell whose page this is and how fresh it is?

!!! speedrun "Speed run · 6 minutes"
    Create a self-refreshing **project** dashboard, `P## - Digital Command Center`, with a **Markdown** header across the top: owner, purpose, last review, a color legend, and links to the Program Charter, the HarborPoint Program Plan and your query folder.

<div class="timer" data-minutes="6" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    1. **Overview › Dashboards** › **+ New Dashboard**. **Name** `P## - Digital Command Center`, **Dashboard Type** **Project Dashboard** (not tied to one team, so it can cover both), tick **Automatically refresh the dashboard every 5 minutes**, then **Create**.
    2. **Edit** › **Add Widget**, search `Markdown`, **Add**.
    3. Hover the widget, **⋯** › **Configure**: **Width** as wide as fits (try `6`), **Height** `2`, **Custom markdown**. Paste the block below, replacing each `<paste…>` with an address copied from your browser (the Charter is **Overview › Wiki** › `Program` › `Program Charter`). **Save**, then **Done Editing**.

    ```markdown
    ## Digital Command Center
    **Owner:** P## (Delivery Manager, Digital Banking) · **Reviewed:** Sprint 14 · **Teams:** Mobile Banking, Digital Accounts

    Answers five questions: current work · delivery · urgent bugs · Feature progress · risk and alignment.
    **Tiles:** green = nothing to do · amber = look today · red = act today. Select any tile to open its query.

    [Program Charter](<paste wiki page URL>) · [HarborPoint Program Plan](<paste plan URL>) · [My queries](<paste query folder URL>)
    ```

<figure class="hp-shot" data-shot="lab05-create-dialog" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › + New Dashboard</span></div>

![The New Dashboard dialog: a project dashboard with auto-refresh ticked, and a name under 32 characters.](../assets/shots/lab05-create-dialog.png){ loading=lazy }

<figcaption markdown>**Project** dashboard, auto-refresh on, and a name **under 32 characters**, or the dialog won't create it.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Leo opens your Command Center and sees a red tile. What tells him what red means, and whether anyone still looks after the page?**

- [ ] The tile's title
- [x] The Markdown header
- [ ] The auto-refresh setting

<div class="quiz-why" markdown>
Only the header carries the legend, the owner and the last review. Auto-refresh keeps the numbers current; it can't say whether anyone still checks them.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My dashboard refreshes itself, and its header shows the owner, the last review, the legend and three working links

!!! takeaway "Takeaway"
    Put the owner, the last review and the meaning of each color on the page itself, because a reader who can't see them will guess.

## Part 3 — Wire up the queries

**The question:** which numbers should turn red, and which items sit behind them?

Each widget below is tagged with the question it answers, numbered Q1 to Q5 as in Part 1's model list; a widget that fits no question doesn't get built. Charts need a **flat list** query.

!!! why "A public page can't read a private query"
    Everyone can open your dashboard, but only you can open **My Queries**. A widget bound to a private query works for you and shows an error to everyone else, so every query here lives in `Shared Queries/Training/P##/`. You'll see exactly this defect on a real dashboard in [Lab 11](../day-3/lab-11-dashboard-wrong.md).

### 3a. Q5 · The risk tile, and a trap

??? info "Skipped Lab 3? Fallback queries"
    Save each in `Shared Queries/Training/P##/`. They match Lab 3 exactly.

    **`04 Features at risk`** (flat list, sorted by Target Date). Group the last three rows. **Expected:** 8 Features.

    | Group | And/Or | Field | Operator | Value |
    |:-:|:--|:--|:--|:--|
    | | | Work Item Type | = | `Feature` |
    | | And | Area Path | Not Under | `HarborPoint\Training` |
    | | And | State | Not In | `Closed,Removed` |
    | ┌ | And | Target Date | <= | `@Today + 21` |
    | │ | Or | Risk | = | `1 - High` |
    | └ | Or | Tags | Contains | `at-risk` |

    **`06 Orphan work`** (Work items and direct links). Top level: `Work Item Type` `=` `User Story`, `Area Path` `Under` `HarborPoint\Digital\Mobile Banking`, `Iteration Path` `=` `@CurrentIteration` (team `Mobile Banking`). Linked items: `Work Item Type` `=` `Feature`. **Only return items that do not have matching links**, link type **Parent** only. **Expected:** 5 stories.

1. **Edit** › **Add Widget** › `Query Tile`. **Title** `Features at risk`, **Query** `Shared Queries/Training/P##/04 Features at risk`.
2. **Conditional formatting** › **+ Add rule**: amber **If number of work items** `>=` `1`, then red `>=` `3`, in that order: when both match, the later rule wins. **Save**.

<div class="quiz quick" markdown>

**Your new tile reads 8, in red, on a page titled *Digital Banking*. How many Digital Features are at risk?**

- [ ] 8: the tile counts Features at risk
- [ ] 8, once the dashboard has refreshed
- [x] You can't tell from the tile: it counts whatever its query covers

<div class="quiz-why" markdown>
The right query on the wrong page. The Lab 3 query covers the **whole program**, so Priya would read "eight Digital Features at risk" when there are three. Nothing on a tile shows its scope: every widget inherits its query's or team's scope, and that scope must match the page title. **Try it:** open `04 Features at risk`. Its only area clause is `Not Under` `HarborPoint\Training`, which leaves all six teams in.
</div>

</div>

3. Fix it without breaking Lab 3: open `04 Features at risk`, add one clause **outside** the OR group, `And` `Area Path` `Under` `HarborPoint\Digital`, and **Save as** (not **Save**) `CC - Digital Features at risk`. Point the tile at it.

**You should see 3:** `Mobile Check Deposit 2.0`, `Spending Insights` and `Real-Time Fraud Alerts` (Mobile Banking owns it, though it serves the Fraud Epic).

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Every widget must pass two tests</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#0f8b8d" markdown="span">:material-help-circle-outline: **Answers a question** <em class="hp-big">Q1–Q5</em> <small>no question: it's decoration</small></div>
<div class="hp-op">+</div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-target: **Matches the page** <em class="hp-big">3, not 8</em> <small>wrong scope: a false number</small></div>
<div class="hp-op">=</div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-check-decagram-outline: **Keep it** <small>everything else comes off</small></div>
</div>
</div>

### 3b. Q4, Q5 · The at-risk list

A count says *how many*; Priya's next question is *which ones*.

4. **Add Widget** › `Query Results`: **Title** `Digital Features at risk`, **Query** `CC - Digital Features at risk`, **Width** `4`. **Display Columns**: `Title`, `State`, `Target Date`, `NodeName`, `Risk`, `Tags`; drop `ID`. (Column missing? Add it in the query's **Column options** and **Save** first.)

**You should see** three different conversations (the percentages come from the Features backlog: a query can't show rollups): `Spending Insights` is 88% done, `Mobile Check Deposit 2.0` is due this sprint at 61%, and `Real-Time Fraud Alerts` is at 4%.

### 3c. Q3, Q5 · Urgent bugs and blocked work

!!! predict "Make a call"
    How many open Priority 1 and 2 bugs do the two digital teams have, and how do they split?

5. Save two flat queries in `Shared Queries/Training/P##/`, each with its own Query Tile:

| Query | Clauses | Tile colors |
|:--|:--|:--|
| `CC - Open P1-P2 bugs (Digital)` | `Work Item Type` `=` `Bug` · `Area Path` `Under` `HarborPoint\Digital` · `State` `<>` `Closed` · `Priority` `<=` `2` | amber `>=` `1`, red `>=` `10` |
| `CC - Blocked work (Digital)` | `Area Path` `Under` `HarborPoint\Digital` · `Tags` `Contains` `blocked` · `State` `Not In` `Closed,Removed` | red `>=` `1`: one blocked item is already a request for help |

**Check your call.** Bugs: **18**, all Mobile Banking's (4 Priority 1, 14 Priority 2). Blocked: **1**, a Mobile story waiting on Security's API. [Lab 7](lab-07-cross-team-bottleneck.md) pulls that thread.

### 3d. Q5 · The orphan tile

6. **Save as** your Lab 3 `06 Orphan work` query to `CC - Orphan stories this sprint (Digital)`, changing only the top-level **Area Path** to `Under` `HarborPoint\Digital`. (`@CurrentIteration` for `Mobile Banking` covers both teams: they share sprints.) Give it a Query Tile: amber `>=` `1`, red `>=` `5`.

**You should see 6**, five of them Mobile's. Six orphans aren't six problems: an SDK upgrade is fair work with no Feature; a banner added on day 3 is a question about mid-sprint intake.

<figure class="hp-shot" data-shot="lab05-query-tile-config" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - Digital Command Center › Edit › Query Tile › Configuration</span></div>

![Query Tile configuration with two conditional formatting rules: amber from 1, red from 5.](../assets/shots/lab05-query-tile-config.png){ loading=lazy }

<figcaption markdown>List rules from mild to severe: amber from 1, red from 5. A count of 6 matches both, so the tile shows **red**.</figcaption>
</figure>

!!! checkpoint "Checkpoint"
    - [ ] My tiles read **3**, **18**, **1** and **6**, each with color rules, and the list names the three Features at risk

!!! takeaway "Takeaway"
    Check every reused query's scope against the page title, and put a list beside each count so every number comes with names.

## Part 4 — Add the charts and team metrics

**The question:** is the sprint on track, and is delivery steady (Q1, Q2)? Query charts show the shape of the work. Analytics widgets show delivery and flow for **one team** each.

### 4a. Q1, Q2, Q4 · Two query charts

7. Save two flat queries with `Node Name`, `State`, `Story Points`, `Parent` and `Tags` as columns (a chart can group only by fields in its query), then add a **Chart for Work Items** for each:

| Query | Clauses | Chart |
|:--|:--|:--|
| `CC - Digital Features by State` | `Work Item Type` `=` `Feature` · `Area Path` `Under` `HarborPoint\Digital` · `State` `<>` `Removed` | **Pie**, **Group by** `State` |
| `CC - Current sprint stories (Digital)` | `Work Item Type` `=` `User Story` · `Area Path` `Under` `HarborPoint\Digital` · `Iteration Path` `=` `@CurrentIteration` (team `Mobile Banking`) | **Stacked bar**, **Y-axis** `Node Name`, **Group by** `State` |

**You should see** 9 Features (5 Active, 2 New, 2 Closed), and 19 Mobile Banking and 9 Digital Accounts stories this sprint.

### 4b. Q1, Q2 · Five team widgets

8. Add these Analytics widgets. Each arrives set to `HarborPoint Team`, so **set Team first** (select the text, type the team name, press **Enter**), then name that team in the **Title**. The team is `Mobile Banking` unless the title says otherwise.

| Widget | Title | Settings |
|:--|:--|:--|
| **Velocity** | `Velocity · Mobile Banking` | **Backlog** `Stories` · **Sum** of `Story Points` · `6` iterations · tick **Display planned work for iterations** |
| **Velocity** | `Velocity · Digital Accounts` | The same |
| **Sprint Burndown** | `Sprint 14 burndown · Mobile Banking` | `Stories` · **Sum** of `Story Points` · `@CurrentIteration` · tick **Show total scope** |
| **Cumulative Flow Diagram** | `Flow · Mobile Banking` | **Backlog** `Stories` · **Rolling period (days)** `80` (back to the start of Sprint 9) |
| **Cycle Time** | `Cycle time · Mobile Banking` | **Work item type** `User Story` · **Rolling period (days)** `80` |

<figure class="hp-shot" data-shot="lab05-velocity-config" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - Digital Command Center › Edit › Velocity › Configuration</span></div>

![Velocity widget configuration, with the Team field at the top.](../assets/shots/lab05-velocity-config.png){ loading=lazy }

<figcaption markdown>**Team** is the setting that matters most, and the widget never shows it unless you put it in the title.</figcaption>
</figure>

**You should see** Mobile completing 33 → 44 while planning 38 → 62 (the last bar is Sprint 14, still running: read up to Sprint 13); Digital Accounts completing about 25 of 26 every sprint; and 5 points added to Mobile's sprint. Lab 6 reads the CFD and Cycle Time.

Side by side, 44 and 26 invite the comparison [Lab 4](../day-1/lab-04-sprint-delivery-report.md) ruled out, so add to your legend: *Velocity is per team; never compare across teams.*

<div class="quiz quick" markdown>

**A colleague uses Copy to Dashboard on your `Velocity · Mobile Banking` widget and retitles the copy `Velocity · Digital Accounts`. Which team does it show?**

- [x] Mobile Banking, the team it was copied from
- [ ] Digital Accounts, because the title says so
- [ ] HarborPoint Team, the default team

<div class="quiz-why" markdown>
A copy keeps its original **Team** setting; a title is only text someone typed. Hence **Team first, title second**.
</div>

</div>

### 4c. Arrange it

9. In **Edit**, drag widgets into reading order. Header and the four tiles across the top: *is anything on fire?* The at-risk list and the two charts next: *where are the Features?* The team widgets below, as diagnostics.

<figure class="hp-shot" data-shot="lab05-command-center-full" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - Digital Command Center</span></div>

![The finished Command Center: header and tiles on top, Features next, team diagnostics below.](../assets/shots/lab05-command-center-full.png){ loading=lazy }

<figcaption markdown>The tiles read **3 / 18 / 1 / 6**, and every team-scoped widget names its team.</figcaption>
</figure>

!!! checkpoint "Checkpoint"
    - [ ] Both charts and all five team widgets show data, and every team widget names its team in its title

!!! takeaway "Takeaway"
    An Analytics widget reads exactly one team and looks plausible whichever team that is, so set Team first and name the team in the title.

## Part 5 — Cut it down for executives

**The question:** which widgets would Dana decide anything from? You need all thirteen on a bad Tuesday; Dana needs about five.

!!! challenge "Challenge: The executive cut"
    Create `P## - Digital Banking Exec View` with **at most six widgets** from your Command Center, and rewrite its header as a one- or two-sentence bottom line. Write one line for each widget you drop.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Ask of each widget: *does an executive decide anything from this, or does a team?* Use **Copy to Dashboard** on each widget you keep, not **Copy Dashboard**, which duplicates every query into a second folder you'd have to maintain.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    1. **+ New Dashboard**: `P## - Digital Banking Exec View`, **Project Dashboard**, auto-refresh on.
    2. On the Command Center, outside **Edit**, hover each kept widget, **⋯** › **Copy to Dashboard**, search `Exec View`, **OK**. Arrange the copies in **Edit**.
    3. The header: *"Digital Banking, Sprint 14. Mobile Check Deposit 2.0 will miss this sprint; Real-Time Fraud Alerts is at risk for PI 4 (Security dependency). Decision needed: see risks below. Owner P##."*

    | Keep | Dana's question |
    |:--|:--|
    | The header, as a bottom line | "Are we going to make it, and what do you need from me?" |
    | Digital Features at risk (list) | "Which commitments are in trouble?" |
    | Digital Features by State (pie) | "How much is done, in flight, or not started?" |
    | Urgent bugs (tile) | "Is quality under control?" |
    | Blocked work (tile) | "Is anything stuck that I could unstick?" |
    | Orphan stories this sprint (tile) | "Is the effort going to our priorities?" |

    **Drop:** both velocity widgets (they invite cross-team comparison), the burndown (it changes daily), CFD and Cycle Time (interpreting them is your job), current sprint stories (story altitude) and the risk count tile (the list says more).

<figure class="hp-shot" data-shot="lab05-exec-view" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - Digital Banking Exec View</span></div>

![The Exec View: six widgets under a header that states the bottom line and the decision needed.](../assets/shots/lab05-exec-view.png){ loading=lazy }

<figcaption markdown>Six widgets, and the most important one is words: the **bottom line** and the **decision needed**.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Mobile's Cumulative Flow shows finished work piling up in Resolved. How should that reach Dana's Exec View?**

- [ ] Copy the CFD across, so she can see the evidence herself
- [x] As a sentence in the header: what it means, and what you need from her
- [ ] It shouldn't: flow is the team's business, not hers

<div class="quiz-why" markdown>
A manager's dashboard is a cockpit: dense, diagnostic, read daily. An executive's is a windscreen: a few big things, each tied to a decision. Dana can't act on a CFD, but she can act on "testing is our bottleneck, and here's the choice".
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My Exec View has at most six widgets under a bottom line, and I can say why I dropped each of the rest

!!! takeaway "Takeaway"
    An exec view keeps only what leads to an executive decision, and its most important widget is the sentence where you say what the numbers mean.

## Part 6 — Share it and keep it honest

**The question:** can someone else read your page cold, and will it still be true next month?

10. **Check who can edit:** **Overview › Dashboards**, hover your row, **⋮** › **Security**. As creator you hold **Edit**, **Delete** and **Manage Permissions**; everyone can view.
11. **Name the upkeep:** add a line to your header, such as `Reviewed every Monday before stand-up; thresholds agreed with Diego and Grace.` Auto-refresh keeps the numbers fresh; only a person keeps them reviewed.

<div class="quiz quick" markdown>

**Diego sees the urgent-bugs tile turn red and asks, "Who decided ten bugs is an emergency?" What's your best move?**

- [x] Agree the threshold with him and Grace, and add it to the legend
- [ ] Raise the red rule to 20, so the tile shows amber
- [ ] Remove the color rules, so nobody argues about them

<div class="quiz-why" markdown>
**A threshold is a policy**: red at 10 says ten urgent bugs is an emergency. It carries weight only if the people it judges agreed to it and every reader can see it.
</div>

</div>

!!! challenge "Challenge: The 30-second test"
    Open your Command Center cold, start the timer, and answer your five Part 1 questions out loud from the first screen alone. Every answer you hesitate over names a widget to fix, move or retitle.

<div class="timer" data-minutes="1" data-label="30-second test: call time at 0:30"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Unsure what a number means: a **title or legend** problem. Unsure where to look: a **layout** problem. A wrong answer: a **scope** problem.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (reference answers)"
    | Question | Answer today |
    |:--|:--|
    | Q1 Current work | 28 stories across both teams; Mobile has 3 in Resolved and added 5 points mid-sprint |
    | Q2 Delivery | Two Digital Features closed; Digital Accounts steady at 24 to 26 points; Mobile's planned vs completed gap is widening |
    | Q3 Urgent bugs | 18 open P1/P2, all Mobile's |
    | Q4 Feature progress | 5 Active, 2 New, 2 Closed; Mobile Check Deposit 2.0 due now at 61% |
    | Q5 Risk and alignment | 3 Features flagged; 1 blocked story on Fraud Alerts; 6 orphan stories this sprint |

!!! why "A stale dashboard is worse than none"
    With no dashboard, people ask you. A stale one answers them for you, wrongly, in your name. You'll see one in [Lab 11](../day-3/lab-11-dashboard-wrong.md).

!!! checkpoint "Checkpoint"
    - [ ] My header names an owner and a review cadence, and I fixed one thing the 30-second test caught

!!! takeaway "Takeaway"
    A dashboard isn't finished until it has a named owner, its last review on the page, and a reader who can use it cold.

## Knowledge check

<div class="quiz" markdown>

**A Velocity widget on a colleague's project dashboard shows about 140 points a sprint, far more than any single HarborPoint team. What do you check first?**

- [ ] Whether the teams have started inflating their estimates
- [ ] Whether the widget counts bugs
- [x] Which team the widget is configured for, because a program-level team adds up several teams' points
- [ ] Whether auto-refresh is turned on

<div class="quiz-why" markdown>
Team-scoped widgets read one team's area and sprints. Point one at the program team, whose area includes everyone's, and you get a sum of six private scales: accurate and meaningless.
</div>

</div>

<div class="quiz" markdown>

**Dana will look at your Exec View for a minute before a steering meeting. Which widget is the strongest candidate to drop?**

- [ ] The list of Digital Features at risk
- [ ] The Markdown header with the bottom line
- [x] The Sprint 14 burndown for Mobile Banking
- [ ] The blocked-work tile

<div class="quiz-why" markdown>
A sprint burndown is a team's daily steering tool and leads to no executive decision. The header and the risk list carry the decisions; the blocked tile is a direct "can you help?".
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. Could you write down the five questions your most-used dashboard answers? Could its owner?
    2. Which of your real widgets would fail the 30-second test: because of its title, its scope, or its existence?
    3. If you could give your executive sponsor only three widgets, which would they be?

!!! bonus "Extra knots"
    1. **Group by tags.** Chart `CC - Current sprint stories (Digital)` with **Group by** `Tags`, selecting `unplanned`, `tech-debt` and `blocked`. What share of Mobile's sprint did nobody plan?
    2. **Critique the front window.** Apply today's two tests to `HarborPoint Program Overview`. Name one widget to remove and one to add.

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes:

    1. **Write the questions onto the page.** Add a **Markdown** header with the owner, the questions the page answers, a review date and a color legend.
    2. **Check every widget's scope.** Compare each query's and each Analytics widget's **Team** with the scope the page title promises.
    3. **Pair your risk count with its list:** a **Query Tile** with written color rules, and a **Query Results** widget beside it.

## Key takeaways

- **Questions first, widgets second.** Write the questions before you open the widget catalog, and take off any widget that answers none of them.
- **Check the scope, show the list.** A reused query brings its own scope: check it against the page title, and put the list beside every count.
- **Team first, title second.** An Analytics widget reads one team and looks plausible whichever it is, so set Team, then name that team in the title.
- **Executives need decisions.** Keep only what leads to an executive decision, and say in words what the numbers mean.
- **Upkeep is part of the build.** Put the owner, the last review and the color meanings on the page: a stale dashboard is worse than none.
