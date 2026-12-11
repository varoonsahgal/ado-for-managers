---
title: Test the Labs
description: Walk every in-class route as a student before the class does.
---

<div class="hp-guidehead">
  <span class="hp-chip hp-chip--glass">Instructor guide</span>
  <span class="hp-chip hp-chip--glass">Monday afternoon and Tuesday</span>
  <h1>Test the labs</h1>
  <p>You're an organization admin, so you'll never hit the permission walls students hit. Test as <code>student41</code> in a private window, and walk the in-class routes in order: later labs reuse what earlier ones build.</p>
</div>

<div class="hp-stats">
  <div class="hp-stat" style="--c:#0f8b8d"><b>10 min</b><span>Smoke test, right after the build</span></div>
  <div class="hp-stat" style="--c:#c8962e"><b>About 2 hours</b><span>The must-test list, if time is short</span></div>
  <div class="hp-stat" style="--c:#2f6fb0"><b>About 6 hours</b><span>Every in-class route, start to finish</span></div>
</div>

## Set up your test student

<ol class="hp-steps" markdown>
<li markdown>Open a **private window** (Chrome: ++cmd+shift+n++) and sign in to [Azure DevOps](https://dev.azure.com/) as `student41`, then open HarborPoint. Your admin account stays signed in in your normal window, so you can fix things side by side.</li>
<li markdown>In the same private window, open [the lab site](../index.md), select **Crew** in the header and enter `P41`. Every ID on the site now shows P41.</li>
<li markdown>Keep this page open in your normal window and tick items as you go. Your ticks are saved in that browser.</li>
</ol>

## Smoke test (10 minutes)

Run this as soon as the build has had 30 minutes to settle. If any item fails, fix it before you test anything else.

<div class="hp-checklist" markdown>

- [ ] The project opens, and **Boards › Backlogs** shows the teams. *If it fails:* the account isn't in the project. Add it on the Users page.
- [ ] A saved query (for example **Shared Queries › HarborPoint Reports › Program - Open bugs**) shows a **Charts** tab. *If not:* the account has Stakeholder access. Change it to Basic.
- [ ] You can create the folder **Shared Queries › Training › P41** and save a query in it. *If not:* the Training folder permission is missing ([fix](rebuild.md#after-the-build)).
- [ ] **Overview › Dashboards › New Dashboard** creates `P41 - Smoke test`. Delete it afterwards.
- [ ] **Overview › Wiki**: you can create the page `/Training/P41/Smoke test`.
- [ ] **Boards › Backlogs**, team `P41 Sandbox`: you see `P41 - Instant Card Controls (planning copy)`, and **Forecasting** appears under **View options**.
- [ ] **Mobile Banking › Analytics › Velocity** shows Sprints 9 to 13.
- [ ] **Boards › Delivery Plans › New plan** opens. Close it without saving.

</div>

## Walk every in-class route

Do each lab's in-class Parts as a student would, with the lab open in the private window. Compare your numbers with each lab's **You should see** tables and Harbor Pilot answers. Where your number differs, write down yours: you can tell the room "your number may say 7, that's fine" instead of being surprised on the day.

<div class="hp-session" style="--c:#0f8b8d" markdown>
<div class="hp-session__head"><b>Session 1 · Charting the Waters</b><span>About 2 hours to test</span></div>

<div class="hp-checklist" markdown>

- [ ] **Azure DevOps basics · "Find four things".** As the test student: `HarborPoint Team` › Epics shows six Epics; `Mobile Check Deposit 2.0` on `Mobile Banking`'s Features backlog is **Active**, in `HarborPoint\Digital\Mobile Banking` and `HarborPoint\PI 4`, with parent `Digital Banking Modernization`; **Boards › Sprints** for `Mobile Banking` marks **Sprint 14** as Current.
- [ ] **Lab 1 · Rounds 1 and 2.** Team `P41 Sandbox` has an **Epics** level, and its Epic `P41 - Travel Notice Pilot (training)` reads **30% of 30** with rollup columns on. Fix all nine faults as the lab describes (change parents, area, iteration, state, Target Date, order and an estimate): the Epic ends at **40% of 35** and `P41 - Travel notice in the app` at **50% of 20**. Capture the three Lab 1 sandbox screenshots before and after (see the rebuild page). Rollup columns can be added on `Digital Portfolio`'s Features backlog.
- [ ] **Lab 2 · your demo, Parts 1–3.** `Program - Current sprint (all teams)` takes `Parent` and `Node Name` columns and shows Mobile's five parentless stories. Velocity set to **Sum of Story Points** shows Sprints 9–13 for Mobile Banking (your Part 2 demo). Expanding `Mobile Check Deposit 2.0` on Mobile's Features backlog shows 14 points in Sprint 15. The stale stories (`Changed Date < @Today - 7`, an Extra knot) depend on the date, so check them Monday and Tuesday.
- [ ] **Lab 3 · Parts 1, 3 and 5.** Queries `01`, `04`, `06` and `06b` save into `Shared Queries/Training/P41`. `04 Features at risk` returns the 8 Features the lab lists; `06 Orphan work` returns 5 stories and 12 points; `06b Last sprint's orphan points` (`@CurrentIteration - 1`, `State = Closed`) returns 6 stories and 23 points.
- [ ] **Lab 4 · Parts 4 and 5.** A pie chart grouped by `Node Name` saves on `04 Features at risk`. The Program Overview dashboard's Mobile bug Burndown widget shows the climb to 42 (your Part 4 demo). The wiki sub-page `Sprint Delivery Report` saves under `/Training/P41`.

</div>
</div>

<div class="hp-session" style="--c:#c8962e" markdown>
<div class="hp-session__head"><b>Session 2 · The Lighthouse</b><span>About 2 hours to test</span></div>

<div class="hp-checklist" markdown>

- [ ] **Lab 5 · Parts 1–3, and your Part 4 demo.** On a new project dashboard: a Query Tile pointing at your `04` query, plus Velocity, Cumulative Flow and Cycle Time widgets for Mobile Banking, all showing data.
- [ ] **Lab 6 · all Parts.** Velocity by count and by points, Cycle Time and the CFD tell the story the lab describes for both teams. The help-plan wiki page saves.
- [ ] **Lab 7 · Parts 1–4.** `P41 - Fraud Alerts Plan` with three teams and two markers. `Real-Time Fraud Alerts` shows a **red** dependency badge. The links query finds the dependencies.
- [ ] **Lab 8 · Parts 1–3.** From an empty page, with no Lab 3 or Lab 5 queries: the four `Exec -` queries return **1**, **4**, **13** and **11**, and `P41 - METP Executive Status` shows red tiles **1** and **4**, 13 Features with none Closed, Mobile's bugs climbing **9 → 42**, and the Fraud Alerts list with one `blocked` story. The **Executive Briefing** wiki page saves.

</div>
</div>

<div class="hp-session" style="--c:#7a4e9e" markdown>
<div class="hp-session__head"><b>Session 3 · Setting the Course</b><span>About 2 hours to test</span></div>

<div class="hp-checklist" markdown>

- [ ] **Lab 9 · Parts 1–3.** The `Digital Accounts` **Capacity** tab opens (read-only). In `P41 Sandbox`, Forecasting at 15 draws sprint lines from Sprint 15, and the planning copy can be reordered.
- [ ] **Lab 10 · Parts 1–3.** As `student41`, create the Feature `P41 - Member Onboarding Redesign` and three stories in `HarborPoint\Training\P41`, with **new** tags `persona-dee`, `persona-jordan` and `persona-amara`. New tags are the risky part: they need the Create tag permission.
- [ ] **Lab 11 · your demo, Parts 1 and 2.** The **Member Support - Delivery Health** dashboard shows the problems Part 1 lists. The **Waiting for sign-off** tile shows a permissions error **on purpose**: it points at a query only the build account can see. The burndown widget points at Sprint 13.
- [ ] **Lab 12 · capstone sprint.** The host creates `/Training/P41/PI 5 Outlook` from the **Executive Briefing (BLUF)** template. If you can, check that a second account (`student42`) can edit that page.

</div>
</div>

## Short on time? Test these first

These are where permissions or setup bite. Everything else is reading data that the build has already checked.

| Lab | Why it can fail | Minutes |
|---|---|:-:|
| 3 | Saving into `Shared Queries/Training` needs the folder permission | 15 |
| 5 | Dashboards need Contributor rights. Analytics widgets need the 30-minute wait | 20 |
| 7 | Delivery Plans need Contributor rights. The red badge needs the dependency links | 15 |
| 9 | Forecasting needs Basic access and the sandbox's sprints | 15 |
| 10 | Creating work items and new tags in the sandbox | 15 |
| 11 | The planted dashboard problems must show for a student, not just for you | 15 |
| 12 | Creating a wiki page from a template, and a crewmate editing it | 10 |

## When a number doesn't match

1. **Does it count days from today?** Stale work and "last 14 days" answers move a little each day. That's expected; tell the room.
2. **Is a chart empty or short?** Analytics lags the data. Wait 30 minutes after the build, then refresh.
3. **Is the right team selected?** Most "wrong" velocity numbers come from the wrong team in the selector.
4. **Still wrong?** Write down the lab, the Part, the expected number and yours. Teach the idea, not the exact number.
