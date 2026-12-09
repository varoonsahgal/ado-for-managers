---
title: "Why Is the Dashboard Wrong?"
lab: 11
day: 3
module: "Module 11 · Management Best Practices and Reporting Governance"
duration: 60
class_minutes: 10
class_parts: [1, 2]
class_note: "Parts 1 and 2 as your instructor's demo: follow along on the page"
sea_state: rough
role: "Acting Program Manager, METP"
summary: "Member Support's dashboard says the team has collapsed. It hasn't. Find every data and query defect, fix them in your sandbox, and stop it happening again."
one_thing: "When a team's numbers fall off a cliff, suspect the record before the team. A chart can be computed perfectly from data that is wrong."
next_title: "Lab 12 · Capstone: The HarborPoint Management Challenge"
next_url: "day-3/lab-12-capstone/"
next_hook: "Ruth's handover note names six things that keep her up at night, and the Executive Committee meets in an hour. Nobody will tell you which tools to use, and halfway through, the facts will change."
---

!!! briefing "Mission briefing"
    The **Member Support - Delivery Health** dashboard has been circulating with the program pack. Its velocity chart reads 18, 17, 19, then 13, then 8, and it shows zero open P1 bugs. It says Member Support fell off a cliff in two sprints, and some people already believe it.

    Somewhere between what the team did and what the dashboard shows, the record broke. Find where, prove it, and stop it happening again, without touching Member Support's real items.

    **Done looks like:** a defect ledger (Part 1), a reconciled velocity (Part 2), and the practices that would have prevented it all (Part 3). Extra knots repair a copy in your sandbox.

<div class="msg" data-initials="CD" data-tone="coral" markdown>
<p class="msg-head"><strong>Carmen Diaz</strong><span>Director, Member Support · 7:36 AM</span></p>

Your dashboard says we've collapsed. My team has never worked harder. We've been an engineer short since Kyle left in Sprint 12, and we still ship every sprint. I've had two calls this week asking whether Member Support needs "intervention". Either the dashboard is wrong or I am.
</div>

<div class="msg" data-initials="LF" data-tone="gold" markdown>
<p class="msg-head"><strong>Leo Fischer</strong><span>PMO Reporting Analyst · 7:52 AM</span></p>

That's my dashboard, sorry. I set it up for the Sprint 13 review and I've been on four other reports since. The queries are in `Shared Queries/PMO Reporting`: open them, but Save As into your own folder if you change anything. Be gentle with me.
</div>

## What you'll walk away with

- Trace every dashboard tile to the data, query, widget or permission behind it
- Tell a **delivery** problem from a **data** problem with arithmetic Azure DevOps already holds
- Choose governance levers by cost and reach, without turning hygiene into surveillance

## Before you set sail

- **Read-only today:** everything that belongs to Member Support: its dashboard, Leo's queries, and its backlog, items and **Velocity** report. Every defect there is a two-click fix. Leave them: an outsider fixing a team's record without the team is how working agreements die.
- **Time-box:** 10 minutes in class, all of it your instructor's demo of Parts 1 and 2. On your own, Parts 1 to 3 take about 30 minutes; Parts 4 to 6 are Extra knots.

## Part 1 — Read the dashboard like a detective

**The question:** what is this dashboard claiming, and where does each claim break?

!!! speedrun "Speed run · 4 minutes"
    Open **Overview › Dashboards** › **Member Support - Delivery Health**. Don't open anything behind it yet. Write down, in plain words, the **five claims** an executive skimming it would take away.

<div class="timer" data-minutes="4" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    Roughly: (1) velocity has collapsed from about 18 to 8; (2) the team completed little in the "current" sprint; (3) open work keeps growing; (4) quality is fine, with zero open P1 bugs; (5) omnichannel progress is modest. **Most of it is false.**

<figure class="hp-shot" data-shot="lab11-ms-dashboard" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › Member Support - Delivery Health (team dashboard)</span></div>

![Leo's page, as Carmen sees it. Velocity collapsing to 13 and 8, a green 0 P1 bugs, and a "current sprint" burndown whose dates end before today: last sprint. Every number here is real. Most of them are wrong.](../assets/shots/lab11-ms-dashboard.png){ loading=lazy }

<figcaption markdown>Velocity collapsing to **13** and **8**, a green **0** P1 bugs, and a "current sprint" burndown whose dates end **before today**: last sprint. Every number is real. Most are wrong. Shown from its author's account, so one tile may look different on yours: a clue.</figcaption>
</figure>

!!! why "A green zero gets nobody looking"
    A velocity cliff had people calling Carmen within days. Zero open P1 bugs has nobody checking, so if it's wrong, it stays wrong. Test the reassuring numbers as hard as the alarming ones.

!!! predict "Make a call"
    Leo's dashboard has **twelve** planted defects. How many live in the **data** (the items), rather than in his queries, widgets and permissions? And how many points did Member Support **truly finish in Sprint 13**? The chart shows 8.

!!! challenge "Challenge: The defect hunt"
    Find **at least 8 of the 12** defects without changing anything of Member Support's. Running a query never changes data, so build read-only queries in **My Queries** freely. Log each in a **defect ledger**:

    | # | Defect | Type | Evidence (item, query clause or widget setting) | Effect on the dashboard |
    |:-:|---|---|---|---|

    The **type** (data, query, widget or permission) says who fixes it: data defects belong to Carmen's team, the rest to Leo.

??? pilot "Harbor Pilot · Hint 1: Take a bearing (the detective's kit)"
    Flat queries with `Area Path` `Under` `HarborPoint\Member Support`, plus columns **Iteration Path**, **Story Points**, **Tags**, **Assigned To** and **Changed Date**:

    | Looking for | Clauses to add |
    |---|---|
    | Done but not closed | `Work Item Type` `=` `User Story`, `State` `=` `Resolved` |
    | Missing estimates | `Work Item Type` `=` `User Story`, `Story Points` `=` *(blank)*, `State` `<>` `Removed` |
    | A departed owner | `Assigned To` `Contains` `Kyle Morgan` |
    | Zombies (Active, untouched for two weeks) | `Work Item Type` `=` `User Story`, `State` `=` `Active`, `Changed Date` `<` `@Today - 14` |
    | Misfiled work (**drop the area clause**) | `Area Path` `=` `HarborPoint` |
    | Tag drift | `Tags` `Contains` `omnichannel`, then `omni-channel`, then `omnichanel` |
    | Duplicates | sort by **Title** |

    Then check Feature states against their rollup, open each `PMO Reporting` query's **Editor**, read the burndown's date range, and notice which tile won't load for you.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | # | Defect | Type | Evidence | Effect |
    |:-:|---|---|---|---|
    | 1 | **Done but left in Resolved** | Data | 6 stories: 2 from Sprint 12 (5 points), 3 from Sprint 13 (8 points), 1 in Sprint 14 | Velocity credits only Closed work |
    | 2 | **Missing Story Points** | Data | `Request category taxonomy cleanup`, Closed in Sprint 13, no points (should be 3), plus 3 New stories | Velocity undercounts by 3 |
    | 3 | **Departed owner** | Data | 4 items assigned to **Kyle Morgan**, who left in Sprint 12 | Work looks staffed. Nobody is doing it |
    | 4 | **Zombies in a past sprint** | Data | 3 stories still **Active** in **Sprint 12** | Hidden from the board, counted as open |
    | 5 | **Wrong area** | Data | 2 **Priority 1** bugs at the root area `HarborPoint` | **Open P1 bugs** shows **0** |
    | 6 | **Tag drift** | Data | `omnichannel` on 6 stories, `omni-channel` on 3, `omnichanel` on 2 | The omnichannel tile counts 6 of 11 |
    | 7 | **Feature states** | Data | **Secure Messaging & Chat** is New with Closed children; **Agent Knowledge Base** is Active at 100% | Finished work looks in flight |
    | 8 | **Duplicate** | Data | `Service request status tracker` twice | Scope double-counted |
    | 9 | **Hard-coded sprint** | Query | Two queries use `Iteration Path` `=` `...\Sprint 13` | "Current" is last sprint |
    | 10 | **"Open" means `<> Closed`** | Query | `MS - Open work` | Counts 4 Removed stories, plus 6 done ones left in Resolved (#1): **10** too many |
    | 11 | **Burndown on the wrong sprint** | Widget | Set to Sprint 13, not `@CurrentIteration` | A finished sprint, presented as now |
    | 12 | **Private query on a shared dashboard** | Permission | A tile bound to its author's **My Queries** | Everyone but Leo sees an error |

    `MS - Open P1 bugs` is a correct query; its zero comes from misfiled data, which is why #5 is a data defect. Renumber your ledger to match this table.

    <!-- VERIFY (needs a second account): the exact error a participant sees on the "Waiting for sign-off" tile, which is bound to the instructor's My Queries. It renders normally for the account that ran the provisioner. -->

<figure class="hp-shot" data-shot="lab11-leo-query-editor" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › Shared Queries › PMO Reporting › MS - Current sprint work › Editor</span></div>

![Hard-coded, in plain sight: the "current sprint" is typed in as Sprint 13. It was right for two weeks and has been quietly wrong ever since. The results hold two more defects: a Closed story with no points, and two spellings of one tag.](../assets/shots/lab11-leo-query-editor.png){ loading=lazy }

<figcaption markdown>The "current sprint" typed in as **Sprint 13**: right for two weeks, quietly wrong ever since.</figcaption>
</figure>

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Twelve defects, four hiding places</b></p>
<div class="hp-flow hp-flow--cards" markdown>
<div class="hp-node hp-node--key" style="--c:#d64545" markdown="span">:material-database-alert-outline: **Data** <em class="hp-big">8</em> <small>states, points, owners, sprints, areas, tags</small></div>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-filter-outline: **Queries** <em class="hp-big">2</em> <small>a typed-in sprint, a wrong "open"</small></div>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-widgets-outline: **Widget** <em class="hp-big">1</em> <small>a burndown stuck on Sprint 13</small></div>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-account-lock-outline: **Permission** <em class="hp-big">1</em> <small>a private query on a shared tile</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">Eight of the twelve live in the items themselves, not in Leo's queries.</p>
</div>

<div class="quiz quick" markdown>

**Leo fixes the four defects in his queries, widget and permissions tonight. What will Member Support's velocity chart show tomorrow?**

- [ ] 18 and 19, now that no sprint is typed in by hand
- [x] Still 13 and 8, because the lost points sit in the items
- [ ] An error, until his private query moves to a shared folder

<div class="quiz-why" markdown>
Velocity reads the items, not Leo's queries. The missing points sit in stories left in Resolved and a Closed story with no estimate, and only Carmen's team can fix those.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My ledger has at least 8 defects, each with evidence and a type, and I changed nothing of Member Support's

!!! takeaway "Takeaway"
    Before you believe a tile, open what's behind it: the data, query, widget and permissions break far more often than the chart.

## Part 2 — Rebuild the true numbers

**The question:** did Member Support's delivery collapse, or did its record? Carmen asked a yes-or-no question. Answer it with arithmetic.

!!! challenge "Challenge: Reconcile 13 and 8"
    Open Member Support's **Velocity** report (**Backlogs** › **Analytics**, **Sum of Story Points**). Explain, point by point, how a team that truly finished **18** points in Sprint 12 and **19** in Sprint 13 shows **13** and **8**. What happened to **Planned**?

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    Velocity credits one thing: points on stories that reached **Closed** within the sprint.

    | Sprint | Truly done | Left in Resolved | Closed with no points | Velocity shows |
    |---|:-:|:-:|:-:|:-:|
    | 12 | 18 | −5 (2 stories) | | **13** |
    | 13 | 19 | −8 (3 stories) | −3 (taxonomy cleanup) | **8** |

    **Planned** barely moved (20, then 18). The team didn't plan less or finish less; the **recording** of completion fell.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>The chart is right, the record is wrong</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2e8b57" markdown="span">:material-checkbox-marked-circle-outline: **Truly done** <em class="hp-big">19</em> <small>points finished in Sprint 13</small></div>
<div class="hp-op">−</div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-tray-full: **Left in Resolved** <em class="hp-big">8</em> <small>3 stories nobody closed</small></div>
<div class="hp-op">−</div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-file-question-outline: **No estimate** <em class="hp-big">3</em> <small>Closed, but Story Points blank</small></div>
<div class="hp-op">=</div>
<div class="hp-node hp-node--key" style="--c:#d64545" markdown="span">:material-chart-bar: **Velocity shows** <em class="hp-big">8</em> <small>the bar on Leo's dashboard</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">Sprint 12 works the same way: 18 points, minus 5 left in Resolved, shows as 13.</p>
</div>

<figure class="hp-shot" data-shot="lab11-velocity-ms" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Member Support › Analytics › Velocity (Sum of Story Points)</span></div>

![Read the blue: the Incomplete segments in Sprints 12 and 13 are finished stories left in Resolved, plus zombies in ended sprints. The collapse to 13 and 8 is a recording problem.](../assets/shots/lab11-velocity-ms.png){ loading=lazy }

<figcaption markdown>Read the blue: the **Incomplete** segments are finished stories left in Resolved, plus zombies in ended sprints.</figcaption>
</figure>

<div class="quiz quick" markdown>

**You call Carmen back. What's your opening line?**

- [x] "Your delivery held at 18 to 19 points; the record of 'done' broke, and here's where."
- [ ] "Your velocity fell by half in two sprints. What happened?"
- [ ] "The dashboard is wrong, so you can ignore it."

<div class="quiz-why" markdown>
The team kept finishing 18 to 19 points, one engineer down; what fell apart was **closing** work and **keeping records**. Open with "your delivery collapsed" and you lose her trust. Say the dashboard is simply wrong and you skip the part her team has to fix.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I can show, point by point, how 18 became 13 and 19 became 8

!!! takeaway "Takeaway"
    When velocity falls off a cliff while Planned holds steady, suspect the record of "done" before you suspect the team.

## Part 3 — Make it stop happening

**The question:** which practices would have stopped all twelve defects, and which are worth what they cost? A dashboard is a contract: the team keeps states, estimates, owners, sprints and areas true, and the report reads them faithfully. Break either side and the chart stays crisp, confident and wrong.

Each lever below reaches more people than the one above it, and is harder to undo. Start at the top.

| Lever | Prevents | Who sets it up | Watch out for |
|---|---|---|---|
| **Working agreement and Definition of Done** ("done means Closed; estimate before Active") | #1, #2, #7 | The team | It already exists in the wiki; Member Support hasn't adopted it |
| **Closing every sprint properly** (move unfinished work on; resolve duplicates) | #4, #8 | The team | Easy to skip on the last day |
| **Off-boarding checklist** (reassign open work before someone's last day) | #3 | The line manager | Nobody owns it until someone writes it down |
| **Dashboard ownership**: shared queries, macros not typed sprints, "open" and "done" defined on the page, a tag vocabulary | #6, #9 to #12 | The dashboard owner | An unowned dashboard decays one sprint at a time |
| **Inherited process rule**, for example *Story Points required on Active* | #2 | Project Collection Administrators | Lands on **every project** on that process at once, and can't target Area or Iteration Path |

<!-- VERIFY (needs an inherited process; the training org has none, and creating one is an org-wide change): the exact dropdown labels in User Story › Rules › New rule. Microsoft's rule reference confirms the actions "Make required" / "Make read-only", that Area Path can't be selected, and that customizations reflect automatically in every project on the process. -->

!!! deliverable "Deliverable"
    `/Training/P##/Dashboard Remediation`:

    1. **Your defect ledger** and **the reconciliation** (18 → 13, 19 → 8) in two lines
    2. **Practices that would have prevented this**, each with the defects it prevents, its owner and its cost
    3. **A 15-minute weekly routine**: what's looked at, by whom, and what happens to each finding
    4. **A five-sentence note to Carmen and Leo**: the bottom line, what broke, what you recommend, and what you need from each of them

??? pilot "Harbor Pilot · Bring it into port (model routine and note)"
    **The 15-minute Monday routine:** the team lead and PO open a health dashboard. Minutes 0 to 5: the watchlist, queries whose healthy answer is zero (Part 6); anything above zero is fixed on the spot or gets a named owner. Minutes 5 to 10: Feature states against their rollup. Minutes 10 to 15: one dashboard check, rotating between queries, widgets and permissions. Findings go into the team's backlog, not a status report.

    **Keep it team-level.** Rank people on a watchlist and they'll game the record: close early, split stories, leave out work that's hard to estimate (Goodhart's law, from [Lab 6](../day-2/lab-06-which-team-needs-help.md)).

    > **Note.** Member Support's delivery didn't collapse: it held at 18 to 19 points a sprint, and the dashboard shows 13 and 8 because finished work wasn't closed and one story lost its estimate. Eight of twelve defects are in the record and four are in the dashboard. Carmen, I recommend your team adopts the Definition of Done the wiki already has, starting with closing the six Resolved stories. Leo, please swap the typed-in sprints for `@CurrentIteration`, define "open" as not Closed or Removed, and move the private tile's query into a shared folder. I'll check the velocity chart with both of you next Monday.

<div class="quiz quick" markdown>

**A second team starts leaving finished stories in Resolved, just like Member Support. Which lever do you reach for first?**

- [ ] An inherited process rule, so every project is covered
- [ ] A weekly ranking of who has the most items in Resolved
- [x] "Done means Closed" in the team's working agreement

<div class="quiz-why" markdown>
Start at the top of the table: a working agreement is cheap, local and owned by the team. A process rule lands on every project at once, and a per-person ranking gets gamed.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My page has the ledger, the reconciliation, my practices with owners and costs, and a note to Carmen and Leo

!!! takeaway "Takeaway"
    Pick the cheapest lever that works: team agreements before process rules, and team-level counts, never per-person scores.

## Part 4 — Repair the record in your sandbox

**The question:** you've proven the record is wrong. Can you make it true? Your sandbox holds a miniature of Member Support's mess, `P## - Omnichannel Service Requests (sandbox)`, with defects 1 to 8 planted in it.

Two things to know first. Two of your sandbox bugs were filed in the shared parent area `HarborPoint\Training`: touch only the ones with **your** prefix. And queries on `HarborPoint\Training\P##` also pick up your Lab 1, Lab 9 and Lab 10 stories: add the **Parent** column to tell them apart.

1. **Record "before" numbers.** Run each query in `Shared Queries/Training/P##/Lab 11 - Inherited queries/`. Expect `Current sprint work` **6** and `Completed this sprint` **4** (two of each are Lab 1's), `Open P1 bugs` **0**, `Open work` **14** Lab 11 rows, `Omnichannel stories` **3**.
2. **Open the full set** with a scratch flat query: `Area Path` `Under` `HarborPoint\Training\P##`, **Or** a grouped (`Area Path` `=` `HarborPoint\Training` **And** `Title` `Contains` `P##`).

!!! challenge "Challenge: Repair the record"
    Fix all eight data defects in your sandbox. Each fix that changes an owner, a sprint or a state gets a one-line **Discussion** comment saying why: that comment stops someone undoing it next week.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Before you click, decide the **true** state of the world: is it done, who owns it, when will it happen, where does it belong? Multi-select rows and use **Edit** to change several at once, then **Save items**.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | # | Sandbox item(s) | Fix |
    |:-:|---|---|
    | 1 | `Request intake form`, `Request status page` (Resolved, Sprint 13) | **State** `Closed`: *"Finished in Sprint 13; closing so it counts as done."* |
    | 2 | `Category taxonomy cleanup` (Closed, no points), `Member notifications` (New) | **Story Points** `3` on the first; estimate the second |
    | 3 | `Escalation rules`, `Presence indicator` (Kyle Morgan) | Clear **Assigned To**: *"Kyle left in Sprint 12. Needs an owner decision from the PO."* |
    | 4 | The same two plus `Attachment scanning` (Active, Sprint 12) | **Iteration Path** `HarborPoint`, **State** `New` |
    | 5 | `Chat disconnects after 60 seconds`, `Request emails sent twice` | **Area Path** `HarborPoint\Training\P##`. Only yours |
    | 6 | `Request status page` (`omni-channel`), `Secure file upload` (`omnichanel`) | Replace with `omnichannel` |
    | 7 | The sandbox Feature (New) | **State** `Active`: it has Closed and Active children |
    | 8 | `Routing rules engine`, twice | On the **New** one, link **Duplicate Of** the Active one, then **State** `Removed` |

    Read **Duplicate Of** from the item you're standing on: this item is a duplicate of the one that survives.

<div class="quiz quick" markdown>

**Unassigning Kyle Morgan's two Active stories makes the team look less staffed on every report. Why do it anyway?**

- [ ] So the stories drop off the board until someone has time
- [x] Because a false owner hides that nobody is doing the work
- [ ] Because only assigned items count toward velocity

<div class="quiz-why" markdown>
Each fix restores the truth, not a better-looking number. With Kyle's name on them, the work looks covered; blank, someone has to decide who owns it, which is the point.
</div>

</div>

!!! takeaway "Takeaway"
    Fix data at its source with a comment that says why, and leave another team's record for that team to fix.

## Part 5 — Fix the queries and prove it

**The question:** the data is true now. Would Leo's queries still tell the truth next sprint?

!!! challenge "Challenge: Honest queries"
    Rewrite the inherited queries so they'd survive next sprint and the next reorganization, using **Save as** into `Shared Queries/Training/P##/` with the prefix `Fixed - `. Add `Fixed - Completed last sprint`. Then switch its macro's team to **P## Sandbox**, run it, and explain what happens.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Two defects are about **time** (use `@CurrentIteration` and `@CurrentIteration - 1`, with team `Member Support` in the box underneath), one about **meaning** (`State` `Not In` `Closed,Removed`), one about **vocabulary** (a grouped **Or** across the three tag spellings). One query was never wrong.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    All flat, keeping `Area Path` `Under` `HarborPoint\Training\P##`. Counts include Lab 1's stories: four in Sprint 14, two in Sprint 13.

    | Saved as | Change | Expected, after Part 4 |
    |---|---|---|
    | `Fixed - Current sprint work` | `@CurrentIteration` (team Member Support), `State` `<>` `Removed` | **8** stories |
    | `Fixed - Completed this sprint` | The same, plus `State` `=` `Closed` | **4**, or **3** if Lab 1's Resolved story is still open |
    | `Fixed - Completed last sprint` | `@CurrentIteration - 1`, plus `State` `=` `Closed` | **6** stories, **17** points (was 4 and 9) |
    | `Fixed - Open P1 bugs` | None: the data was wrong, not the query | **2** |
    | `Fixed - Open work` | `State` `Not In` `Closed,Removed`; `Work Item Type` `In` `User Story,Bug` | **10** Lab 11 rows |
    | `Fixed - Omnichannel stories` | `State` `<>` `Removed`, plus a grouped **Or** of the three tag spellings | **5** |

    **Why the sandbox team fails on `- 1`:** it means "the sprint before the current one *in this team's sprint list*", and your sandbox team's list starts at Sprint 14. Azure DevOps refuses with *VS403721*. A macro is only as good as the team behind it, and **Save as** keeps the old team, so check the team box every time.

    **Validate it** on a project dashboard `P## - Sandbox Health`: a Markdown header with your definitions and before-and-after table, a Query Tile per `Fixed - ` query (P1 bugs red at 1 or more), and a Sprint Burndown on `@CurrentIteration`.

<figure class="hp-shot" data-shot="lab11-sandbox-health" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - Sandbox Health</span></div>

![Before and after, in a reference sandbox without Lab 1's stories: Open P1 bugs turns red at 2, Completed last sprint says 4 (13 points), and the burndown is on Sprint 14. Open work reads 36 because it also counts Lab 9 and Lab 10 stories.](../assets/shots/lab11-sandbox-health.png){ loading=lazy }

<figcaption markdown>**Open P1 bugs** turns red at 2. This reference sandbox had no Lab 1 stories, so yours reads higher: **Completed last sprint** says 6 (17 points), not 4, and **Open work** also counts your other labs' stories.</figcaption>
</figure>

<div class="quiz quick" markdown>

**The fastest way to make "Open P1 bugs" show 2 is to widen it to `Area Path Under HarborPoint\Training`. Why not?**

- [x] It compensates for bad data, and pulls in everyone else's bugs
- [ ] Widened queries can't be shown on a Query Tile
- [ ] It would show 2 today, which is still wrong

<div class="quiz-why" markdown>
Across 30 sandboxes it returns up to 60 bugs; on the real dashboard, `Under HarborPoint` pulls in every team's. A query that compensates for bad data goes wrong in a new way each time the data changes. Fix the data, and catch misfiling with a watchlist.
</div>

</div>

!!! takeaway "Takeaway"
    An honest query uses macros for time, explicit state lists for meaning and one vocabulary for tags, and it never compensates for bad data.

## Part 6 — Build a watchlist

**The question:** how will you know next month that the record has drifted again? A watchlist is a handful of queries whose healthy answer is **zero**.

!!! challenge "Challenge: Queries that should say zero"
    In `Shared Queries/Training/P##/Watchlist`, build **at least three** against Member Support's real area (queries are read-only) and record each count: active work untouched for 14 days; stories in Resolved for more than 5 days; unestimated stories; Active work in one of the last three sprints; open work assigned to someone who has left; anything at the project's root area.

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    All flat, with `Area Path` `Under` `HarborPoint\Member Support` except the last.

    | Name | Clauses | Today |
    |---|---|:-:|
    | `Stale active work` | `Work Item Type` `In` `User Story,Bug`; `State` `=` `Active`; `Changed Date` `<` `@Today - 14` | **3** |
    | `Resolved but not closed` | `Work Item Type` `=` `User Story`; `State` `=` `Resolved`; `Resolved Date` `<` `@Today - 5` | **6** |
    | `Unestimated stories` | `Work Item Type` `=` `User Story`; `Story Points` `=` *(blank)*; `State` `<>` `Removed` | **4** |
    | `Active in a past sprint` | `State` `=` `Active`; grouped **Or**: `@CurrentIteration - 1`, `- 2`, `- 3`, team Member Support | **3** |
    | `Assigned to a leaver` | `Assigned To` `Contains` `Kyle Morgan`; `State` `Not In` `Closed,Removed` | **4** |
    | `Root-area work` | `Area Path` `=` `HarborPoint` | **2** |

    Lab 2's stale-work query used 7 days to catch drift inside a sprint; a watchlist hunts zombies a whole sprint old, so 14 keeps it quiet until something is truly abandoned. `Root-area work` covers every team at once: put it on the program dashboard.

<figure class="hp-shot" data-shot="lab11-watchlist" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › Shared Queries › Training › P## › Watchlist › Active in a past sprint</span></div>

![Three grouped Or clauses, @CurrentIteration - 1, - 2 and - 3, each pinned to team Member Support in the box underneath. The healthy answer is zero. Today it's 3: two of them still carry Kyle Morgan's name.](../assets/shots/lab11-watchlist.png){ loading=lazy }

<figcaption markdown>Three grouped **Or** clauses, each pinned to team **Member Support**. The healthy answer is zero; today it's **3**.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Which of the six watchlist queries is the weakest, and why?**

- [ ] `Root-area work`: it can't be scoped to one team
- [ ] `Stale active work`: 14 days is too long to wait
- [x] `Assigned to a leaver`: a query can't know who has left

<div class="quiz-why" markdown>
You have to type each leaver's name in, so it only finds the people you already knew about. The durable fix is a process step, *reassign open work before the last day*, with the query as a monthly backstop.
</div>

</div>

!!! takeaway "Takeaway"
    A few team-level queries whose healthy answer is zero, looked at weekly, catch bad data before it reaches an executive.

## Knowledge check

<div class="quiz" markdown>

**A team's velocity drops from 19 to 8 in one sprint, and its Planned line is flat. What do you check first?**

- [ ] Whether the team needs extra capacity
- [ ] Whether the Velocity widget is set to the right team
- [x] Whether finished work actually reached Closed, with Story Points, in that sprint
- [ ] Whether the team has been inflating its estimates

<div class="quiz-why" markdown>
Velocity sums points on Closed items only. A sudden drop with flat planning is usually a recording problem: work left in Resolved, points left blank, items parked in old sprints.
</div>

</div>

<div class="quiz" markdown>

**Which of today's defects could an inherited process rule actually prevent?**

- [ ] Active stories left behind in a past sprint
- [x] Stories moving to Active with no Story Points
- [ ] Work filed at the root area
- [ ] Three spellings of the same tag

<div class="quiz-why" markdown>
Rules can make a field required on a state change, but they can't target Area or Iteration Path, and they don't govern tags. Even the rule that works applies to every project on the process, so it's a governance decision, not a quick fix.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. Which dashboard in your organization would you least like to audit the way you audited Leo's? What's the first query you'd run?
    2. When a team's numbers look bad in your status pack, is the next conversation with the team, or about the team?
    3. What does "done" mean in your tools today, and does every team mean the same thing?

!!! bonus "Extra knots"
    1. **The honest late bar.** Add a **Velocity** widget for `Member Support` with **Highlight work completed late** on. If Carmen's team closed its old Resolved stories today, would Sprints 12 and 13 jump back to 18 and 19, or show the work as late? Which would you rather show Dana?
    2. **Write the tag vocabulary.** Draft `/Training/P##/Tag Vocabulary` with the canonical tags from today and from [Lab 10](lab-10-personas.md), who may add a tag, and how a misspelling gets retired.

<!-- Facilitator: Velocity credits work to the sprint in its Iteration Path. With "Highlight work completed late" on, items Closed after that sprint's end date are drawn as a separate "Completed Late" segment. So Sprints 12 and 13 climb back toward 18 and 19, with the late part visibly marked. That is the honest bar to show Dana. -->

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes:

    1. **Audit one tile before your next report.** Read its query's **Editor**: look for a sprint typed in by hand, and "open" written as `State` `<>` `Closed`.
    2. **Build three queries whose healthy answer is zero** in a shared `Watchlist` folder: stale active work, stories long in Resolved, and anything at the root area.
    3. **Look at the counts with the team, not about the team,** for 15 minutes with one team lead and Product Owner. Keep them team-level, never per person.

## Key takeaways

- **Open what's behind the tile.** A dashboard breaks in its data, queries, widgets or permissions; the chart is usually the one part that's right.
- **Suspect the record before the team.** Delivery rarely collapses in one sprint, but record-keeping often does: falling velocity with flat Planned is the tell.
- **Fix data at the source.** Change the item, say why in its Discussion, and never write a query that compensates for bad data.
- **Watch for zero.** A few team-level queries whose healthy answer is zero, reviewed weekly, catch bad data before it reaches an executive.
- **Pick the cheapest lever that works.** Team agreements are cheap and local, process rules land on every project at once, and per-person hygiene scores get gamed.
