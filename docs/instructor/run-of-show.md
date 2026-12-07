---
title: Run of Show
description: Minute-by-minute plans for three 3-hour sessions, for both cohorts.
---

<div class="hp-guidehead">
  <span class="hp-chip hp-chip--glass">Instructor guide</span>
  <span class="hp-chip hp-chip--glass">Wed Dec 9 to Fri Dec 11</span>
  <h1>Run of show</h1>
  <p>The same plan twice a day: the morning cohort (P01–P20) from 9:00 to 12:00, and the afternoon cohort (P21–P40) from 1:00 to 4:00, Eastern. Every lab runs its in-class route, and the lab header says which Parts. Four blocks are your demos, not hands-on: all of Lab 2 and Lab 11, and Part 4 of Labs 4 and 5. The time they free is buffer.</p>
  <div class="hp-guidehead__links">
    <a class="hp-btn hp-btn--brass" href="../../slides/">Open the slides</a>
    <a class="hp-btn hp-btn--ghost" href="../../day-1/">Session 1 page</a>
    <a class="hp-btn hp-btn--ghost" href="../../day-2/">Session 2 page</a>
    <a class="hp-btn hp-btn--ghost" href="../../day-3/">Session 3 page</a>
  </div>
</div>

## Before every session (30 minutes)

<div class="hp-checklist" markdown>

- [ ] Open the [slides](../slides/index.html) (**G** for the slide list, **N** for speaker notes), the session's day page, and the HarborPoint project in [Azure DevOps](https://dev.azure.com/) as yourself
- [ ] Open **Mobile Banking › Analytics › Velocity**: it loads. If Azure DevOps is having a bad day, you'll know before the room does
- [ ] Have the roster open (ID, name, account), and post the links in the chat: course site, project, slides
- [ ] Session 3 only: have the five crews and the exec question cards ready

</div>

**Between cohorts (12:00 to 1:00):** nothing to reset. The afternoon cohort uses its own sandboxes, P21 to P40. Fix anything that confused the morning, then eat.

## Session 1 · Charting the Waters

<div class="hp-session" style="--c:#0f8b8d" markdown>
<div class="hp-session__head"><b>Session 1 · Wednesday</b><span>Finding answers in Azure DevOps · Labs 1–4</span></div>

| AM | PM | Block | What you do |
|:-:|:-:|---|---|
| 9:00 | 1:00 | **Welcome** · 15 | Introductions, opening slides and the room rules (below). Everyone enters their ID under **Crew** and opens Azure DevOps in a second window. Everything today is done solo, at your own screen. End on the **question of the day** slide: Dana's "why has mobile banking fallen behind?" Say you'll answer it together by 11:40 |
| 9:15 | 1:15 | **Azure DevOps basics** · 6 | Three slides only: *Everything is a work item*, *Area Path and Iteration Path*, *States: what counts as done*. Two minutes each. Skip the rest of the basics section: each lab teaches its own number |
| 9:21 | 1:21 | **Lab 1** · Rounds 1 and 2 · 22 | Show "How Lab 1 plays". Round 1 is **Beat Ruth**, and opening your own sandbox is the sign-in check: anyone who can't gets `student42` now, or follows on your screen until the break. Give 2 minutes for the view, then 12 on the timer; score by hands at the end (seven is Bosun, nine is Harbor Pilot). At 6 minutes call out: "If your Epic still says 30, you haven't found the orphan." When time's called, finish the missed fixes with the room from *Which fix changed which number*; the two most missed are the Feature in the wrong area and the Feature left Active at 100%. Round 2, 6 minutes: everyone builds the rollup view, and ask the room where the 107 points went |
| 9:43 | 1:43 | **Lab 2** · your demo · 10 | **You drive; they follow on the page.** Part 1, 3 minutes: open `Program - Current sprint (all teams)` with `Parent` and `Node Name` columns, and show Mobile's five parentless stories. Part 2, 3 minutes: the "which team delivered more?" poll slide first, then both Velocity reports and the 62/44 gap. Part 3, 4 minutes: Mobile's Features backlog. Take the yes/no vote on `Mobile Check Deposit 2.0` by hands, then ask for the three pieces of evidence out loud. Lab 4's readout reuses all three views, so name each one as you open it |
| 9:53 | 1:53 | **Break** · 10 | Fix anyone who couldn't sign in. Walk the room. Who's behind? |
| 10:03 | 2:03 | **Lab 3** · Parts 1, 3 and 5 · 38 | Everyone saves `01`, `04`, `06` and `06b` in their own **Shared Queries › Training** folder. Day 2 needs `04` and `06`. On `04`, stop the room before the triage and ask "eight at risk: escalate them all?", then show the triage slide. In Part 5, take the "what share of 44 moved a Feature?" guesses by show of hands before anyone saves `06b`. **This is the block that runs long**, and the buffer after it is there for it. If Part 5 hasn't started 30 minutes in, the room builds `06b` with you on screen |
| 10:41 | 2:41 | **Buffer** · 12 | Lab 3 spills into it. If it doesn't, start Lab 4 early |
| 10:53 | 2:53 | **Lab 4** · Part 4 as your demo, Part 5 · 25 | **Part 4 is your demo, 5 minutes:** build the pie on `04` on your screen and ask the room for the headline and the lie in it. Then show the two headlines (the last two bars of the Mobile bug widget on the Program Overview dashboard; the two Velocity reports' Sprint 13 bars) and have them call the lie in each. Part 5, twenty minutes, hands-on: call time at 10 minutes left ("bullet 1 and bullet 5 first, the table can be three rows") |
| 11:18 | 3:18 | **Debrief: the Marcus round** · 17 | Three or four people read their five bullets. After each, the room plays Marcus: one "how do you know?" per readout, and the presenter has ten seconds to open the view. Then vote by hands on the best bottom line. Ask one person who scored Harbor Pilot in Round 1 what they'd check first in their own backlog on Monday |
| 11:35 | 3:35 | **Close** · 5 | The field card: everyone reads today's four "one thing" lines and puts one "Back in your own harbor" move in their calendar. Point at the day page's three best Extra knots |
| 11:40 | 3:40 | **Buffer** · 20 | You will use it. If you haven't, let people start the Extra knots, or try Lab 2's Parts 1 to 3 themselves |

<div class="hp-session__foot" markdown>**Running late?** Spend the buffer after Lab 3 first. In Lab 1, call Round 1 at seven faults and finish the rest on your screen. In the Lab 2 demo, skip Part 1. In Lab 3, build `06b` as a demo. Never cut Lab 4 Part 5 or the Marcus round: the readout is the day.</div>
</div>
</div>

## Session 2 · The Lighthouse

<div class="hp-session" style="--c:#c8962e" markdown>
<div class="hp-session__head"><b>Session 2 · Thursday</b><span>Dashboards, metrics and cross-team visibility · Labs 5–8</span></div>

| AM | PM | Block | What you do |
|:-:|:-:|---|---|
| 9:00 | 1:00 | **Recap** · 5 | "What did Priya hear yesterday?" Two answers, no slides |
| 9:05 | 1:05 | **Lab 5** · Parts 1–3, Part 4 as your demo · 30 | Remind them: dashboards are visible to everyone, so start each name with their ID. Anyone without query `04` uses the fallback in Part 3. **Part 4 is your demo, 5 minutes:** on your own dashboard, add the Mobile Banking Velocity and Cycle Time widgets, setting **Team** first. They add the rest of Part 4 after class; nothing later in the day needs it |
| 9:35 | 1:35 | **Lab 6** · all Parts · 35 | Take the gut-call vote by show of hands before anyone opens a chart. Everyone reads Mobile Banking in full and Digital Accounts for the contrast rows (1, 3, 4 and 7); the hints carry the rest |
| 10:10 | 2:10 | **Break** · 10 | |
| 10:20 | 2:20 | **Lab 7** · Parts 1–4 · 40 | Say it twice: **don't drag cards on a Delivery Plan**. Dragging moves real work for everyone. Call time at 12 minutes left for the options in Part 4 |
| 11:00 | 3:00 | **Lab 8** · Parts 1–3 · 30 | They choose two risks, build the executive view and write the one-page briefing |
| 11:30 | 3:30 | **Buffer** · 15 | Lab 8 Part 3 spills into it: let it, the briefing is the point. If it doesn't, take a third volunteer in the briefing round |
| 11:45 | 3:45 | **Briefing round** · 15 | Lab 8 Part 4 for the whole room: two volunteers brief for 3 minutes each. You play Dana and draw two question cards |

<div class="hp-session__foot" markdown>**Running late?** Spend the buffer first. Then demo Lab 7 Part 3 (the links query) yourself, and keep Part 4's options for the room.</div>
</div>

## Session 3 · Setting the Course

<div class="hp-session" style="--c:#7a4e9e" markdown>
<div class="hp-session__head"><b>Session 3 · Friday</b><span>Forecasting, personas and strategic decisions · Labs 9–12</span></div>

| AM | PM | Block | What you do |
|:-:|:-:|---|---|
| 9:00 | 1:00 | **Kickoff** · 5 | Ruth's handover slide. Form **five crews of four**; each crew picks a host |
| 9:05 | 1:05 | **Lab 9** · Parts 1–3 · 30 | Reordering is fine **only in the sandbox**. Read out Dana's "give it to Mobile" message before Part 3 |
| 9:35 | 1:35 | **Lab 10** · Parts 1–3 · 30 | One persona developed in full, three stories, then scoring. Don't let them skip Part 3 |
| 10:05 | 2:05 | **Lab 11** · your demo · 10 | **You drive; they follow on the page.** Part 1, 6 minutes: open the dashboard and ask for its five claims out loud. Then show one defect of each kind: the query typed to Sprint 13, the two P1 bugs filed at the root area `HarborPoint`, and the burndown stuck on Sprint 13. Signed in as the account that built the project, the "Waiting for sign-off" tile loads for you; tell them it errors for everyone else, because its query is private. Part 2, 4 minutes: Member Support's Velocity report, 18 → 13 and 19 → 8 with Planned flat. Land the line the capstone needs: **Member Support's true throughput is about 18** |
| 10:15 | 2:15 | **Break** · 10 | Hosts create the crew wiki page (capstone host setup) |
| 10:25 | 2:25 | **Capstone sprint** · 50 | Run the timers on screen: Investigate 15, Plan 10, Prioritize 10, Recommend 15. Hand out curveballs at minute 15 only if the room is on time |
| 11:15 | 3:15 | **Buffer** · 10 | Crews finish the briefing page and pick a presenter. If nobody needs it, start the committee early |
| 11:25 | 3:25 | **Executive Committee** · 30 | Each crew: 3 minutes to brief, 1 question card, and a minute to change over. You and the other crews are the committee |
| 11:55 | 3:55 | **Close** · 5 | The field card, and one move each person will make on Monday |

<div class="hp-session__foot" markdown>**Running late?** Spend the buffer first. Then skip the curveballs, and give each crew 3 minutes with no question. Never cut the presentations: they're the payoff.</div>
</div>

## Room rules (say them in Session 1)

1. **The six HarborPoint teams are shared by 40 people.** Look, filter and change your own views freely, but never edit, drag, reorder or re-estimate their work.
2. **Your sandbox is yours.** Anything goes in `HarborPoint\Training\` plus your ID.
3. **Start everything you create with your ID**: queries, dashboards, plans, wiki pages.
4. **Stuck for 3 minutes?** Open a Harbor Pilot hint. Still stuck? Raise your hand.
5. **Finished early?** Do the lab's Extra knots.

!!! insight "Use the Quick checks out loud"
    Every in-class Part has a one-question **Quick check**. Once per lab, stop the room before anyone clicks an answer and take a show of hands. Then ask someone who picked a wrong option to explain their choice. Those are your best teaching moments.

## When things go wrong in class

| Problem | Quick fix |
|---|---|
| A student can't sign in | Give them `student42` and the P42 sandbox now, and fix their own account at the break |
| No **Charts** tab | They have Stakeholder access. **Users** › the student › **Change access level › Basic**, then they refresh |
| Someone edited a real team's work | Open the item's **History**, set the field back, and remind the room of rule 1 |
| Charts empty or still loading | Analytics lags. Use the backlog or query view for now and come back to the chart |
| A lab is running long | Each session's "Running late?" note says what to demo instead |
| A student finishes early | Point them at the Extra knots, or have them help a neighbor |
| Azure DevOps is down | Teach from the slides: every lab has its key screenshots and takeaways there. Check [Azure DevOps status](https://status.dev.azure.com) |

## After the last session

<div class="hp-checklist" markdown>

- [ ] Remove students, or switch them to Stakeholder, the same day ([how](students.md#7-cost-and-clean-up))
- [ ] Block the training accounts in Entra
- [ ] Save anything you want to keep, such as good student briefings from the wiki
- [ ] In two weeks: delete `HarborPoint-Nov`, and later the class project, when no one needs it

</div>
