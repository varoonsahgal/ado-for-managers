---
title: Instructor Guide
description: Prepare, test and run the 9-hour HarborPoint course for two cohorts of 20.
---

<div class="hp-guidehead">
  <span class="hp-chip hp-chip--glass">Instructor guide</span>
  <span class="hp-chip hp-chip--glass">2 cohorts · 3 sessions · 9 hours</span>
  <h1>Get ready for Wednesday</h1>
  <p>Everything between now and the last session, in order: get 40 students signed in, rebuild the training project, test the labs as a student would, and run each 3-hour session on time.</p>
  <div class="hp-guidehead__links">
    <a class="hp-btn hp-btn--brass" href="https://dev.azure.com/">Open Azure DevOps</a>
    <a class="hp-btn hp-btn--ghost" href="../slides/">Slides</a>
    <a class="hp-btn hp-btn--ghost" href="run-of-show/">Run of show</a>
  </div>
</div>

<div class="hp-stats">
  <div class="hp-stat" style="--c:#0f8b8d"><b>40 students</b><span>Two cohorts of 20. Morning uses P01–P20, afternoon uses P21–P40</span></div>
  <div class="hp-stat" style="--c:#c8962e"><b>3 × 3 hours</b><span>Wed Dec 9 to Fri Dec 11. Both cohorts follow the same plan</span></div>
  <div class="hp-stat" style="--c:#2f6fb0"><b>12 labs</b><span>Each lab has a shorter in-class route. The rest is optional</span></div>
  <div class="hp-stat" style="--c:#2e8b57"><b>About $7 a day</b><span>While 41 accounts have Basic access. About $35 for the week</span></div>
</div>

## The four jobs

<div class="grid cards" markdown>

-   :material-account-plus:{ .lg .middle } **Add students**

    ---

    Choose how students sign in, create their accounts, give them Basic access, and send the welcome note.

    [:octicons-arrow-right-24: Add students](students.md)

-   :material-database-refresh:{ .lg .middle } **Rebuild the project**

    ---

    Monday morning: a fresh HarborPoint whose dates line up with Wednesday to Friday, with 42 sandboxes.

    [:octicons-arrow-right-24: Rebuild the project](rebuild.md)

-   :material-clipboard-check:{ .lg .middle } **Test the labs**

    ---

    Sign in as a test student and walk every in-class route, so you meet the problems before the room does.

    [:octicons-arrow-right-24: Test the labs](test.md)

-   :material-human-male-board:{ .lg .middle } **Run the sessions**

    ---

    Minute-by-minute plans for both cohorts, what to say, what to cut when you run late, and what to do when things break.

    [:octicons-arrow-right-24: Run of show](run-of-show.md)

</div>

## Countdown

Tick items as you go. Your ticks are saved in this browser.

<div class="hp-timeline hp-checklist" markdown>

<div class="hp-timeline__item" style="--c:#e07a3f" markdown>
<div class="hp-timeline__when"><b>Friday, Dec 4</b><span>Today · decide and ask</span></div>

- [ ] Choose how students sign in: training accounts or guest invites ([how to choose](students.md#1-choose-how-students-sign-in))
- [ ] Email the client's IT contact the site list and the sign-in question ([note to send](students.md#a-note-for-the-clients-it-team))
- [ ] Ask the client for both class lists, with names and which cohort each person is in
- [ ] Turn off security defaults so students skip the Authenticator setup ([how](students.md#two-step-sign-in-security-defaults))
- [ ] Create your own test account, `student41` ([how](students.md#3-create-the-accounts))
- [ ] Ask one student to try signing in from a work laptop by Monday
</div>

<div class="hp-timeline__item" style="--c:#c8962e" markdown>
<div class="hp-timeline__when"><b>Weekend, Dec 5–6</b><span>Prepare</span></div>

- [ ] Create the 40 student accounts, plus `student42` as a spare ([how](students.md#3-create-the-accounts))
- [ ] Build `participants.csv` for the setup tool ([how](students.md#4-give-them-basic-access-in-azure-devops))
- [ ] Read the [run of show](run-of-show.md) and practice the opening five minutes
- [ ] Optional: click through the labs in today's project to learn the flow (its dates are out of date, so its numbers won't match)
</div>

<div class="hp-timeline__item" style="--c:#0f8b8d" markdown>
<div class="hp-timeline__when"><b>Monday, Dec 7</b><span>Rebuild day · start at 7:00 AM ET</span></div>

- [ ] Create a new access token and rename the old project to `HarborPoint-Nov` ([how](rebuild.md#before-you-start))
- [ ] Run the build: about 45–60 minutes ([commands](rebuild.md#run-the-build))
- [ ] Check that all 41 accounts have **Basic** access ([how](students.md#4-give-them-basic-access-in-azure-devops))
- [ ] Wait 30 minutes, then run the [10-minute smoke test](test.md#smoke-test-10-minutes) as `student41`
- [ ] Send the welcome note: sign in by **Tuesday 5 PM** ([template](students.md#5-send-the-welcome-note))
</div>

<div class="hp-timeline__item" style="--c:#2f6fb0" markdown>
<div class="hp-timeline__when"><b>Tuesday, Dec 8</b><span>Test day</span></div>

- [ ] Walk every in-class route as `student41` (about 6 hours), or the [must-test list](test.md#short-on-time-test-these-first) (about 2 hours)
- [ ] At 5 PM, check who hasn't signed in yet ([how](students.md#6-check-whos-ready)) and follow up
- [ ] Get ready: the roster with each person's ID, five crews per cohort, exec question cards
</div>

<div class="hp-timeline__item" style="--c:#7a4e9e" markdown>
<div class="hp-timeline__when"><b>Wednesday to Friday, Dec 9–11</b><span>Class</span></div>

- [ ] Wednesday: do the [pre-session checks](run-of-show.md#before-every-session-30-minutes) and teach Session 1, morning and afternoon
- [ ] Thursday: Session 2, morning and afternoon
- [ ] Friday: Session 3, morning and afternoon
</div>

<div class="hp-timeline__item" style="--c:#2e8b57" markdown>
<div class="hp-timeline__when"><b>Friday, Dec 11, after 4 PM</b><span>Wrap up</span></div>

- [ ] Remove students, or switch them to Stakeholder, to stop the charges ([how](students.md#7-cost-and-clean-up))
- [ ] Block the training accounts so no one can sign in, and turn security defaults back on ([how](students.md#two-step-sign-in-security-defaults))
- [ ] In two weeks, delete the `HarborPoint-Nov` project
</div>

</div>

## Key facts

| What | Value |
|---|---|
| Lab site (students) | [varoonsahgal.github.io/ado-for-managers](https://varoonsahgal.github.io/ado-for-managers/) |
| Azure DevOps project | `dev.azure.com/<your-org>/HarborPoint`. The address stays in your private notes, never on this site |
| Users and access | **Organization settings › Users** in Azure DevOps |
| Student accounts | [Microsoft Entra admin center](https://entra.microsoft.com) › Users |
| Setup tool and its full guide | [`environment/README.md`](https://github.com/varoonsahgal/ado-for-managers/blob/main/environment/README.md) |
| Session times | Morning 9:00–12:00, afternoon 1:00–4:00 (Eastern). The [run of show](run-of-show.md) has both clocks |
| IDs | Morning P01–P20, afternoon P21–P40, your test account P41, spare P42 |

!!! insight "What changed from the three-day version"
    The labs are the same. Each lab header now shows its **in-class route**: the Parts to do in the session. The other Parts are marked **Extra knot**, for anyone who wants the full lab later. The capstone is a 50-minute sprint instead of 150 minutes, and each crew briefs for 3 minutes. Team-admin rights are no longer needed in class, so you skip 40 manual steps.
