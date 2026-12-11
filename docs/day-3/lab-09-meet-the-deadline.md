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

    **Instant Card Controls** lets members lock and unlock a card and set travel notices from the app. It's Digital Accounts' Feature, tagged `leadership-ask`, and hasn't started: 20 stories, 105 estimated points, and four stories with no estimate. Dana wants all of it by the end of Sprint 17, before holiday travel.

    **Done looks like:** a capacity number you can defend line by line (Part 1), a forecast at that capacity (Part 2), and a note to Dana with a range and options (Part 3).

<div class="msg" data-initials="DW" data-tone="navy" markdown>
<p class="msg-head"><strong>Dana Whitfield</strong><span>EVP, Member Experience · 8:06 AM</span></p>

Welcome to the hot seat. Members need Instant Card Controls before holiday travel: lock a lost card, tell us they're traveling, the works. **All of it, by the end of Sprint 17.** Can we do it? I'd like a yes, but I'll take a true answer.
</div>

## What you'll walk away with

- Turn velocity and availability into a capacity number you can defend, line by line
- Run the backlog forecast tool with an honest velocity, and read its lines
- Answer "can we?" with a range, conditions and options, and turn down the "fastest team" fix with evidence

## Before you set sail

- **Your sandbox:** team `P## Sandbox` holds `P## - Instant Card Controls (planning copy)`: the real Feature's 20 stories, same points and order, no sprints. **Reorder, tag and re-estimate these freely.** (This lab drops the `P## - ` prefix when it names a story.)
- **Read only:** `Digital Accounts` and `Mobile Banking`. View options and report settings are per user.
- **Time-box:** 30 minutes: Part 1 (8 minutes), Part 2 (12), Part 3 (10). Parts 4 and 5 are Extra knots.

!!! warning "Two backlogs, two rules"
    In your **sandbox** backlog, drag, tag and estimate as you like. On **Digital Accounts'** backlog you only look: dragging a story there re-ranks it for everyone in the room.

## Part 1 — Work out the real capacity

**The question:** how much will Card Controls actually get in Sprints 15 to 17?

Start from history. Digital Accounts' **Velocity** report (**Backlogs** › **Analytics**, by **Sum of Story Points**) shows **24, 26, 25, 24, 26** points completed in Sprints 9 to 13, against plans of 25 to 27: a steady **25** a sprint, for *all* its work. Dana's request needs **35** a sprint for Card Controls alone (105 points over Sprints 15 to 17; Sprint 14 is already under way). A team that varies by two points a sprint is predictable, not slow.

<figure class="hp-shot" data-shot="lab09-da-velocity" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Digital Accounts › Analytics › Velocity (Sum of Story Points)</span></div>

![Five completed sprints: 24, 26, 25, 24, 26. The Average Velocity card reads 25 and leaves the in-progress Sprint 14 out.](../assets/shots/lab09-da-velocity.png){ loading=lazy }

<figcaption markdown>Five completed sprints: **24, 26, 25, 24, 26**. Average Velocity: **25**.</figcaption>
</figure>

But 25 assumes all five delivery engineers (the team's availability page, step 1 below, lists them) are present, and these three sprints have a holiday, a vacation, an absence and a new hire. **Capacity** is what's left once you subtract who's out and what else is promised.

!!! predict "Make a call"
    Guess **how many points Card Controls will get** across Sprints 15 to 17, and whether Dana's request is **late, tight or out of reach**.

1. Open **Overview › Wiki** › `Teams` › `Digital Accounts Availability`: who is out, when, and who joins.
2. Open **Boards › Sprints**, `Digital Accounts`, `Sprint 16`, **Capacity** tab. Look, but don't **Save**. (The backlog's forecast never reads this tab: you type its velocity yourself.)

<figure class="hp-shot" data-shot="lab09-capacity-s16" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Sprints › Digital Accounts › Sprint 16 › Capacity</span></div>

![Team days off: 2 days, and the header already says 8 work days, not 10. The two-day holiday is recorded, but no one's personal time off is: that's what the wiki page is for.](../assets/shots/lab09-capacity-s16.png){ loading=lazy }

<figcaption markdown>The holiday is recorded (**8 work days**, not 10), but no one's personal time off is: that's what the wiki page is for.</figcaption>
</figure>

**Convert days to points.** Five engineers for ten working days is **50 engineer-days**, and a normal sprint completes about **25 points**, so each engineer-day is worth about **0.5 points**. Now you can price each absence on its own line, and anyone who doubts the total can check a line.

!!! challenge "Challenge: The capacity worksheet"
    1. **Gross capacity.** For each sprint, subtract the lost engineer-days from 50 and multiply by 0.5.
    2. **Card Controls' share.** Subtract what Digital Accounts must deliver first: the rest of **Online Account Opening** (committed, due end of Sprint 16), the rest of **Spending Insights** (committed, due end of Sprint 15), and bugs and support.
    3. **The judgment.** Compare what's left with Dana's 105 points: late, tight or out of reach?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    - Sprint 15: Noah Kim is out 3 days.
    - Sprint 16: a 2-day company holiday for everyone, and Olivia Grant is out 5 days. Wes Turner joins, ramping up: count about 0 points from him.
    - Sprint 17: a 1-day holiday for everyone; Wes adds about 2 points.
    - After Sprint 14, Online Account Opening has **9 points** left and Spending Insights **5**. Reserve about **10%** for bugs and support.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | Sprint | Days lost | Available | Points |
    |---|---|:-:|:-:|
    | 15 | Noah Kim, 3 | 47 | **23.5** |
    | 16 | Holiday 2 × 5 = 10; Olivia Grant, 5 | 35 | **17.5** |
    | 17 | Holiday 1 × 5 = 5; plus Wes about 2 points | 45 | **24.5** |
    | **Total** | | | **65.5** |

    Then 65.5 − 9 (Online Account Opening) − 5 (Spending Insights) − 6.5 (10% for bugs) ≈ **45 for Card Controls, 15 a sprint**.

    **So what? Full scope isn't late. It's impossible.** Even if Digital Accounts dropped everything else, 65 is not 105. The question becomes "what can members have by Sprint 17?"

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Capacity is what's left after the subtractions</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-account-group-outline: **Gross capacity** <em class="hp-big">65.5</em> <small>Sprints 15 to 17, minus who's out</small></div>
<div class="hp-op">−</div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-briefcase-check-outline: **Committed Features** <em class="hp-big">9 + 5</em> <small>Online Account Opening, Spending Insights</small></div>
<div class="hp-op">−</div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-bug-outline: **Bugs and support** <em class="hp-big">6.5</em> <small>about 10% of capacity</small></div>
<div class="hp-op">=</div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-credit-card-lock-outline: **Card Controls** <em class="hp-big">≈ 45</em> <small>15 a sprint, not Dana's 35</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">"25 a sprint, so 75" is the most common forecast there is. **Forecast with what's left.**</p>
</div>

<div class="quiz quick" markdown>

**Digital Accounts' plan for Sprint 16 assumes the usual 25 points, "because the team is so steady." What's wrong with that?**

- [ ] Nothing: five steady sprints make 25 safe to plan with
- [x] It ignores the holiday and Olivia Grant's five days out
- [ ] It should use 26, the team's best recent sprint

<div class="quiz-why" markdown>
Sprint 16 loses 15 engineer-days, which leaves about 17.5 points for all of the team's work. Steady history tells you the rate for a *normal* sprint. **Try it:** look for Olivia Grant's five days on Sprint 16's **Capacity** tab. They aren't there: the tab holds only what someone typed in.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My worksheet gives about 65 points in Sprints 15 to 17, and about 45 (15 a sprint) left for Card Controls

!!! takeaway "Takeaway"
    Velocity is the rate for a normal sprint; capacity is what's left after absences, committed work and support, so forecast with capacity.

## Part 2 — Forecast in the sandbox

**The question:** at an honest velocity, which Card Controls stories land by Sprint 17? The forecast tool walks the backlog in order, adds up Story Points, and draws a line wherever the velocity you type runs out for a sprint.

1. **Boards › Backlogs**, team `P## Sandbox`, **Stories** level.
2. **View options**: **Parents**, **In Progress Items**, **Completed Child Items** and **Side Pane** Off; **Forecasting** On. Clear any filter: a filter disables Forecasting.
3. Check that `Card lock and unlock service and API`, the first planning-copy story, is at the top. If another sandbox item sits above it, right-click › **Move to position...** and send it below the planning copy.
4. In the banner **Forecasting based on velocity of**, type `25`.

A blue line appears under the last story that fits in each sprint, starting with **Sprint 15**: the tool starts at the sprint *after* the current one.

!!! challenge "Challenge: Three velocities, three answers"
    Run the forecast at **25**, **20** and **15**. For each, record the points that land by Sprint 17 and whether the whole MVP lands. The MVP (minimum viable product: the must-haves) is eight stories, #1 to #4 and #6 to #9 (44 points); #5 is a "should". Which would you show Dana?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Three sprints at one velocity make one budget: 75, 60 or 45 points. Keep a running total down the Story Points column. Which velocity matches Part 1?

    <figure class="hp-shot" data-shot="lab09-hint-forecast-options" markdown>
    <div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories › View options</span></div>

    ![The View options panel, opened from the sliders icon: Forecasting On, everything else Off, Side Pane Off. The blue banner reads Forecasting based on velocity of 25.](../assets/shots/lab09-hint-forecast-options.png){ loading=lazy }

    <figcaption markdown>**View options** (the sliders icon): **Forecasting** On, everything else Off. Type the velocity in the blue banner. Here five Lab 1 stories still sit above `Card lock and unlock service and API`: move them below it first (step 3).</figcaption>
    </figure>

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | # | Story | Points | Running total | Sprint 17 line at… |
    |:-:|---|:-:|:-:|---|
    | 1 | Card lock and unlock service and API | 8 | 8 | |
    | 2 | Lock and unlock a card in online banking and the app | 5 | 13 | |
    | 3 | Real-time card status sync with card processor | 8 | 21 | |
    | 4 | Travel notice self-service | 5 | 26 | |
    | 5 | Travel notice auto-expiry and reminders *(should)* | 3 | 29 | |
    | 6 | Card control change notifications | 5 | 34 | |
    | 7 | Card controls audit trail | 5 | 39 | |
    | 8 | Accessibility review for card controls | 3 | **42** | **15** (budget 45) |
    | 9 | Fraud team view of member-locked cards | 5 | 47 | |
    | 10 | Spending limits by category | 8 | **55** | **20** (budget 60) |
    | 11 | Merchant category blocking | 13 | 68 | |
    | 12 | International transaction toggle | 5 | **73** | **25** (budget 75) |

    At 25 and 20, the whole MVP lands. At **15** it doesn't: MVP story #9 misses. **Show Dana 15**, the only velocity Part 1 supports. Even then, the Sprint 16 line is optimistic: the tool uses one velocity for every sprint, but Sprint 16 has only 17.5 points for *all* the team's work.

<figure class="hp-shot" data-shot="lab09-forecast-15" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories · Forecasting at velocity 15</span></div>

![Each blue line closes a sprint, labelled at its last story. At an honest 15, the Sprint 17 line falls under Accessibility review, and MVP story Fraud team view of member-locked cards lands a sprint late.](../assets/shots/lab09-forecast-15.png){ loading=lazy }

<figcaption markdown>At an honest 15, the **Sprint 17** line falls under *Accessibility review*, and MVP story *Fraud team view* lands a sprint late.</figcaption>
</figure>

<div class="quiz quick" markdown>

**A colleague wants to show Dana the forecast at 20: "It's halfway between the average and the worst case." What's the problem?**

- [ ] It's too cautious for a team whose velocity is this steady
- [ ] At 20 the MVP misses, so it's bad news either way
- [x] Nothing supports 20; your capacity worksheet supports 15

<div class="quiz-why" markdown>
Fifteen comes from your worksheet. Twenty splits the difference between a hope and a fact, and shows Dana 55 points she won't get. At 20 the MVP lands, which is exactly why it's tempting.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I have 73, 55 and 42 points by Sprint 17 at 25, 20 and 15, and I can say why 15 is the honest one

!!! takeaway "Takeaway"
    The forecast tool is only as honest as the velocity you type, so type the capacity you worked out, not the team's average.

## Part 3 — Answer Dana

**The question:** what do you tell Dana? Here's everything the lab finds. Parts 4 and 5 are Extra knots, so their results are here for you to use now:

| | What you found |
|---|---|
| Capacity | About **45** points (15 a sprint) for Card Controls; Dana's ask needs 105 |
| Forecast | At 15, **42** points land by Sprint 17, and MVP story #9 misses |
| Reshape (Part 4) | Reordered, the **44**-point MVP fits, with about **1** point of buffer. **Four** stories are unsized |
| Naive run (Part 5) | Forecasting the real backlog at 25 promises **55**, ten too many |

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
Mobile's points climbed while its story count stayed flat ([Lab 6](../day-2/lab-06-which-team-needs-help.md)), it delivered 71% of plan last sprint, and it already owns Check Deposit and Fraud Alerts. A team new to a codebase also starts slowly: adding people to late work tends to make it later. Answer a resourcing idea with evidence and a better option, not just a no.
</div>

</div>

!!! challenge "Challenge: Options, then a recommendation"
    1. Build a short options table: at least one **scope**, one **resources** and one **timeline** option, plus "say yes and hope" as a baseline. For each: what members get by Sprint 17, the risk, and **who decides**.
    2. Write your note in [Lab 8](../day-2/lab-08-executive-status-review.md)'s shape: bottom line, decisions with named owners, then a forecast as a range with its conditions.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    - "MVP minus one" buys a real buffer: which MVP story could follow a sprint later with the least harm to members?
    - Online Account Opening is due in Sprint 16. Taking capacity from it moves a problem; it doesn't solve one.
    - `Card lock and unlock service and API` is also the predecessor Fraud Alerts' auto-lock story waits on ([Lab 7](../day-2/lab-07-cross-team-bottleneck.md)). Putting it first helps two Features.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (model options and note)"
    | Option | What members get by Sprint 17 | Risk | Who decides |
    |---|---|---|---|
    | **0. Say yes to all of it** | On paper, everything; in practice about 45 of 105 points | A public miss before holiday travel | Nobody, until Sprint 17 |
    | **1. Scope: the MVP**, the rest in PI 5 | Lock and unlock, travel notices, notifications, status sync, audit trail, fraud team view | About one point of buffer | Dana, with Ben Adeyemi |
    | **2. Scope: MVP minus one** (fraud team view a sprint later) | All the member-facing controls | Low; about six points of buffer | Dana and Simone |
    | **3. Resources: move it to Mobile** | Probably less, not more | Ramp-up; destabilizes Mobile | Dana, but don't recommend it |
    | **4. Timeline: all of it, later** | Nothing beyond the MVP | The rest lands in Sprint 20 at the earliest | Dana |

    **Recommend option 1, with option 2 ready the moment the buffer goes.**

    > **Bottom line.** We can't deliver all of Instant Card Controls by Sprint 17: it's 105 points plus four unsized stories, and Digital Accounts has about 45 points for it. We *can* deliver the member-facing MVP, including card lock and travel notices, by Sprint 17, and I recommend we commit to that.
    >
    > **Decisions needed.** (1) Approve the MVP as the Sprint 17 commitment, the rest in PI 5. (2) Keep Online Account Opening's Sprint 16 date protected. (3) Ask Ben Adeyemi to size the four unestimated stories this week.
    >
    > **Forecast, as a range.** MVP by Sprint 17: achievable but tight, about one point of buffer, if the committed work finishes as planned and nothing is added mid-sprint. MVP minus the fraud team view: very likely. Full scope: Sprint 20 at the earliest.
    >
    > **Why not Mobile Banking.** Points aren't comparable across teams, and Mobile is already our most stretched team. I'll re-run this forecast every sprint and tell you the moment the buffer is gone.

!!! deliverable "Deliverable"
    `/Training/P##/Card Controls Outlook`, with your bottom line, the decisions you need from Dana, your forecast as a range with its conditions, your options table and, as an appendix, your capacity worksheet.

!!! checkpoint "Checkpoint"
    - [ ] My note opens with the bottom line, asks Dana for specific decisions with owners, and gives a range with conditions

!!! takeaway "Takeaway"
    Answer "can we?" with a range, its conditions and a better option, and never fix a deadline by handing work to the team that only looks fastest.

## Part 4 — Reshape the scope

**The question:** can the MVP fit without anyone working harder? At 15, it misses by one story. Before you report a miss, ask whether the order is right.

!!! challenge "Challenge: Make the MVP fit"
    In your sandbox, with Forecasting at **15**:

    1. Tag the eight MVP stories `MVP`, then change the order so the **whole MVP lands by Sprint 17** without changing an estimate.
    2. Then drag #17, `Recurring payment exceptions when a card is locked`, to the top. What happens to the lines, and why?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Multi-select the MVP stories, right-click › **Edit**, **Tags (Add)** `MVP`. Then look for the untagged story inside the MVP block. For #17, look at its Story Points.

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
    **The MVP fits.** Drag #5, `Travel notice auto-expiry and reminders` (3 points), to just below #9. The first eight stories are now the MVP, **44 points** inside the 45-point budget: a buffer of about one point, which is effectively none.

    **The trap.** #17 has no Story Points, so the lines don't move: the tool treats it as free. Yet "what happens to a member's recurring bills when their card is locked?" may be an MVP question. Drag it back.

<figure class="hp-shot" data-shot="lab09-forecast-mvp-reordered" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories · Forecasting at 15, MVP tagged, one story moved</span></div>

![No estimate changed. Moving one should story below the MVP pulls the whole MVP above the Sprint 17 line, 44 points in a 45-point budget.](../assets/shots/lab09-forecast-mvp-reordered.png){ loading=lazy }

<figcaption markdown>No estimate changed: moving one *should* story pulls the whole MVP above the **Sprint 17** line.</figcaption>
</figure>

<div class="quiz quick" markdown>

**You drag an unestimated story to the top of the backlog, and the forecast lines don't move. What's the right conclusion?**

- [ ] The story is small enough not to matter
- [ ] The forecast already allows for it
- [x] The tool counts it as zero, so you can't know if it fits until it's sized

<div class="quiz-why" markdown>
A blank adds nothing to the sum. "It all fits" often means "we haven't sized the hard parts yet." Before anyone quotes a forecast, ask how many items in its scope have no estimate.
</div>

</div>

!!! takeaway "Takeaway"
    Backlog order is a scope decision, and an unestimated story is never as free as the forecast makes it look.

## Part 5 — Run the naive forecast on the real backlog

**The question:** what would the tool have said if you'd skipped Parts 1 and 2? Most people run it on the real backlog at the team's average.

1. **Boards › Backlogs**, team `Digital Accounts`, **Stories**. Set the same **View options** as Part 2 (they're yours alone) and a velocity of `25`. **Don't drag anything.**
2. When you've finished, turn **Forecasting** Off again.

!!! challenge "Challenge: Spot the blind spots"
    How many Card Controls points land by Sprint 17 on this forecast? List every reason it's more optimistic than Part 1.

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    The first line reads **Sprint 15**. Above it sit the rest of Online Account Opening and Spending Insights, **20 points**, including two stories *planned for Sprint 14*. Card Controls gets the rest of the 75-point budget: **55 points** by Sprint 17, ten more than the honest 45. The blind spots:

    - **It skips the current sprint** and **ignores sprint assignments**: only backlog order and Story Points matter.
    - **It ignores in-progress work**: Active and Resolved items never compete for capacity.
    - **It uses one velocity for every sprint**, knowing nothing of holidays or absences.
    - **It counts unestimated items as zero** and **reserves nothing** for bugs and support.

<figure class="hp-shot" data-shot="lab09-real-backlog-forecast" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Digital Accounts › Stories · Forecasting at 25 (In Progress Items off)</span></div>

![The naive forecast never shows Sprint 14. Two stories planned for Sprint 14 sit in the first bucket, labelled Sprint 15, with the rest of the committed work. Card Controls then gets 55 points by the Sprint 17 line, ten more than the honest 45.](../assets/shots/lab09-real-backlog-forecast.png){ loading=lazy }

<figcaption markdown>Two stories *planned* for Sprint 14 sit in the first bucket, labelled **Sprint 15**.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Two stories planned for Sprint 14 show up above the line labelled Sprint 15. What is the tool doing?**

- [x] Ignoring sprint assignments, and filling sprints from the next one in backlog order
- [ ] Moving stories that will slip out of Sprint 14
- [ ] Putting stories with no sprint first

<div class="quiz-why" markdown>
The tool reads only backlog order, Story Points and one velocity. It never looks at Iteration Path, so it doesn't know what's already planned. It's a calculator, not an oracle: run naively, it shows a sponsor the answer she hoped for.
</div>

</div>

!!! takeaway "Takeaway"
    Know what the forecast tool ignores before you quote it, because a naive run shows a sponsor the answer she hoped for.

## Knowledge check

<div class="quiz" markdown>

**At velocity 25, the forecast shows 12 Card Controls stories landing by Sprint 17. Why shouldn't you take that to Dana?**

- [ ] The forecast tool can't see beyond two sprints
- [x] 25 is the team's whole velocity in a normal sprint; Card Controls gets about 15 after absences, committed work and bugs
- [ ] Digital Accounts' velocity is too stable to trust
- [ ] The forecast tool only works for Features, not stories

<div class="quiz-why" markdown>
Capacity math turns "the team does 25" into "this Feature gets about 45 over three sprints." The tool can't do that subtraction for you.
</div>

</div>

<div class="quiz" markdown>

**Midway through Sprint 15, Spending Insights needs more than the 5 points you set aside. Your note said the MVP fits if the committed work finishes as planned. What do you do?**

- [ ] Wait and report it at the end of Sprint 17
- [ ] Ask the team to make it up with overtime
- [ ] Quietly move one MVP story to PI 5
- [x] Re-run the forecast and tell Dana, with a fallback ready

<div class="quiz-why" markdown>
A range is only useful with its conditions, and one just broke. With about one point of buffer, extra committed work comes straight out of the MVP. Dropping scope is Dana's decision, so bring her a fallback such as MVP minus one.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. When did someone last ask you "can we do all of it by…?" How did you answer, and how did it turn out?
    2. How many items in your biggest backlog have no estimate? What would your forecast say if they were sized?
    3. Which of your teams would you call "slow"? Is it slow, or predictable?

!!! bonus "Extra knots"
    1. **Size the unknowns.** Give the four unestimated stories placeholder estimates in the sandbox, restore the original order and forecast at 25. How many sprints of Digital Accounts' *entire* capacity does the full scope cost?
    2. **Protect the predecessor.** Fraud Alerts' auto-lock story needs `Card lock and unlock service and API` by Sprint 16. At 15, which sprint does it land in? Draft a one-line message to Hannah Cole and Ben Adeyemi that turns both dates from assumed into agreed.

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes:

    1. **Turn a velocity into a capacity.** Take one team's average velocity, then subtract team days off, known absences, committed work and about 10% for bugs and support.
    2. **Run the forecast at two velocities**, the average and your capacity. The gap between the lines is your range. Don't drag anything.
    3. **Count the blanks before you quote a date.** Count the stories with no Story Points in the Feature you're most likely to be asked about, and ask who will size them this week.

## Key takeaways

- **Capacity, not velocity.** A steady velocity is the rate for a normal sprint. Subtract absences, committed work and support, and forecast with what's left.
- **The tool believes what you type.** It knows one velocity, backlog order and Story Points, so type your worked-out capacity, not the team's average.
- **Order is scope.** Moving one "should" below the MVP turned a miss into a fit, and an unestimated story is never as free as it looks.
- **Know the blind spots.** The tool skips the current sprint and ignores in-progress work, sprint assignments, absences and unsized items.
- **Answer with a range and options.** A range with conditions is something a sponsor can act on. Don't move work to the "fastest" team: velocity isn't comparable, and that team is usually the busiest.
