---
title: Welcome Aboard
description: How the HarborPoint labs work, your participant ID, and what to check before Day 1.
---

# Welcome aboard

You already know your way around Azure DevOps. This course isn't about where the buttons are. It's about what a manager can **see**, **conclude** and **decide** with the data already sitting in Boards.

Over three 3-hour sessions you work inside **HarborPoint Financial**, a member-owned financial cooperative in the middle of a big transformation program. Its delivery data lives in a real Azure DevOps project: six teams, twenty-four Features, five sprints of history, and every messy problem you've ever had to explain to a VP. Twelve hands-on labs take you from reading the portfolio to briefing leadership on the next PI. The [course slides](../slides/) hold the instructor's deck and every lab's takeaways.

<div class="msg" data-initials="RE" data-tone="teal" markdown>
<p class="msg-head"><strong>Ruth Ellison</strong><span>Program Manager, METP · 7:55 AM</span></p>

Welcome to Project Lighthouse. A word of advice from someone who's run more programs than she cares to count: **the dashboard is never the territory.** Learn to ask *how do we know?* and you'll be fine. Grab a coffee, set your crew number, and I'll see you in the briefing.
</div>

## How the course runs

**Three sessions of three hours, nine hours in all.** Each session is one "day" of the voyage, and each lab marks what to do in class:

- <span class="hp-tag">In class</span> Parts you do during the session. The lab's header says which ones and how long.
- <span class="hp-tag" style="--c:#8a6a4f">Extra knot</span> Parts to skip in class. Finish them later if you want the full lab; nothing in class depends on them.

## How the three sessions flow

| Session | Theme | You'll leave able to… |
|---|---|---|
| **1 · Charting the Waters** | Finding answers in Azure DevOps | Trace any Feature to the portfolio priority it serves, read a team's real workload at Feature level, build reusable management queries and charts |
| **2 · The Lighthouse** | Dashboards, metrics and cross-team visibility | Build dashboards that answer management questions, read delivery metrics without being fooled, untangle cross-team dependencies |
| **3 · Setting the Course** | Forecasting, personas and strategic decisions | Forecast honestly with ranges, prioritize by member impact, fix the data your reports depend on, brief leadership on the next PI |

## The rhythm of every lab

Each lab is a **mission** with the same shape:

1. **Mission briefing**: the situation, your role, and what "done" looks like.
2. **Speed run** (most labs): think you know this already? Prove it against the clock and skip ahead.
3. **Parts**: the hands-on work. Each Part opens with its question and closes with a **checkpoint** and a one-sentence **takeaway**, the lesson to keep.
4. **Quick checks**: one question inside a Part, right after you've seen the idea. You get the reasoning as soon as you answer.
5. **Why notes and Lighthouse insights**: a *Why* note gives the reason behind a step; an insight gives the lesson that lasts beyond this course.
6. **Picture to remember**: each lab's big idea as one simple diagram you could redraw on a whiteboard.
7. **Make a call**: before the biggest reveal, you write down a guess. Being wrong on paper is how the lesson sticks.
8. **Harbor Pilot hints**: tiered help on every challenge, from a nudge to the full solution.
9. **Knowledge check and Captain's log**: test your judgment, then connect it to your own job.
10. **Back in your own harbor**: three moves to make in *your* Azure DevOps, then the lab's one thing to remember. Every lab's one thing, takeaways and moves are collected on [your field card](../resources/field-card.md), one printable page to take home.

### Try the components

These are live. Click them.

!!! speedrun "Speed run · 2 minutes"
    Without looking anything up: name **three things** a Feature-level manager can learn from a backlog that a sprint taskboard will never tell them.

<div class="timer" data-minutes="2" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Think about *time* (what's due when), *alignment* (what serves which priority), and *completeness* (how much is really left).

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    Picture the **Features** backlog with a **Progress by Story Points** rollup column, the **Target Date** column and **Parents** turned on.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    A few good answers:

    - **How far along each Feature really is**, using rollup progress by points and not by optimism.
    - **What's due soon versus how much is left**, comparing Target Date with remaining points.
    - **Which work serves which portfolio priority**, and which work serves *none* (orphan stories).
    - **Where the portfolio order and the team's actual effort disagree.**

!!! predict "Make a call"
    Before you open the knowledge check below: a team's velocity doubles in three sprints. Write down, in five words, what you think happened. Then check.

!!! why "Why make a guess first"
    When you guess before you look, your brain has something to compare the answer with. A surprise, even a small one, is what makes a fact stick.

!!! insight "Lighthouse insight"
    Most status meetings argue about **opinions** of progress. Azure DevOps already holds the **evidence**: dates, states, links, history. Your edge is knowing which evidence answers which question, and where it lies to you.

!!! reef "Reef ahead: the green dashboard"
    A dashboard can be green on the outside and red on the inside: a "watermelon". Every lab has at least one trap like this. Fall into it here, so you don't on Monday.

<div class="quiz" markdown>

**A team's velocity doubled in three sprints, and stories completed per sprint stayed flat. What is the most likely explanation?**

- [ ] The team doubled its productivity
- [x] Average story size (estimates) grew, a pattern often called point inflation
- [ ] The team stopped estimating bugs
- [ ] The velocity chart is broken

<div class="quiz-why" markdown>
Velocity is a sum of **estimates**, not a measure of output. When the *count* of items finished stays flat while points climb, the yardstick changed, not the speed. You'll test this on real data in [Lab 6](../day-2/lab-06-which-team-needs-help.md).
</div>

</div>

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Velocity is a count times a size</b></p>
<div class="hp-flow" markdown>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-speedometer: **Velocity** <small>points finished per sprint</small></div>
<div class="hp-op">=</div>
<div class="hp-node" style="--c:#0f8b8d" markdown="span">:material-counter: **Stories finished** <small>how many items</small></div>
<div class="hp-op">×</div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-ruler: **Average size** <small>points per story</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">If velocity doubles while the count stays flat, **the size grew, not the speed.**</p>
</div>

!!! harbor "Back in your own harbor"
    Every lab ends with three moves like these, for your own organization:

    1. **Open your own Features backlog** and note how far along your three most important Features say they are.
    2. **Ask one team lead** what "done" means on their board.
    3. **Compare the two.** That's the gap this course teaches you to see.

!!! checkpoint "Checkpoint: try one"
    - [ ] I opened all three Harbor Pilot hints above (no shame, that's what they're for)
    - [ ] I answered the knowledge check

!!! takeaway "Takeaway"
    Before you believe a number, ask how it's made: velocity counts estimates, and only Closed work counts as done.

## Your participant ID

Your instructor gives you a **participant ID** (for example `P07`). A whole room works in one project, so everything you create carries it. The labs write it as `P##`. **Save your ID here** (or with the **Crew** chip in the header) and every `P##` on this site fills in for you.

<div class="hp-pid-form"></div>

Queries go in `Shared Queries/Training/P##/`, wiki pages under `/Training/P##/`, dashboards and plans are named `P## - …`, and work items live only in your sandbox area `HarborPoint\Training\P##`. The [environment map](environment.md#your-conventions) has the full table.

!!! warning "Look, but don't touch"
    The six HarborPoint delivery teams' backlogs, boards, estimates, ordering and settings are **shared by everyone in the room**, so treat them as **read-only**. Your hands-on changes happen in your **sandbox** (`HarborPoint\Training\P##` and the **P## Sandbox** team), where you can't break anything that matters.

## Sea states (difficulty)

| Sea state | What to expect |
|---|---|
| <span class="hp-sea hp-sea--calm"><span class="hp-sea__bars"><i></i><i></i><i></i><i></i></span>Calm</span> | Guided steps with challenges along the way |
| <span class="hp-sea hp-sea--choppy"><span class="hp-sea__bars"><i></i><i></i><i></i><i></i></span>Choppy</span> | A mix of guided work and challenges you solve yourself |
| <span class="hp-sea hp-sea--rough"><span class="hp-sea__bars"><i></i><i></i><i></i><i></i></span>Rough</span> | Mostly challenges, with Harbor Pilot hints if you need them |
| <span class="hp-sea hp-sea--storm"><span class="hp-sea__bars"><i></i><i></i><i></i><i></i></span>Storm</span> | Open-ended. You decide the approach and defend it |

## Before you set sail

!!! checkpoint "Pre-flight checklist"
    - [ ] I signed in **before the first session** with the account my instructor sent, and set up two-step sign-in (Microsoft Authenticator) if asked
    - [ ] I can open the **HarborPoint** project at the URL my instructor shared, in a private browser window if my work account gets in the way
    - [ ] I have **Basic** access. **Boards › Queries** shows a **Charts** tab on a saved query (Stakeholder access can't do that)
    - [ ] I know my participant ID and saved it on this page
    - [ ] I can see my sandbox area `HarborPoint\Training\P##` and the **P## Sandbox** team
    - [ ] I skimmed [Meet HarborPoint](harborpoint.md) and the [environment map](environment.md)

!!! tip "Use two windows"
    Keep these instructions on one side of your screen and Azure DevOps on the other. Most labs flip between them constantly.

## Progress and privacy

Checkpoints, completed labs and your participant ID are stored **only in this browser**. Nothing is sent anywhere. To start over:

<button type="button" class="hp-btn hp-btn--line" data-hp-reset>Reset my lab progress</button>
