---
title: Run of Show
description: Minute-by-minute plans for three 3-hour sessions, for both cohorts.
---

<div class="hp-guidehead">
  <span class="hp-chip hp-chip--glass">Instructor guide</span>
  <span class="hp-chip hp-chip--glass">Wed Dec 9 to Fri Dec 11</span>
  <h1>Run of show</h1>
  <p>The same plan twice a day: the morning cohort (P01–P20) from 9:00 to 12:00, and the afternoon cohort (P21–P40) from 1:00 to 4:00, Eastern. Every lab runs its in-class route; the lab header says which Parts.</p>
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
| 9:00 | 1:00 | **Welcome** · 8 | Opening slides and the room rules (below). Everyone enters their ID under **Crew**. Everything today is done solo, at your own screen. End on the **question of the day** slide: Dana's "why has mobile banking fallen behind?" Say you'll answer it together by 11:45 |
| 9:08 | 1:08 | **Azure DevOps basics** · 6 | Three slides only: *Everything is a work item*, *Area Path and Iteration Path*, *States: what counts as done*. Two minutes each. Skip the rest of the basics section: Lab 1 Round 1 is the "find it" exercise, and each lab teaches its own number |
| 9:14 | 1:14 | **Lab 1** · Rounds 1–4 · 34 | Show "How Lab 1 plays", start the Round 1 timer on your screen too (6 minutes, five clues); anyone who can't open HarborPoint gets `student42` now, or follows on your screen until the break. Round 2: take the first/last guesses by show of hands before they look. Round 3 is **Beat Ruth**: 12 minutes, score by hands at the end (seven is Bosun, nine is Harbor Pilot). At 6 minutes call out: "If your Epic still says 30, you haven't found the orphan." When time's called, finish the missed fixes with the room from *Which fix changed which number*; the two most missed are the Feature in the wrong area and the Feature left Active at 100%. Round 4: everyone builds the rollup view, and ask the room where the 107 points went |
| 9:48 | 1:48 | **Lab 2** · Parts 1 and 3 · 22 | Part 1 is a 6-minute speed run with the steps on the page. **Part 2 is your demo, 4 minutes:** show the "which team delivered more?" poll slide first, then the Velocity report for both teams, then the 62/44 gap. Part 3 is 10 minutes: take the yes/no vote and ask for the three pieces of evidence out loud |
| 10:10 | 2:10 | **Break** · 10 | Fix anyone who couldn't sign in. Walk the room. Who's behind? |
| 10:20 | 2:20 | **Lab 3** · Parts 1, 3 and 5 · 38 | Everyone saves `01`, `04`, `06` and `06b` in their own **Shared Queries › Training** folder. Day 2 needs `04` and `06`. On `04`, stop the room before the triage and ask "eight at risk: escalate them all?", then show the triage slide. In Part 5, take the "what share of 44 moved a Feature?" guesses by show of hands before anyone saves `06b`. **This is the block that runs long.** If you're past 10:50, the room builds `06b` with you on screen |
| 10:58 | 2:58 | **Lab 4** · Parts 4 and 5 · 30 | Part 4, ten minutes: 4 to build the pie on `04`, then you show the two headlines (the last two bars of the Mobile bug widget on the Program Overview dashboard; the two Velocity reports' Sprint 13 bars) and everyone writes the lie in each. Part 5, twenty minutes: call time at 10 minutes left ("bullet 1 and bullet 5 first, the table can be three rows") |
| 11:28 | 3:28 | **Debrief: the Marcus round** · 17 | Three or four people read their five bullets. After each, the room plays Marcus: one "how do you know?" per readout, and the presenter has ten seconds to open the view. Then vote by hands on the best bottom line. Ask one person who scored Harbor Pilot in Round 3 what they'd check first in their own backlog on Monday |
| 11:45 | 3:45 | **Close** · 5 | The field card: everyone reads today's four "one thing" lines and puts one "Back in your own harbor" move in their calendar. Point at the day page's three best Extra knots |
| 11:50 | 3:50 | **Buffer** · 10 | You will use it. If you haven't, let people start the Extra knots |

<div class="hp-session__foot" markdown>**Running late?** In Lab 1, call Round 3 at seven faults and finish the rest on your screen. In Lab 2, skip Part 1's full table: one line for Mobile Banking is enough, then straight to Part 3. In Lab 3, build `06b` as a demo. Never cut Lab 4 Part 5 or the Marcus round: the readout is the day.</div>
</div>
</div>

## Session 2 · The Lighthouse

<div class="hp-session" style="--c:#c8962e" markdown>
<div class="hp-session__head"><b>Session 2 · Thursday</b><span>Dashboards, metrics and cross-team visibility · Labs 5–8</span></div>

| AM | PM | Block | What you do |
|:-:|:-:|---|---|
| 9:00 | 1:00 | **Recap** · 5 | "What did Priya hear yesterday?" Two answers, no slides |
| 9:05 | 1:05 | **Lab 5** · Parts 1–4 · 45 | Remind them: dashboards are visible to everyone, so start each name with their ID. Anyone without query `04` uses the fallback in Part 3 |
| 9:50 | 1:50 | **Lab 6** · all Parts · 35 | Take the gut-call vote by show of hands before anyone opens a chart. Everyone reads Mobile Banking in full and Digital Accounts for the contrast rows (1, 3, 4 and 7); the hints carry the rest |
| 10:25 | 2:25 | **Break** · 10 | |
| 10:35 | 2:35 | **Lab 7** · Parts 1, 2, 4, 6 · 40 | Say it twice: **don't drag cards on a Delivery Plan**. Dragging moves real work for everyone. Call time at 12 minutes left for the options in Part 6 |
| 11:15 | 3:15 | **Lab 8** · Parts 1–3 · 30 | They choose two risks, build the executive view and write the one-page briefing |
| 11:45 | 3:45 | **Briefing round** · 15 | Lab 8 Part 4 for the whole room: two volunteers brief for 3 minutes each. You play Dana and draw two question cards |

<div class="hp-session__foot" markdown>**Running late?** Demo Lab 7 Part 4 (the links query) yourself, and keep Part 6's options for the room.</div>
</div>

## Session 3 · Setting the Course

<div class="hp-session" style="--c:#7a4e9e" markdown>
<div class="hp-session__head"><b>Session 3 · Friday</b><span>Forecasting, personas and strategic decisions · Labs 9–12</span></div>

| AM | PM | Block | What you do |
|:-:|:-:|---|---|
| 9:00 | 1:00 | **Kickoff** · 5 | Ruth's handover slide. Form **five crews of four**; each crew picks a host |
| 9:05 | 1:05 | **Lab 9** · Parts 2, 3, 6 · 30 | Reordering is fine **only in the sandbox**. Read out Dana's "give it to Mobile" message before Part 6 |
| 9:35 | 1:35 | **Lab 10** · Parts 2–4 · 30 | One persona developed in full, three stories, then scoring. Don't let them skip Part 4 |
| 10:05 | 2:05 | **Lab 11** · Parts 1, 2, 6 · 30 | The "Waiting for sign-off" tile shows an error on purpose. Let them find out why |
| 10:35 | 2:35 | **Break** · 10 | Hosts create the crew wiki page (capstone host setup, step 4) |
| 10:45 | 2:45 | **Capstone sprint** · 50 | Run the timers on screen: Investigate 15, Plan 10, Prioritize 10, Recommend 15. Hand out curveballs at minute 15 only if the room is on time |
| 11:35 | 3:35 | **Executive Committee** · 20 | Each crew: 3 minutes to brief, 1 question card. You and the other crews are the committee |
| 11:55 | 3:55 | **Close** · 5 | The field card, and one move each person will make on Monday |

<div class="hp-session__foot" markdown>**Running late?** Skip the curveballs, and give each crew 3 minutes with no question. Never cut the presentations: they're the payoff.</div>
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
