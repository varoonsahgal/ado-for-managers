---
title: "Azure DevOps Basics"
description: "The words every lab assumes: work items and their types, parent and child links, Area and Iteration Paths, states, and where to look."
---

# Azure DevOps basics

Fifteen minutes on the words every lab uses: what a work item is, how an Epic differs from a Feature, the two paths every item carries, what counts as done, and where to look.

Session 1 opens with a ten-minute version of this page. Already fluent? Try [Check yourself](#check-yourself) at the bottom. If you get all four right, skip ahead to the [environment map](environment.md).

## Everything is a work item

A **work item** is one record of work: an Epic, a Feature, a story or a bug. Backlogs, boards, queries, charts and dashboards are all views of these same records. When a view looks wrong, open the work item.

<figure class="hp-shot" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Work item form › Feature › Mobile Check Deposit 2.0</span></div>

![The work item form for the Feature Mobile Check Deposit 2.0: its title and owner at the top, then State, Area and Iteration, then planning fields such as Priority, Risk and Target Date, and its parent Epic under Related Work.](../assets/shots/lab01-f2-work-item-form.png){ loading=lazy }

<figcaption markdown>One Feature's form. Every work item has the same parts: who, what state, which team, when, and how it links to other work.</figcaption>
</figure>

| On the form | What it tells you |
|:--|:--|
| **Type and ID** | `Feature 1365`. The type decides which fields and states the item has |
| **Title** and **Assigned To** | What it is, and the one person accountable for it |
| **State** | Where it is in its life: New, Active, Resolved or Closed |
| **Area** and **Iteration** | Which team owns it, and when it's planned |
| **Fields** and **Tags** | Facts you can query: Priority, Risk, Business Value, Target Date, and labels such as `at-risk` |
| **Related Work** | Its parent and its children |
| **History** (the clock icon) | Every change ever made: who, what and when |

## Five types, and the difference is size

HarborPoint uses the **Agile** process, which has five work item types. They nest inside each other, largest first.

| Type | What it is | Typical size | HarborPoint example |
|:--|:--|:--|:--|
| **Epic** | A strategic outcome | Months, several teams | `Digital Banking Modernization` |
| **Feature** | A capability members or the business would notice | Weeks. One team owns it, and it lands within a PI | `Mobile Check Deposit 2.0` |
| **User Story** | One slice of a Feature, from the user's side | Days. Fits in one sprint | `Deposit limit check before submission` |
| **Bug** | Something that doesn't work as it should | Usually days | `Check deposit fails for images larger than 5 MB` |
| **Task** | One step of a story: build, test, review | Hours | Not used at HarborPoint, or in this course |

!!! insight "A quick test: who notices when it's done?"
    An **Epic**: the Executive Committee. A **Feature**: members, or a business owner. A **story**: the Product Owner at the sprint review. A **Task**: only the person who did it.

??? note "PBI or Issue? Other processes, other names"
    The Scrum process calls the story level a **Product Backlog Item**, and the Basic process calls it an **Issue**. The shape is the same. HarborPoint's bugs sit on the Stories backlog next to the stories, and are normally not estimated.

## Parent and child: how work adds up

Work items connect with **links**. The one that matters most is **Parent/Child**: an Epic is the parent of its Features, and a Feature is the parent of its stories and bugs.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Strategy reaches the teams through Parent/Child links</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#12355b" markdown="span">:material-layers-triple-outline: **Epic** <small>Fraud Detection &amp; Security</small></div>
<div class="hp-arrow"></div>
<div class="hp-node hp-node--key" style="--c:#0f8b8d" markdown="span">:material-flag-outline: **Feature** <small>Real-Time Fraud Alerts</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#2e8b57" markdown="span">:material-checkbox-marked-circle-outline: **Stories and bugs** <small>the work that delivers it</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">Progress climbs these links: a Feature's progress bar adds up its children, and an Epic's adds up its Features. **You live at the Feature level.**</p>
</div>

Links are what make the numbers add up. A story with no parent still gets done, but it moves no Feature and serves no priority. Lab 2 shows how much of a sprint that can be.

Two other link types appear later in the course: **Predecessor/Successor** ("this must finish before that", the dependencies you'll trace on Day 2) and **Related** (context only). Every link exists only because someone added it on an item's **Links** tab; plans and queries just show what's there.

## Two addresses: Area Path and Iteration Path

Every work item carries two paths. The **Area Path** says **who** owns it. The **Iteration Path** says **when** it's planned.

=== "Area Path: who"

    ```text
    HarborPoint
    ├── Digital
    │   ├── Mobile Banking
    │   └── Digital Accounts
    ├── Security
    ├── Core Platform
    ├── Branch Experience
    └── Member Support
    ```

    The area decides which team's backlog an item shows up on. Owning isn't building: a Feature's area is its owning team, but its stories can sit in other teams' areas.

=== "Iteration Path: when"

    ```text
    HarborPoint
    ├── PI 3   Sprint 9 · 10 · 11 · 12      last PI
    ├── PI 4   Sprint 13 · 14 · 15 · 16     current PI  ◀ Sprint 14 is now
    └── PI 5   Sprint 17 · 18 · 19 · 20     next PI
    ```

    Sprints last two weeks, and four sprints make a **Program Increment (PI)**. Stories go in a sprint; HarborPoint's Features sit on the PI that contains their target sprint.

A **team** ties the two together: it's the areas a team owns plus the sprints it follows. Almost every view in Boards shows one team at a time, picked in the team selector.

!!! reef "Reef ahead: the wrong team"
    "My Feature is missing" almost always means the wrong team, or the wrong backlog level. Check both before you conclude the work isn't there.

## States: what counts as done

Stories, bugs, Features and Epics all move through the same four states.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Only Closed counts as done</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#5a6b7d" markdown="span">**New** <small>not started</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#0f8b8d" markdown="span">**Active** <small>someone is working on it</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#c8962e" markdown="span">**Resolved** <small>built, waiting for test or sign-off</small></div>
<div class="hp-arrow"></div>
<div class="hp-node hp-node--key" style="--c:#2e8b57" markdown="span">**Closed** <small>done</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">Stories, Features and Epics have a fifth state, **Removed**: cancelled, and out of every count.</p>
</div>

A parent doesn't change state by itself: a Feature stays **New** until someone sets it Active, whatever its stories are doing. Progress bars, Velocity and burndowns credit **only Closed** work. A story waiting in Resolved feels finished to the team, and counts as unfinished on every chart. Board columns can have their own names, such as "Ready for QA", but each column maps to one of these states, and the charts read the state.

## Where to look

The same work items, six views, each in the menu on the left. **Boards** names both a section of that menu and one page inside it, so **Boards › Queries** means the Boards section, then Queries. If the menu shows only icons, hover the green Boards icon.

| View | Where | Use it to see |
|:--|:--|:--|
| **Backlog** | **Boards › Backlogs** | A ranked list, where the order is the plan. Pick a level: Epics, Features or Stories |
| **Board** | **Boards › Boards** | The same items as cards in columns, showing where work is waiting |
| **Sprint** | **Boards › Sprints** | One team's current two weeks: what it planned, and how it's going |
| **Query** | **Boards › Queries** | Any question across any teams. Saved queries feed charts and dashboards |
| **Dashboard** | **Overview › Dashboards** | Tiles built from queries and team reports: the view at a glance |
| **Delivery Plan** | **Boards › Delivery Plans** | Many teams' Features on one calendar, with their dependencies |

Two selectors at the top of most Boards pages decide what you see: the **team** (top left) and the **backlog level** (top right).

## The numbers you'll hear all week

Story Points
:   A team's estimate of a story's size, compared with its other stories, usually on a scale like 1, 2, 3, 5, 8, 13.

Velocity
:   The Story Points (or items) a team Closed per sprint. Teams use it to plan the next sprint.

Capacity
:   What a team can actually take on in a sprint, after holidays and time off.

Rollup
:   A parent's progress, added up from its children's Closed work. A Feature at 61% has 61% of its child Story Points Closed.

!!! insight "Lighthouse insight"
    Every number in Azure DevOps is built from fields people fill in: estimates, states and links. When those are wrong, so is the number. Keep asking *how is this number made?* and you'll rarely be fooled.

## Check yourself

<div class="quiz quick" markdown>

**"Members can open a checking account online, start to finish." Which work item type is that?**

- [ ] Epic
- [x] Feature
- [ ] User Story
- [ ] Task

<div class="quiz-why" markdown>
Members would notice it, one team can own it, and it fits inside a PI. It's HarborPoint's `Online Account Opening` Feature. Its stories are the slices, such as one screen of the application.
</div>

</div>

<div class="quiz quick" markdown>

**Which field tells you which team owns a work item?**

- [ ] Assigned To
- [ ] Iteration Path
- [x] Area Path
- [ ] Tags

<div class="quiz-why" markdown>
The **Area Path** is the owning team. **Assigned To** is one person, and the **Iteration Path** is *when*, not *who*.
</div>

</div>

<div class="quiz quick" markdown>

**A story is Resolved: built, and waiting for the tester. Does its Feature's progress bar count it as done?**

- [ ] Yes, Resolved means finished
- [x] No, only Closed counts
- [ ] Only if it has Story Points

<div class="quiz-why" markdown>
Progress bars, Velocity and burndowns credit only **Closed** work. Resolved work shows as unfinished, however finished it feels to the team.
</div>

</div>

<div class="quiz quick" markdown>

**`Adaptive Multi-Factor Authentication` isn't on the `Digital Portfolio` team's Features backlog. What's the most likely reason?**

- [ ] It was deleted
- [x] It's owned by Security, an area outside the Digital Portfolio team
- [ ] Features only appear on the Epics backlog
- [ ] Its stories haven't started yet

<div class="quiz-why" markdown>
A team only sees the areas it covers. `Digital Portfolio` covers the two Digital teams, and this Feature's Area Path is `HarborPoint\Security`. Switch to `HarborPoint Team` to see the whole program.
</div>

</div>

!!! takeaway "Takeaway"
    Every view is a lens on the same work items. Before you trust what you see, check the team, the level and the state.

!!! tip "Where next"
    The [environment map](environment.md) shows how HarborPoint is set up: every team, field, tag and shared query. Keep the [Glossary](../resources/glossary.md) open for any word you don't recognize. Then head to [Day 1](../day-1/index.md).
