---
title: "One Service, Different Customer Needs"
lab: 10
day: 3
module: "Module 10 · Using Customer Personas to Improve Backlog Prioritization"
duration: 55
class_minutes: 30
class_parts: [1, 2, 3]
sea_state: choppy
role: "Acting Program Manager, METP"
summary: "Redesign member onboarding for three very different members. Build personas, write persona-driven stories, and prioritize by member impact."
one_thing: "The member doesn't see your org chart. A persona only changes what gets built when it reaches the acceptance criteria."
next_title: "Lab 11 · Why Is the Dashboard Wrong?"
next_url: "day-3/lab-11-dashboard-wrong/"
next_hook: "Member Support's dashboard says the team has fallen off a cliff, and two people have already called Carmen about 'intervention'. Either the dashboard is wrong or she is, and you have to prove which before Dana reads it again."
---

!!! briefing "Mission briefing"
    Card Controls was a question of *how much*. This one is *for whom*. Member onboarding is split in two: **Online Account Opening** belongs to Digital Accounts, **In-Branch Digital Onboarding** to Branch Experience. Two teams, two Epics, and one member who often crosses from one to the other halfway through.

    Ruth also handed you an argument between the branch champion and the digital director. Make it about members instead of channels: **personas → persona stories → scored priority.**

    **Done looks like:** evidence-based personas (Part 1), persona stories in your sandbox (Part 2), and a scored, ordered backlog with a recommendation (Part 3).

<div class="msg" data-initials="HA" data-tone="gold" markdown>
<p class="msg-head"><strong>Hector Alvarez</strong><span>VP, Branch Network · 8:14 AM</span></p>

Members we onboard in a branch hold **2.1 products** after a year; digital-only members hold **1.4**. And **62%** of the over-60s we onboard in branch never switch on digital banking. I'm not asking you to slow digital down. I'm asking you not to design Dee out of her own credit union.
</div>

<div class="msg" data-initials="PR" data-tone="teal" markdown>
<p class="msg-head"><strong>Priya Raman</strong><span>Director, Digital Banking · 8:31 AM</span></p>

**58%** of new members start online, and **41%** of those applications die at ID verification. That's the leak. Fix the leak first, then we can talk about branches. Happy to be proven wrong with numbers.
</div>

## What you'll walk away with

- Build personas from evidence, and tell a finding from an assumption
- Write persona stories whose acceptance criteria change what gets built
- Prioritize with a transparent model people argue with, instead of the loudest voice in the room

## Before you set sail

- **Read, never change:** the `Digital Accounts` and `Branch Experience` work, and the wiki's `Research`, `Personas` and `Templates` pages.
- **You'll create:** persona pages under `/Training/P##/Personas/`, the Feature `P## - Member Onboarding Redesign` with persona stories in `HarborPoint\Training\P##`, and `/Training/P##/Onboarding Priorities`.
- **Time-box:** 30 minutes: Part 1 (8 minutes, **one** persona in full), Part 2 (10, **three** stories), Part 3 (12). Never skip Part 3. Part 4 is an Extra knot.

## Part 1 — Develop the personas

**The question:** who are the members, and where does the journey break for each? Three starter personas live in the wiki. You'll finish copies in your own space; in class, develop one fully and skim the other two.

| Persona | Who they are | The starter page says |
|---|---|---|
| **Dee Harmon** | 68, retired bookkeeper, member for 41 years | Branch-first, wary of fraud, values a **named person** |
| **Jordan Reyes** | 24, apprentice marine electrician | Mobile-only, applies at **11 pm**, **abandons at friction** |
| **Amara Okafor** | 37, military spouse who relocates often | Starts online and **finishes in branch**; needs **save-and-resume** and **remote upload** |

1. Open **Overview › Wiki** › `Research` › `Onboarding Research Findings` in a second tab. Every claim you add should trace back to it or to a starter persona.
2. Under `/Training/P##`, add a sub-page `Personas` and, under it, one page per persona. Paste in the starter page's Markdown (close the original **without saving**), and fill every section marked **To be developed**.

The numbers you'll keep reaching for:

| Finding | Number |
|---|---|
| New members who start online | **58%** |
| Online applications abandoned at **ID verification** | **41%** |
| Average branch onboarding time | **47 minutes** |
| Products after 12 months: branch-onboarded vs digital-only | **2.1** vs **1.4** |
| Branch-onboarded members over 60 who never go digital | **62%** |
| Online starters who visit a branch and **re-enter their data** | **83%** |

!!! challenge "Challenge: Map the journey, find the break"
    Add a journey table to each persona page, with six stages as rows: **Discover**, **Apply**, **Verify identity**, **Fund and first use**, **Go digital**, **Second product**.

    | Stage | Channel | What they do | Where it breaks for them | Evidence |
    |---|---|---|---|---|

    Find at least one **break** per persona, where HarborPoint loses them, slows them down or makes them repeat themselves. Give each break evidence, and mark anything without it *(assumption)*.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    The research hands you one break per persona. **Jordan** breaks at **Verify identity**, online at night with no one to ask: the 41%. **Amara** breaks at the **handoff** from online to branch: the 83%. **Dee** breaks at **Go digital**, the 62%, but check what she's *trying* to do: she may want fraud alerts from someone she trusts, not an app.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    A model journey for **Amara Okafor**. Yours can differ, as long as the break has evidence.

    | Stage | Channel | What she does | Where it breaks | Evidence |
    |---|---|---|---|---|
    | Discover | Web | Compares accounts after a relocation notice | | *(assumption)* |
    | Apply | Web, evenings | Stops when a document is missing | Can she save and come back? | Starter persona |
    | Verify identity | Web, then branch | Can't upload business documents remotely | Remote upload missing | Starter persona |
    | Fund and first use | Branch | Re-types everything she entered online | **Re-entry** | **83%** re-enter their data |
    | Go digital | Mobile | Already digital-confident | | *(assumption)* |
    | Second product | Mixed | Business account after the next move? | Will her data follow her? | *(assumption)* |

    **Her quote:** *"I've moved four times in ten years. Don't make me tell you who I am twice in one week."* A quote is a design tool, not a fact.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>One journey, three members, three different breaks</b></p>
<div class="hp-flow" markdown>
<div class="hp-node" style="--c:#2f6fb0" markdown="span">:material-web: **Apply** <em class="hp-big">58%</em> <small>of new members start online</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#0f8b8d" markdown="span">:material-card-account-details-outline: **Verify identity** <em class="hp-big">41%</em> <small>Jordan: online applications die here</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-swap-horizontal: **Fund, first use** <em class="hp-big">83%</em> <small>Amara: re-enters data in branch</small></div>
<div class="hp-arrow"></div>
<div class="hp-node" style="--c:#7a4e9e" markdown="span">:material-cellphone-off: **Go digital** <em class="hp-big">62%</em> <small>Dee: over-60s who never go digital</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">Average the three and you get a member who doesn't exist, whose break shows nowhere. **A break with evidence is a backlog candidate; a break without one is a research question.**</p>
</div>

<div class="quiz quick" markdown>

**A teammate adds a line to Amara's page: "She'd pay a fee for faster account opening." Nothing in the research says so. What should happen to that line?**

- [ ] Delete it: a persona may only hold research numbers
- [x] Keep it, marked *(assumption)*, as a question to research
- [ ] Cite the 58% who start online as its evidence

<div class="quiz-why" markdown>
Unmarked, a guess reads like a finding, and someone will build on it; marked, it's a question worth researching. The 58% says where members start, not what they'd pay.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] At least one persona page is complete, with a journey table and a break backed by evidence, and every guess marked *(assumption)*

!!! takeaway "Takeaway"
    A persona is only as strong as its evidence: tie every break to a number, and label everything else an assumption.

## Part 2 — Put the personas into Azure DevOps

**The question:** how does a persona change what the team actually builds? On a story, a persona can appear in the **title** (who it's for), a **tag** (so you can count and chart it) or the **acceptance criteria**: the *Given/When/Then* conditions the team builds and tests against. Only the last one changes the product. Work in your sandbox only.

1. **Boards › Backlogs**, team `P## Sandbox`, **Features**. Create the Feature `P## - Member Onboarding Redesign`, with **Area Path** `HarborPoint\Training\P##`, **Iteration Path** `HarborPoint`, **Business Value** `13` and **Time Criticality** `8` (as on both real onboarding Features), and an **Effort** on the same scale. Leave **Parent** empty.
2. Add each story with the **+** on your Feature's row › **User Story**, so it gets the Parent link. For each, set:
    - **Title** in the member's voice, prefixed `P## - `
    - **Tags**: exactly one of `persona-dee`, `persona-jordan` or `persona-amara`. Copy the spelling exactly.
    - **Acceptance Criteria**: 2 or 3 Given/When/Then statements specific to that persona
    - **Story Points**: a rough estimate (`ID document capture with auto-crop` is a 5), and **Iteration Path** `HarborPoint`
3. Link each story to its persona page, so anyone picking it up can open the journey behind it: **Links** tab › **Add link** › **Existing item**, **Link type** **Wiki page**, **Find page**, and pick *your* copy.

<figure class="hp-shot" data-shot="lab10-story-form" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Work item › User Story › Links tab</span></div>

![A persona-driven story: one persona-jordan tag, a Parent link to your Feature, and a Wiki page link to Jordan's persona, added from the Links tab.](../assets/shots/lab10-story-form.png){ loading=lazy }

<figcaption markdown>One `persona-jordan` tag, a Parent link to your Feature, and a **Wiki page** link to Jordan's persona.</figcaption>
</figure>

!!! why "One spelling, or you have four personas"
    Tags can't be renamed or deleted in the web UI, so a stray `persona_amara` lives on as a fourth persona in every count and chart. In [Lab 11](lab-11-dashboard-wrong.md), three spellings of `omnichannel` make a dashboard tile miss five of eleven stories.

!!! challenge "Challenge: One capability, three personas"
    Write **ID verification** as **three stories**, one per persona, each with its own acceptance criteria:

    - **Dee**, in branch, with a staff member alongside her
    - **Jordan**, by phone camera at 11 pm
    - **Amara**, uploading documents remotely and finishing in branch without re-entering anything

    Then comment on your Feature: why would the generic *"As a member, I want to verify my identity so that I can open an account"* fail two of these three members? After class, add 3 to 6 more stories that fix the other breaks.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    Ask what "done" means *to that member*: the time of day, the channel, who's with them, and what they must never do twice. Make at least one criterion measurable (a time, or "zero fields re-entered") and one that protects them from their worst moment.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    **Dee** (`persona-dee`): *As Dee, joining a new product in my branch, I want a named staff member to verify my ID with me so that I know exactly who has my documents.*

    - Given Dee is with a staff member, when her ID is scanned, then she sees the staff member's name on the confirmation and gets a receipt.
    - Given verification fails, when the staff member retries, then Dee is never asked to come back another day.

    **Jordan** (`persona-jordan`): *As Jordan, applying on my phone late at night, I want to capture my ID with the camera and get a decision in minutes so that I don't give up and try another bank.*

    - Given it's 11 pm, when Jordan captures his ID, then he sees an accept or retry result within minutes, with no call-back.
    - Given the image is blurry, when capture fails, then the app tells him how to fix it on the spot.

    **Amara** (`persona-amara`): *As Amara, starting online and finishing in branch, I want to upload my documents from anywhere and have the branch see everything I entered so that I prove who I am once.*

    - Given Amara saved her application online, when she arrives at any branch, then staff open it with zero fields re-entered.
    - Given she uploads documents remotely, when she resumes on another device, then the uploads are still attached.

    **So what? A generic story passes testing and fails members.** Its natural build is Jordan's camera flow. Dee gets a channel she doesn't trust; Amara gets verified twice.

<div class="hp-diagram" markdown>
<p class="hp-diagram__title">Picture to remember<b>One capability, three definitions of done</b></p>
<div class="hp-flow hp-flow--cards" markdown>
<div class="hp-node" style="--c:#7a4e9e" markdown="span">:material-storefront-outline: **Dee** <em class="hp-big">In branch</em> <small>a named staff member and a receipt</small></div>
<div class="hp-node" style="--c:#0f8b8d" markdown="span">:material-cellphone: **Jordan** <em class="hp-big">11 pm</em> <small>phone camera, a decision in minutes</small></div>
<div class="hp-node" style="--c:#c8962e" markdown="span">:material-swap-horizontal: **Amara** <em class="hp-big">Zero</em> <small>fields re-entered at the branch</small></div>
</div>
<p class="hp-diagram__cap" markdown="span">The same ID check, written three ways. Only the acceptance criteria differ.</p>
</div>

<div class="quiz quick" markdown>

**A team puts "for Dee" in a story's title and adds `persona-dee`, but leaves the acceptance criteria generic. What changes in what they build?**

- [ ] It's built for Dee, because the title names her
- [ ] It's built for Dee once the tag shows on a dashboard
- [x] Nothing: the team builds and tests against the criteria

<div class="quiz-why" markdown>
If a named staff member and a receipt aren't in the criteria, Dee doesn't get them. Titles and tags label the work; criteria define it.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] My Feature has three ID-verification stories, each with one persona tag, Given/When/Then criteria and a link to its persona page

!!! takeaway "Takeaway"
    A title and a tag only label a story; a persona changes the product only when it reaches the acceptance criteria the team builds and tests against.

## Part 3 — Prioritize by member impact

**The question:** which fix goes first, and can you defend the order to both Hector and Priya? Each will read it as a verdict on their channel, so make the reasoning visible enough to argue with.

<figure class="hp-shot" data-shot="lab10-sandbox-backlog" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › P## Sandbox › Stories (Parents on)</span></div>

![Before scoring, with all six stories written: one Feature, three personas, in the order you wrote them. The three ID-verification stories sit side by side: one capability, built three different ways.](../assets/shots/lab10-sandbox-backlog.png){ loading=lazy }

<figcaption markdown>Before scoring, with all six stories written: the three ID-verification stories sit side by side. Scoring pulls them apart.</figcaption>
</figure>

!!! predict "Make a call"
    Which persona's story will finish at the top, and will your top 3 lean **branch, digital or a mix**?

!!! challenge "Challenge: Score it, then defend it"
    1. On `/Training/P##/Onboarding Priorities`, score each story:

        | Story | Persona | Reach (1–3) | Impact (1–3) | Confidence | Effort (points) | Score |
        |---|---|---|---|---|---|---|

        **Score = Reach × Impact × Confidence ÷ Effort.** **Reach** is how many members the break touches; **Impact** is how much fixing it changes what happens to them. **Confidence** is 1.0 when a research number supports your inputs, 0.8 when it partly does, 0.5 for an assumption. Cite the number behind every input.

    2. Drag your sandbox stories into score order under your Feature (**Stories** level, **Parents** on, no filter).
    3. Write a **three-sentence recommendation** to Priya and Hector: your top 3 and why, which real Feature should own each (`Online Account Opening` or `In-Branch Digital Onboarding`), and the one decision you need from them.

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    **Reach:** online starters are 58% of new members, so Jordan-type breaks score high; Amara-type members are an unmeasured slice of that 58%, so lower your confidence, not your guess. **Impact:** losing 41% at one step is maximum funnel impact; re-entering data 83% of the time is high friction, not always a lost member. **Effort:** a cheap fix with medium reach can beat an expensive one.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    An illustrative table: the inputs are judgments, but every one needs a reason.

    | Story | Persona | Reach | Impact | Conf. | Effort | Score |
    |---|---|:-:|:-:|:-:|:-:|:-:|
    | Camera ID capture with a decision in minutes | Jordan | 3 (58%) | 3 (41%) | 1.0 | 5 | **1.80** |
    | Application status and what's missing, any hour | Jordan | 3 | 2 | 0.8 | 3 | **1.60** |
    | Branch opens the online application, zero re-entry | Amara | 2 | 3 (83%) | 0.8 | 3 | **1.60** |
    | Digital set up in branch by a named person | Dee | 2 (62%) | 2 | 1.0 | 3 | **1.33** |
    | Staff-assisted ID check with a named receipt | Dee | 1 | 2 | 0.8 | 2 | **0.80** |
    | Remote document upload, resume on any device | Amara | 2 | 3 | 0.8 | 8 | **0.60** |

    **A model top 3:** camera ID capture (the biggest leak, 41% of the 58%), zero re-entry in branch (83% of channel-crossers repeat themselves, and In-Branch Digital Onboarding's pre-fill story already exists), and status at any hour (a cheap 3-pointer).

    **So what? Every story in that top 3 serves a member who started online, and Dee isn't in it.** Reach × funnel impact counts **heads through the door**, not what happens next: branch-onboarded members hold 2.1 products, digital-only 1.4. Add a **Value per member** column and Dee climbs. The facts didn't change; the **objective** did, and choosing the objective is a leadership decision. Put it in your recommendation.

<div class="quiz quick" markdown>

**Hector reads your scoring table and says, "This order is stacked against branches." What's your most useful reply?**

- [x] Ask which input he thinks is wrong, and what he'd use
- [ ] Tell him the formula is objective, so the order stands
- [ ] Move Dee's story to the top to keep the peace

<div class="quiz-why" markdown>
A visible model lets him argue with an input instead of with you: one Reach score takes ten minutes to settle, a channel war takes a whole PI. If he says it leaves out relationship value, he's right: add the Value column.
</div>

</div>

!!! checkpoint "Checkpoint"
    - [ ] Every story has a scored row with evidence, my sandbox is in score order, and my recommendation asks for one decision

!!! takeaway "Takeaway"
    A visible scoring model moves the argument from people to inputs, but what the model counts as value is a leadership decision, not arithmetic.

## Part 4 — See the journey the portfolio splits

**The question:** who already owns this journey, and where do the owners meet?

!!! speedrun "Speed run · 6 minutes"
    Read-only. Find the **two** Features that serve member onboarding (team, Epic, progress, target), their stories that touch **ID verification**, **save-and-resume** and **re-entering data in branch**, and whether a **Predecessor/Successor** link joins them.

<div class="timer" data-minutes="6" data-label="Speed run"></div>

??? pilot "Harbor Pilot · Hint 1: Take a bearing"
    **Boards › Backlogs**, team `HarborPoint Team`, **Features**, **Parents** on, with **Progress by Story Points** and **Target Date** columns. Filter by `account opening`, then `onboarding`, then clear the filter to read progress. Each Feature's **Links** tab shows its dependencies.

??? pilot "Harbor Pilot · Hint 2: Bring it into port (full solution)"
    | | Online Account Opening | In-Branch Digital Onboarding |
    |---|---|---|
    | Team | Digital Accounts (PO Ben Adeyemi) | Branch Experience (PO Maya Johnson) |
    | Epic (rank) | Digital Banking Modernization (#2) | Branch Experience Transformation (#4) |
    | Progress · target | **59%** · end of Sprint 16 | **15%** · end of Sprint 17 |
    | Business Value · Time Criticality | 13 · 8 | 13 · 8 |

    ID verification: `ID document capture with auto-crop` (online) and `ID scan at branch onboarding`. Save-and-resume: `Application save and resume`. Re-entry: `Pre-fill member data from online application` (branch). **Link between the two Features: none.** Branch pre-fill needs the data a member saved online, and nothing connects them.

<figure class="hp-shot" data-shot="lab10-onboarding-features" markdown>
<div class="hp-shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>Boards › Backlogs › HarborPoint Team › Features (Progress by Story Points, Target Date)</span></div>

![Two halves of one member journey, in two teams and two Epics: Online Account Opening at 59% under Epic #2, In-Branch Digital Onboarding at 15% under Epic #4. Same Business Value, same Time Criticality, no link between them.](../assets/shots/lab10-onboarding-features.png){ loading=lazy }

<figcaption markdown>Two halves of one journey, in two teams and two Epics, rated equally, with no link between them.</figcaption>
</figure>

<div class="quiz quick" markdown>

**Amara re-enters her data in branch because the branch pre-fill story can't see what she saved online. Who owns that handoff today?**

- [ ] Digital Accounts, because the data starts online
- [x] Nobody: it falls between two teams' Features, with no link
- [ ] Branch Experience, because the pre-fill story is theirs

<div class="quiz-why" markdown>
Neither Feature is wrong; the **journey** has no owner. The member doesn't see your org chart, and personas are the cheapest way to make the journey visible as one thing before anyone redraws a team boundary.
</div>

</div>

!!! takeaway "Takeaway"
    When two teams each own half of a member's journey, the handoff between them belongs to nobody, and that's usually where members fall through.

## Knowledge check

<div class="quiz" markdown>

**Your team's backlog has one story: "As a member, I want to verify my identity so that I can open an account." What's the strongest objection?**

- [ ] It has no Story Points
- [x] It hides three different definitions of done, so it will be built for one channel and fail members in the others
- [ ] It should be a Feature, not a story
- [ ] Identity verification belongs to Security, not to onboarding

<div class="quiz-why" markdown>
"The member" is an average, and averages get built for the most visible case. Only acceptance criteria make each member's "done" testable.
</div>

</div>

<div class="quiz" markdown>

**Branch-onboarded members hold 2.1 products after a year, and digital-only members hold 1.4. What can you safely conclude?**

- [ ] Branch onboarding causes members to buy more products
- [ ] Digital onboarding should be scaled back
- [x] The groups differ in value, but members choose their channel, so the number alone can't say why
- [ ] The digital channel has a defect

<div class="quiz-why" markdown>
It's a correlation. It's a strong reason to keep relationship value in your model, not proof that moving everyone into a branch would add products.
</div>

</div>

## Captain's log

!!! log "Captain's log"
    1. Pick a journey your customers take across two of your teams. Who owns the whole journey today?
    2. Which of your stories are written for "the user"? Which real people would their acceptance criteria fail?
    3. What does your organization count as "value" in its channel metrics? Which of those would Dee agree with?

!!! bonus "Extra knots"
    1. **Feature-level WSJF-lite.** Compute (Business Value + Time Criticality) ÷ Effort for Online Account Opening (13 + 8 over 56) and In-Branch Digital Onboarding (13 + 8 over 33). Which scores higher, and what does it say that the lower-scoring one sits under the higher-ranked Epic? The capstone uses this model.
    2. **Tags or a field?** A custom **Persona** picklist can be required and charts cleanly, but only a Project Collection Administrator can add it, and it changes every project on that process. When would you switch from tags, and who would own the list?

!!! harbor "Back in your own harbor"
    Three moves for your first week back, about 30 minutes:

    1. **Find a journey nobody owns.** Open the **Links** tab of each team's Feature for one cross-team service. No link between them means the handoff has no owner.
    2. **Draft one persona page** with a quote, goals, frustrations and one break backed by a number you already have. Mark everything else *(assumption)*.
    3. **Rewrite one generic story with its Product Owner,** adding Given/When/Then criteria for the person it would fail.

## Key takeaways

- **Personas run on evidence.** Tie every break to a number and mark everything else as an assumption.
- **Acceptance criteria are where personas bite.** One generic story usually serves one persona and fails the rest.
- **Make priority arguable.** A visible scoring model turns "branch vs digital" into "which input is wrong?"
- **Check what the model counts.** Heads through the door and relationship value give different orders, and choosing between them is a leadership decision.
- **The journey has no owner.** The breaks hide at handoffs between channels, which often fall between two teams' Features.
