---
title: "Can HarborPoint Meet the Deadline?"
lab: 9
day: 3
module: "Module 9 · Forecasting Delivery and Managing Capacity"
duration: 55
class_minutes: 30
class_parts: [2, 3, 6]
sea_state: rough
role: "Acting Program Manager, METP"
summary: "The EVP wants all of Instant Card Controls before holiday travel. Use velocity, capacity and the forecast tool to give her an honest answer and a better option."
one_thing: "Velocity is a rate, not a promise. Subtract who's out and what's already committed, then answer 'can we?' with a range and a better option."
next_title: "Lab 10 · One Service, Different Customer Needs"
next_url: "day-3/lab-10-personas/"
next_hook: "Hector and Priya are both quoting research, and both are right about something. You inherit their branch-versus-digital argument, and your job is to turn it into a conversation about three real members."
---

!!! briefing "Mission briefing"
    Yesterday you briefed Dana on the program's risks. This morning Ruth Ellison hands you the program itself: she retires at the end of PI 4, and you're acting Program Manager for Project Lighthouse. Dana's first request is a big one.

    **Instant Card Controls** lets members lock and unlock a card, set travel notices and control how a card is used, from the app or online banking. It's Digital Accounts' Feature, tagged `leadership-ask` because Dana asked for it directly. It hasn't started: 20 stories, 105 estimated points, and four stories with no estimate. It's planned for Sprints 15 to 17, and Dana wants all of it by the end of Sprint 17, before holiday travel.

    Instead of a gut feeling or a single date, you'll build one calculation, a line per Part. **Done looks like:**

    1. **History:** the team's real rate per sprint (Part 1)
    2. **Capacity:** how much of that rate Card Controls actually gets, in a worksheet (Part 2)
    3. **Forecast:** which stories that buys by Sprint 17, in three forecast runs (Part 3)
    4. **Reshape:** an order that makes the MVP fit (Part 4)
    5. **Check:** where the tool would have flattered you (Part 5)
    6. **Answer:** a bottom-line-up-front note to Dana, with a range and options (Part 6)

<div class="msg" data-initials="DW" data-tone="navy" markdown>
<p class="msg-head"><strong>Dana Whitfield</strong><span>EVP, Member Experience · 8:06 AM</span></p>

Welcome to the hot seat. First question for you as program manager: members need Instant Card Controls before holiday travel. Lock a lost card, tell us they're traveling, the works. **All of it, by the end of Sprint 17.** Can we do it? I'd like a yes, but I'll take a true answer. By end of day, please.
</div>

## What you'll walk away with

- Judge whether a team's velocity history is steady enough to forecast from
- Turn velocity and availability into a capacity number you can defend, line by line
- Run the backlog forecast tool with an honest velocity, and read its lines
- Reshape scope by changing the order, and spot the unestimated work inside "it fits"
- Name the forecast tool's blind spots before they mislead an executive
- Answer "can we?" with a range, conditions and options, and turn down the "fastest team" fix with evidence

## Before you set sail

- **Access:** Basic. Forecasting and the Capacity tab aren't available with Stakeholder access.
- **Your sandbox:** team `P## Sandbox`, area `HarborPoint\Training\P##`. It holds `P## - Instant Card Controls (planning copy)`: the real Feature's 20 stories, with the same points and order, and no sprints. **Reorder, tag and re-estimate these freely.**
    - Every sandbox title starts with `P## - `. This lab drops the prefix when it names a story.
    - The sandbox's current sprint is Sprint 14, so its forecasts start at Sprint 15: exactly the sprints Dana is asking about.
    - The same area holds the Lab 11 practice set, `P## - Omnichannel Service Requests (sandbox)`. Leave it alone, below the planning copy.
- **Read only:** `Digital Accounts` (backlog, Velocity, Capacity) and `Mobile Banking`. View options and report settings are per user, so changing those is fine.
- **You'll create:** the wiki page `/Training/P##/Card Controls Outlook`.
- **Time-box:** 30 minutes in class: Part 2 (8 minutes), Part 3 (12) and Part 6 (10). Part 6's table gives you the numbers from the Parts you skip. Parts 1, 4 and 5 are Extra knots for after class.

!!! warning "Two backlogs, two rules"
    In your **sandbox** backlog, drag, tag and estimate as you like. On **Digital Accounts'** backlog you only look: dragging a story there re-ranks it for everyone in the room.

## Part 1 — Read the history

**How much does Digital Accounts really finish in a sprint, and how steady is it?** Every forecast starts from what the team has done, not what it plans.

!!! speedrun "Speed run · 6 minutes"
    For team `Digital Accounts`, find:

    1. Completed Story Points for each of Sprints 9 to 13, and their mean
    2. Planned versus completed for each sprint: how reliable is the team's plan?
    3. The points Dana's request needs per sprint, if all 105 estimated points must land in Sprints 15, 16 and 17

<div class="timer" data-minutes="6" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    The team's backlog has an **Analytics** tab. The Velocity report there shows planned and completed work per sprint.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    **Boards › Backlogs**, team `Digital Accounts`, **Stories** level › **Analytics** › **Velocity** › **View full report**. Set **Velocity by** to Sum of Story Points and **Number of Iterations** to **Last 6 iterations**.

    | Sprint | 9 | 10 | 11 | 12 | 13 |
    |---|:-:|:-:|:-:|:-:|:-:|
    | Planned | 26 | 26 | 25 | 27 | 26 |
    | Completed | **24** | **26** | **25** | **24** | **26** |

    **Mean 25.0, range 24 to 26.** The plan holds: the weakest sprint, Sprint 12, delivered 24 of 27. The **Average Velocity** card at the top right agrees (25), leaving out the in-progress Sprint 14. Dana's request is 105 points in three sprints: **35 points per sprint**, for Card Controls alone.

    **So what?** Digital Accounts has never completed more than 26 in a sprint, for *all* its work. The rate is trustworthy, and nowhere near 35.

<figure class="hp-shot" data-shot="lab09-da-velocity" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Digital Accounts › Analytics › Velocity (Sum of Story Points)</span></div>

![Five completed sprints: 24, 26, 25, 24, 26. The Average Velocity card reads 25 and leaves the in-progress Sprint 14 out.](../assets/shots/lab09-da-velocity.png){ loading=lazy }

<figcaption markdown>Five completed sprints: **24, 26, 25, 24, 26**. The Average Velocity card reads **25** and leaves the in-progress Sprint 14 out.</figcaption>
</figure>

!!! insight "Lighthouse insight: a stable team is a forecastable team"
    Digital Accounts' greatest asset isn't speed. It's that 25 means 25: output that varies by two points a sprint can be forecast. Mobile Banking's inflating points, which you met in [Lab 6](../day-2/lab-06-which-team-needs-help.md), can't. Protect predictability; don't push against it.

!!! checkpoint "Checkpoint"
    - [ ] I have Digital Accounts' completed points for Sprints 9 to 13 and their mean, 25
    - [ ] I know Dana's request needs 35 points per sprint for Card Controls alone

!!! takeaway "Takeaway"
    Start every forecast from what the team has actually finished: a steady 25 is worth more than a hopeful 35.

## Part 2 — Work out the real capacity

**How much of that 25 will Card Controls actually get in Sprints 15 to 17?** Velocity is the rate for a normal sprint with all five engineers present. These sprints have a holiday, a vacation, an absence and a new hire. **Capacity** is what you'll actually get, once you subtract who's out and what else is promised.

!!! predict "Make a call"
    Before you open anything, write down two guesses: **how many points Card Controls will actually get** across Sprints 15 to 17, and whether Dana's request is **late, tight or out of reach**. The worksheet will tell you how close you were.

1. Open **Overview › Wiki** › `Teams` › `Digital Accounts Availability`. Note who is out, when, and who joins.
2. Open **Boards › Sprints**, team `Digital Accounts`, `Sprint 16`, **Capacity** tab. Look at the **Team days off** row (2 days) and the header (**8 work days**, not 10). Nobody has entered personal time off, which is why the wiki page matters. You're viewing; don't **Save** anything.

<figure class="hp-shot" data-shot="lab09-capacity-s16" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Sprints › Digital Accounts › Sprint 16 › Capacity</span></div>

![Team days off: 2 days, and the header already says 8 work days, not 10. The two-day holiday is recorded, but no one's personal time off is: that's what the wiki page is for.](../assets/shots/lab09-capacity-s16.png){ loading=lazy }

<figcaption markdown>**Team days off: 2 days**, and the header already says **8 work days**, not 10. The holiday is recorded, but no one's personal time off is: that's what the wiki page is for.</figcaption>
</figure>

**The conversion rate.** Digital Accounts has **five delivery engineers**: Olivia Grant, Noah Kim, Fatima Hassan, Lucas Meyer and Chloe Martin. An **engineer-day** is one engineer working one day. Five engineers for ten working days is **50 engineer-days**, and a normal sprint completes about **25 points**, so each engineer-day is worth about **0.5 points**. Crude, but good enough.

!!! why "Why count in engineer-days"
    Absences come in days: a holiday, a vacation, a few days out. Velocity comes in points. Once you know a day is worth about half a point, you can price every absence and show your working line by line. Anyone who doubts the total can check one line instead of arguing with the answer.

!!! challenge "Challenge: The capacity worksheet"
    **Step 1. Gross capacity.** Complete the worksheet: subtract each sprint's lost days, then multiply by 0.5.

    | Sprint | Normal engineer-days | Days lost (who, why) | Available engineer-days | Points at 0.5 per day |
    |---|:-:|---|:-:|:-:|
    | Sprint 15 | 50 | | | |
    | Sprint 16 | 50 | | | |
    | Sprint 17 | 50 | | | |
    | **Total** | | | | |

    **Step 2. Card Controls' share.** Subtract what Digital Accounts must deliver before Card Controls gets a point:

    - **Online Account Opening** is a committed PI 4 Feature, due at the end of Sprint 16
    - **Spending Insights** is committed too, due at the end of Sprint 15
    - Bugs and support work don't stop because a Feature is important

    **Step 3. The judgment.** Compare what's left with Dana's 105 points. Is her request late, tight or out of reach?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    A holiday costs every engineer a day; a vacation costs one person; a new hire adds capacity, but not at full speed. For the committed Features, open each from the **Features** backlog and look at its children left after Sprint 14.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    - Sprint 15: Noah Kim is out 3 days.
    - Sprint 16: a 2-day company holiday for everyone, and Olivia Grant is out 5 days.
    - Sprint 17: a 1-day holiday for everyone. Wes Turner joined in Sprint 16. He's ramping up, so count about 0 points from him in Sprint 16 and about 2 in Sprint 17.
    - After Sprint 14, Online Account Opening has **9 points** left and Spending Insights has **5**. Reserve about **10%** of capacity for bugs and support.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    **Step 1. Gross capacity: about 65 points.**

    | Sprint | Normal | Days lost | Available | Points |
    |---|:-:|---|:-:|:-:|
    | Sprint 15 | 50 | Noah Kim, 3 days | 47 | **23.5** |
    | Sprint 16 | 50 | Holiday, 2 days × 5 people = 10; Olivia Grant, 5 days. Wes Turner adds about 0 | 35 | **17.5** |
    | Sprint 17 | 50 | Holiday, 1 day × 5 people = 5 | 45 | 22.5, plus Wes Turner about 2 = **24.5** |
    | **Total** | | | | **65.5, call it 65** |

    **Step 2. Card Controls' share: about 45 points, or 15 a sprint.**

    | Capacity | Points |
    |---|:-:|
    | Sprints 15 to 17, all of Digital Accounts' work | 65.5 |
    | minus Online Account Opening (left after Sprint 14) | − 9 |
    | minus Spending Insights (left after Sprint 14) | − 5 |
    | minus about 10% of 65 for bugs and support | − 6.5 |
    | **Left for Instant Card Controls** | **≈ 45** |
    | **Per sprint, over three sprints** | **≈ 15** |

    **Step 3. So what? Full scope isn't late. It's impossible.** It's 105 estimated points plus four unestimated stories, and even if Digital Accounts dropped everything else, 65 is not 105. The question is no longer "can we?" but "what can members have by Sprint 17?"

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
<p class="hp-diagram__cap" markdown="span">The team's 25 a sprint shrinks to 65.5 over three sprints once you take out who's away. Take out what's already promised, and about 45 is left. **Forecast with what's left.**</p>
</div>

!!! reef "Reef ahead: “just use the average”"
    "The team does 25 a sprint, so three sprints is 75" is the most common forecast in any organization. Here it's wrong by 30 points, because it assumes everyone is present, all the capacity goes to one Feature, and nothing else is committed.

<div class="quiz quick" markdown>

**Digital Accounts' plan for Sprint 16 assumes the usual 25 points, "because the team is so steady." What's wrong with that?**

- [ ] Nothing: five steady sprints make 25 safe to plan with
- [ ] It should use 26, the team's best recent sprint
- [x] It ignores the holiday and Olivia Grant's five days out
- [ ] Nothing: the Capacity tab shows no personal time off

<div class="quiz-why" markdown>
Velocity is the rate for a normal sprint with all five engineers present. Sprint 16 loses 10 engineer-days to the holiday and 5 to Olivia Grant, which leaves about 17.5 points for all of the team's work. The Capacity tab only shows what someone typed in, and nobody entered personal time off: that's why you read the wiki page.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My worksheet gives 23.5, 17.5 and 24.5 points for Sprints 15, 16 and 17, about 65 in total
    - [ ] After the committed work and a bug allowance, about 45 points are left for Card Controls: 15 a sprint

!!! takeaway "Takeaway"
    Velocity is the rate for a normal sprint; capacity is what's left after absences, committed work and support, so forecast with capacity.

## Part 3 — Forecast in the sandbox

**At an honest velocity, which Card Controls stories land by Sprint 17?** The forecast tool turns Part 2's budget into stories: it walks the backlog in order, adds up Story Points, and draws a line wherever the velocity you entered runs out for a sprint. Quick, visual and very literal.

**Set it up** in your sandbox:

1. **Boards › Backlogs**, team `P## Sandbox`, **Stories** level.
2. **View options**: **Parents** Off, **In Progress Items** Off, **Completed Child Items** Off, **Side Pane** Off. Then turn **Forecasting** On.
3. Clear any filter (**Clear and dismiss filtering**). A filter disables Forecasting.
4. Add `Story Points` and `Tags` with **Column Options**, if they aren't showing.
5. Check the top of the list. The first item should be `P## - Card lock and unlock service and API`, with the 20 planning-copy stories following in order. If other sandbox items sit above it, right-click them › **Move to position...** and send them below the planning copy, or their Story Points will eat into your forecast.
6. In the banner **Forecasting based on velocity of**, select the number and type `25`.

A **Forecast** column appears on the left. Under the last story that fits in each sprint, it draws a blue line labelled with that sprint's name. The first line is **Sprint 15**: the tool always starts at the sprint *after* the team's current one.

!!! challenge "Challenge: Three velocities, three answers"
    Run the forecast at **25**, **20** and **15**. For each, record the last story above the **Sprint 17** line, the points that land by Sprint 17, and whether the whole MVP lands. The eight MVP stories are #1, #2, #3, #4, #6, #7, #8 and #9 in the original order (44 points). #5 is a "should".

    | Velocity | Last story above the Sprint 17 line | Points by Sprint 17 | Whole MVP lands? |
    |:-:|---|:-:|:-:|
    | 25 | | | |
    | 20 | | | |
    | 15 | | | |

    Then decide: which of the three would you show Dana, and why?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Three sprints at one velocity make one cumulative budget: unused velocity carries into the next sprint.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    The budgets are 75, 60 and 45 points. Keep a running total down the Story Points column: the Sprint 17 line falls under the last story that fits the budget. Which velocity matches what Part 2 says Card Controls will actually get?

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    The running total, in the original order:

    | # | Story | Points | Running total | Sprint 17 line here at velocity… |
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

    At **25** (73 points) and **20** (55 points), the whole MVP lands. At **15** (42 points) it doesn't: MVP story #9, `Fraud team view of member-locked cards`, misses.

    **So what? Show Dana 15.** It's the only velocity that matches Part 2: about 45 points over three sprints. Twenty-five is the team's *whole* velocity, as if the committed Features, bugs, the holiday and two absences didn't exist. Twenty is a hopeful middle with no evidence behind it.

    The Sprint 16 line is still optimistic. The tool uses one velocity for every sprint, but Sprint 16 has only 17.5 points for *all* of Digital Accounts' work, and Online Account Opening is due that sprint. The per-sprint lines are wrong even when the Sprint 17 total is right.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>The tool believes whatever velocity you type</b></p>
<div class="hp-flow" markdown>
<div class="hp-node hp-node--dim" style="--c:#d64545" markdown="span">:material-speedometer: **Team average** <em class="hp-big">25</em> <small>73 points, whole MVP lands</small></div>
<div class="hp-op">vs</div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-calculator-variant-outline: **Worked-out capacity** <em class="hp-big">15</em> <small>42 points, MVP story #9 misses</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">Same backlog, same order, same estimates. Only the number you typed changed. **Type the capacity you worked out, not the team's average.**</p>
</div>

<figure class="hp-shot" data-shot="lab09-forecast-15" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories · Forecasting at velocity 15</span></div>

![Each blue line closes a sprint, labelled at its last story. At an honest 15, the Sprint 17 line falls under Accessibility review, and MVP story Fraud team view of member-locked cards lands a sprint late.](../assets/shots/lab09-forecast-15.png){ loading=lazy }

<figcaption markdown>Each blue line closes a sprint, labelled at its last story. At an honest 15, the **Sprint 17** line falls under *Accessibility review*, and MVP story *Fraud team view of member-locked cards* lands a sprint late.</figcaption>
</figure>

<div class="quiz quick" markdown>

**A colleague wants to show Dana the forecast at 20: "It's halfway between the average and the worst case, a fair compromise." What's the problem?**

- [x] Nothing supports 20; your capacity worksheet supports 15
- [ ] It's too cautious for a team whose velocity is this steady
- [ ] At 20 the MVP misses, so it's bad news either way
- [ ] The tool only accepts the velocity the team recorded

<div class="quiz-why" markdown>
The tool spends whatever velocity you type. Fifteen comes from your worksheet: about 45 points over three sprints. Twenty splits the difference between a hope and a fact, and it shows Dana 55 points she won't get. (At 20 the MVP does land, which is exactly why it's tempting.)
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My table shows 73, 55 and 42 points by Sprint 17 at velocities 25, 20 and 15
    - [ ] I can say why 15 is the honest velocity for Card Controls, and why the Sprint 16 line is still optimistic

!!! takeaway "Takeaway"
    The forecast tool is only as honest as the velocity you type, so type the capacity you worked out, not the team's average.

## Part 4 — Reshape the scope

**Can the MVP fit without anyone working harder?** At an honest velocity, the MVP misses by one story. Before you report a miss, ask whether the order is right.

!!! challenge "Challenge: Make the MVP fit"
    In your sandbox, with Forecasting on at **15**:

    1. Tag the eight MVP stories `MVP`.
    2. Change the order so the **whole MVP lands by Sprint 17**, without changing a single estimate.
    3. Then run the trap: drag #17, `Recurring payment exceptions when a card is locked`, to the top of the list. Watch the forecast lines. What happened, and what does it tell you?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    One story above the MVP's last item isn't MVP. For the trap, look at the story's Story Points.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    Multi-select the eight MVP stories (Ctrl- or Cmd-click), right-click › **Edit**, choose the field **Tags (Add)** with the value `MVP`, and select **OK**. (**Tags (Add)** appends; it never wipes existing tags.) Then look for the untagged story inside the MVP block.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    **The MVP fits.** Drag #5, `Travel notice auto-expiry and reminders` (3 points), to just below #9. Now the first eight stories are the MVP: 8 + 5 + 8 + 5 + 5 + 5 + 3 + 5 = **44 points**, inside the 45-point budget. The Sprint 17 line now falls under `Fraud team view of member-locked cards`, with `Travel notice auto-expiry and reminders` just below it.

    **The buffer is about one point** (45 − 44), which is effectively none. One sick week, one urgent bug or one story bigger than its estimate, and the MVP misses.

    **The trap.** Move #17 to the top and the lines don't move: it has no Story Points, so the tool treats it as free. Drag #17 back to the bottom before you continue.

    **So what?** A "should" was standing in front of a "must", so ordering is a scope decision. And a fit with no buffer and four unsized stories is a fit with conditions.

<figure class="hp-shot" data-shot="lab09-forecast-mvp-reordered" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories · Forecasting at 15, MVP tagged, one story moved</span></div>

![No estimate changed. Moving one should story below the MVP pulls the whole MVP above the Sprint 17 line, 44 points in a 45-point budget.](../assets/shots/lab09-forecast-mvp-reordered.png){ loading=lazy }

<figcaption markdown>No estimate changed. Moving one *should* story below the MVP pulls the whole MVP above the **Sprint 17** line: 44 points in a 45-point budget.</figcaption>
</figure>

!!! reef "Reef ahead: zero points look free"
    "It all fits" often means "we haven't sized the hard parts yet." Four of these twenty stories are unsized, and #17 isn't trivial: if a member locks a card, what happens to their recurring bills? That may be an MVP question. Before anyone quotes a forecast, ask how many items in its scope have no estimate.

!!! checkpoint "Checkpoint"
    - [ ] Eight stories in my sandbox carry the `MVP` tag
    - [ ] At velocity 15, all eight land above the Sprint 17 line after I moved `Travel notice auto-expiry and reminders` below them
    - [ ] I saw that moving an unestimated story to the top didn't move the lines, and I moved it back

!!! takeaway "Takeaway"
    Backlog order is a scope decision, and an unestimated story is never as free as the forecast makes it look.

## Part 5 — Run the naive forecast on the real backlog

**What would the tool have told you if you'd skipped Parts 2 to 4?** Most people run it on the real backlog at the team's average. See what that gives you.

1. **Boards › Backlogs**, team `Digital Accounts`, **Stories** level.
2. **View options**: **Parents** Off, **In Progress Items** Off, **Completed Child Items** Off, **Side Pane** Off, **Forecasting** On. These settings are yours alone.
3. Set the velocity to `25`, the team's average. **Don't drag anything.**
4. When you've finished the challenge, turn **Forecasting** Off again.

!!! challenge "Challenge: Spot the blind spots"
    Which sprint does the tool think the stories above its first line land in, and what's already in that sprint? Where does Card Controls start, and how far does it get by Sprint 17? List every reason this forecast is more optimistic than Part 2.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    With **In Progress Items** Off, everything that's Active right now is hidden from the list and from the forecast. And the tool doesn't read the **Iteration Path** at all.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    The first line reads **Sprint 15**. Above it sit the remaining committed Online Account Opening and Spending Insights stories, all New, **20 points**, including two still *planned for Sprint 14*. The tool assumes Sprint 14 finishes on its own and pours what's left into Sprint 15. Card Controls gets the rest of the three-sprint budget: 75 − 20 = 55, stories #1 to #10, **55 points** by Sprint 17. That's the whole MVP plus a "should".

    The blind spots:

    - **It skips the current sprint.** Forecasting starts at the next sprint, as if this one will finish whatever it holds.
    - **It ignores in-progress work.** Active and Resolved items don't count, so they never compete for capacity.
    - **It ignores sprint assignments.** Only backlog order and Story Points matter.
    - **It uses one velocity for every sprint.** It knows nothing about the holiday, Noah's or Olivia's days out, or Wes ramping up.
    - **It counts unestimated items as zero.** Unestimated bugs and the four unsized Card Controls stories are free.
    - **It reserves nothing** for bugs and support.

    **So what?** The tool is a calculator, not an oracle. Run naively, it promises Card Controls 55 points, ten more than the honest 45, with the authority of a chart.

<figure class="hp-shot" data-shot="lab09-real-backlog-forecast" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Digital Accounts › Stories · Forecasting at 25 (In Progress Items off)</span></div>

![The naive forecast never shows Sprint 14. Two stories planned for Sprint 14 sit in the first bucket, labelled Sprint 15, with the rest of the committed work. Card Controls then gets 55 points by the Sprint 17 line, ten more than the honest 45.](../assets/shots/lab09-real-backlog-forecast.png){ loading=lazy }

<figcaption markdown>The naive forecast never shows Sprint 14. Two stories *planned* for Sprint 14 sit in the first bucket, labelled **Sprint 15**, with the rest of the committed work. Card Controls then gets 55 points by the **Sprint 17** line, ten more than the honest 45.</figcaption>
</figure>

!!! checkpoint "Checkpoint"
    - [ ] I saw the real backlog's forecast start at Sprint 15, with 20 points of committed work (some of it planned for Sprint 14) in the first bucket
    - [ ] I can list at least four reasons the naive forecast is more optimistic than my capacity math
    - [ ] I turned Forecasting off on Digital Accounts' backlog and dragged nothing

!!! takeaway "Takeaway"
    Know what the forecast tool ignores before you quote it, because a naive run shows a sponsor the answer she hoped for.

## Part 6 — Answer Dana

**What do you tell Dana?** Here's the whole calculation:

| Part | What you found |
|---|---|
| 1. History | Digital Accounts completes a steady **25** points a sprint. Dana's ask needs **35** a sprint for Card Controls alone |
| 2. Capacity | About **65** points in Sprints 15 to 17 for all work, and about **45** (15 a sprint) left for Card Controls |
| 3. Forecast | At 15, **42** points land by Sprint 17, and MVP story #9 misses |
| 4. Reshape | Reordered, the **44**-point MVP fits, with about **1** point of buffer. **Four** stories are unsized |
| 5. Check | The naive forecast promises **55**, ten too many |

Before you can send anything, a second message arrives.

<div class="msg" data-initials="DW" data-tone="navy" markdown>
<p class="msg-head"><strong>Dana Whitfield</strong><span>EVP, Member Experience · 11:52 AM</span></p>

Thinking about this over lunch. If Digital Accounts can't do all of it, **give it to Mobile Banking**. They have the highest velocity in the program. Problem solved?
</div>

!!! challenge "Challenge: Reply in three sentences"
    Before you read on, write a three-sentence reply to Dana. Be respectful, be specific, and offer her something better.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    You compared these two teams in [Lab 6](../day-2/lab-06-which-team-needs-help.md). Recall Mobile's points against its finished stories, its plan reliability, its open bugs and the Features it already owns. Then recall which Fraud Alerts story waits on Card Controls ([Lab 7](../day-2/lab-07-cross-team-bottleneck.md)).

??? pilot "Harbor Pilot · Hint 2: Bring it into port (a model reply)"
    > Mobile's velocity looks highest, but points aren't comparable across teams, and Mobile's climb from 33 points to the mid-40s came with a flat 12 or so stories a sprint. They delivered 71% of their plan last sprint, carry 42 open bugs and already own two of our most at-risk Features, Check Deposit and Fraud Alerts, so moving Card Controls would put three priorities at risk instead of one. I'd rather give members the part of Card Controls they need for holiday travel by Sprint 17 with the team that knows it, and I'll send you that plan this afternoon.

    **So what?** Answer a resourcing idea with evidence and a better option, not just a no.

!!! reef "Reef ahead: “give it to the team with the highest velocity”"
    It sounds like a resourcing decision. It's a measurement error: points are team currency, and Mobile's are inflating ([Lab 6](../day-2/lab-06-which-team-needs-help.md)). The "fast" team is also the overloaded one. And even a healthy team new to a codebase starts slowly and slows the original team while it learns: adding people to late work tends to make it later (Brooks's law). That's why Wes Turner counts for about 2 points in Sprint 17, not the 4.5 a settled engineer would add (9 days at 0.5).

Now give Dana the real answer.

!!! challenge "Challenge: Options, then a recommendation"
    Build a short options table: at least one option each for **scope**, **resources** and **timeline**, plus "say yes and hope" as a baseline. For each: what members get by Sprint 17, the risk, and who decides. Then write your bottom-line-up-front (BLUF) note in the shape you used for Dana in [Lab 8](../day-2/lab-08-executive-status-review.md): bottom line, decisions with named owners, then evidence.

!!! why "Why every option names who decides"
    You don't pick the option: Dana does, sometimes with others. Naming who decides turns your table into choices she can make today. "Say yes and hope" is the option nobody decides, so the calendar decides it for her in Sprint 17.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    You have three dials: what you deliver (scope), who delivers it (resources) and when (timeline). The table at the top of this Part constrains all three, and so do the two committed Features Digital Accounts can't drop.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    - "MVP minus one" gives you a real buffer: which MVP story could follow a sprint later with the least harm to members?
    - Online Account Opening is due in Sprint 16. Taking capacity from it moves a problem; it doesn't solve one.
    - Someone needs to size the four unestimated stories this week. Who owns that?
    - `Card lock and unlock service and API` is also the predecessor that Fraud Alerts' auto-lock story waits on. Putting it first helps two Features.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (model options and note)"
    | Option | What members get by Sprint 17 | Risk | Who decides |
    |---|---|---|---|
    | **0. Say yes to all of it** (baseline) | On paper, everything. In practice, about 45 of 105 points, in whatever order they land | A public miss before holiday travel, and Online Account Opening slips too | Nobody, until Sprint 17 |
    | **1. Scope: the MVP by Sprint 17**, the rest in PI 5 | Lock and unlock, travel notices, notifications, status sync, audit trail, fraud team view | About one point of buffer | Dana, with Ben Adeyemi |
    | **2. Scope: MVP minus one** (for example, the fraud team view a sprint later) | All the member-facing controls | Low; buffer of about six points | Dana and Simone (the fraud team view is a fraud operations tool) |
    | **3. Resources: borrow engineers or move it to Mobile** | Probably less, not more, by Sprint 17 | Ramp-up cost; destabilizes Mobile or the lender | Dana, but don't recommend it |
    | **4. Timeline: all of it, later** | Nothing beyond the MVP | The remaining 61 points, plus four unsized stories, land in Sprint 20 at the earliest, even with almost all of Digital Accounts' PI 5 capacity | Dana |
    | **5. Take capacity from Online Account Opening** | A few more Card Controls points | Breaks a committed PI 4 objective due in Sprint 16 | Dana and Priya; recommend against |

    **So what?** Recommend option 1, with option 2 ready the moment the buffer goes.

    **A model BLUF note** (`/Training/P##/Card Controls Outlook`):

    > **Bottom line.** We can't deliver all of Instant Card Controls by Sprint 17: it's 105 points plus four unsized stories, and Digital Accounts has about 45 points for it in Sprints 15 to 17. We *can* deliver the member-facing MVP, including card lock and unlock and travel notices, by Sprint 17, and I recommend we commit to that.
    >
    > **Decisions needed from you.** (1) Approve the MVP as the Sprint 17 commitment, with the rest in PI 5. (2) Keep Online Account Opening's Sprint 16 date protected. (3) Ask Ben Adeyemi to size the four unestimated stories this week, starting with recurring payments on a locked card, which may belong in the MVP.
    >
    > **Forecast, as a range.** MVP (44 points) by end of Sprint 17: achievable but tight, with about one point of buffer, if Online Account Opening and Spending Insights finish as planned, no work is added mid-sprint, and the four unsized stories stay out of the MVP. MVP minus the fraud team view: very likely. Full scope: late PI 5, Sprint 20 at the earliest, before the four unsized stories are estimated.
    >
    > **Why not Mobile Banking.** Points aren't comparable across teams, and Mobile is already the program's most stretched team: 71% of plan, 42 open bugs, and Check Deposit and Fraud Alerts.
    >
    > **What I'm doing next.** Card lock and unlock goes first, because Fraud Alerts' auto-lock story also depends on it. I'll re-run this forecast at the start of each sprint and tell you the moment the buffer is gone.

!!! insight "Lighthouse insight: forecast in ranges"
    A single date is a promise; a range is information. "The MVP by Sprint 17 if three things hold" tells Dana what you know, what you don't, and what she can influence. Run the forecast at a pessimistic and a realistic velocity, and the gap between the lines *is* your range.

!!! deliverable "Deliverable"
    A wiki page `/Training/P##/Card Controls Outlook` (a sub-page of your `P##` page under **Overview › Wiki**) with your bottom line, the decisions you need from Dana, your forecast as a range with its conditions, your options table, and your capacity worksheet as an appendix.

<div class="quiz quick" markdown>

**Midway through Sprint 15, Spending Insights turns out to need more than the 5 points you set aside. Your note told Dana the MVP fits if the committed work finishes as planned. What do you do?**

- [ ] Wait and report it at the end of Sprint 17
- [ ] Ask the team to make it up with overtime
- [ ] Quietly move one MVP story to PI 5
- [x] Re-run the forecast and tell Dana, with a fallback ready

<div class="quiz-why" markdown>
Conditions are what make a range useful: they tell Dana what would change the answer, and one just did. With about one point of buffer, extra committed work comes straight out of the MVP. Re-run the forecast and bring her a fallback, such as MVP minus one: dropping scope is her decision, not yours.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My reply to "give it to Mobile" is three sentences and offers a better option
    - [ ] My options table has at least one scope, one resource and one timeline option, plus a baseline
    - [ ] My note opens with the bottom line, asks Dana for specific decisions, and gives a range with conditions
    - [ ] It's saved at `/Training/P##/Card Controls Outlook`

!!! takeaway "Takeaway"
    Answer "can we?" with a range, its conditions and a better option, and never fix a deadline by handing work to the team that only looks fastest.

## Knowledge check

<div class="quiz" markdown>

**At velocity 25, the forecast shows 12 Card Controls stories landing by Sprint 17. Why shouldn't you take that to Dana?**

- [ ] The forecast tool can't see beyond two sprints
- [x] 25 is the team's whole velocity in a normal sprint. Card Controls gets about 15 a sprint after absences, committed work and a bug allowance
- [ ] Digital Accounts' velocity is too stable to trust
- [ ] The forecast tool only works for Features, not stories

<div class="quiz-why" markdown>
Capacity math turns "the team does 25" into "this Feature gets about 45 over three sprints." The tool can't do that subtraction for you.
</div>

</div>

<div class="quiz" markdown>

**You drag an unestimated story to the top of the backlog and the forecast lines don't move. What's the right conclusion?**

- [ ] The story is small enough not to matter
- [ ] The forecast already allows for it
- [x] The tool treats it as zero points, so the forecast can't tell you whether it fits until it's estimated
- [ ] Forecasting is disabled for unestimated stories

<div class="quiz-why" markdown>
A blank adds nothing to the sum. Four of Card Controls' twenty stories are unsized, and one of them, recurring payments on a locked card, may matter to members a great deal. Estimate before you promise.
</div>

</div>

<div class="quiz" markdown>

**Dana says: "Give it to Mobile Banking, they have the highest velocity." What's the strongest reason not to?**

- [ ] Mobile Banking doesn't work on cards
- [ ] Digital Accounts would lose its velocity
- [x] Velocity isn't comparable across teams, and Mobile is the most overloaded team in the program
- [ ] It would need a new Delivery Plan

<div class="quiz-why" markdown>
Each team sizes its own points, and Mobile's have inflated while its story count stayed flat. Its plan reliability is 71%, its bug count has grown nearly fivefold, and it already owns two at-risk Features. Moving work to the busiest team makes the whole program later.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. When did someone last ask you "can we do all of it by…?" How did you answer, and how did it turn out?
    2. Does anyone in your organization subtract absences, committed work and support load before forecasting from velocity?
    3. How many items in your biggest backlog have no estimate? What would your forecast say if they were sized?
    4. Which of your teams would you call "slow"? Is it slow, or predictable?
    5. How would your sponsor react to a range instead of a date? What would make it easier to accept?

!!! bonus "Extra knots"
    1. **Required velocity.** In your sandbox, restore the original order and raise the velocity until every estimated story lands by Sprint 17. You need **35**, and at that velocity all four unestimated stories land too, for free. Compare 35 with Digital Accounts' best-ever sprint for *all* its work.
    2. **Size the unknowns.** Give the four unestimated stories placeholder estimates in the sandbox, restore the original order and forecast at velocity 25. How many sprint lines does the full scope need? That's how many sprints of Digital Accounts' *entire* capacity Card Controls costs. Does it change your PI 5 range?
    3. **Protect the predecessor.** In your sandbox at velocity 15, which sprint does `Card lock and unlock service and API` land in? Check it against your worksheet: how many points does Card Controls really get in Sprint 15, once the committed work comes first? Fraud Alerts' auto-lock story needs the API by Sprint 16. Draft a one-line message to Hannah Cole and Ben Adeyemi that turns both dates from assumed into agreed.

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes in your own Azure DevOps:

    1. **Turn a velocity into a capacity.** For one team, read the average from **Analytics** › **Velocity** on its backlog, then open **Boards › Sprints** › **Capacity** for the next sprint. Subtract team days off, known absences, committed work and about 10% for bugs and support. Nothing changes unless you select **Save**.
    2. **Run the forecast at two velocities.** On that team's **Stories** backlog, clear any filter, turn on **Forecasting** in **View options**, and run it once at the team's average and once at the capacity you just worked out. The gap between the two lines is your range. View options are yours alone; just don't drag anything.
    3. **Count the blanks before you quote a date.** In the Feature you're most likely to be asked about, count the stories with no Story Points: the forecast treats each as free. Take that count and your range to the next "can we?" conversation, and ask who will size them this week.

## Key takeaways

- **Start from steady history.** A team's finished work is your rate. A steady 25 beats a hopeful 35.
- **Capacity, not velocity.** Velocity assumes a normal sprint. Subtract absences, committed work and support, and forecast with what's left.
- **The tool believes what you type.** It knows only one velocity, backlog order and Story Points, so type in your worked-out capacity, not the team's average.
- **Order is scope.** Moving one "should" below the MVP turned a miss into a fit without changing an estimate. An unestimated story is never as free as it looks.
- **Know the blind spots.** The tool skips the current sprint and ignores in-progress work, sprint assignments, absences and unsized items. Run naively, it shows a sponsor what she hoped for.
- **Answer with a range and options.** A range with conditions is information a sponsor can act on. Don't move work to the "fastest" team: velocity isn't comparable, and that team is usually the busiest.
