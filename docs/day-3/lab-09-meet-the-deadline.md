---
title: "Can HarborPoint Meet the Deadline?"
lab: 9
day: 3
module: "Module 9 · Forecasting Delivery and Managing Capacity"
duration: 55
class_minutes: 30
class_parts: [1, 2, 3]
sea_state: rough
role: "Acting Program Manager, METP"
summary: "The EVP wants all of Instant Card Controls before holiday travel. Use velocity, capacity and the forecast tool to give her an honest answer and a better option."
one_thing: "Velocity is a rate, not a promise. Subtract who's out and what's already committed, then answer 'can we?' with a range and a better option."
next_title: "Lab 10 · One Service, Different Customer Needs"
next_url: "day-3/lab-10-personas/"
next_hook: "Hector and Priya are both quoting research, and both are right about something. You inherit their branch-versus-digital argument, and your job is to turn it into a conversation about three real members."
---

!!! briefing "Mission briefing"
    Ruth Ellison retires at the end of PI 4, and you're acting Program Manager for Project Lighthouse. Dana's first request is a big one.

    **Instant Card Controls** lets members lock and unlock a card and set travel notices in the app. Digital Accounts owns it, and work hasn't started. It has 20 stories: 16 are estimated, at 105 points in total, and 4 have no estimate yet. Dana wants all of it by the end of Sprint 17, before holiday travel.

    **How you'll answer her, in three steps:**

    1. Work out how many points the team can really spend on Card Controls, after time off and other promised work (Part 1).
    2. Type that number into the backlog's forecast tool and see which stories fit by Sprint 17 (Part 2).
    3. Write Dana a short note: what members can have by Sprint 17, how sure you are, and the options she can choose from (Part 3).

<div class="msg" data-initials="DW" data-tone="navy" markdown>
<p class="msg-head"><strong>Dana Whitfield</strong><span>EVP, Member Experience · 8:06 AM</span></p>

Welcome to the hot seat. Members need Instant Card Controls before holiday travel: lock a lost card, tell us they're traveling, the works. **All of it, by the end of Sprint 17.** Can we do it? I'd like a yes, but I'll take a true answer.
</div>

## What you'll walk away with

- Turn velocity and time off into a capacity number you can explain line by line
- Run the backlog forecast tool with an honest velocity, and read what it shows
- Answer "can we?" with a range, conditions and options, and push back on "give it to the fastest team" with evidence

## Before you set sail

- **Your sandbox:** team `P## Sandbox` has `P## - Instant Card Controls (planning copy)`, a copy of the real Feature: the same 20 stories, points and order, but not assigned to any sprint. It's there so you can experiment without touching the real backlog: reorder, tag and re-estimate freely. Every story name there starts with `P## - `; this page leaves that out.
- **Time-box:** 30 minutes: Part 1 (8 minutes), Part 2 (12), Part 3 (10). Parts 4 and 5 are Extra knots.

!!! warning "Two backlogs, two rules"
    **Your sandbox:** drag, tag and estimate as you like. **Digital Accounts' and Mobile Banking's backlogs:** look only. Dragging a story there changes its order for everyone in the class. View options and report settings are safe to change: they affect only your own screen.

## Part 1 — Work out the real capacity

**The question:** how many points can Digital Accounts really spend on Card Controls in Sprints 15, 16 and 17?

**Start with velocity.** Digital Accounts' **Velocity** report (**Backlogs** › **Analytics**, by **Sum of Story Points**) shows **24, 26, 25, 24 and 26** points finished in Sprints 9 to 13. That's a steady **25 points a sprint**, for all of the team's work. A team whose numbers move by only a point or two is predictable, not slow.

<figure class="hp-shot" data-shot="lab09-da-velocity" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Digital Accounts › Analytics › Velocity (Sum of Story Points)</span></div>

![Five finished sprints: 24, 26, 25, 24, 26. The Average Velocity card reads 25 and leaves out Sprint 14, which is still in progress.](../assets/shots/lab09-da-velocity.png){ loading=lazy }

<figcaption markdown>Five finished sprints: **24, 26, 25, 24, 26**. Average Velocity: **25**.</figcaption>
</figure>

**Now compare it with Dana's request.** Card Controls is 105 points. Sprint 14 is already under way, so the work has to fit in the next three sprints: 15, 16 and 17. That's 105 ÷ 3 = **35 points a sprint**, for Card Controls alone, from a team that finishes 25 points a sprint in total.

**Velocity isn't capacity.** 25 is what the team finishes in a normal sprint, with all five engineers at work. These three sprints aren't normal: there are company holidays, people out, and a new hire. The team also has other work it has already promised to finish. **Capacity** is what's left for Card Controls after you take all of that out. The rest of this Part works out that number, step by step.

!!! predict "Make a call"
    Guess **how many points Card Controls will really get** across Sprints 15 to 17. Is Dana's request **late**, **tight** or **out of reach**?

1. Open **Overview › Wiki** › `Teams` › `Digital Accounts Availability`. It lists the five engineers, who is out and when, and who joins.
2. Open **Boards › Sprints**, `Digital Accounts`, `Sprint 16`, **Capacity** tab. Look, but don't **Save**.

<figure class="hp-shot" data-shot="lab09-capacity-s16" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Sprints › Digital Accounts › Sprint 16 › Capacity</span></div>

![Team days off: 2 days, and the header says 8 work days, not 10. The company holiday is recorded, but no one's personal time off is.](../assets/shots/lab09-capacity-s16.png){ loading=lazy }

<figcaption markdown>The company holiday is recorded (**8 work days**, not 10). Personal time off isn't, which is why you need the wiki page.</figcaption>
</figure>

**Turn days into points.** Time off is counted in days, but velocity is counted in points, so you need a way to convert days into points. Use **engineer-days**: one engineer working for one day.

- A sprint has 10 working days, and the team has 5 engineers. So a normal sprint has 5 × 10 = **50 engineer-days**.
- In a normal sprint, the team finishes about **25 points**.
- So each engineer-day is worth about 25 ÷ 50 = **0.5 points**.

Now you can put a price on every absence. An engineer out for 3 days costs 3 engineer-days, which is 3 × 0.5 = 1.5 points.

!!! challenge "Challenge: The capacity worksheet"
    1. **Points per sprint.** For each of Sprints 15, 16 and 17, start with 50 engineer-days and subtract the engineer-days lost to time off. Multiply the engineer-days left by 0.5 to get points. A company holiday costs one engineer-day for *each* of the five engineers. For example, if one engineer is out for 2 days, the sprint has 50 − 2 = 48 engineer-days left, which is 48 × 0.5 = 24 points.
    2. **What's left for Card Controls.** Add the three sprints' points together. Then take away the work the team must finish first: the points still to do on **Online Account Opening** (due at the end of Sprint 16) and on **Spending Insights** (due at the end of Sprint 15), plus about **10%** of the total for bugs and support. What remains is Card Controls' capacity. Divide it by 3 to get a number per sprint: you'll type that number into the forecast in Part 2.
    3. **Your verdict.** Compare Card Controls' capacity with Dana's 105 points. Is her request late, tight or out of reach?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    These come from the `Digital Accounts Availability` wiki page:

    - **Sprint 15:** Noah Kim is out 3 days.
    - **Sprint 16:** a 2-day company holiday for all five engineers, and Olivia Grant is out 5 days. Wes Turner joins, but he's still learning the code: count 0 points from him.
    - **Sprint 17:** a 1-day company holiday for all five engineers. Wes adds about 2 points.
    - **Work still to do after Sprint 14:** 9 points of Online Account Opening and 5 points of Spending Insights.

    A company holiday hits everyone at once: a 2-day holiday for five engineers is 2 × 5 = 10 engineer-days. Wes isn't one of the five, so he isn't in the 50 engineer-days. Add his points on top.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    **Step 1: points per sprint.** Every sprint starts with **50 engineer-days** (5 engineers × 10 working days). Take away the engineer-days lost to time off, then multiply the engineer-days left by **0.5**, the points one engineer-day produces.

    | Sprint | Engineer-days lost (out of 50) | Engineer-days left | Points (engineer-days left × 0.5) |
    |---|---|:-:|:-:|
    | 15 | Noah Kim out 3 days: **3** | 50 − 3 = **47** | 47 × 0.5 = **23.5** |
    | 16 | Holiday, 2 days × 5 engineers = 10, plus Olivia Grant out 5 days = 5: **15** | 50 − 15 = **35** | 35 × 0.5 = **17.5** |
    | 17 | Holiday, 1 day × 5 engineers: **5** | 50 − 5 = **45** | 45 × 0.5 = 22.5, plus about 2 from Wes = **24.5** |
    | **Total** | | | 23.5 + 17.5 + 24.5 = **65.5** |

    Wes Turner is new, so he isn't counted in the engineer-days. In Sprint 16 he's still learning (0 points); in Sprint 17 he adds about 2 points on top.

    **Step 2: what's left for Card Controls.** The 65.5 points are for *all* the team's work. Take away what has to come first:

    | | Points |
    |---|:-:|
    | The team's points in Sprints 15 to 17 | 65.5 |
    | Online Account Opening, still to do | − 9 |
    | Spending Insights, still to do | − 5 |
    | Bugs and support, about 10% of 65.5 | − 6.5 |
    | **Left for Card Controls** | **45**, which is 45 ÷ 3 = **15 a sprint** |

    **Step 3: the verdict. Out of reach.** Card Controls needs 105 points, and the team has about 45 for it. Even if the team dropped all its other work, its 65.5 points are still far short of 105. So the real question becomes: what can members have by Sprint 17?

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Capacity is what's left after the subtractions</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-account-group-outline: **Team's points** <em class="hp-big">65.5</em> <small>Sprints 15 to 17, after time off</small></div>
<div class="hp-op">−</div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-briefcase-check-outline: **Promised work** <em class="hp-big">9 + 5</em> <small>Online Account Opening, Spending Insights</small></div>
<div class="hp-op">−</div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-bug-outline: **Bugs and support** <em class="hp-big">6.5</em> <small>about 10%</small></div>
<div class="hp-op">=</div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-credit-card-lock-outline: **Card Controls** <em class="hp-big">≈ 45</em> <small>15 a sprint, not the 35 Dana needs</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">The usual mistake is "25 a sprint, so 75 points." **Forecast with what's left.**</p>
</div>

<div class="quiz quick" markdown>

**Digital Accounts' plan for Sprint 16 assumes the usual 25 points, "because the team is so steady." What's wrong with that?**

- [ ] Nothing: five steady sprints make 25 safe to plan with
- [x] It ignores the holiday and Olivia Grant's five days out
- [ ] It should use 26, the team's best recent sprint

<div class="quiz-why" markdown>
Sprint 16 loses 15 engineer-days: 10 for the 2-day holiday (2 days × 5 engineers) and 5 for Olivia Grant. That leaves 35 engineer-days, or about 35 × 0.5 = 17.5 points, for all of the team's work. A steady history tells you what a *normal* sprint delivers, and Sprint 16 isn't normal. **Try it:** look for Olivia Grant's five days on Sprint 16's **Capacity** tab. They aren't there: the tab holds only what someone typed in.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My worksheet gives about 65 points in Sprints 15 to 17, and about 45 (15 a sprint) left for Card Controls

!!! takeaway "Takeaway"
    Velocity is what a team finishes in a normal sprint. Capacity is what's left after time off, promised work and support. Forecast with capacity.

## Part 2 — Forecast in the sandbox

**The question:** if Card Controls gets 15 points a sprint, which stories will be done by the end of Sprint 17?

**How the forecast tool works.** You type one velocity, and the tool assumes the team finishes that many points in *every* sprint. It goes down the backlog from the top, keeping a running total of Story Points, and draws a line for each sprint:

- the **Sprint 15** line where the running total would go past 1 × your velocity,
- the **Sprint 16** line where it would go past 2 × your velocity,
- the **Sprint 17** line where it would go past 3 × your velocity, and so on.

Everything above a sprint's line is forecast to be done by the end of that sprint. For example, at velocity 15, the first two stories add up to 8 + 5 = 13 points. The third story would take the total to 21, past 15, so the Sprint 15 line goes after the second story.

The tool uses only three things: backlog order, Story Points and the number you type. It doesn't read the **Capacity** tab, which is why you worked out the number yourself in Part 1.

1. **Boards › Backlogs**, team `P## Sandbox`, **Stories** level.
2. **View options**: turn **Forecasting** On, and **Parents**, **In Progress Items**, **Completed Child Items** and **Side Pane** Off. Clear any filter: Forecasting is unavailable while a filter is on.
3. Check that `Card lock and unlock service and API`, the first story of the planning copy, is at the top. The forecast counts from the top, so any other story above it would use up points first. If another sandbox story is above it, right-click that story › **Move to position...** and move it below the planning copy.
4. In the blue banner **Forecasting based on velocity of**, type `25`.

Blue lines appear between stories. The first is labelled **Sprint 15**: the tool always starts with the sprint after the current one.

!!! challenge "Challenge: Three velocities, three answers"
    Run the forecast at **25** (the team's average), **20** and **15** (your capacity for Card Controls). For each, write down how many points sit above the **Sprint 17** line, and whether the whole MVP is above it. Which forecast would you show Dana?

    The **MVP** (minimum viable product) is the smallest set of stories worth releasing to members: here, eight must-have stories worth 44 points. They are #1 to #4 and #6 to #9 in the backlog's **Order** column. Story #5 is nice to have, not a must-have.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    **Where does the Sprint 17 line go?** Sprint 17 is the third sprint the tool counts (15, 16, then 17). So by the end of Sprint 17, it has allowed three sprints' worth of points: 3 × the velocity you typed.

    | Velocity you type | Points allowed by the end of Sprint 17 |
    |:-:|:-:|
    | 25 | 3 × 25 = **75** |
    | 20 | 3 × 20 = **60** |
    | 15 | 3 × 15 = **45** |

    Add up the Story Points column from the top of the backlog. The Sprint 17 line falls under the last story where your running total is still at or below the number in the table. Which velocity did Part 1 give you?

    <figure class="hp-shot" data-shot="lab09-hint-forecast-options" markdown>
    <div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories › View options</span></div>

    ![The View options panel, opened from the sliders icon: Forecasting On, everything else Off, Side Pane Off. The blue banner reads Forecasting based on velocity of 25.](../assets/shots/lab09-hint-forecast-options.png){ loading=lazy }

    <figcaption markdown>**View options** (the sliders icon): **Forecasting** On, everything else Off. Type the velocity in the blue banner. In this picture, five Lab 1 stories still sit above `Card lock and unlock service and API`: move them below it first (step 3).</figcaption>
    </figure>

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    The running total adds each story's points to the ones above it. The Sprint 17 line falls under the last story whose running total fits the points allowed: 45 at velocity 15, 60 at 20, and 75 at 25.

    | # | Story | Points | Running total | Sprint 17 line falls here at velocity… |
    |:-:|---|:-:|:-:|---|
    | 1 | Card lock and unlock service and API | 8 | 8 | |
    | 2 | Lock and unlock a card in online banking and the app | 5 | 13 | |
    | 3 | Real-time card status sync with card processor | 8 | 21 | |
    | 4 | Travel notice self-service | 5 | 26 | |
    | 5 | Travel notice auto-expiry and reminders *(nice to have)* | 3 | 29 | |
    | 6 | Card control change notifications | 5 | 34 | |
    | 7 | Card controls audit trail | 5 | 39 | |
    | 8 | Accessibility review for card controls | 3 | **42** | **15** (45 points) |
    | 9 | Fraud team view of member-locked cards | 5 | 47 | |
    | 10 | Spending limits by category | 8 | **55** | **20** (60 points) |
    | 11 | Merchant category blocking | 13 | 68 | |
    | 12 | International transaction toggle | 5 | **73** | **25** (75 points) |

    **What each velocity says:**

    - **At 25**, 73 points are done by Sprint 17. The whole MVP (stories #1 to #9) is done.
    - **At 20**, 55 points are done by Sprint 17. The whole MVP is still done.
    - **At 15**, only 42 points are done by Sprint 17. After story #8 the running total is 42; story #9 would take it to 47, past the 45 allowed. So MVP story #9 is a sprint late.

    **Show Dana 15**, because it's the only number Part 1 supports. Even 15 is a little generous for Sprint 16. The tool gives Card Controls the same 15 points every sprint, but in Sprint 16 the whole team has only 17.5 points, and some of those go to Online Account Opening (due that sprint) and to bugs.

<figure class="hp-shot" data-shot="lab09-forecast-15" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories · Forecasting at velocity 15</span></div>

![Each blue line ends a sprint and is labelled at its last story. At 15, the Sprint 17 line falls under Accessibility review, and the MVP story Fraud team view of member-locked cards is a sprint late.](../assets/shots/lab09-forecast-15.png){ loading=lazy }

<figcaption markdown>At 15, the **Sprint 17** line falls under *Accessibility review*. MVP story *Fraud team view* is a sprint late.</figcaption>
</figure>

<div class="quiz quick" markdown>

**A colleague wants to show Dana the forecast at 20, "halfway between the average and the worst case." What's the problem?**

- [ ] It's too cautious for a team whose velocity is this steady
- [ ] At 20 the MVP misses, so it's bad news either way
- [x] Nothing supports 20; your capacity worksheet supports 15

<div class="quiz-why" markdown>
Your worksheet gives 15. Nothing gives 20: it's a compromise between the number you hoped for and the number you worked out, and it promises Dana 55 points she won't get. It's tempting because at 20 the whole MVP fits.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] By Sprint 17: 73 points at 25, 55 at 20 and 42 at 15, and I can say why 15 is the one to show Dana

!!! takeaway "Takeaway"
    The forecast tool trusts whatever velocity you type. Type the capacity you worked out, not the team's average.

## Part 3 — Answer Dana

**The question:** what do you tell Dana? You need a short answer she can act on: what members can have by Sprint 17, how sure you are, and what she needs to decide. This table sums up what the lab finds. Parts 4 and 5 are optional, so their results are included here for you to use now.

| | What you found |
|---|---|
| Capacity (Part 1) | About **45** points for Card Controls, 15 a sprint. Dana's request needs 105 |
| Forecast (Part 2) | At 15, **42** points are done by Sprint 17. MVP story #9 is a sprint late |
| Reorder (Part 4) | Move one nice-to-have story below the MVP and the whole **44**-point MVP fits, with about **1** point to spare. **Four** stories have no estimate yet |
| Team backlog at 25 (Part 5) | Forecasting the real backlog at the team's average promises **55** points: 10 more than the team has |

Before you can send anything, a second message arrives.

<div class="msg" data-initials="DW" data-tone="navy" markdown>
<p class="msg-head"><strong>Dana Whitfield</strong><span>EVP, Member Experience · 11:52 AM</span></p>

If Digital Accounts can't do all of it, **give it to Mobile Banking**. They have the highest velocity in the program. Problem solved?
</div>

<div class="quiz quick" markdown>

**Which reply to Dana holds up?**

- [ ] "Yes: Mobile's 44 points a sprint is nearly double Digital Accounts' 25."
- [x] "Points aren't comparable across teams, and Mobile is our most overloaded team. Here's a better option."
- [ ] "No: Mobile Banking doesn't work on cards."

<div class="quiz-why" markdown>
Each team sizes stories its own way, so one team's points don't compare with another's. Mobile's points went up while the number of stories it finished stayed flat ([Lab 6](../day-2/lab-06-which-team-needs-help.md)). It delivered 71% of its plan last sprint, and it already owns Check Deposit and Fraud Alerts. A team new to the code also starts slowly. Answer a resourcing idea with evidence and a better option, not just a no.
</div>

</div>

!!! challenge "Challenge: Options, then a recommendation"
    1. **Make a short options table.** Include at least one **scope** option (deliver less), one **resources** option (more or different people) and one **timeline** option (deliver later), plus "say yes and hope" for comparison. For each option, write what members get by Sprint 17, the risk, and **who decides**.
    2. **Write a short note to Dana.** Put the bottom line first, then the decisions you need and who makes each one, then your forecast as a range with its conditions. It's the same shape as [Lab 8](../day-2/lab-08-executive-status-review.md)'s briefing.

    A **range** tells Dana how sure you are, instead of one date that's either right or wrong: what is very likely to be done, what could be done if things go well, and what's out of reach. Its **conditions** are what has to stay true for it to hold, such as "nothing new is added mid-sprint".

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    - Delivering the MVP minus one story gives you real room to spare. Which MVP story could arrive a sprint later and hurt members least?
    - Online Account Opening is due in Sprint 16. Taking people from it just moves the problem somewhere else.
    - `Card lock and unlock service and API` is also the story Fraud Alerts' auto-lock story is waiting for ([Lab 7](../day-2/lab-07-cross-team-bottleneck.md)). Doing it first helps both Features.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (model options and note)"
    | Option | What members get by Sprint 17 | Risk | Who decides |
    |---|---|---|---|
    | **0. Say yes to all of it** | On paper, everything; in practice about 45 of 105 points | A public miss before holiday travel | Nobody, until Sprint 17 |
    | **1. Scope: the MVP**, the rest in PI 5 | Lock and unlock, travel notices, notifications, status sync, audit trail, fraud team view | Tight: 44 points in a 45-point budget, about one point to spare | Dana, with Ben Adeyemi (Digital Accounts' Product Owner) |
    | **2. Scope: MVP minus one** (fraud team view a sprint later) | All the controls members use themselves | Low: 44 − 5 = 39 points in 45, about six to spare | Dana and Simone (the fraud team is Simone's) |
    | **3. Resources: move it to Mobile** | Probably less, not more | A new team must learn the code first, and Mobile is already overloaded | Dana, but don't recommend it |
    | **4. Timeline: keep all of it, move the date** | The MVP, as in option 1 | 105 − 45 = 60 points are left after Sprint 17. Even if the team spends all 25 points a sprint on it, that takes Sprints 18, 19 and 20, after holiday travel, and four stories still have no estimate | Dana |

    **Recommend option 1, and keep option 2 ready in case the spare point disappears.** Option 1 gives members everything on the must-have list; option 2 is your fallback if anything slips.

    > **Bottom line.** We can't deliver all of Instant Card Controls by Sprint 17: it's 105 points plus four unestimated stories, and Digital Accounts has about 45 points for it. We *can* deliver the MVP, including card lock and travel notices, by Sprint 17, and I recommend we commit to that.
    >
    > **Decisions needed.** (1) Approve the MVP as the Sprint 17 commitment, with the rest in PI 5. (2) Keep Online Account Opening's Sprint 16 date protected. (3) Ask Ben Adeyemi to estimate the four unestimated stories this week.
    >
    > **Forecast, as a range.** MVP by Sprint 17: achievable but tight, with about one point to spare, as long as the promised work finishes as planned and nothing is added mid-sprint. MVP minus the fraud team view: very likely. Everything: Sprint 20 at the earliest.
    >
    > **Why not Mobile Banking.** Points aren't comparable across teams, and Mobile is already our most stretched team. I'll re-run this forecast every sprint and tell you as soon as the spare point is gone.

!!! deliverable "Deliverable"
    `/Training/P##/Card Controls Outlook`, with your bottom line, the decisions you need from Dana, your forecast as a range with its conditions, your options table and, as an appendix, your capacity worksheet.

!!! checkpoint "Checkpoint"
    - [ ] My note opens with the bottom line, asks Dana for specific decisions with owners, and gives a range with conditions

!!! takeaway "Takeaway"
    Answer "can we?" with a range, its conditions and a better option. Don't fix a deadline by moving work to the team that only looks fastest.

## Part 4 — Reshape the scope

**The question:** can the whole MVP fit by Sprint 17 without anyone working harder? At velocity 15 it misses by one story: #9 lands a sprint late. Before you report that, check the backlog order. The forecast fills each sprint from the top, so the order decides what fits.

!!! challenge "Challenge: Make the MVP fit"
    In your sandbox, with Forecasting at **15**:

    1. Tag the eight MVP stories (#1 to #4 and #6 to #9) `MVP`. Then change the order, without changing any estimate, so the whole MVP is above the **Sprint 17** line.
    2. Then drag #17, `Recurring payment exceptions when a card is locked`, to the top. What happens to the lines? Why?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Select the MVP stories (Ctrl-click), right-click › **Edit**, and set **Tags (Add)** to `MVP`. Then look for the one untagged story sitting among the MVP stories. For #17, look at its Story Points.

    <figure class="hp-shot" data-shot="lab09-hint-context-menu" markdown>
    <div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories · stories selected, right-click</span></div>

    ![Four selected stories and their right-click menu, with Edit and Move to position highlighted.](../assets/shots/lab09-hint-context-menu.png){ loading=lazy }

    <figcaption markdown>Ctrl-click to select several stories, then right-click. **Edit** changes them all at once; **Move to position...** reorders without dragging.</figcaption>
    </figure>

    <figure class="hp-shot" data-shot="lab09-hint-bulk-tag" markdown>
    <div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Right-click › Edit › Edit work items</span></div>

    ![The Edit work items dialog: Field Tags (Add), Value MVP, with the suggestion Use "MVP".](../assets/shots/lab09-hint-bulk-tag.png){ loading=lazy }

    <figcaption markdown>Field **Tags (Add)**, value `MVP`, then **OK**. **Use "MVP"** means the tag is new, so you're creating it.</figcaption>
    </figure>

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    **The MVP fits.** Move #5, `Travel notice auto-expiry and reminders` (3 points), to just below #9. Now the first eight stories are exactly the MVP.

    Why that works: #5 was sitting inside the MVP, adding 3 points to the running total of every story below it. With #5 moved out of the way, #9's running total drops from 47 to 44, which is under the 45 points allowed by the end of Sprint 17 at velocity 15. The whole MVP, **44 points**, now fits. That leaves only one point to spare, so in practice there's no buffer.

    **The trap.** #17 has no Story Points, so the lines don't move: the tool counts it as zero. But what happens to a member's recurring bills when their card is locked may well be a must-have. Drag it back.

<figure class="hp-shot" data-shot="lab09-forecast-mvp-reordered" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories · Forecasting at 15, MVP tagged, one story moved</span></div>

![No estimate changed. Moving one nice-to-have story below the MVP pulls the whole MVP above the Sprint 17 line: 44 points in a 45-point budget.](../assets/shots/lab09-forecast-mvp-reordered.png){ loading=lazy }

<figcaption markdown>No estimate changed: moving one nice-to-have story pulls the whole MVP above the **Sprint 17** line.</figcaption>
</figure>

<div class="quiz quick" markdown>

**You drag an unestimated story to the top of the backlog, and the forecast lines don't move. What's the right conclusion?**

- [ ] The story is small enough not to matter
- [ ] The forecast already allows for it
- [x] The tool counts it as zero, so you can't know if it fits until it's estimated

<div class="quiz-why" markdown>
A story with no estimate adds nothing to the total. So "it all fits" can just mean "we haven't estimated the hard parts yet." Before you quote a forecast, count the stories in it that have no estimate.
</div>

</div>

!!! takeaway "Takeaway"
    Backlog order decides what fits, so changing the order is a scope decision. A story with no estimate is never as free as the forecast makes it look.

## Part 5 — Run the naive forecast on the real backlog

**The question:** what would you have told Dana if you'd skipped Parts 1 and 2? Most people run the tool on the team's real backlog at the team's average velocity. Try it and see what it gets wrong.

1. **Boards › Backlogs**, team `Digital Accounts`, **Stories**. Set the same **View options** as in Part 2 (they change only your own screen) and type a velocity of `25`. **Don't drag anything.**
2. When you've finished, turn **Forecasting** Off again.

!!! challenge "Challenge: Spot the blind spots"
    How many Card Controls points sit above the Sprint 17 line? List every reason this forecast is more optimistic than your Part 1 number.

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    At 25, the tool allows 3 × 25 = **75 points** by the end of Sprint 17. The first line is labelled **Sprint 15**, and above it sit the rest of Online Account Opening and Spending Insights: **20 points**, including two stories that are *planned for Sprint 14*. Card Controls gets what's left of the 75: 75 − 20 = **55 points** by Sprint 17. That's ten more than the honest 45 from Part 1. Why it's too optimistic:

    - **It skips the current sprint and ignores which sprint a story is planned for.** Only backlog order and Story Points count.
    - **It ignores work in progress.** Active and Resolved stories don't use up any capacity.
    - **It uses the same velocity for every sprint**, so it knows nothing about holidays or absences.
    - **It counts unestimated stories as zero** and **sets nothing aside** for bugs and support.

<figure class="hp-shot" data-shot="lab09-real-backlog-forecast" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Digital Accounts › Stories · Forecasting at 25 (In Progress Items off)</span></div>

![The naive forecast never shows Sprint 14. Two stories planned for Sprint 14 sit in the first group, labelled Sprint 15, with the rest of the promised work. Card Controls then gets 55 points by the Sprint 17 line, ten more than the honest 45.](../assets/shots/lab09-real-backlog-forecast.png){ loading=lazy }

<figcaption markdown>Two stories *planned* for Sprint 14 sit in the first group, labelled **Sprint 15**.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Two stories planned for Sprint 14 show up above the line labelled Sprint 15. What is the tool doing?**

- [x] Ignoring sprint assignments, and filling sprints from the next one in backlog order
- [ ] Moving stories that will slip out of Sprint 14
- [ ] Putting stories with no sprint first

<div class="quiz-why" markdown>
The tool reads only backlog order, Story Points and the velocity you type. It never looks at Iteration Path, so it doesn't know what's already planned. Run this way, it tells a sponsor what she hoped to hear.
</div>

</div>

!!! takeaway "Takeaway"
    Know what the forecast tool ignores before you quote it. Run on the real backlog at the team's average, it tells a sponsor what she hoped to hear.

## Knowledge check

<div class="quiz" markdown>

**At velocity 25, the forecast shows 12 Card Controls stories done by Sprint 17. Why shouldn't you take that to Dana?**

- [ ] The forecast tool can't see beyond two sprints
- [x] 25 is the team's whole velocity in a normal sprint; Card Controls gets about 15 after time off, promised work and bugs
- [ ] Digital Accounts' velocity is too stable to trust
- [ ] The forecast tool only works for Features, not stories

<div class="quiz-why" markdown>
The capacity worksheet turns "the team does 25 a sprint" into "this Feature gets about 45 over three sprints." The tool can't do that subtraction for you.
</div>

</div>

<div class="quiz" markdown>

**Midway through Sprint 15, Spending Insights needs more than the 5 points you set aside. Your note said the MVP fits if the promised work finishes as planned. What do you do?**

- [ ] Wait and report it at the end of Sprint 17
- [ ] Ask the team to make it up with overtime
- [ ] Quietly move one MVP story to PI 5
- [x] Re-run the forecast and tell Dana, with a fallback ready

<div class="quiz-why" markdown>
Your forecast depended on a condition, and that condition just broke. With about one point to spare, any extra promised work comes straight out of the MVP. Dropping scope is Dana's decision, so tell her now and bring a fallback such as MVP minus one.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. When did someone last ask you "can we do all of it by…?" How did you answer, and how did it turn out?
    2. How many items in your biggest backlog have no estimate? What would your forecast say if they were estimated?
    3. Which of your teams would you call "slow"? Is it slow, or predictable?

!!! bonus "Extra knots"
    1. **Estimate the unknowns.** Give the four unestimated stories rough estimates in the sandbox, put the original order back, and forecast at 25. How many sprints of Digital Accounts' *entire* capacity does the full scope need?
    2. **Protect the story another team needs.** Fraud Alerts' auto-lock story needs `Card lock and unlock service and API` by Sprint 16. At 15, which sprint is it done in? Draft a one-line message to Hannah Cole (Mobile Banking's Product Owner) and Ben Adeyemi (Digital Accounts' Product Owner) so they agree that date, instead of each assuming it.

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes:

    1. **Turn a velocity into a capacity.** Take one team's average velocity, then subtract team days off, known absences, promised work and about 10% for bugs and support.
    2. **Run the forecast at two velocities**, the average and your capacity. The gap between the two lines is your range. Don't drag anything.
    3. **Count the blanks before you quote a date.** Count the stories with no Story Points in the Feature you're most likely to be asked about, and ask who will estimate them this week.

## Key takeaways

- **Capacity, not velocity.** Velocity is what a team finishes in a normal sprint. Subtract time off, promised work and support, and forecast with what's left.
- **The tool trusts what you type.** It uses only one velocity, backlog order and Story Points, so type the capacity you worked out, not the team's average.
- **Order decides what fits.** Moving one nice-to-have story below the MVP turned a miss into a fit. A story with no estimate is never as free as it looks.
- **Know the blind spots.** The tool skips the current sprint and ignores work in progress, sprint assignments, absences and unestimated stories.
- **Answer with a range and options.** A range with conditions is something a sponsor can act on. Don't move work to the "fastest" team: points don't compare across teams, and that team is usually the busiest.
