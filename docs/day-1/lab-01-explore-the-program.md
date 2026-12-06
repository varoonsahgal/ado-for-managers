---
title: "Explore HarborPoint's Transformation Program"
lab: 1
day: 1
module: "Module 1 · Azure DevOps from a Manager's Perspective"
duration: 60
class_minutes: 34
class_parts: [1, 2, 3, 4]
class_unit: Round
sea_state: choppy
role: "Delivery Manager, Digital Banking"
summary: "Your first morning: a treasure hunt through a portfolio you've never seen, nine faults Ruth planted in a backlog of your own, and an Epic whose numbers tell you when you've fixed them all."
one_thing: "The backlog order is the decision. When it disagrees with reality, don't quietly fix the list: find out who should decide, and ask them."
next_title: "Lab 2 · The Monday Morning Manager Challenge"
next_url: "day-1/lab-02-monday-morning-manager/"
next_hook: "Back from a week's leave, you find 140 unread messages and one that matters: Dana wants to know why mobile banking has fallen behind. Priya needs a Feature-level answer by ten, and the status view you just built is where you start."
---

!!! briefing "Mission briefing"
    You've just been appointed **Delivery Manager, Digital Banking** at HarborPoint Financial, reporting to Priya Raman. You inherit a slice of the **Member Experience Transformation Program**, the multi-year program everyone calls *Project Lighthouse*: six teams, six Epics, twenty-four Features, none of which you've seen.

    You know Azure DevOps. You don't know *this* portfolio, and Priya wants fresh eyes on it before lunch. Four rounds, about thirty-five minutes, and you keep score.

    **Done looks like:**

    - **Round 1:** five portfolio facts found against the clock
    - **Round 2:** the one Epic whose rank and facts disagree
    - **Round 3:** nine planted faults found and fixed in your own backlog, until the Epic reads **40% of 35 points**
    - **Round 4:** Priya's portfolio on one screen, and the 107 points it hides

<div class="msg" data-initials="PR" data-tone="teal" markdown>
<p class="msg-head"><strong>Priya Raman</strong><span>Director, Digital Banking · 8:12 AM</span></p>

Welcome aboard. Before you meet the teams, learn the portfolio. I've got ten minutes at 11:30. Don't bring me a status report; bring me **three things that look odd**. Everyone who's been here six months has stopped seeing them. And learn Mobile Banking first: Dana is already asking why mobile has fallen behind, and tomorrow that question lands on you.
</div>

## What you'll walk away with

- Find portfolio facts fast, and know which view and team context each came from
- Read a portfolio as a **ranked list**, and notice when rank and reality disagree
- Repair the five things that break a backlog's numbers: parent links, Area Path, Iteration Path, state and estimates
- Build a Feature status view with **rollup** columns, and know what its bars do and don't count
- Tell apart who **owns** a Feature, which priority it **serves**, and who **builds** it

## How this lab plays

- **Work on your own.** Type your answers into the boxes. They check themselves. Two misses and a **Show me** button appears; a revealed answer scores nothing.
- **Rounds 1, 2 and 4 are read-only** on the six real teams. **Round 3 is in your sandbox**, where anything goes.
- **Keep a Fresh Eyes list.** Each round ends with one line for Priya. After class, Round 7 turns them into a page.
- **Access:** Basic. Teams you'll use: `HarborPoint Team`, `Digital Portfolio`, `Mobile Banking` and your own `P## Sandbox` ([environment map](../start/environment.md)). Column and view options are saved per user: change them freely.

## Round 1 — Treasure hunt

Five clues, six minutes, any view you like. The answer scores the point; knowing *where* it lives is the prize. This is also your sign-in check: if you can't open HarborPoint, raise your hand now.

<div class="hunt" data-title="Treasure hunt" data-minutes="6" data-timer-label="Six minutes" data-ranks="Deckhand|Bosun|Harbor Pilot" markdown>

<div class="hunt-q" data-accept="8|eight" data-answer="8 Features" markdown>
How many Features does **Digital Banking Modernization** have, counting the closed ones?

<div class="hunt-where" markdown>
**8**: two Closed, four Active, two New. Fastest: `Shared Queries/HarborPoint Reports/Portfolio - Epics and Features`, or the `Digital Portfolio` Features **board**, whose Closed column shows the two the backlog hides. The backlog says six, and it isn't wrong: Round 4 explains.

<figure class="hp-shot" data-shot="lab01-digital-features-board-closed" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Boards › Digital Portfolio › Features</span></div>

![The board's Closed column holds the two Features the backlog hides: Paperless Statements & Documents (20 of 20 stories) and Mobile App Redesign (19 of 19). Eight Features, not six.](../assets/shots/lab01-digital-features-board-closed.png){ loading=lazy }

<figcaption markdown>The board's **Closed** column holds the two Features the backlog hides: `Paperless Statements & Documents` (20 of 20 stories) and `Mobile App Redesign` (19 of 19). Eight Features, not six.</figcaption>
</figure>
</div>
</div>

<div class="hunt-q" data-accept="detection|frauddetection|fraudsecurity" data-answer="Fraud Detection &amp; Security" markdown>
Which Epic sits at the **top** of the portfolio?

<div class="hunt-where" markdown>
**Fraud Detection & Security.** **Boards › Backlogs**, team `HarborPoint Team`, level **Epics**, row 1. No column shows the rank; the row order *is* the rank.
</div>
</div>

<div class="hunt-q" data-accept="transfer|membertomember|m2m|member2member" data-answer="Member-to-Member Transfers" markdown>
Which Digital Banking Feature has **no child work at all**?

<div class="hunt-where" markdown>
**Member-to-Member Transfers.** Same backlog: no expand arrow, an empty progress cell. Planned for PI 5 and not yet broken down. Fine in Sprint 14, not in Sprint 16.
</div>
</div>

<div class="hunt-q" data-accept="14+4" data-answer="Sprint 14, in PI 4" markdown>
Which sprint is **current**, and which PI is it in?

<div class="hunt-where" markdown>
**Sprint 14, PI 4.** **Boards › Sprints**, any team: the sprint picker marks **Current**. The path reads `HarborPoint\PI 4\Sprint 14`.
</div>
</div>

<div class="hunt-q" data-accept="mandatory" data-answer="mandatory" markdown>
**Bonus.** Which tag does the **last-ranked** Epic carry?

<div class="hunt-where" markdown>
`mandatory`. Row 6 of the `HarborPoint Team` Epics backlog, with **Tags** added as a column. A mandatory Epic ranked last? Hold that thought for Round 2.
</div>
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I scored at least 4 of 5, and I can say which view each answer came from

!!! takeaway "Takeaway"
    The view and the team context decide what you're shown, so check where a number came from before you repeat it.

## Round 2 — Spot the odd one out

**The goal:** six Epics sit on the portfolio backlog in rank order. **One of them is in the wrong place**: its position in the list says one thing, and its own fields say another. Find it, and write one question for Priya about it. Six minutes; you change nothing.

**How to read a ranked list.** On a backlog, the **row order is the rank**: row 1 is what teams do first, row 6 last. Nobody types that rank into a field; people drag rows to set it. The fields on each row are *claims* about how important the item is. On a healthy backlog the claims and the order agree. You're looking for the row where they don't.

!!! predict "Make a call"
    Before you look: which Epic do you expect in row 1, and which in row 6? Write both down.

**Set up the view (1 minute):**

1. **Boards › Backlogs**, team `HarborPoint Team`, level **Epics**.
2. **Column Options › + Add a column**: `Priority`, `Target Date`, `Tags` and `Area Path`. Select **OK**.

**Then read, top to bottom (3 minutes).** For each row, check three things against its position:

| Signal | Question to ask | What would look odd |
|:--|:--|:--|
| **Priority** field | Does it match the row's place? | A Priority 1 ranked below Priority 2s |
| **Target Date** | Is the deadline near, or fixed by someone outside HarborPoint? | An early, immovable date on a low-ranked row |
| **Tags** | Does a tag say this isn't optional? | `mandatory` on a row near the bottom |

One row fails all three. That's your odd one out.

!!! challenge "Challenge: Name the odd one out"
    One line each. Fix nothing, this is reconnaissance.

    1. **Which Epic** is ranked lower than its own fields say it should be?
    2. **What on its row** makes it more urgent than its position suggests? Name the field and the value.
    3. **Which team owns it** (its Area Path), and which *other* Epic does that same team own?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Start at row 6 and read upward. Compare each row's **Priority** with the rows above it, then look at its **Tags**. Then compare the **Area Path** of row 6 with row 1.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | Order | Epic | Area (owner) | Priority | Runs | Tags |
    |:-:|:--|:--|:--|:--|:--|
    | 1 | `Fraud Detection & Security` | Security | 1 | Sprint 9 → 20 | |
    | 2 | `Digital Banking Modernization` | Digital | 1 | Sprint 9 → 20 | |
    | 3 | `Customer Support Modernization` | Member Support | 2 | Sprint 9 → 19 | |
    | 4 | `Branch Experience Transformation` | Branch Experience | 2 | Sprint 9 → 20 | |
    | 5 | `Platform Foundations` | Core Platform | 2 | Sprint 9 → 16 | `enabler` |
    | 6 | `Compliance: Examination Readiness` | Security | **1** | Sprint 12 → **18** | `mandatory` |

    1. **`Compliance: Examination Readiness`, row 6.** It carries **Priority 1**, like the top two rows, yet sits below three Priority 2 Epics.
    2. Its **Target Date** is the end of **Sprint 18**, the earliest deadline on the list after the enabler, and the only one HarborPoint didn't choose: regulatory exam fieldwork begins then. Its tag is `mandatory`.
    3. **Security** owns it, and Security also owns row 1, `Fraud Detection & Security`.

    **So what?** The Compliance Epic was added in Sprint 12 and nobody re-ranked the portfolio. *If the team that owns priority number one also carries the mandatory exam work, which wins when they collide?* You'll answer that in [Lab 7](../day-2/lab-07-cross-team-bottleneck.md).

    <figure class="hp-shot" data-shot="lab01-epics-backlog" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › HarborPoint Team › Epics</span></div>

![Six Epics in portfolio order. Row 6 carries Priority 1 and the mandatory tag, and it's ranked last.](../assets/shots/lab01-epics-backlog.png){ loading=lazy }

<figcaption markdown>Six Epics in portfolio order. Row 6 carries **Priority 1** and the `mandatory` tag, and it's ranked last.</figcaption>
</figure>

??? note "Want a second opinion? Read the charter"
    The backlog is what teams will do; the **Program Charter** is what leaders said they wanted. Open **Overview › Wiki › Program › Program Charter** and find the FY2027 priorities. The row the charter marks **Mandatory** is the row the backlog ranks last.

    <figure class="hp-shot" data-shot="lab01-program-charter-priorities" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Wiki › Program › Program Charter › FY2027 portfolio priorities</span></div>

![The charter's own ranking. The bottom row is Mandatory, not optional, and the only date HarborPoint didn't pick: exam fieldwork begins in Sprint 18. Now compare it with row 6 of the Epics backlog.](../assets/shots/lab01-program-charter-priorities.png){ loading=lazy }

<figcaption markdown>The charter's own ranking. The bottom row is **Mandatory**, not optional, and the only date HarborPoint didn't pick: *exam fieldwork begins in Sprint 18*. Now compare it with row 6 of the Epics backlog.</figcaption>
</figure>

<div class="quiz quick" markdown>

**A director tells you three Epics are all "Priority 1". Where do you look to see which one the teams will actually work on first?**

- [ ] The **Priority** field
- [x] The **backlog order**
- [ ] The **Target Date**
- [ ] The **Tags**

<div class="quiz-why" markdown>
Priority fields are opinions: any number of items can say Priority 1, but only one can be first. Plans, forecasts and people all read the backlog **order** as the rank. The order is the decision.
</div>

</div>

!!! insight "Lighthouse insight: a backlog can't hold two rankings"
    Priority fields, tags and charters are *claims*. The backlog order is the *decision*, because it's the one ranking that plans, forecasts and teams actually read. When a claim and the order disagree, the fix is never to sort the list by a column. It's to find the person whose decision is missing, and ask for it.

**Fresh Eyes line 1:** *the mandatory Epic is ranked last; who should decide where it belongs?*

!!! checkpoint "Checkpoint"
    - [ ] I can name the odd one out, the field that gives it away, and the team that owns it
    - [ ] I wrote one question for Priya about where it belongs

!!! takeaway "Takeaway"
    Backlog order is the portfolio's real ranking: when it disagrees with reality, a decision is missing, so ask who should make it.

## Round 3 — Ruth's nine faults

<div class="msg" data-initials="RE" data-tone="teal" markdown>
<p class="msg-head"><strong>Ruth Ellison</strong><span>Program Manager, METP · 8:40 AM</span></p>

I've left you a present in your sandbox: a small pilot from the archive, **Travel Notice Pilot**. I roughed up its data the way real backlogs get roughed up. **Nine things are wrong.** Find them, fix them, and the numbers will tell you when you're done. I've been doing this to new delivery managers for thirty years. Most find seven.
</div>

**The goal.** Ruth has broken nine things in a small practice backlog that only you can see. Find all nine and fix them. You won't have to guess when you're finished: the Epic's progress bar starts at **30% of 30 points** and reads **40% of 35 points** once every fault is fixed. Nothing here is real work, so click freely.

**Why it matters.** Every number you will ever quote from Azure DevOps, a percent done, a point total, what's in a sprint, depends on five small fields being filled in correctly. Leave one blank or wrong and the number lies, and nobody notices. Ruth's nine faults are nine wrong fields.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Five fields under every number</b></p>
<div class="hp-flow hp-flow--cards" markdown>
<div class="hp-node" style="--c:#0f8b8d" markdown="span">:material-file-tree-outline: **Parent link** <small>which Feature and Epic it counts toward</small></div>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-account-group-outline: **Area Path** <small>whose backlog it shows up on</small></div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-calendar-month-outline: **Iteration Path** <small>which sprint, or which PI, will show it</small></div>
<div class="hp-node" style="--c:#7a4e9e" markdown="span">:material-progress-check: **State** <small>whether the bar counts it as done</small></div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-counter: **Estimate** <small>how much it adds to the total</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">Every one of Ruth's nine faults is one of these five fields, set wrong or left blank. Fix the field and the number fixes itself.</p>
</div>

**Set up your view (2 minutes):**

1. **Boards › Backlogs**, team **`P## Sandbox`**, level **Epics**.
2. **View options**: turn **In Progress Items** and **Completed Child Items** On. (On the Features and Stories levels, also turn **Parents** On.)
3. **Column Options › + Add a column**: `State`, `Area Path`, `Iteration Path`, `Target Date`, `Priority`, `Business Value`, `Story Points`. Then **+ Add a rollup column › From quick list**: **Progress by Story Points** and **Sum of Story Points**. **OK**.
4. Expand the Epic `P## - Travel Notice Pilot (training)` and everything under it. This tree is where you'll hunt.

<figure class="hp-shot" data-shot="lab01-sandbox-epic-before" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Epics (expanded, with rollup columns)</span></div>

![Ruth's present, before you touch it: the Epic reads 30% of 30, Travel dates picker sits beside the Features instead of under one, and the branch Feature carries an ⓘ: its Area Path belongs to another team.](../assets/shots/lab01-sandbox-epic-before.png){ loading=lazy }

<figcaption markdown>Ruth's present, before you touch it: the Epic reads **30% of 30**, `Travel dates picker` sits beside the Features instead of under one, and the branch Feature carries an ⓘ: its Area Path belongs to another team.</figcaption>
</figure>

**How to hunt.** Don't open items one at a time. Read the tree top to bottom and look for four kinds of odd:

| Look for | What it looks like on screen | The field behind it |
|:--|:--|:--|
| **Something in the wrong place** | A story sitting beside the Features instead of under one. A story at the very bottom under *Unparented*. A Feature with an ⓘ marker, or missing from your Features backlog | Parent link, Area Path |
| **An empty cell** | A blank Target Date. A blank Story Points | Target Date, Estimate |
| **A state that doesn't match the facts** | A Feature at 100% that's still Active. A story that has shipped but isn't Closed | State |
| **An order or a date that doesn't fit** | A Priority 1 Feature ranked last. An Iteration Path that names a PI instead of a sprint | Rank, Iteration Path |

Three of the nine are visible in the screenshot above before you click anything. The rest take one more look: a column, a Feature's stories, or an item's Discussion.

<div class="hp-stats" markdown>
<div class="hp-stat" style="--c:#d64545"><b>30% of 30</b><span>where the Epic starts</span></div>
<div class="hp-stat" style="--c:#2e8b57"><b>40% of 35</b><span>where it ends, all nine fixed</span></div>
<div class="hp-stat" style="--c:#c8962e"><b>23% → 50%</b><span>Travel notice in the app, and nobody wrote code</span></div>
<div class="hp-stat" style="--c:#12355b"><b>4 of 9</b><span>fixes that never move the Epic's bar at all</span></div>
</div>

!!! predict "Make a call"
    Look at your expanded tree. Without opening anything, how many of the nine faults can you already see? Write the number down. Ruth will ask for it at the end.

!!! challenge "Challenge: Beat Ruth"
    You have **twelve minutes**. Each clue below describes one kind of fault. For each one:

    1. Find the item in your tree and type its name in the box.
    2. Fix it in Azure DevOps. If you're stuck, open **The fix**.
    3. Glance at the Epic's bar. When all nine are fixed it reads **40% of 35**, and `P## - Travel notice in the app` reads **50% of 20**.

    **Scoring.** Ruth's average new delivery manager finds seven. Seven makes you a Bosun; all nine, a Harbor Pilot. **Halfway check:** at six minutes, if the Epic's total still reads **30**, you haven't found the orphan yet.

    **When time is called**, stop hunting. Open *Which fix changed which number* at the end of this round and make the fixes you missed with the room, so your Epic reads **40% of 35** before Round 4.

<div class="hunt" data-title="Ruth's nine faults" data-minutes="12" data-timer-label="Twelve minutes" data-ranks="Deckhand|Bosun|Harbor Pilot" data-reveal-label="The fix" markdown>

<div class="hunt-q" data-accept="picker|dates" data-answer="Travel dates picker" markdown>
**Skipped a level.** One story is attached straight to the Epic, skipping its Feature. The Epic counts it, but no Feature does. Which story?

<div class="hunt-where" markdown>
`Travel dates picker` sits right under the Epic, beside the Features. Open it from the tree (it's Closed, so the Stories backlog hides it). Under **Related Work**, change its **Parent** to `P## - Travel notice in the app`. The Epic's number doesn't move, because it already counted the story. The Feature gains 2 finished points.
</div>
</div>

<div class="hunt-q" data-accept="push|notification|expire" data-answer="Push notification when a travel notice expires" markdown>
**Orphan.** One story has no parent at all, so it counts toward nothing. Which story?

<div class="hunt-where" markdown>
`Push notification when a travel notice expires`. On the **Stories** backlog with **Parents** on, it sits at the very bottom under *Unparented Stories*. Set its **Parent** to `P## - Travel notice in the app`. The Epic's total grows by 3 points: work it never knew it had.
</div>
</div>

<div class="hunt-q" data-accept="branch|phone" data-answer="Travel notice at the branch and by phone (Area Path is HarborPoint\Training)" markdown>
**Wrong area.** The Epic has three Features, but your Features backlog shows only two. Which Feature is missing, and why?

<div class="hunt-where" markdown>
`P## - Travel notice at the branch and by phone` has its **Area Path** set to `HarborPoint\Training`, one level above yours, so your team doesn't own it. In the tree it carries an ⓘ marker ("owned by another team"); on your Features backlog it isn't there at all. Open it and set **Area** to `HarborPoint\Training\P##`. It appears on your Features backlog straight away. A team's backlog shows only its own area, here and in the real portfolio.

<figure class="hp-shot" data-shot="lab01-sandbox-feature-b-greyed" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories (Parents on)</span></div>

![The Feature your team doesn't own shows as a parent row with an ⓘ marker: its stories are in your area, the Feature isn't. At the bottom, under Unparented Stories, the orphan that counts toward nothing.](../assets/shots/lab01-sandbox-feature-b-greyed.png){ loading=lazy }

<figcaption markdown>The Feature your team doesn't own shows as a parent row with an ⓘ marker: its stories are in your area, the Feature isn't. At the bottom, under *Unparented Stories*, the orphan that counts toward nothing.</figcaption>
</figure>
</div>
</div>

<div class="hunt-q" data-accept="staff" data-answer="Branch staff can record a travel notice" markdown>
**In a PI, not a sprint.** One story's Iteration Path names the whole PI instead of a sprint, so no sprint board will ever show it. Which story?

<div class="hunt-where" markdown>
`Branch staff can record a travel notice`: its **Iteration Path** reads `HarborPoint\PI 4`. Set it to `HarborPoint\PI 4\Sprint 15`. Features can sit on a PI; stories belong in a sprint.
</div>
</div>

<div class="hunt-q" data-accept="saved|profile" data-answer="Travel notice saved to member profile" markdown>
**Finished, but not Closed.** One story has shipped and been approved, yet the bar counts it as not done. Which story?

<div class="hunt-where" markdown>
`Travel notice saved to member profile` is **Resolved**. Open it: the Discussion says it's deployed and approved. Set its **State** to **Closed** and watch `Travel notice in the app` jump. Progress bars count only **Closed**. Resolved means the code is finished, not that the work is.

<figure class="hp-shot" data-shot="lab01-sandbox-resolved-story" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Work item form › User Story › Travel notice saved to member profile</span></div>

![The evidence. State Resolved, and Ruth's comment: deployed, and approved by Compliance. That's what makes Closing it a correction rather than a cosmetic.](../assets/shots/lab01-sandbox-resolved-story.png){ loading=lazy }

<figcaption markdown>The evidence. State **Resolved**, and Ruth's comment: deployed, and approved by Compliance. That's what makes Closing it a correction rather than a cosmetic.</figcaption>
</figure>
</div>
</div>

<div class="hunt-q" data-accept="policy|limits" data-answer="Travel notice policy and limits" markdown>
**Done, but still open.** One Feature's stories are all Closed and its Target Date has passed, yet it's still Active. Which Feature?

<div class="hunt-where" markdown>
`P## - Travel notice policy and limits`: 100% of 4 points, due at the end of Sprint 13, still **Active**. Set its **State** to **Closed**. The Epic's points don't change, and the Feature still shows in the tree because you turned on **Completed Child Items**. But it leaves your **Features** backlog and every "open Features" list and plan it was still sitting on.
</div>
</div>

<div class="hunt-q" data-accept="branch|phone" data-answer="Travel notice at the branch and by phone (no Target Date)" markdown>
**No date.** One Feature has no Target Date, so no plan can place it and no "due soon" query can find it. Which Feature?

<div class="hunt-where" markdown>
`P## - Travel notice at the branch and by phone` again: its **Target Date** cell is empty. Set it to the **last day of Sprint 16** (**Boards › Sprints** shows the dates). Two faults on one Feature is normal. The item nobody can see is the item nobody maintains.
</div>
</div>

<div class="hunt-q" data-accept="intheapp|app" data-answer="Travel notice in the app" markdown>
**Ranked wrong.** One Feature's fields say "most important" and its position says "least". Which Feature?

<div class="hunt-where" markdown>
`P## - Travel notice in the app`: **Priority 1**, **Business Value 13**, due at the end of **Sprint 15**, yet ranked below a Priority 3 discovery Feature and a Priority 2 Feature due later. On your **Features** backlog, drag it to the top. It's the same disagreement you found in Round 2, only here you're the one who decides.
</div>
</div>

<div class="hunt-q" data-accept="edit|cancel" data-answer="Edit or cancel a travel notice" markdown>
**An estimate nobody typed in.** One story's size is written in words, where no total can read it. Which story?

<div class="hunt-where" markdown>
`Edit or cancel a travel notice` has an empty **Story Points** cell. Its Description says *refinement estimate: 2 points*. Type **2**. A total can only add up what someone typed, which is why `Instant Card Controls` in the real portfolio shows 105 points with four stories still unsized.
</div>
</div>

</div>

**You should see** when all nine are fixed:

| Item | Before | After |
|:--|:--|:--|
| `P## - Travel Notice Pilot (training)` (Epic) | 30% of **30** points | **40% of 35** points |
| `P## - Travel notice in the app` | 23% of 13, ranked **last** | **50% of 20**, ranked **first** |
| `P## - Travel notice at the branch and by phone` | not on your backlog, no date | 0% of 11, due end of Sprint 16 |
| `P## - Travel notice policy and limits` | Active at 100% | **Closed**, gone from the Features backlog |

If a rollup cell stays grey, refresh the page: it recalculates in the background.

<figure class="hp-shot" data-shot="lab01-sandbox-epic-after" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Epics (all nine faults fixed)</span></div>

![All nine fixed: the Epic reads 40% of 35, Travel notice in the app is 50% of 20 and on top, the branch Feature has a date, and the finished Feature has gone to Closed.](../assets/shots/lab01-sandbox-epic-after.png){ loading=lazy }

<figcaption markdown>All nine fixed: the Epic reads **40% of 35**, `Travel notice in the app` is **50% of 20** and on top, the branch Feature has a date, and the finished Feature has gone to Closed.</figcaption>
</figure>

??? pilot "Harbor Pilot · Which fix changed which number"
    | Fix | Epic (points) | Feature A (points) | Anything else |
    |:--|:--|:--|:--|
    | Re-parent the skipped story | no change | +2 total, +2 done | |
    | Parent the orphan | +3 total | +3 total | |
    | Fix the Feature's area | no change | | Feature B appears on your backlog |
    | Sprint, not PI | no change | | The story appears in Sprint 15 |
    | Close the Resolved story | +5 done | +5 done | |
    | Close the finished Feature | no change | | It leaves the backlog and every open-Features list |
    | Set the Target Date | no change | | Feature B can sit on a plan |
    | Re-rank | no change | | Your Features backlog now reads like the priority it claims |
    | Enter the estimate | +2 total | +2 total | |

    Four of the nine fixes never moved the Epic's bar. The bar is one lens. A Feature with no date, in the wrong area, scheduled to no sprint, is invisible to three others.

!!! insight "Lighthouse insight: the Feature that got better without anyone writing code"
    `Travel notice in the app` went from **23% to 50%** in ten minutes, and the pilot itself didn't change at all. Nine wrong fields were hiding 7 points of finished work and 7 points of work nobody had counted. A progress bar measures how well the data is kept as much as how much work is done.

    There's a trap on the other side: a team that closes work *to* move a bar. The difference is evidence. Ruth's Resolved story had a Discussion saying it was deployed and approved, so closing it corrected the record. When a bar jumps, ask which kind of change made it jump.

<div class="quiz quick" markdown>

**You closed the Resolved story and the Feature's bar jumped from 23% to 48%. What did you actually change about the pilot?**

- [ ] Nothing: the work was finished either way, you corrected the record
- [ ] You accepted untested work as done
- [ ] You moved 5 points of work into this sprint
- [x] Nothing about the pilot; you made the data say what the Discussion already said

<div class="quiz-why" markdown>
The story was deployed and approved: the work was done, the record wasn't. Closing it corrects the data. The trap is the reverse move, closing work *because* it would improve the bar, which the second option describes. The Discussion is your evidence that this was the first case, not the second.
</div>

</div>

<div class="msg" data-initials="RE" data-tone="teal" markdown>
<p class="msg-head"><strong>Ruth Ellison</strong><span>Program Manager, METP · 9:05 AM</span></p>

Seven is the average. Now look at the number you wrote down before you touched anything. The gap between that and nine is how many faults you'd have reported to Priya as *progress*. Every backlog you'll ever inherit has a version of these. Nobody planted them.
</div>

**Fresh Eyes line 2:** *how many of the real portfolio's bars rest on links and states nobody has checked?*

!!! checkpoint "Checkpoint"
    - [ ] My Epic `P## - Travel Notice Pilot (training)` reads **40% of 35 points**
    - [ ] `P## - Travel notice in the app` reads **50% of 20** and sits at the top of my Features backlog
    - [ ] `P## - Travel notice at the branch and by phone` is on my backlog with a Target Date, and `Travel notice policy and limits` is Closed

!!! takeaway "Takeaway"
    Five fields carry every number you'll ever quote (parent, area, iteration, state, estimate), so when a bar surprises you, check the fields before you believe the bar.

## Round 4 — Now for real: Priya's portfolio on one screen

**The goal.** Build the view you'll come back to for the next two days: every Digital Feature on one screen, with how far along it is, how big it is, who owns it and when it's due, without opening a single work item. Then test what that screen tells you, with one sum.

**Why it matters.** This is the screen a manager glances at before a meeting. Round 3 showed you how its numbers can be wrong. This round shows you what one of them leaves out.

!!! predict "Make a call"
    Once it's built, will the Epic's percent done look **better or worse** than the Features you can see under it? Round 3 just showed you a Closed Feature vanish from a backlog. Decide before you build.

**Build the view (3 minutes):**

1. **Boards › Backlogs**, team `Digital Portfolio`, level **Features**.
2. **View options**: turn **Parents**, **In Progress Items** and **Completed Child Items** On.
3. **Column Options › + Add a column**: `Area Path`, `Target Date`, `Business Value`, `Tags`. Then **+ Add a rollup column › From quick list**: **Progress by Story Points**, **Sum of Story Points** and **Progress by all Work Items**. **OK**.

**Then test it.** Read the Epic's two numbers, add up its Features, and find the gap.

<div class="hunt" data-title="The missing points" data-ranks="Deckhand|Bosun|Harbor Pilot" markdown>

<div class="hunt-q" data-accept="58+455" data-answer="58% of 455 points" markdown>
What does the Epic **Digital Banking Modernization** read? Give its percent done by Story Points and its total points.

<div class="hunt-where" markdown>
**58% of 455.** It's the Epic row, which shows because **Parents** is on. Keep both numbers. You're about to test them.
</div>
</div>

<div class="hunt-q" data-accept="348" data-answer="348 points" markdown>
Now add up **Sum of Story Points** for the six Features you can see under it. What do you get?

<div class="hunt-where" markdown>
**348**: 93 + 51 + 0 + 105 + 56 + 43. The Epic says 455. So 107 points are being counted that you can't see.
</div>
</div>

<div class="hunt-q" data-accept="closed|redesign|paperless|hidden" data-answer="Two Closed Features: Mobile App Redesign (55) and Paperless Statements &amp; Documents (52)" markdown>
Where are the other **107** points?

<div class="hunt-where" markdown>
In **two Closed Features**: `Mobile App Redesign` (55) and `Paperless Statements & Documents` (52). A backlog hides closed items at its own level, exactly the way your finished Feature vanished in Round 3. The Epic's bar still counts them. To see them, open the `Digital Portfolio` Features **board** and look in the Closed column. So the Epic looks healthier than the Features you can see, which settles your call.
</div>
</div>

</div>

<figure class="hp-shot" data-shot="lab01-digital-features-rollup" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › Digital Portfolio › Features (Parents on, three rollup columns)</span></div>

![The Epic reads 58% of 455 points, but its six visible Features add up to only 348. Note Spending Insights at 88% and Real-Time Fraud Alerts at 4%.](../assets/shots/lab01-digital-features-rollup.png){ loading=lazy }

<figcaption markdown>The Epic reads **58% of 455 points**, but its six visible Features add up to only 348. Note `Spending Insights` at **88%** and `Real-Time Fraud Alerts` at **4%**.</figcaption>
</figure>

**Two more things to notice, for later:**

- `Real-Time Fraud Alerts` sits in a Mobile Banking area, but its parent is *Fraud Detection & Security*, not this Epic. Round 6 comes back to it.
- `Instant Card Controls` reads 105 points, and four of its twenty stories have no estimate. That's Ruth's ninth fault, out in the real world.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Rollup climbs the tree, and only Closed work counts</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2e8b57" markdown="span">:material-checkbox-marked-circle-outline: **Stories** <em class="hp-big">17 of 26</em> <small>closed under one Feature</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#0f8b8d" markdown="span">:material-flag-outline: **Feature** <em class="hp-big">61%</em> <small>Mobile Check Deposit 2.0, by points</small></div>
<div class="hp-arrow"></div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-layers-triple-outline: **Epic** <em class="hp-big">58%</em> <small>of 455 points, closed Features included</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">Each level adds up the level below it, closed work included, even when the backlog hides it.</p>
</div>

<div class="quiz quick" markdown>

**`Spending Insights` is the most complete active Digital Feature, at 88%. Its Business Value is 5. `Real-Time Fraud Alerts` (value 20) is at 4%, and `Instant Card Controls` (value 20, Dana's ask) hasn't started. What do you tell Priya?**

- [ ] Good news: the most complete Feature is nearly there
- [x] It's true, and it's the lowest-value active Feature; ask Digital Accounts why it went ahead of a value-20 leadership ask
- [ ] Bad news: 88% means it's late
- [ ] Move Digital Accounts onto Fraud Alerts

<div class="quiz-why" markdown>
Progress tells you how far along the work is, not whether it's the right work. Finishing `Spending Insights` makes sense: only 5 points are left. The sharp question is why a value-5 Feature went ahead of `Instant Card Controls`, which the same team owns. There may be a good reason, such as a dependency, so ask before you judge. And don't ask why Digital Accounts didn't help Mobile: capacity doesn't pour from one team into another.
</div>

</div>

**Fresh Eyes line 3:** *the most complete Digital Feature is the least valuable one; was that a choice?*

<div class="msg" data-initials="PR" data-tone="teal" markdown>
<p class="msg-head"><strong>Priya Raman</strong><span>Director, Digital Banking · 11:34 AM</span></p>

Three things that look odd, each with the screen it came from and a number. The last one nobody has said out loud in six months. Keep the list; you'll need it at ten tomorrow, when Dana asks why mobile has fallen behind.
</div>

!!! checkpoint "Checkpoint"
    - [ ] My `Digital Portfolio` Features backlog shows the three rollup columns. Labs 2 and 4 use this view
    - [ ] I can say where the 107 points are

!!! takeaway "Takeaway"
    A rollup column turns a Features backlog into a one-screen status report. It tells you how far along the work is, not whether it's the right work, and it counts closed work the backlog hides.

## Round 5 — Four lenses on one Feature

Azure DevOps shows a Feature in at least four places. Priya fires four questions about `Mobile Check Deposit 2.0`, Digital Banking's biggest active Feature and the one due soonest. Answer each, and note which view answered it fastest.

<div class="hunt" data-title="Four questions, four lenses" data-ranks="Deckhand|Bosun|Harbor Pilot" markdown>

<div class="hunt-q" data-accept="61+93" data-answer="61% of 93 points" markdown>
"How far along is it, and how big?"

<div class="hunt-where" markdown>
**61% of 93 points**, due at the end of **this** sprint. **Lens 1, the backlog row** on your `Digital Portfolio` Features backlog: every Feature at once, but no *why*.
</div>
</div>

<div class="hunt-q" data-accept="high|atrisk|1" data-answer="Risk 1 - High, tagged at-risk" markdown>
"Has anyone already flagged it? What's its Risk, and which tag says so?"

<div class="hunt-where" markdown>
**Risk `1 - High`**, tagged `at-risk`. **Lens 2, the work item form.** Select the title. **History** shows every change, by whom and when; the Discussion holds the comment that came with the tag. One item at a time, but the only lens with a memory.

<figure class="hp-shot" data-shot="lab01-f2-work-item-form" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Work item form › Feature › Mobile Check Deposit 2.0</span></div>

![Lens 2, the form: Risk 1 - High, the at-risk tag, and a Target Date at the end of this sprint. The Discussion shows who raised the flag, and when.](../assets/shots/lab01-f2-work-item-form.png){ loading=lazy }

<figcaption markdown>Lens 2, the form: **Risk 1 - High**, the `at-risk` tag, and a **Target Date** at the end of *this* sprint. The Discussion shows who raised the flag, and when.</figcaption>
</figure>
</div>
</div>

<div class="hunt-q" data-accept="17+26|17" data-answer="17 of 26 stories" markdown>
"How many of its stories are done, out of how many?"

<div class="hunt-where" markdown>
**17 of 26** stories, and **1 of 10** bugs. **Lens 3, the Features board**: **Boards › Boards**, team `Mobile Banking`, level **Features**. The card's child annotations say it. Columns show where work waits; a board has no calendar.
</div>
</div>

<div class="hunt-q" data-accept="demo|system" data-answer="PI 4 System Demo, at the end of Sprint 16" markdown>
"On the program plan, which milestone comes first after today?"

<div class="hunt-where" markdown>
**PI 4 System Demo**, end of Sprint 16. **Lens 4, the Delivery Plan**: **Boards › Delivery Plans › HarborPoint Program Plan**, the Mobile Banking row. The `Mobile Check Deposit 2.0` card ends a few days after the **today** line, and `Real-Time Fraud Alerts` carries a red dependency badge. **Look, don't drag:** dragging a card moves the real work item for everyone.

<figure class="hp-shot" data-shot="lab01-program-plan-f2" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Delivery Plans › HarborPoint Program Plan</span></div>

![Lens 4, the calendar: Mobile Check Deposit 2.0 ends a few days after today, and Real-Time Fraud Alerts carries a red dependency badge.](../assets/shots/lab01-program-plan-f2.png){ loading=lazy }

<figcaption markdown>Lens 4, the calendar: `Mobile Check Deposit 2.0` ends a few days after **today**, and `Real-Time Fraud Alerts` carries a **red** dependency badge.</figcaption>
</figure>
</div>
</div>

</div>

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>Four lenses, four questions</b></p>
<div class="hp-flow hp-flow--cards" markdown>
<div class="hp-node" style="--c:#0f8b8d" markdown="span">:material-format-list-bulleted: **Backlog row** <small>How far along? How big?</small></div>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-card-text-outline: **Work item form** <small>Why? Who changed what, and when?</small></div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-view-column-outline: **Board** <small>Where is the work stuck?</small></div>
<div class="hp-node" style="--c:#7a4e9e" markdown="span">:material-calendar-range: **Delivery Plan** <small>When will it land, next to other teams?</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">**How far, why, where, when.** A status claim that holds up uses at least two lenses.</p>
</div>

!!! challenge "Challenge: Find the 11 points the bar refuses to count"
    `Biometric Login` reads 53%. Somewhere on Mobile Banking's boards sit **11 points of finished code** that rollup calls *not done*. Find them, and say why they're stuck.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    You met this in Round 3: finished isn't Closed. Which column on a Stories board means "finished, waiting"?

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    **Boards › Boards**, team `Mobile Banking`, level **Stories**, the **Resolved** column. Skip the bugs; three stories carry points: 11 in all, code complete and waiting for QA. Two are `Biometric Login`'s, one is `Mobile Check Deposit 2.0`'s. Mobile Banking has **one tester**. Close them and Biometric Login would read about 69%.

    Also on this board: **Active 16/5** and **Resolved 6/5** in red. Both columns are over their work-in-progress limit of five. Nobody enforces it, but the board is telling you the team has started far more than it can finish.

    <figure class="hp-shot" data-shot="lab01-mobile-stories-resolved" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Boards › Mobile Banking › Stories</span></div>

![Three stories, 11 points of finished code, wait in Resolved for the team's only tester. The red 16/5 and 6/5 headers: both columns are over their limit.](../assets/shots/lab01-mobile-stories-resolved.png){ loading=lazy }

<figcaption markdown>Three stories, **11 points** of finished code, wait in Resolved for the team's only tester. The red **16/5** and **6/5** headers: both columns are over their limit.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Priya asks: "Who moved the target date on Mobile Check Deposit 2.0, and when?" Which lens do you open?**

- [ ] The Delivery Plan
- [x] The work item form, and its **History**
- [ ] The Features board
- [ ] The backlog with rollup columns

<div class="quiz-why" markdown>
Only the form keeps **History**: every change, who made it and when. The plan shows where the date is now, not who moved it.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] I answered all four questions and can name the lens for each
    - [ ] I can explain why `Biometric Login` is further along than 53%, and still not done

!!! takeaway "Takeaway"
    No single view gives a Feature's status. Pair at least two, and check the board before you quote a progress bar.

## Round 6 — Who owns what

Round 4 left a loose end: a Feature on Priya's backlog that isn't in her Epic. Three fields answer three questions managers mix up all the time:

| Question | Where Azure DevOps records it |
|:--|:--|
| Which team **owns** it? | The Feature's **Area Path** |
| Which priority does it **serve**? | Its **Parent** link, the Epic above it |
| Who actually **builds** it? | The **Area Paths of its children** |

The area tree is HarborPoint's org chart for work. A delivery team sees only its own area; `Digital Portfolio` and `HarborPoint Team` include sub-areas, which is why Priya sees both Digital teams on one backlog, and `HarborPoint Team` leaves out `Training`, so your sandbox never clutters program views. You felt this in Round 3: one wrong Area Path and a Feature fell off your backlog.

!!! challenge "Challenge: Priority one, built by whom?"
    One Feature serves the portfolio's **number one** priority, yet a **Digital** team owns and mostly builds it. Find it, then answer:

    1. Which team owns it, and which Epic does it serve?
    2. How many of its child stories sit in each team's area, and how many points?
    3. Whose progress report will it show up in, and whose will it be missing from?

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    It's tagged `cross-team`. To see all its children, you need a team whose area covers *every* builder.

??? pilot "Harbor Pilot · Hint 2: Set the heading"
    **Boards › Backlogs**, team `HarborPoint Team`, level **Features**, **Parents** On and **Completed Child Items** On. Add **Node Name** and **Story Points**. Expand the Feature under *Fraud Detection & Security*. Leave the bugs out of your count.

??? pilot "Harbor Pilot · Hint 3: Bring it into port (full solution)"
    **`Real-Time Fraud Alerts`**, tagged `cross-team`. **Mobile Banking** owns it; it serves *Fraud Detection & Security*, priority number one.

    | Children in area | Stories | Points |
    |:--|:-:|:-:|
    | Mobile Banking | 7 | 30 |
    | Security | 2 | 13 |
    | Core Platform | 2 | 8 |
    | **Total** | **11** | **51** (2 done, 4%) |

    It counts toward Simone Laurent's Epic and is missing from Priya's, though a Digital team owns it and does most of the building. **So what?** Report Digital's progress Epic by Epic and the Digital Feature most likely to hurt the program is invisible. Put it on your Fresh Eyes list.

    <figure class="hp-shot" data-shot="lab01-f9-children-by-area" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › HarborPoint Team › Features › Real-Time Fraud Alerts expanded</span></div>

![One Feature, three builders. Node Name shows seven stories in Mobile Banking (30 points), two in Security (13) and two in Core Platform (8). Mobile's bugs ride along in the same tree.](../assets/shots/lab01-f9-children-by-area.png){ loading=lazy }

<figcaption markdown>One Feature, three builders. **Node Name** shows seven stories in Mobile Banking (30 points), two in Security (13) and two in Core Platform (8). Mobile's bugs ride along in the same tree.</figcaption>
</figure>

!!! insight "Lighthouse insight: Features are the unit of conversation"
    Leadership talks in priorities and Epics; teams talk in stories. The **Feature** is where the two meet: small enough to deliver in a PI, big enough to mean something to Dana. Make Features your unit of status and treat stories as **evidence**: drop a level to prove a point, then climb back up.

!!! checkpoint "Checkpoint"
    - [ ] I can say who owns and builds `Real-Time Fraud Alerts`, and which priority it serves

!!! takeaway "Takeaway"
    Owns, serves and builds are three different questions, and the Feature most likely to hurt you is the one where the three answers split.

## Round 7 — Fresh eyes for Priya

It's 11:20. You have three Fresh Eyes lines and ten minutes to make them a page.

!!! deliverable "Deliverable"
    A wiki page `/Training/P##/Fresh Eyes` with **three questions** for Priya, each with the view it came from and one number.

    1. **Overview › Wiki**, find `Training`, hover it, open its **⋯** menu, **Add sub-page**, name it `P##`, save.
    2. Add `Fresh Eyes` beneath `P##` the same way. Lab 2 adds its readout next to it.

??? pilot "Harbor Pilot · A model page"
    > 1. **The mandatory Epic is ranked last.** *Compliance: Examination Readiness* carries Priority 1 and a regulator's date in Sprint 18, and sits at row 6 of the Epics backlog. Who decides where it belongs, and when do we tell Security which of its two Epics wins? *(HarborPoint Team › Epics backlog)*
    > 2. **Our most complete Feature is our least valuable.** `Spending Insights` is 88% done at Business Value 5, while `Instant Card Controls` (value 20, Dana's ask) hasn't started and `Real-Time Fraud Alerts` (value 20) is at 4%. Was that sequence a choice? *(Digital Portfolio › Features backlog, rollup)*
    > 3. **Our riskiest Feature isn't in our Epic.** `Real-Time Fraud Alerts` is owned and mostly built by Mobile Banking but serves *Fraud Detection & Security*, so a Digital Epic report never shows it. How do we want it reported? *(HarborPoint Team › Features, Node Name)*

    Three questions, three views, three numbers, no adjectives. That's a Fresh Eyes page.

!!! checkpoint "Checkpoint"
    - [ ] `/Training/P##/Fresh Eyes` exists with three questions, each naming its view

!!! takeaway "Takeaway"
    Fresh eyes are a one-time asset: write down what looks odd on your first day, with the view that showed it, before the portfolio starts looking normal.

## Knowledge check

<div class="quiz" markdown>

**The Compliance Epic is mandatory, carries Priority 1, and is ranked last on the Epics backlog. What's the best reading?**

- [ ] Compliance is the least important Epic, as the backlog says
- [ ] Priority 1 overrides backlog order, so no action is needed
- [x] Ranking and reality disagree, and someone with authority needs to decide where it belongs
- [ ] The backlog is misconfigured and should be sorted by Priority

<div class="quiz-why" markdown>
Plans, forecasts and people read backlog order as rank. A mandatory Epic with a regulator's date sitting last isn't a data error; it's a decision nobody made when the Epic arrived in Sprint 12. And a backlog can't be sorted by a column: people set its order.
</div>

</div>

<div class="quiz" markdown>

**A Feature on a real team's backlog reads 40% by Story Points. Which of these would make the bar understate the truth?**

- [ ] A story scheduled to the wrong sprint
- [x] Finished stories left in Resolved, and finished stories with no parent link
- [ ] A Feature with no Target Date
- [ ] The Feature being ranked too low

<div class="quiz-why" markdown>
Rollup counts Closed descendants, reached through Parent links. Finished work in Resolved counts as not done, and finished work with no parent isn't counted at all. The other three faults are real, but they hide the Feature from sprints, plans and priority, not from its own progress bar.
</div>

</div>

<div class="quiz" markdown>

**Dana asks: "When will Real-Time Fraud Alerts land, compared with the System Demo and the other teams it needs?" Which view answers fastest?**

- [ ] The Digital Portfolio Features backlog with rollup columns
- [ ] The Mobile Banking Features board
- [x] A Delivery Plan with the contributing teams' rows and the PI markers
- [ ] The Feature's work item form

<div class="quiz-why" markdown>
Only a Delivery Plan puts several teams, dates, milestone markers and dependency badges on one screen. The backlog says how far along; the plan says when, and who's waiting on whom.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. Where does your portfolio *ranking* live today: backlog order, a slide, or someone's head? Do they agree?
    2. Of Ruth's nine faults, which three would you find in your own backlog this afternoon? Which one would surprise your leadership most?
    3. Think of a Feature one team "owns" but three build. Whose report shows it, and whose misses it?
    4. What does "done" mean on your teams' boards, and how much finished-but-not-Closed work hides in your progress bars?

!!! bonus "Extra knots"
    1. **Break it again, on purpose.** In your sandbox, move one closed story under `Travel notice in the app` to Resolved, then back. Watch which rollup columns react, and how long they take. Now you know what a lagging bar looks like.
    2. **The program's front window.** Open **Overview › Dashboards › HarborPoint Program Overview**. For each widget, note the question it answers and its lens. Which of the four lens questions does it *not* answer? Keep your notes for Lab 5.
    3. **The Feature that won't close.** On the `HarborPoint Team` Features backlog, find a real Feature at 100% progress but still **Active**, Ruth's sixth fault in the wild. Check its **Target Date**. What does it do to a portfolio report? (You'll meet it again in Lab 3 and on Day 3.)

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes in your own Azure DevOps:

    1. **Hold your ranking up to the light.** Lay the Epics (or top-level) backlog your leadership treats as the portfolio beside your last written priority list. Note every disagreement, and who could settle it.
    2. **Run Ruth's nine on one real Feature.** Pick your most important Feature and check its tree for each fault: stories parented to the wrong level or to nothing, items in the wrong area, stories on a PI node, finished work in Resolved, missing dates and estimates. Count what you find before you quote its percentage again.
    3. **Build your Feature status view once.** On your Features backlog, add **Progress by Story Points**, **Sum of Story Points** and **Progress by all Work Items**. Column settings are per user, so nobody else is affected, and you can retire the "how far along" spreadsheet.

## Key takeaways

<div class="hp-stats" markdown>
<div class="hp-stat" style="--c:#d64545"><b>Row 6</b><span>where the mandatory Epic sits. The order is the decision</span></div>
<div class="hp-stat" style="--c:#2e8b57"><b>40% of 35</b><span>the number that told you all nine faults were fixed</span></div>
<div class="hp-stat" style="--c:#c8962e"><b>107 points</b><span>closed work the backlog hides and the Epic still counts</span></div>
<div class="hp-stat" style="--c:#12355b"><b>2 lenses</b><span>the minimum behind any status claim you repeat</span></div>
</div>

- **Know where the answer lives.** View and team context decide what you see: the backlog shows six Digital Features, the Epic has eight.
- **The order is the decision.** Priority fields are opinions; backlog order is the real ranking. When rank and reality disagree, find out who should decide.
- **Five fields carry every number.** Parent link, Area Path, Iteration Path, State and estimate. Nine faults in those fields hid 7 points of finished work and 7 of unseen scope; check the fields before you believe the bar.
- **Rollup is your status report.** Rollup columns put an Epic's Feature status on one screen, closed work included. They show how far along the work is, not whether it's the right work.
- **Progress bars count only Closed.** Resolved work shows as not done, so know what "done" means on a team's board before you quote its percentage.
- **Owns, serves, builds.** Area Path, Parent link and the children's areas answer three different questions. Cross-team Features hide in the gaps.
