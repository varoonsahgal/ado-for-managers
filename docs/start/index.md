---
title: Welcome Aboard
description: Your participant ID, what to check before Session 1, and how the labs work.
---

# Welcome aboard

This course isn't about where the buttons are. It's about what a leader can **see**, **conclude** and **decide** with the data already sitting in Azure Boards.

You'll work inside **HarborPoint Financial**, a member-owned financial cooperative in the middle of a big transformation program. Its delivery data lives in a real Azure DevOps project: six teams, twenty-four Features, five sprints of history, and every messy problem you've ever had to explain to a VP. Twelve hands-on labs take you from reading the portfolio to briefing leadership on the next PI.

<div class="msg" data-initials="RE" data-tone="teal" markdown>
<p class="msg-head"><strong>Ruth Ellison</strong><span>Program Manager, METP · 7:55 AM</span></p>

Welcome to Project Lighthouse. A word of advice from someone who's run more programs than she cares to count: **the dashboard is never the territory.** Learn to ask *how do we know?* and you'll be fine. Grab a coffee, set your crew number, and I'll see you in the briefing.
</div>

## Your participant ID

Your instructor gives you a **participant ID** (for example `P07`). A whole room works in one project, so everything you create carries it. The labs write it as `P##`. **Save your ID here** (or with the **Crew** chip in the header) and every `P##` on this site fills in for you.

<div class="hp-pid-form"></div>

Queries go in `Shared Queries/Training/P##/`, wiki pages under `/Training/P##/`, dashboards and plans are named `P## - …`, and work items live only in your sandbox area `HarborPoint\Training\P##`. The [environment map](environment.md#your-conventions) has the full table.

!!! warning "Look, but don't touch"
    The six HarborPoint delivery teams' backlogs, boards, estimates, ordering and settings are **shared by everyone in the room**, so treat them as **read-only**. Your hands-on changes happen in your **sandbox** (`HarborPoint\Training\P##` and the **P## Sandbox** team), where you can't break anything that matters.

## Before Session 1

!!! checkpoint "Pre-flight checklist"
    - [ ] I signed in **before the first session** with the account my instructor sent, and set up two-step sign-in (Microsoft Authenticator) if asked
    - [ ] I can open the **HarborPoint** project at the URL my instructor shared, in a private browser window if my work account gets in the way
    - [ ] I have **Basic** access. **Boards › Queries** shows a **Charts** tab on a saved query (Stakeholder access can't do that)
    - [ ] I know my participant ID and saved it on this page
    - [ ] I can see my sandbox area `HarborPoint\Training\P##` and the **P## Sandbox** team
    - [ ] New to Azure DevOps, or rusty? I read [Azure DevOps basics](basics.md) (15 minutes), or passed its quick check
    - [ ] I skimmed [Meet HarborPoint](harborpoint.md)

!!! tip "Use two windows"
    Keep these instructions on one side of your screen and Azure DevOps on the other. Most labs flip between them constantly.

## How the course runs

Three sessions of three hours, nine hours in all. Each session is one "day" of the voyage.

| Session | Theme | You'll leave able to… |
|---|---|---|
| **1 · Charting the Waters** | Finding answers in Azure DevOps | Trace any Feature to the portfolio priority it serves, read a team's real workload at Feature level, build reusable management queries and charts |
| **2 · The Lighthouse** | Dashboards, metrics and cross-team visibility | Build dashboards that answer management questions, read delivery metrics without being fooled, untangle cross-team dependencies |
| **3 · Setting the Course** | Forecasting, personas and strategic decisions | Forecast honestly with ranges, prioritize by member impact, fix the data your reports depend on, brief leadership on the next PI |

Each lab marks what to do in class:

- <span class="hp-tag">In class</span> Parts you do during the session. The lab's header says which ones and how long.
- <span class="hp-tag" style="--c:#8a6a4f">Extra knot</span> Parts to skip in class. Finish them later if you want the full lab; nothing in class depends on them.

Each lab's **sea state** tells you how much help to expect: <span class="hp-sea hp-sea--calm"><span class="hp-sea__bars"><i></i><i></i><i></i><i></i></span>Calm</span> guided steps, <span class="hp-sea hp-sea--choppy"><span class="hp-sea__bars"><i></i><i></i><i></i><i></i></span>Choppy</span> some challenges, <span class="hp-sea hp-sea--rough"><span class="hp-sea__bars"><i></i><i></i><i></i><i></i></span>Rough</span> mostly challenges, <span class="hp-sea hp-sea--storm"><span class="hp-sea__bars"><i></i><i></i><i></i><i></i></span>Storm</span> open-ended.

The [course slides](../slides/) hold the instructor's deck and every lab's takeaways.

## How a lab works

Every lab is a **mission** with the same shape:

1. **Mission briefing**: the situation, your role, and what "done" looks like. Most labs then offer a **Speed run**: prove you already know it, and skip ahead.
2. **Parts**: the hands-on work. Each opens with its question and ends with a **checkpoint** and a one-sentence **takeaway**.
3. **Make a call** and **Quick checks**: write down a guess before the big reveal, and answer one question once you've seen the idea.
4. **Harbor Pilot hints**: stuck on a challenge? Open them one at a time, from a nudge to the full solution.
5. **Reefs** and **Lighthouse insights**: the plausible-but-wrong conclusion the data invites, and the lesson that lasts.
6. **Back in your own harbor**: three moves to make in *your* Azure DevOps. Every lab's moves and takeaways collect on [your field card](../resources/field-card.md), one printable page.

### Try two of them

!!! speedrun "Speed run · 2 minutes"
    Without looking anything up: name **three things** a Feature-level manager can learn from a backlog that a sprint taskboard will never tell them.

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
    A team's velocity doubles in three sprints. Before you answer the quick check below, write down in five words what you think happened.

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

## Progress and privacy

Checkpoints, completed labs and your participant ID are stored **only in this browser**. Nothing is sent anywhere. To start over:

<button type="button" class="hp-btn hp-btn--line" data-hp-reset>Reset my lab progress</button>
