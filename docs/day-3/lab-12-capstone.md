---
title: "Capstone: The HarborPoint Management Challenge"
lab: 12
day: 3
module: "Module 12 · Capstone"
duration: 150
class_minutes: 50
class_parts: [1, 2, 3, 4]
class_unit: Phase
sea_state: storm
role: "Acting Program Manager, METP"
summary: "Six concerns, one executive committee, one hour. Investigate, plan, prioritize and recommend a realistic outlook for PI 5."
one_thing: "The data won't decide for you. Know who typed each number, speak in ranges, and get the right people to make the trade-offs on purpose."
next_title: "Your Field Card"
next_url: "resources/field-card/"
next_eyebrow: "Take it home"
next_go: "Open your field card"
next_hook: "Take every lab's one thing, its key takeaways and its Monday moves home on one printable page, ready to pin beside your screen on your first day back."
---

!!! briefing "Mission briefing"
    This morning you forecast one Feature, prioritized one journey and repaired one dashboard. This afternoon the whole program lands on your desk. You and your crew are acting **Program Managers for the Member Experience Transformation Program** (METP), and the Executive Committee wants **a realistic outlook for PI 5 (Sprints 17 to 20), and the decisions they must make to get it.**

    Every view you need is one you used in Labs 1 to 11. What's new: nobody tells you which ones, the concerns tangle, and halfway through, the facts change.

    **Done looks like:** an evidence board (Phase 1), a PI 5 worksheet (Phase 2), a decision table (Phase 3) and a one-page briefing at `/Training/P##/PI 5 Outlook` (Phase 4). Then three minutes in front of the Executive Committee.

<div class="msg" data-initials="RE" data-tone="teal" markdown>
<p class="msg-head"><strong>Ruth Ellison</strong><span>Program Manager, METP · 12:58 PM</span></p>

My handover note, the short version. **Six things keep me up at night:** Fraud Alerts may miss PI 4. Mobile Banking's unfinished work keeps growing. We haven't met a sprint commitment there in a while. Security is the knot every dependency runs through. Hector and Priya are pulling the program in two directions. And Dana needs a PI 5 outlook she can defend upstairs. **Don't trust a number until you know who typed it**, and never give an executive a single date.
</div>

<div class="msg" data-initials="DW" data-tone="navy" markdown>
<p class="msg-head"><strong>Dana Whitfield</strong><span>EVP, Member Experience · 1:04 PM</span></p>

Give me a **realistic outlook for PI 5** and the **decisions you need from us**. Not a status report. Tell me what we'll deliver, how sure you are, what it costs, and what we're choosing *not* to do. Bad news first.
</div>

## What you'll walk away with

- Turn six vague concerns into evidence (a Feature, a number, a source) in minutes
- Build a capacity-versus-demand outlook as ranges, and absorb a change in the facts without starting over
- Turn value, member research and personas into trade-off decisions, each with a cost and an owner
- Brief executives in confidence bands, with what you need, from whom, and by when

## Before you set sail

- **Form a crew of 4** and pick a **host**. The crew's pages live under the host's ID, so wherever this page shows your ID, crewmates type **the host's** instead.
- **Host setup (in the break):** create the wiki page `/Training/P##/PI 5 Outlook` from `/Templates/Executive Briefing (BLUF)`. Any Contributor can edit it, so the whole crew writes there, one at a time: the wiki doesn't merge two people's edits.
- **Roles:** one person keeps the evidence board honest, one owns capacity and the worksheet, one owns the briefing and presents. Everyone investigates in Phase 1.
- **The rules haven't changed.** Real teams' data is read-only. Do any what-if in your sandbox, where your Lab 9 planning copy is still waiting.

## The voyage plan

A **50-minute sprint** on timers.

| Phase | Minutes | Clock | You produce |
|---|:-:|:-:|---|
| 1 · Investigate | **15** | 0–15 | Evidence board: the six concerns, each tied to Features, teams and numbers |
| 2 · Plan | **10** | 15–25 | PI 5 worksheet: capacity versus demand, as ranges. **The curveball lands here** |
| 3 · Prioritize | **10** | 25–35 | Ranked candidates and a decision table |
| 4 · Recommend | **15** | 35–50 | The briefing page, and who presents |
| Present | **3 + 1** per crew | after | Three minutes to brief, one exec question card |

Phases 5 (Analyze: the `PI 5 candidates` query and throughput choices) and 6 (Visualize: a crew dashboard) are Extra knots.

!!! why "Crews lose this lab in Phase 1"
    Six concerns, fifteen minutes, four people. A crew that investigates everything together ends Phase 1 with a perfect evidence board and no time left for the outlook. Split the six concerns between you before the timer starts.

## Phase 1 — Investigate

**The question:** what does the data say about each of the six concerns? **You learned this in [Lab 1](../day-1/lab-01-explore-the-program.md) and [Lab 6](../day-2/lab-06-which-team-needs-help.md):** the backlog order is a decision, and no single chart is a finding.

!!! challenge "Challenge: The evidence board"
    In your wiki page, one row per concern, at Feature altitude:

    | Leadership concern | Which Features and teams | Evidence (a number, and where you found it) | How much do you trust it? |
    |---|---|---|---|
    | A major Feature may miss its delivery target | | | |
    | One team has a growing backlog of incomplete work | | | |
    | Recent sprint commitments have not been met | | | |
    | Dependencies between teams are causing delays | | | |
    | Member priorities are shifting between branch and digital | | | |
    | Executives need a realistic outlook for the next PI | | | |

    Underneath, list **what HarborPoint delivered recently** and **one risk leadership didn't name**. Which finding goes in front of Dana first?

<div class="timer" data-minutes="15" data-label="Investigate"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Your `Sprint Delivery Report` (Lab 4), `Team Help Plan` (Lab 6) and `Fraud Alerts Options` (Lab 7) pages already answer four of the six concerns: check nothing has changed. Then:

    - **Portfolio:** team `HarborPoint Team`, **Epics**, then **Features** with rollup columns, against `/Program/Program Charter`.
    - **Commitments and carry-over:** each team's **Velocity** report.
    - **Dependencies:** the **HarborPoint Program Plan** (the **PI 5 Planning** marker), plus your Lab 7 plan and query.
    - **Branch versus digital:** `Research` › `Member Pulse Survey Q3`, which you haven't read yet.
    - **The risk nobody named:** look at the portfolio's *shape* (rank, empty Features, data you proved wrong this morning), not at a single team.

<figure class="hp-shot" data-shot="lab12-pulse-survey" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Wiki › Research › Member Pulse Survey Q3</span></div>

![Three findings that pull in different directions: +28% branch demand from members 55+, 71% naming fraud their top worry in every segment, and digital-only onboarding at 2.9 / 5. Read all three before you pick a side.](../assets/shots/lab12-pulse-survey.png){ loading=lazy }

<figcaption markdown>**+28%** branch demand from members 55+, **71%** naming fraud their top worry in *every* segment, and digital-only onboarding at **2.9 / 5**. Read all three before you pick a side.</figcaption>
</figure>

<div class="quiz quick" markdown>

**A crewmate fills in a row: "Mobile Banking: the team is overloaded." Can your crew move on?**

- [ ] Yes. It names a team, so it's specific enough
- [ ] Yes, once the rest of the crew agrees with it
- [x] Not yet. It needs a number and that number's source

<div class="quiz-why" markdown>
Agreement isn't evidence. "71% of plan delivered, Velocity report" turns an opinion into a finding. Add it, then move on.
</div>

</div>

!!! checkpoint "Minimum evidence"
    - [ ] Every concern names a Feature or team **and** a number with its source, and we found one risk not on leadership's list

!!! takeaway "Takeaway"
    A concern becomes a finding only when it names a Feature, a number and that number's source, and the risk that hurts most is often the one nobody named.

## Phase 2 — Plan

**The question:** what can PI 5 actually hold? **You learned this in [Lab 9](lab-09-meet-the-deadline.md):** velocity is a rate, not a promise. Subtract what's already spoken for, and answer with a range.

At the start of this phase your instructor may hand your crew **one curveball** ([Curveballs](#curveballs)). When it arrives, don't start over: add an **"After the curveball"** row and show what moved.

!!! challenge "Challenge: The PI 5 outlook worksheet"
    **A. Capacity** for new Feature work in PI 5. The **low** end assumes PI 5 looks like the last two sprints; the **high** end assumes your fixes work.

    | Team | Throughput you trust | Gross (× 4 sprints) | Adjustments | Usable range |
    |---|---|---|---|---|
    | Mobile Banking | | | | |
    | Digital Accounts | | | | |
    | Security | | | | |
    | Core Platform | | | | |
    | Branch Experience | | | | |
    | Member Support | | | | |

    **B. Demand**

    | Candidate | Value (BV / TC) | What's left, and how sure? | Dependencies | Fits, tight, no or can't tell? |
    |---|---|---|---|---|
    | Member-to-Member Transfers | | | | |
    | Instant Card Controls (after the MVP) | | | | |
    | Real-Time Fraud Alerts (PI 4 spill) | | | | |
    | Account Takeover Protection | | | | |
    | Callback Scheduling | | | | |
    | Teller Workstation Refresh | | | | |
    | In-Branch Digital Onboarding (remainder) | | | | |

<div class="timer" data-minutes="10" data-label="Plan"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Start from roughly **4 × recent throughput**, then subtract: Security's exam work until fieldwork in Sprint 18, the Sprint 17 holiday, Digital Accounts' Sprint 17 on the Card Controls MVP (Lab 9), bugs, and anything from PI 4 that won't finish. Watch Mobile Banking's points and Member Support's real throughput. For demand, add **Sum of Story Points** and **Progress by Story Points** to the Features backlog, and check each candidate's dependency badge on the Program Plan: one has no children to depend on anything.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (reference worksheet; open it after you've filled yours)"
    A reference, not *the* answer: crews who reason differently from the same evidence can score just as well.

    | Team | Throughput | Adjustments | Usable for new Feature work |
    |---|---|---|---|
    | Mobile Banking | ~12 stories a sprint (count flat while points rose) | Holiday; bug reserve (42 open, 3 Critical); PI 4 spill; orphan intake | **Roughly half the gross**, if intake is controlled. Don't forecast in points |
    | Digital Accounts | 25 pts | Sprint 17 on the Card Controls MVP; ~10% bugs | **~65 to 70 pts**; **~55** if Hector gets an engineer |
    | Security | ~21 pts | ~50% mandatory in Sprints 17–18; Fraud Scoring Engine v2's tail | **~45 to 60 pts**, mostly Sprints 19–20 |
    | Core Platform | ~20 pts | Holiday | **~60 to 75 pts**, the program's spare capacity |
    | Branch Experience | ~17 pts | Holiday; In-Branch Digital Onboarding remainder | **~60 to 65 pts** before its own Features |
    | Member Support | ~18 pts *true* (13 and 8 are data, not delivery) | Holiday; data clean-up; spill | **~45 to 60 pts** |

    | Candidate | Value (BV/TC) | What's left | Verdict |
    |---|---|---|---|
    | Member-to-Member Transfers | 20 / 8 | **No children, no Effort** | **Can't tell.** Decompose it with Core Platform in Sprint 16, or don't commit it |
    | Instant Card Controls after the MVP | 20 / 20 | 61 pts + 4 unestimated | **Tight** |
    | Real-Time Fraud Alerts spill | 20 / 20 | Depends on the Lab 7 decision | **Tight** for Security |
    | Account Takeover Protection | 13 / 5 | 34 pts | **Fits** in Sprints 19–20 |
    | Callback Scheduling | 5 / 5 | 21 pts; 2 stories still assigned to Kyle Morgan | **Fits** once they get a real owner |
    | Teller Workstation Refresh | 5 / 2 | 21 pts | **Fits** |
    | In-Branch Digital Onboarding remainder | 13 / 8 | 28 of 33 pts | **Fits**: back-loaded, not under-staffed |

    **So what?** Branch Experience, Core Platform and Member Support have room; Digital Accounts and Security are tight; Mobile Banking can't take new Feature work until it stabilizes; and the most valuable new Feature can't be forecast at all. "Fits" for a Feature with nothing inside is a guess.

<div class="quiz quick" markdown>

**Mobile Banking's velocity rose from 33 to 45 points, while it kept finishing about 12 stories a sprint. What goes in its throughput column?**

- [x] About 12 stories a sprint, by count
- [ ] 45 points a sprint, its latest velocity
- [ ] 33 to 45 points a sprint, as a range

<div class="quiz-why" markdown>
When points climb but the story count stays flat, the estimates grew, not the output ([Lab 6](../day-2/lab-06-which-team-needs-help.md)). Member Support is the same trap in reverse: its 13 and 8 are a record defect, so use its true ~18 ([Lab 11](lab-11-dashboard-wrong.md)).
</div>

</div>

!!! checkpoint "Minimum evidence"
    - [ ] Every team has a range with its adjustments, every candidate has a verdict, and any curveball has its own row

!!! takeaway "Takeaway"
    Usable capacity is gross throughput minus what's already spoken for, always as a range, and a plan built that way absorbs a curveball instead of starting over.

## Phase 3 — Prioritize

**The question:** what *should* PI 5 hold, and who has to agree? **You learned this in [Lab 10](lab-10-personas.md) and [Lab 7](../day-2/lab-07-cross-team-bottleneck.md):** a value score makes a trade-off arguable, and most bottlenecks are priority decisions nobody made.

!!! challenge "Challenge: Rank the candidates and build the decision table"
    1. **Rank the seven candidates** with a value model whose arithmetic you can show, such as (Business Value + Time Criticality) ÷ Effort. Adjust it, in writing, for the **Member Pulse Survey** and **two of your Lab 10 personas**.
    2. **Decide Hector's request** (in the wiki's `Research` › `Member Pulse Survey Q3`) for one Digital Accounts engineer on In-Branch Digital Onboarding: yes, no or "yes, but", with its cost.
    3. **Build a decision table** of 3 to 5 decisions the Executive Committee must make:

    | Decision needed | Options | We recommend | Evidence | Who decides | Needed by |
    |---|---|---|---|---|---|

<div class="timer" data-minutes="10" data-label="Prioritize"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    The survey cuts three ways: branch demand, fraud worry, and weak digital-only onboarding. Which candidates serve the members who worry most? For Hector: is Branch Experience short of capacity, or of Digital Accounts' *knowledge* for the pre-fill story? And compare the Epic order with where capacity actually goes: one decision belongs on every crew's table.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (reference ranking; several are defensible)"
    | Candidate | BV + TC | Effort | Score |
    |---|:-:|:-:|:-:|
    | Real-Time Fraud Alerts | 40 | 51 | **0.78** |
    | In-Branch Digital Onboarding | 21 | 33 | **0.64** |
    | Account Takeover Protection | 18 | 34 | **0.53** |
    | Callback Scheduling | 10 | 21 | **0.48** |
    | Instant Card Controls | 40 | 105 | **0.38** (**0.66** on the remaining 61) |
    | Teller Workstation Refresh | 7 | 21 | **0.33**, first to give way |
    | Member-to-Member Transfers | 28 | — | **n/a**: can't score what isn't sized |

    **Adjustments:** fraud is the top worry in every segment (71%), so Fraud Alerts, Account Takeover Protection and the card lock stay on top. Dee and the +28% branch demand back In-Branch Digital Onboarding. Digital-only onboarding at 2.9/5 is a reason to *protect* Digital Accounts.

    **Hector:** "Yes, but": offer time-boxed pairing on the pre-fill story instead of a transfer that costs Card Controls a fifth of its capacity.

    **Typical decisions:** (1) rank the Compliance Epic where reality puts it, or reserve Security capacity through fieldwork (Simone and the Executive Committee); (2) Fraud Alerts' PI 4 MVP and date (Simone and Dana); (3) Hector's request (Priya and Hector); (4) no new Feature work for Mobile Banking until its quality bar holds, and Member-to-Member Transfers decomposed in Sprint 16 (Priya, with Diego and Nadia); (5) what PI 5 *won't* do (Hector).

    **So what?** Security ranked its own work for the exam, and Mobile's intake decided what its sprints held. Priorities you don't rank get ranked for you; the outlook's job is getting the right people to make those trade-offs on purpose.

<div class="quiz quick" markdown>

**Your crew is filling in the decision table. Which line belongs there?**

- [ ] "Real-Time Fraud Alerts tops our value model, at 0.78."
- [x] "Teller Workstation Refresh moves out if anything slips. Hector decides."
- [ ] "Mobile Banking carries 42 open bugs, 3 of them Critical."

<div class="quiz-why" markdown>
A decision row names a choice, what it costs and who makes it. A score and a bug count are evidence: they support a decision, but don't ask for one.
</div>

</div>

!!! checkpoint "Minimum evidence"
    - [ ] Our ranking shows its arithmetic and one survey or persona adjustment, and every decision has a named decider and a "needed by" sprint

!!! takeaway "Takeaway"
    A ranking is only an input; the deliverable is each trade-off as a decision, with its cost and a named owner.

## Phase 4 — Recommend

**The question:** could Dana act on your page in five minutes? **You learned this in [Lab 8](../day-2/lab-08-executive-status-review.md):** the answer first, then the risks that matter, then a decision one named person can say yes or no to.

!!! challenge "Challenge: The PI 5 outlook briefing"
    Finish `/Training/P##/PI 5 Outlook`, on about one screen:

    1. **Bottom line** (2 to 3 sentences): what PI 5 can realistically deliver, and the biggest condition attached.
    2. **The outlook** in three bands: **Committed** (we'd bet on it), **Likely** (if a named decision goes our way), **Not committed** (and why).
    3. **Top three risks**, each with its evidence and what you'll watch.
    4. **The decision table** from Phase 3, and **what we will not do** in PI 5.
    5. **Your curveball**: one line on how it changed the outlook.

    Then agree who presents, and who takes which kind of question.

<div class="timer" data-minutes="15" data-label="Recommend"></div>

??? pilot "Harbor Pilot · Take a bearing"
    A strong bottom line often reads *"We can deliver X and Y in PI 5 with high confidence; Z depends on decision D; W can't be committed until it's sized."* Cut any sentence that doesn't say what we'll deliver, how sure we are, what it costs, or what we won't do.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>An outlook is bets with odds</b></p>
<div class="hp-flow hp-flow--cards" markdown>
<div class="hp-node" style="--c:#2e8b57" markdown="span">:material-check-decagram-outline: **Committed** <em class="hp-big">fits</em> <small>sized and staffed: we'd bet on it</small></div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-scale-balance: **Likely** <em class="hp-big">tight</em> <small>if a named decision goes our way</small></div>
<div class="hp-node" style="--c:#d64545" markdown="span">:material-help-circle-outline: **Not committed** <em class="hp-big">can't tell</em> <small>no date yet, and say why</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">The big word is the Phase 2 verdict that usually lands in each band.</p>
</div>

<div class="quiz quick" markdown>

**Your outlook puts the rest of Instant Card Controls under Likely. What must sit beside it?**

- [ ] A single delivery date, so Dana can plan around it
- [ ] Digital Accounts' velocity for the last five sprints
- [x] The decision or condition it depends on, and who owns it

<div class="quiz-why" markdown>
"Likely" without its condition is a hope. "Likely, if Digital Accounts keeps all five engineers (Hector's request, Priya decides)" is something the committee can act on in the room.
</div>

</div>

!!! deliverable "Deliverable"
    `/Training/P##/PI 5 Outlook` (host's ID): bottom line, outlook bands, risks, decision table, "will not do" and curveball note, plus a three-minute presentation ready to run.

!!! checkpoint "Minimum evidence"
    - [ ] Our bottom line comes first with no single date for anything uncertain, every decision has a named decider, and a crewmate who didn't write it can present it

!!! takeaway "Takeaway"
    An outlook is a set of bets with odds: commit what's sized and staffed, tie the rest to named decisions, and say plainly what can't be committed yet.

## The Executive Committee

Each crew gets **three minutes** to brief and answers **one** question card. The instructor and other crews play the committee. Present from your briefing page, not slides.

<div class="timer" data-minutes="3" data-label="Briefing"></div>

<div class="timer" data-minutes="1" data-label="Exec question"></div>

### Exec question cards

The committee draws one per crew, and you won't know which. Prepare for all of them.

| # | Asked by | The question |
|:-:|---|---|
| 1 | **Dana Whitfield** | "Bottom line: will PI 5 deliver what we need? Yes, no, or it depends, and on what?" |
| 2 | **Marcus Reed** | "Which number in your briefing would you bet your job on, and which one wouldn't you?" |
| 3 | **Simone Laurent** | "If exam fieldwork moved a sprint earlier tomorrow, what breaks first?" |
| 4 | **Hector Alvarez** | "Members over 55 are booking branch appointments 28% more. Why isn't the branch first?" |
| 5 | **Carmen Diaz** | "Did your outlook use the dashboard that says my team collapsed?" |
| 6 | **Dana Whitfield** | "What happens if we make none of these decisions today?" |
| 7 | **Marcus Reed** | "Mobile Banking has the highest velocity in the program. Why aren't you giving them more?" |
| 8 | **Priya Raman** | "What do I tell Digital Accounts on Monday about Hector's request?" |
| 9 | **Ruth Ellison** | "What's the one thing in this program that nobody is measuring, and should be?" |

??? info "What strong answers have in common (open after your crew has presented)"
    - They **start with the answer**, then the evidence and its **source**: "Digital Accounts' Velocity report, five sprints at 24 to 26 points".
    - They put **uncertainty in numbers**: "45 to 60 points; we're planning on 45".
    - They **turn a challenge into a decision**: "If you want the branch first, the cost is X. Is that the trade you want?"
    - On card 7, they never compare velocity across teams.

??? info "Scoring rubric (1 to 4 per criterion, 20 in all; crews score themselves first)"
    | Criterion | 1 · Adrift | 2 · Coasting | 3 · On course | 4 · Master navigator |
    |---|---|---|---|---|
    | **Evidence** | Claims without sources | Some numbers, few sources | Every claim has a number and a source | …and the crew says which data it distrusts and why |
    | **Insight** | Restates the six concerns | Finds the obvious risks | Connects risks to a root cause | Finds what leadership didn't ask about, and makes it actionable |
    | **Realism of forecast** | Single dates, 100% capacity | Ranges for some teams | Ranges for every team, adjusted | Stated assumptions, confidence bands, curveball absorbed |
    | **Prioritization** | Loudest stakeholder wins | A value model, applied mechanically | Value model adjusted for the survey and two personas | Explicit trade-offs: cost, members served, what won't happen |
    | **Communication** | Decisions buried | BLUF attempted; decisions vague | BLUF and deciders, in three minutes | Executives could decide in the room |

## Curveballs

!!! warning "Instructor cards"
    **One curveball per crew**, handed out at the start of Phase 2 (about minute 15). In a tight session, skip it. Open yours only when it's called.

??? note "Curveball A: The examiners move up the date"
    **Simone Laurent, 2:41 PM:** "The regulator has moved exam fieldwork to start in **Sprint 17**, not Sprint 18. Non-negotiable. I need to know today what that does to the program."

    Think through: the compliance Features lose a sprint, and the pre-exam crunch lands in Sprint 16, alongside the risk-score API that Fraud Alerts waits on. What happens to Security's range and the Fraud Alerts spill? Who decides?

??? note "Curveball B: The branch gets reinforcements"
    **Hector Alvarez, 2:41 PM:** "The board approved **two more branch onboarding staff** for PI 5. I need In-Branch Digital Onboarding live in every branch in PI 5. And I'm renewing my request for a Digital Accounts engineer."

    Think through: are branch staff delivery capacity? Does this change your answer on the engineer, or just make it more urgent?

??? note "Curveball C: Sev 1 on mobile deposit"
    **Diego Ramirez, Mobile Banking, 2:41 PM:** "`App crashes when switching accounts during deposit` is hitting members in production at scale. It's **1 - Critical**. We need the whole team on it for **all of Sprint 15**."

    Think through: Mobile loses a sprint of PI 4. What happens to Check Deposit 2.0 and Mobile's Fraud Alerts stories? How much more spills into PI 5?

## Phase 5 — Analyze

**The question:** which numbers will you stake the forecast on, and what lands in PI 5? **You learned this in [Lab 11](lab-11-dashboard-wrong.md):** when a team's numbers fall off a cliff, suspect the record before the team.

!!! challenge "Challenge: Find the landing zone, then pick your instruments"
    1. Save `PI 5 candidates` in `Shared Queries/Training/P##/PI 5 Outlook`: every open Feature targeted at PI 5, with the columns an executive trade-off needs.
    2. Which work isn't on that list but will land in PI 5 anyway?
    3. For each team, choose **one throughput measure** you'd trust, and name **one number you refuse to forecast from**.

??? pilot "Harbor Pilot · Bring it into port (full solution)"
    A flat list: `Work Item Type` `=` `Feature`, `Area Path` `Not Under` `HarborPoint\Training`, `State` `Not In` `Closed,Removed`, `Iteration Path` `Under` `HarborPoint\PI 5`. Columns `Title`, `Node Name`, `State`, `Target Date`, `Business Value`, `Time Criticality`, `Effort`, `Risk`, `Tags`.

    Expect **ten** Features, and they're not all new work: six of the seven candidates, two mandatory compliance Features, and two `PI4-Committed` Features whose Target Date slid into Sprint 17. **Four of the ten are already spoken for**, and the Fraud Alerts spill isn't on the list at all.

    **Throughput:** Mobile Banking by **count**, Member Support from your Lab 11 reconciliation (~18), the rest from their Velocity reports. The number to refuse: Member Support's 13 and 8, or Mobile's points.

<figure class="hp-shot" data-shot="lab12-pi5-candidates" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Queries › Shared Queries › Training › P## › PI 5 Outlook › PI 5 candidates</span></div>

![Ten Features land in PI 5, and three carry PI4-Committed: work promised for PI 4 that now finishes in Sprint 17. The bottom row has the joint-highest Business Value and no Effort at all. You can't forecast what nobody has sized.](../assets/shots/lab12-pi5-candidates.png){ loading=lazy }

<figcaption markdown>Ten Features land in PI 5, some promised for PI 4. The bottom row has the joint-highest Business Value and **no Effort at all**.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Real-Time Fraud Alerts will spill into PI 5, but it isn't in `PI 5 candidates`. Why?**

- [ ] It's already Closed
- [x] Its Iteration Path still says PI 4, and the query reads Iteration Path
- [ ] It lives in the Training area, which the query excludes

<div class="quiz-why" markdown>
A landing-zone query shows what's *targeted*, not what's *coming*. Work promised for PI 4 that won't finish stays invisible until someone moves its dates, which is why question 2 exists.
</div>

</div>

!!! takeaway "Takeaway"
    Choosing your instruments *is* the analysis: an inflated, defective or missing input flows straight into an executive commitment.

## Phase 6 — Visualize

**The question:** can Dana see your argument before you say it? **You learned this in [Lab 5](../day-2/lab-05-command-center.md):** a dashboard is a set of answers, not a set of widgets.

The host creates the project dashboard `P## - PI 5 Outlook` (or copies Lab 8's), then gives each crewmate **Edit dashboard**: the dashboard's **⋮** › **Security**, search, **Allow**.

<figure class="hp-shot" data-shot="lab12-dashboard-security" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › ⋮ › Security (P## - PI 5 Outlook)</span></div>

![Search for a crewmate (or, as here, a group), select them, and set Edit dashboard to Allow. The green tick means it's saved: there's no Save button.](../assets/shots/lab12-dashboard-security.png){ loading=lazy }

<figcaption markdown>Set **Edit dashboard** to **Allow**. The green tick means it's saved: there's no Save button.</figcaption>
</figure>

!!! challenge "Challenge: Eight widgets, one argument"
    Build it with **8 widgets or fewer**. First, write in a **Markdown** widget the **four questions** it answers for Dana; every other widget must answer one. Include one **trend** and one view of **PI 5 demand by team**. Then run Lab 5's **30-second test** on someone from another crew.

??? pilot "Harbor Pilot · Bring it into port (a layout many crews land on)"
    | Row | Left | Middle | Right |
    |---|---|---|---|
    | 1 | **Markdown**: BLUF and the four questions | **Query Tile**: PI 5 candidates | **Query Tile**: open P1 bugs |
    | 2 | **Query Results**: `PI 5 candidates` | (wide) | **Chart**: candidates by `Node Name` |
    | 3 | **Velocity**: Mobile Banking, by count | **Chart**: Mobile's open bugs, trend | **Markdown**: decisions, with owners |

    Team-scoped widgets need the right **Team**: a wrong team is the most common capstone defect.

<figure class="hp-shot" data-shot="lab12-crew-dashboard" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Overview › Dashboards › P## - PI 5 Outlook (one reference crew&#x27;s answer)</span></div>

![Eight widgets, one argument. The bottom line and the four questions come first, the Mobile Banking evidence is on the right (12 stories a sprint by count; open bugs from 9 to 42), and the decisions sit at the bottom, each with a name and a sprint. Yours can look different. It should be just as easy to read cold.](../assets/shots/lab12-crew-dashboard.png){ loading=lazy }

<figcaption markdown>The bottom line and four questions first, the evidence in the middle, the decisions at the bottom.</figcaption>
</figure>

<div class="quiz quick" markdown>

**A crewmate wants a ninth widget: every open bug in the program. What decides whether it goes on?**

- [x] Whether it answers one of the four questions at the top
- [ ] Whether there's still room on the screen
- [ ] Whether it shows a trend

<div class="quiz-why" markdown>
The four questions are the removal test. A widget that answers none of them is decoration, however true its number.
</div>

</div>

!!! takeaway "Takeaway"
    An executive dashboard makes one argument: if a widget doesn't answer one of the questions written at the top, take it off.

## Knowledge check

<div class="quiz" markdown>

**Your worksheet gives Member Support room for about 50 points of new work in PI 5, but its velocity chart reads 18, 17, 19, 13, 8. An executive challenges the number. What's the strongest reply?**

- [ ] "Fair point. We'll use the chart's average, about 15 a sprint."
- [ ] "We'll use the last sprint, 8, to be safe."
- [x] "The last two bars are a data defect. Real throughput is about 18, and fixing the data is one of our recommendations."
- [ ] "Velocity charts are always wrong, so we didn't use them."

<div class="quiz-why" markdown>
"Being safe" with bad data isn't conservative: it's wrong in a different direction, and it starves a healthy team of work. Name the defect, give the corrected figure, and turn the problem into an action.
</div>

</div>

<div class="quiz" markdown>

**Hector asks for one Digital Accounts engineer for In-Branch Digital Onboarding. Branch Experience's capacity covers the Feature's remaining points. What's the best response?**

- [ ] Approve it: branch demand is up 28%
- [x] Offer time-boxed pairing on the Digital Accounts integration, and show what a full transfer would cost Card Controls
- [ ] Decline it: digital is a higher-ranked priority than branch
- [ ] Ask Digital Accounts to absorb it by working harder

<div class="quiz-why" markdown>
The Feature needs knowledge of Digital Accounts' online application, not headcount. "+28%" is a reason to care about branch members, not evidence Branch Experience lacks engineers, and the transfer would cut the Feature that guards against the survey's top worry.
</div>

</div>

## Facilitator reference: a strong answer

??? pilot "Harbor Pilot · After the presentations: one strong answer, in outline"
    Crews that reason well land in different places, and that's the point of the debrief. A strong answer usually looks like this.

    **Bottom line.** PI 5 can deliver the fraud-protection work and the branch onboarding with high confidence, and most of Instant Card Controls if Digital Accounts keeps its team. Member-to-Member Transfers can't be committed until it's sized, and Mobile Banking must stabilize before it takes on new Features.

    - **Committed:** Account Takeover Protection, In-Branch Digital Onboarding, Callback Scheduling (once Kyle Morgan's stories have owners), the Card Controls MVP by Sprint 17.
    - **Likely:** the rest of Instant Card Controls by Sprint 20; the Fraud Alerts spill in Sprint 17. Both depend on decisions.
    - **Not committed:** Member-to-Member Transfers. Teller Workstation Refresh is first to give way.

    **Top risks:** Security as the single point of failure until the exam ends; Mobile Banking's quality debt; reporting data that is wrong in places. **Avoided:** single dates, 100% capacity, forecasting from bad data, and comparing velocity across teams.

## Captain's log

!!! log "Captain's log"
    1. Which of the six concerns would your own leadership raise first? Could you build its evidence board from your own data?
    2. Which number in your current reporting would you refuse to forecast from, if you were honest? Who types it?
    3. **Your first 30 days back.** Write three commitments: one *query* you'll build on your real project, one *dashboard* change, and one *conversation* about a trade-off nobody has decided. Date each, and tell someone in this room.

!!! bonus "Extra knots"
    1. **Absorb a second curveball.** Take another crew's card and update your outlook in 10 minutes.
    2. **Re-score with your own model** (WSJF, cost of delay, a weighted scorecard). If the ranking doesn't change, what does that say about models versus inputs?

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes, to give your 30-day commitments something to stand on:

    1. **Choose your instruments.** For each team you report on, compare **Velocity** by points and by count, and write the measure you'd forecast from and the number you refuse to.
    2. **Find the Feature with nothing inside.** Add rollup columns and **Effort** to your Features backlog. A high-value Feature with no children can't be forecast yet: note who should decompose it, by when.
    3. **Sort next quarter into three bands,** Committed, Likely and Not committed, with the decision beside every Likely item. That's the first draft of your next outlook.

## Key takeaways

- **Evidence before opinion.** A concern becomes a finding only when it names a Feature, a number and its source, and the risk that hurts most is often the one nobody named.
- **Choose your instruments first.** Inflated points, data defects and unsized Features flow straight into executive commitments.
- **Capacity is what's left.** Take holidays, mandatory work, bugs and spill out of gross throughput and give a range: a plan built that way absorbs a curveball.
- **Decisions, not rankings.** Value, member research and personas make a trade-off arguable, but the deliverable is a decision with a cost and a named owner.
- **An outlook is bets with odds.** Commit what's sized and staffed, tie the rest to named decisions, and say plainly what can't be committed yet.
