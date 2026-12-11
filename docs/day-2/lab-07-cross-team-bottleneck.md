---
title: "The Cross-Team Bottleneck"
lab: 7
day: 2
module: "Module 7 · Connecting Teams, Backlogs, and Delivery Plans"
duration: 55
class_minutes: 40
class_parts: [1, 2, 3, 4]
sea_state: rough
role: "Delivery Manager, Digital Banking"
summary: "Real-Time Fraud Alerts, priority number one, is slipping. Trace its dependencies across three teams, find the one the plan can't show, and give the CRO options she can actually decide on."
one_thing: "A plan with no red lines is not a plan with no risk. Most cross-team bottlenecks are priority decisions nobody made, so bring options and name who decides."
next_title: "Lab 8 · The Executive Status Review"
next_url: "day-2/lab-08-executive-status-review/"
next_hook: "The Executive Committee has heard 'delays' from three directions, and Dana has ten minutes on Thursday. You get one page to tell her whether Lighthouse will make it, the two things that worry you most, and what you need her to decide."
---

!!! briefing "Mission briefing"
    **Real-Time Fraud Alerts** lets members confirm or deny a suspicious transaction from the app within seconds. It sits under the number one Epic, Mobile Banking owns it, Security and Core Platform build parts of it, and it's due at the PI 4 System Demo (where every team shows leadership what the PI delivered), the end of Sprint 16. It is 4% done.

    You've seen it twice: a red line in Lab 2 and the one **Blocked** story on your Command Center. Today you pull that thread. The work it waits on sits in a team you don't manage, so your job is to make the problem visible and give the priority's owner options.

    **Done looks like:** a Delivery Plan that shows the conflict (Parts 1–2), a saved query that shows what the plan can't (Part 3), and an options matrix with a five-sentence recommendation for Simone (Part 4).

<div class="msg" data-initials="SL" data-tone="coral" markdown>
<p class="msg-head"><strong>Simone Laurent</strong><span>Chief Risk Officer · 7:48 AM</span></p>

Fraud Alerts is our number one priority and a committed PI 4 objective. I heard, secondhand, that it's "a bit behind." I don't do secondhand. Tell me who's waiting on whom, how late it really is, and what my options cost. If a decision is mine, say so. I'm with Dana at four.
</div>

## What you'll walk away with

- Put a cross-team initiative on one calendar, and read a red dependency line for what it is
- Find what a Delivery Plan cannot show with a direct-links query
- Turn a scheduling conflict into options, each with a cost and a named decider
- Extra knots: size a dependency at story level, and trace a slip to its root cause

## Before you set sail

- **Stands alone:** no earlier lab needed. Labs 2 and 5 only set up the story.
- **Read, never change** the teams' work. You build your own plan instead of touching the official **HarborPoint Program Plan**.
- **Time-box:** 40 minutes, Parts 1 to 4. Protect 12 minutes for Part 4: the options are the point.

!!! warning "Look, but don't drag"
    A Delivery Plan is a live view, not a copy: every card *is* the real work item. Dragging a card or its edge rewrites its Iteration or Target Date for everyone, on every backlog and plan. On this plan you **select**; you never **drag**.

## Part 1 — Put three teams on one calendar

**The question:** which teams build Fraud Alerts, and when does each part land?

A **Delivery Plan** lays several teams' backlogs on one sprint calendar, a row per team, and draws the dependency links between their cards. Cards come from each team's backlog, so a Feature appears when its team's row is on the plan; you don't add Features one by one. **Markers** put the dates that aren't sprints, a demo or an exam, on the same calendar, so a collision shows without any date math.

The dependency links already exist: someone created them on the work items, and the plan only draws them. The briefing names the teams to add.

!!! speedrun "Speed run · 8 minutes"
    Build a Delivery Plan named `P## - Fraud Alerts Plan` with:

    - the **Features** backlog of `Mobile Banking`, `Security` and `Core Platform`
    - a marker `PI 4 System Demo` on the last day of Sprint 16, and `Regulatory exam fieldwork` on the first day of Sprint 18
    - cards that show their parent, tags and a child rollup bar

<div class="timer" data-minutes="8" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Plans live under **Boards › Delivery Plans**: the entry below **Queries** in the left menu's Boards section, not a tab on the board page. Create the plan first: its sprint cells show the dates you need. Then, in the plan's **Settings**, use **Markers** and **Fields**.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    1. **Boards › Delivery Plans** › **+ New plan**. **Name** `P## - Fraud Alerts Plan`.
    2. In the team grid, set **Project** `HarborPoint`, **Team** `Mobile Banking`, **Backlog** `Features`. **+ Add team** twice more for `Security` and `Core Platform`, both at `Features`. Select **Create**.
    3. Note the dates in the **Sprint 16** and **Sprint 18** cells.
    4. **Settings** › **Markers** › **+ Add marker**: the last day of Sprint 16, **Label** `PI 4 System Demo`. Add a second on the first day of Sprint 18, `Regulatory exam fieldwork`.
    5. **Fields**: turn on **Show Parent** (each card names its Epic), **Show Tags** and **Show child rollup data**. **Save**.
    6. Expand every row (the arrow next to **Teams**) and zoom until Sprints 13 to 18 fill the screen. Zoom out further to see a whole PI or several months at once.

    No **+ Add marker** button? Check you're in **your** plan, `P## - Fraud Alerts Plan`: other plans, the official **HarborPoint Program Plan** among them, open read-only for you.

    <figure class="hp-shot" data-shot="lab07-hint-new-plan" markdown>
    <div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Delivery Plans › + New plan</span></div>

    ![The New delivery plan panel: three rows, Mobile Banking, Security and Core Platform, each at Features. Delivery Plans in the left menu, Add team and Create are highlighted.](../assets/shots/lab07-hint-new-plan.png){ loading=lazy }

    <figcaption markdown>Steps 1 and 2: one row per team, each at **Features**. **+ Add team** adds a row; **Create** builds the plan.</figcaption>
    </figure>

    <figure class="hp-shot" data-shot="lab07-hint-plan-markers" markdown>
    <div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Delivery Plans › P## - Fraud Alerts Plan › Settings › Markers</span></div>

    ![Plan settings, Markers tab: PI 4 System Demo on 1/8/2027 and Regulatory exam fieldwork on 1/25/2027. The Fields tab sits just below Markers.](../assets/shots/lab07-hint-plan-markers.png){ loading=lazy }

    <figcaption markdown>Steps 4 and 5: one row per marker, a date and a label. **Fields** is the next tab down. Shown read-only here; on your own plan you can type in the boxes.</figcaption>
    </figure>

    **Expected result:** `Real-Time Fraud Alerts`, in the Mobile Banking row, ends right at your System Demo marker. In the Security row, `Fraud Scoring Engine v2` runs a full sprint past it.

<div class="quiz quick" markdown>

**To see how the plan would look if `Fraud Scoring Engine v2` ended a sprint sooner, you drag its card's edge back one sprint. What did you just change?**

- [ ] Only your own plan, because you built it
- [x] The Feature's real Target Date, for everyone
- [ ] A what-if copy you can throw away later

<div class="quiz-why" markdown>
A Delivery Plan is a live editing surface, not a copy. "Your plan" only means you own its settings, so select, never drag.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My plan shows three team rows at Features level, with both markers in place

!!! takeaway "Takeaway"
    Put every contributing team on one calendar, with the dates that matter marked, before anyone argues about who is late.

## Part 2 — Read the red line

**The question:** a Security Feature runs past the System Demo. Does that matter to Fraud Alerts?

**Two words first.** A dependency is one link, read from either end:

- **Predecessor:** the item that must land first. `Fraud Scoring Engine v2` is Fraud Alerts' predecessor.
- **Successor:** the item waiting on it. Fraud Alerts is Fraud Scoring Engine v2's successor.

It's a link, not a field, so there's no Predecessor box on the form: find it on the work item's **Links** tab, or under **Related Work**.

1. Select the chain-link badge on `Real-Time Fraud Alerts` (red means a conflict). The **Dependencies** dialog lists seven pairs: Feature rows (trophy icon) and the story rows inside them (book icon). Each arrow points at the predecessor, wherever it sits, so the arrows don't all face one way. One that points *forward* in time means the item is waiting on something scheduled later: a conflict, shown red.

    | Waiting | Predecessor (must land first) | Verdict |
    |---|---|---|
    | `Real-Time Fraud Alerts` (Sprint 16) | `Fraud Scoring Engine v2`, Security (Sprint 17) | **Red:** ends a sprint *after* Fraud Alerts is due |
    | Two Fraud Alerts stories (Sprints 14 and 15) | `Real-time fraud risk score API` (Sprint 16) | **Red:** both wait on one later story |
    | `Real-Time Fraud Alerts` | `Unified Notification Service`, Core Platform (Sprint 15) | Fine |
    | Three more story pairs | | Fine |

    **Why two kinds of date?** A Feature sits on a whole PI, so its **Iteration End Date** is the PI's last day for every Feature and says nothing; its **Target Date** is the promise, so Feature rows compare Target Dates. A story sits in one sprint, so story rows compare the end dates of their sprints.

    **Story links don't roll up.** The Feature pair and the story pairs are separate links that someone created separately. Linking two stories never links their Features, so a plan at Features level misses any dependency that exists only between stories. Part 3 finds one.

2. **Close** it and select **Show and hide dependencies** to draw every line. Black is fine; red with a ⊗ is a conflict.

<figure class="hp-shot" data-shot="lab07-plan-feature-red-line" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Delivery Plans › P## - Fraud Alerts Plan (dependencies shown)</span></div>

![The link button draws every dependency. One line is red with a ⊗: Fraud Alerts ends at the System Demo, and its predecessor a sprint later.](../assets/shots/lab07-plan-feature-red-line.png){ loading=lazy }

<figcaption markdown>One line is **red with a ⊗**: Fraud Alerts ends at the System Demo, its predecessor a sprint later.</figcaption>
</figure>

3. Now find your **exam marker**. Security's two compliance Features, `Audit Evidence Automation` and `Access Review Automation`, are both still running when examiners arrive. So the obvious fix, "Security pauses compliance for a sprint and builds our API", trades Fraud Alerts' date for a fixed regulatory one. Keep that in mind for Part 4.

!!! predict "Make a call"
    From the red line alone, **how late will Fraud Alerts be?** Write your guess down: Part 4 checks it.

<div class="quiz quick" markdown>

**A director sees the red line and says, "So Fraud Alerts will be exactly one sprint late." What does the red line actually prove?**

- [ ] Fraud Alerts will land exactly one sprint late
- [ ] Mobile can't start any Fraud Alerts work yet
- [x] The item being waited on ends after the one waiting

<div class="quiz-why" markdown>
Red means one thing: the predecessor's end date is later than the successor's. It doesn't say how much of the predecessor is needed (Part 5: one story), why the date moved (Part 6: History) or how late Fraud Alerts lands (Part 4: sprint data).
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My plan shows a red line from `Fraud Scoring Engine v2` to `Real-Time Fraud Alerts`, and I wrote down my gut answer to "how late?"

!!! takeaway "Takeaway"
    A red line only says two end dates disagree, so it's your job to find out why, by how much and what to do.

## Part 3 — Find what the plan can't see

**The question:** which dependencies can't the plan draw? Ask the data directly.

!!! predict "Make a call"
    **How many teams does Fraud Alerts really depend on, counting every team that owns a linked item?**

!!! challenge "Challenge: Ask the data directly"
    Build a query of every Fraud Alerts story with a **Predecessor** or **Successor** link, the linked item indented underneath, showing each item's team and sprint. Save it as `Fraud Alerts dependencies` in `Shared Queries/Training/P##/`, then find the dependency your plan never showed.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    It's a question about *links*: use **Work items and direct links**, top level `Parent` `=` Fraud Alerts' ID, **Only return items that have matching links**, link types **Predecessor** and **Successor**. Add `Node Name` and `Iteration Path` as columns: ownership and timing are the point. (There's no Team field: a work item has an Area Path, and `Node Name`, its last part, names the team.)

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    1. Open `Real-Time Fraud Alerts` from the plan and note its **ID**.
    2. **Boards › Queries** › **New** › **New query**. **Query type**: **Work items and direct links**.
    3. **Filters for top level work items**: **Field** `Parent` (not `Work Item Type`), `=`, *the ID*, here `2123`. Leave **Filters for linked work items** at the default.
    4. **Filter options**: **Only return items that have matching links**. **Types of links**: **Return selected link types**, ticking only **Predecessor** and **Successor**.
    5. **Column options**: `Work Item Type`, `Title`, `State`, `Node Name`, `Iteration Path`, `Assigned To`, `Tags`.
    6. **Run query**, **Expand all**, and **Save** as `Fraud Alerts dependencies` in `Shared Queries/Training/P##`.

    <figure class="hp-shot" data-shot="lab07-hint-links-query" markdown>
    <div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › + New › New query › Editor</span></div>

    ![The query editor: Query type Work items and direct links, top-level filter Parent = 2123, linked filters at their defaults, Only return items that have matching links, and only Predecessor and Successor ticked.](../assets/shots/lab07-hint-links-query.png){ loading=lazy }

    <figcaption markdown>Steps 2 to 4: **Work items and direct links**, `Parent` `=` `2123` at the top level, linked filters left at their defaults, **Only return items that have matching links**, and only **Predecessor** and **Successor** ticked.</figcaption>
    </figure>

    **Expected result:** **16** rows: **7** of Fraud Alerts' 11 stories at the top level, with **9** linked rows beneath them. Every linked item is another Fraud Alerts story except one: `Card lock and unlock service and API`, Node Name `Digital Accounts`, State `New`, Iteration Path `HarborPoint`: **no sprint at all**. It is a predecessor of `Auto-lock card after a member denies a transaction` (Sprint 16).

    **Reading it:** every top-level row is a child of 2123; the other four stories have no Predecessor or Successor link, so **Only return items that have matching links** drops them. A Feature's stories can belong to different teams (`Node Name` shows whose), which is why most links here join two Fraud Alerts stories. An indented row is **linked to** the row above it, not its child: in this query type, indenting means a link. To see which way a link points, add the **Link Type** column. Tick only **Predecessor** to ask "who could block us?", only **Successor** to ask "who could we block?".

<figure class="hp-shot" data-shot="lab07-direct-links-query" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › Shared Queries › Training › P## › Fraud Alerts dependencies</span></div>

![Each linked story, with its partner indented below. One partner belongs to a fourth team and has no sprint (HarborPoint), so it can never turn red on a plan.](../assets/shots/lab07-direct-links-query.png){ loading=lazy }

<figcaption markdown>One partner belongs to a **fourth team** and has no sprint (`HarborPoint`), so it can never turn red on a plan.</figcaption>
</figure>

**So what? Fraud Alerts depends on four teams, not three,** and the fourth's story has no sprint, so it can never turn red: the dialog files it under "fine" and no plan draws its line (more in [Lab 9](../day-3/lab-09-meet-the-deadline.md)). Its Iteration Path is the root, `HarborPoint`, where a story waits until its team plans it into a sprint: identified, not committed. **The query also shrinks the Security problem:** two Mobile stories wait on **one 8-point story**, the risk-score API in Sprint 16, not on all of Fraud Scoring Engine v2.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>A plan draws a line only when all three are true</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-link-variant: **A link** <small>Predecessor or Successor</small></div>
<div class="hp-op">+</div>
<div class="hp-node" style="--c:#0f8b8d" markdown="span">:material-account-group-outline: **On the plan** <small>both teams have a row</small></div>
<div class="hp-op">+</div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-calendar-check-outline: **Dated** <small>both items have dates</small></div>
<div class="hp-op">=</div>
<div class="hp-node hp-node--key" style="--c:#12355b" markdown="span">:material-vector-line: **A line** <small>black if fine, red if in conflict</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">**No line is not no risk.** The card-lock API misses two: it has no sprint, and Digital Accounts has no row on your plan.</p>
</div>

<div class="quiz quick" markdown>

**`Biometric Login` is tagged `cross-team`, and Security has a story under it in Sprint 15. Your plan shows no dependency line for it. What can you conclude?**

- [ ] Biometric Login has no cross-team risk
- [x] Nothing yet: either there's no dependency, or nobody linked it
- [ ] Security's part of Biometric Login is on schedule

<div class="quiz-why" markdown>
A plan draws only the links someone created, between items it can show. No line means no data, not no risk: ask Hannah and Aisha, and link it if it's real. **Try it:** open `Biometric Login` › **Links**. You'll find its parent and its child stories, Security's among them, but no Predecessor or Successor.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My saved query returns 7 top-level stories, and I found the predecessor with no sprint and its team

!!! takeaway "Takeaway"
    No line is not no risk: a plan draws only the links people made between dated items on it, so pair every plan with a direct-links query.

## Part 4 — Give Simone real options

**The question:** what can Simone actually decide? Start from what happened; Parts 5 and 6 (Extra knots) show the evidence.

!!! note "What happened, in brief"
    - **Why it moved.** On day 2 of this sprint, Aisha Karimi moved `Fraud Scoring Engine v2` from Sprint 15 to 17 (PI 4 to PI 5) to protect exam work. Nothing downstream moved: Fraud Alerts still targets Sprint 16, marked `PI4-Committed`.
    - **Security is over-committed.** 58% of its Sprint 14 points go to `compliance`. Its plans grew from 24 to 36 points while it kept completing 20 to 22.
    - **Nobody ranked the trade.** The mandatory Compliance Epic ranks last of six, and Simone owns it *and* the number one Epic.
    - **So how late?** Check your Part 2 guess. "One sprint" is the best case: the API sits in Sprint 16, which already holds 28 points against Security's usual 21 and loses two days to a holiday. Then Mobile still has to integrate it and get it past [Lab 6](lab-06-which-team-needs-help.md)'s one tester.

The real handoffs, from the item waited on (left) to the item waiting (right): red is a conflict, amber fragile, green fine, dashed on no plan.

```mermaid
flowchart LR
    subgraph FL["Feature level: what the plan shows first"]
        F10["Fraud Scoring Engine v2<br/>Security · ends Sprint 17"]
        F23["Unified Notification Service<br/>Core Platform · ends Sprint 15"]
        F9["Real-Time Fraud Alerts<br/>Mobile Banking · due Sprint 16"]
    end
    subgraph SL["Story level: the real handoffs"]
        API["Risk score API<br/>Security · Sprint 16"]
        FB["Decision feedback<br/>Security · Sprint 16"]
        PUSH["Push channel<br/>Core Platform · Sprint 14"]
        LOCK["Card lock API<br/>Digital Accounts · no sprint"]
        CD["Confirm or deny<br/>Mobile · Sprint 14 · blocked"]
        IA["In-app alert<br/>Mobile · Sprint 15"]
        AL["Auto-lock card<br/>Mobile · Sprint 16"]
        PN["Push notification<br/>Mobile · Sprint 15"]
    end
    F10 -->|conflict| F9
    F23 -->|ok| F9
    API -->|conflict| CD
    API -->|conflict| IA
    FB -->|same sprint| AL
    PUSH -->|ok| PN
    LOCK -.->|not on any plan| AL
    classDef red fill:#fdecea,stroke:#c0392b,color:#4a1410
    classDef amber fill:#fff4e0,stroke:#d4881c,color:#4a3008
    classDef ok fill:#e8f5ee,stroke:#2e8b57,color:#123d26
    classDef ghost fill:#f1f3f5,stroke:#7a8794,stroke-dasharray:4 3,color:#2b3640
    class F9,F10,API,CD,IA red
    class FB,AL amber
    class F23,PUSH,PN ok
    class LOCK ghost
    linkStyle 0,2,3 stroke:#c0392b,stroke-width:2px
    linkStyle 4 stroke:#d4881c,stroke-width:2px
```

!!! why "Pressure creates carry-over, not capacity"
    "Ask Security to stretch" has been tried for five sprints: its plans grew by half while it kept completing 20 to 22 points, and its carry-over grew with them. Leave it off your matrix.

!!! challenge "Challenge: The options matrix"
    Build a matrix with **at least five options** plus a **do-nothing baseline**. Every option takes time or scope from someone: name who pays, or each option looks free.

    | Option | What changes | Effect on Fraud Alerts' date | Risk | Who pays | Who decides |
    |---|---|---|---|---|---|

    Then write a **five-sentence recommendation**: bottom line, recommendation, cost, the decision you need from Simone, and how you'll prevent a repeat.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Change the **sequence**, the **scope**, the **capacity**, the **date** or the **dependency**, or fix the **system** that caused it. Whoever's priority gives way decides. Real levers:

    - **Non-mandatory Security work** in Sprints 14 and 15: three 5-point Adaptive MFA and scoring stories not yet started. Adaptive MFA shares Fraud Alerts' Epic, so that trade is Simone's.
    - **Core Platform has room:** 12 points planned in Sprint 15 and 5 in Sprint 16, against a velocity of about 20.
    - **The confirm/deny UI is built**, so an agreed API contract lets Mobile keep moving.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    A model matrix. Yours can differ, as long as every row has a named decider and an honest cost.

    | Option | What changes | Effect on the date | Risk | Who pays | Who decides |
    |---|---|---|---|---|---|
    | **0. Do nothing** | API lands Sprint 16 | Misses PI 4, found at the System Demo | Maximum surprise | Members; trust in PI commitments | Nobody, which is the problem |
    | **1. Re-sequence Security** | API into Sprint 15; defer 8–10 points of non-mandatory work | Sprint 16 possible, not certain | Sprint 15 is already full | Adaptive MFA slips | Simone (both are hers), with Aisha |
    | **2. Contract-first** | Mobile builds against an agreed API mock | Shortens everything after the API | Rework if the contract changes | Mobile, a little | Hannah and Aisha |
    | **3. Descope the MVP** | Auto-lock moves to PI 5 | Sprint 16 realistic for the MVP | Auto-lock waits a PI | Members, for a PI | Simone, with Hannah and Priya |
    | **4. Borrow Core Platform** | Core Platform takes API plumbing | Could pull the API forward | Ramp-up, system access | Core Platform's spare capacity | Nadia and Aisha, via Ruth |
    | **5. Move the date** | Fraud Alerts to Sprint 17; re-plan the objective | Sprint 17, honestly | A sprint more fraud exposure | PI 4 credibility | Dana and Simone |
    | **6. Fix the ranking** | Rank the Compliance Epic where reality has it | None this PI; prevents the next | An uncomfortable conversation | Nothing new: the cost becomes visible | Simone and the Executive Committee |
    | **7. Question the link** | Can the API serve today's scores first? | Could decouple from Sprint 17 | Rework when v2 lands | Security | Aisha and Hannah |

    **So what? Read down the last column.** Simone is named on four of the seven options, because she owns both priorities in conflict. It's her decision; your job is to make it easy.

    **A model recommendation:**

    > As planned, Fraud Alerts misses PI 4: to protect mandatory exam work, Security pushed Fraud Scoring Engine v2 to Sprint 17, and the risk-score API Mobile is already blocked on lands in Sprint 16. I recommend a smaller MVP in Sprint 16 (alerts plus confirm/deny), auto-lock in PI 5, and Mobile building against an agreed API contract this week. That works only if the API lands in Sprint 15, by deferring 8 to 10 points of Adaptive MFA or borrowing Core Platform; exam work stays protected. Simone, both sides of that trade are yours, so the call is yours; if you'd rather keep Adaptive MFA whole, we move Fraud Alerts to Sprint 17 with Dana now, not at the System Demo. Either way, let's rank the Compliance Epic where it really sits, so leaders make this trade, not one team.

<div class="quiz quick" markdown>

**In your own program, one option speeds up a top priority by delaying a Feature that a different executive owns. Who should your matrix name as the decider?**

- [ ] The lead of the team that would do the work
- [ ] The executive whose priority gets faster
- [x] The executive whose Feature would be delayed

<div class="quiz-why" markdown>
Whoever's priority gives way decides. Simone can trade Adaptive MFA for Fraud Alerts because both sit under her Epic; she can't give away someone else's Feature.
</div>

</div>

!!! deliverable "Deliverable"
    `/Training/P##/Fraud Alerts Options`, with your matrix, five sentences, and links to your plan and query. [Lab 8](lab-08-executive-status-review.md) makes it risk 1 of your briefing.

!!! checkpoint "Checkpoint"
    - [ ] Every option has a date effect, a risk, who pays and a named decider, and my five sentences ask Simone for one specific decision

!!! takeaway "Takeaway"
    Bring options, not alarms: each with its effect on the date, its risk, who pays and a named decider.

## Part 5 — Drop below the waterline

**The question:** how big is the problem? The Feature line says *that* there is one. Drop one level down to size it on the plan.

1. **Settings** › **Teams**: add the same three teams at **Backlog** `Stories`. **Field criteria**: `Work Item Type` `<>` `Bug`. **Save**.
2. Expand all rows, zoom in on Sprints 14 to 16, **Filter** on **Parent Work Item** = `Real-Time Fraud Alerts`, and show dependencies.

!!! challenge "Challenge: Map the chain"
    Map each of the four links: predecessor and successor (team, sprint), and **red, fine or fragile**. One isn't red but should worry you. Then read the **Discussion** on the `blocked` story.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Start with Security's Stories row in Sprint 16. Equal end dates never count as a conflict: does "not red" mean "safe"?

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | Predecessor | Successor | Verdict |
    |---|---|---|
    | `Real-time fraud risk score API` (Security, Sprint 16) | `Member confirms or denies a flagged transaction` (Mobile, Sprint 14, Active, `blocked`) | **Red.** Mobile started two sprints before the thing it needs exists |
    | `Real-time fraud risk score API` (Security, Sprint 16) | `Show real-time fraud alert in the app` (Mobile, Sprint 15) | **Red** |
    | `Alert decision feedback to fraud engine` (Security, Sprint 16) | `Auto-lock card after a member denies a transaction` (Mobile, Sprint 16) | **Fragile.** Same sprint, so never flagged: a badge compares end dates, not the order of work inside a sprint |
    | `High-priority push channel for fraud alerts` (Core Platform, Sprint 14) | `Push notification for high-risk transactions` (Mobile, Sprint 15) | **Fine** |

    The confirm/deny Discussion: *"UI done; can't integrate until Security's risk-score API exists."* **So what? Mobile isn't slow on this Feature; it's parked.** That 4% measures a waiting room, not a work rate.

<figure class="hp-shot" data-shot="lab07-plan-story-level" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Delivery Plans › P## - Fraud Alerts Plan › Stories rows, filtered to Real-Time Fraud Alerts</span></div>

![Red badges: two Mobile stories (Sprints 14 and 15) wait on Security's risk-score API (Sprint 16). Auto-lock's green badge hides a same-sprint handoff: fragile, and never flagged.](../assets/shots/lab07-plan-story-level.png){ loading=lazy }

<figcaption markdown>Two Mobile stories wait on Security's **risk-score API** (Sprint 16). Auto-lock's green badge hides a same-sprint handoff.</figcaption>
</figure>

<div class="quiz quick" markdown>

**You're about to ask Aisha for help. What do you ask her to bring forward?**

- [x] One 8-point story: the risk-score API
- [ ] All of Fraud Scoring Engine v2, a sprint earlier
- [ ] Nothing until the exam is over: compliance comes first

<div class="quiz-why" markdown>
The Feature line says Fraud Alerts waits on all 65 points of Fraud Scoring Engine v2; the story links say one 8-point story, which can be found without touching exam work. Drop a level before you escalate.
</div>

</div>

!!! takeaway "Takeaway"
    The Feature line finds the problem and the story links size it: the narrower the real handoff, the more options you have.

## Part 6 — Follow the evidence to the root cause

**The question:** why did the date slip? Simone will ask for the cause, and "Security is busy" is not an answer.

!!! speedrun "Speed run · 10 minutes"
    Write one line of evidence for each question, and where you found it.

    1. **Who moved Fraud Scoring Engine v2, when, and what reason did they record?**
    2. **When it moved, what else moved?**
    3. **Where is Security's capacity going this sprint?** In points and as a share.
    4. **Is Security over-committed, or just unlucky?**
    5. **What does the portfolio say should come first, and what did HarborPoint promise for PI 4?**

<div class="timer" data-minutes="10" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    1. `Fraud Scoring Engine v2` › **History**, with the funnel's **Fields** set to `Target Date`.
    2. The `Real-Time Fraud Alerts` form (Target Date, Tags) and its Mobile stories.
    3. **Boards › Sprints**, `Security`, `Sprint 14`, **Backlog**, with `Parent` and `Tags` columns.
    4. Security's **Velocity** report, then **View options** › **Side Pane** › **Planning** for Sprints 15 and 16.
    5. The `HarborPoint Team` **Epics** backlog, and the wiki page `Program` › `PI 4 Objectives`.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | # | Evidence |
    |:-:|:--|
    | 1 | **Aisha Karimi**, day 2 of this sprint: Sprint 15 → 17 and PI 4 → 5. *"Re-planned: exam-readiness work (Audit Evidence Automation and Access Review Automation) takes priority until exam fieldwork in Sprint 18. The risk-score API for Fraud Alerts moves to Sprint 16."* |
    | 2 | **Nothing.** Fraud Alerts still targets Sprint 16 with `PI4-Committed` and no `at-risk` tag. |
    | 3 | Six `compliance` stories: **21 of 36 points, 58%**. **Zero** for Fraud Alerts. |
    | 4 | **Over-committed.** Planned 24 → 36 while Completed stayed at 20 to 22. Sprint 16 holds 28 points, *including the API*, and loses two holiday days. |
    | 5 | The mandatory Compliance Epic ranks **last of six**; Simone owns it *and* the number one Epic. PI 4 Objectives lists Fraud Alerts as **committed**. |

<figure class="hp-shot" data-shot="lab07-f10-history" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Work item › Fraud Scoring Engine v2 › History, filtered by Fields: Target Date</span></div>

![One revision by Aisha Karimi, day 2 of Sprint 14: a reason in the comment, the PI moved from 4 to 5, and the Target Date pushed a month.](../assets/shots/lab07-f10-history.png){ loading=lazy }

<figcaption markdown>Filter History to one field and the noise disappears: one revision by **Aisha Karimi**, with her reason.</figcaption>
</figure>

<figure class="hp-shot" data-shot="lab07-security-sprint14" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Sprints › Security › Sprint 14 › Backlog (Parent, Tags, Story Points added)</span></div>

![Six compliance stories, 21 of 36 points, all under the Compliance Epic, and not one point for Fraud Alerts.](../assets/shots/lab07-security-sprint14.png){ loading=lazy }

<figcaption markdown>Six `compliance` stories, **21 of 36 points**, and not one point for Fraud Alerts.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Simone asks why Fraud Alerts slipped. What's the root cause?**

- [ ] Mobile started its stories two sprints before the API they need
- [x] A priority decision nobody made: the mandatory Compliance Epic ranks last, so Security chose alone
- [ ] Aisha moved a committed date without asking anyone

<div class="quiz-why" markdown>
The red line runs between two teams, but the conflict is between two Epics: one ranked first, one ranked last but mandatory. Aisha made a reasonable call, alone, because the portfolio gave her no answer.
</div>

</div>

!!! takeaway "Takeaway"
    Most cross-team bottlenecks are priority decisions nobody made: when the portfolio doesn't rank the work, the busiest team ranks it for you.

## Knowledge check

<div class="quiz" markdown>

**Aisha moves Fraud Scoring Engine v2's Target Date back to the end of Sprint 16, the same day Fraud Alerts is due. What happens on your plan?**

- [ ] The Feature-level conflict and the story-level conflicts all clear
- [x] The Feature-level line turns black, but the risk-score API still lands two sprints after confirm/deny needs it
- [ ] The line stays red, because a predecessor must end before its successor, not on the same day
- [ ] The dependency link is removed, because the dates now match

<div class="quiz-why" markdown>
Equal end dates don't conflict, but the API story still sits after the stories that need it. Fixing the line isn't fixing the problem.
</div>

</div>

<div class="quiz" markdown>

**Security spends 58% of Sprint 14 on mandatory exam work while the number one priority waits. What's the best first move?**

- [ ] Ask Security to pause compliance work until Fraud Alerts ships
- [ ] Ask Security to fit the API in alongside everything else this sprint
- [x] Put the trade-off between the two Epics in front of Simone, who owns both, with options and their costs
- [ ] Move Real-Time Fraud Alerts to the Security team

<div class="quiz-why" markdown>
The exam date is fixed and Security's output is flat, so pausing compliance and pushing harder are both off the table. It's an unmade decision between two priorities with one owner.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. Could you map your most important cross-team initiative's dependencies in 15 minutes? If not, what's missing?
    2. Which mandatory work in your portfolio isn't ranked anywhere, but quietly eats capacity?
    3. Who owns both sides of your hardest cross-team conflict? Have they been asked to choose?

!!! bonus "Extra knots"
    1. **Watermelon check.** Add a plan styling rule for Features with `Risk` `=` `1 - High`. Three cards light up. How many carry the `at-risk` tag, and what does that say about a tile that counts the tag?
    2. **Prove the invisible.** Add `Digital Accounts` at `Stories` level and look for the card-lock API. Why isn't it there? What would turn the auto-lock line red, and would that be good news?

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes:

    1. **Put your cross-team initiative on one plan,** each team at **Features** level, with the date that matters marked. Look, don't drag.
    2. **Save a direct-links query beside it** with `Node Name` and `Iteration Path`, and look for linked items with no sprint or from a team not on the plan.
    3. **Ask who decided.** Filter one red line's predecessor **History** to `Target Date`, then ask whose priority gave way, and whether they chose.

## Key takeaways

- **One calendar first.** Put every contributing team on one plan before anyone argues about who is late.
- **A red line is a question.** It only says two end dates disagree; why, by how much and what to do is your job.
- **No line is not no risk.** Plans draw only links between dated items on the plan, so pair every plan with a direct-links query.
- **Bottlenecks are unmade decisions.** When the portfolio doesn't rank mandatory work, the busiest team ranks it for you.
- **Bring options, not alarms.** Give each one its effect on the date, its risk, who pays and a named decider.
