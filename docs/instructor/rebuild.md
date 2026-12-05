---
title: Rebuild the Project
description: Monday's fresh build of HarborPoint, so its dates line up with the class.
---

<div class="hp-guidehead">
  <span class="hp-chip hp-chip--glass">Instructor guide</span>
  <span class="hp-chip hp-chip--glass">Monday, Dec 7 · 7:00 AM ET</span>
  <h1>Rebuild the project</h1>
  <p>The labs expect "today" to be in the second week of Sprint 14. A build made on Monday makes that true from Wednesday to Friday. It takes about an hour, plus 30 minutes for the charts to catch up.</p>
</div>

<div class="hp-stats">
  <div class="hp-stat" style="--c:#0f8b8d"><b>Mon 7:00 AM</b><span>Start time. Testing starts about 9:00</span></div>
  <div class="hp-stat" style="--c:#c8962e"><b>45–60 min</b><span>Build time: about 6,900 requests, one at a time</span></div>
  <div class="hp-stat" style="--c:#2f6fb0"><b>42 sandboxes</b><span>P01–P40 for students, P41 for you, P42 spare</span></div>
  <div class="hp-stat" style="--c:#7a4e9e"><b>+30 min</b><span>For Analytics. Velocity and flow charts lag the data</span></div>
</div>

## Why Monday

The build writes five sprints of backdated history ending on the day you run it. Some lab answers count days back from today, such as "stories untouched for 7 days", so they drift a little each day after the build.

| Build on | Result |
|---|---|
| Today (Friday) | Sprint 14 ends today. By Monday the project is in Sprint 15 and the labs no longer match |
| Saturday or Sunday | Sprint dates work, but day-counting answers are off by one or two days by Friday |
| **Monday** | **What the tool is designed for: the class runs 2 to 4 days after the build** |
| Tuesday | Also fine, but it leaves you less time to test |

The project in your organization today was built on November 14, so its dates are out of date. Don't teach from it.

## Before you start

<div class="hp-checklist" markdown>

- [ ] **The repo is on your laptop**, with its Python environment set up: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt requests`
- [ ] **`participants.csv` is ready** in `environment/out/` ([how](students.md#4-give-them-basic-access-in-azure-devops)), and the student accounts exist
- [ ] **New access token.** In Azure DevOps: **User settings** (the icon at top right) › **Personal access tokens** › **New Token**. Name `harborpoint-seed`, your organization, expires in 7 days, **Custom defined** with the scopes in the [setup guide's token table](https://github.com/varoonsahgal/ado-for-managers/blob/main/environment/README.md#personal-access-token-pat). Include **Member Entitlement Management (Read & write)** and **Graph (Read & manage)**: adding students needs them.
- [ ] **Token saved** where the tool looks for it. Copy it, then run: `mkdir -p ~/.config/harborpoint && pbpaste > ~/.config/harborpoint/pat && chmod 600 ~/.config/harborpoint/pat`
- [ ] **Old project renamed.** Open the current project › **Project settings › Overview**, change the name to `HarborPoint-Nov`, and save. Renaming frees the name for the new build, and old links keep working. Don't delete it yet: it's your fallback.

</div>

## Run the build

Run these from the repo folder. Replace `YOUR-ORG` with your organization's name: the part after `dev.azure.com/` in your project's address. Each step must succeed before the next.

```bash
cd environment
PY=../.venv/bin/python

# 1. Make the data: 42 sandboxes, with history ending today
$PY -m harborpoint.generate --participants 42 --out out/dataset.json

# 2. Check every number the labs quote. Must end with: VERIFY PASSED
$PY -m harborpoint.verify out/dataset.json

# 3. Practice run with no network. Must finish with no errors
$PY -m harborpoint.provision --org https://dev.azure.com/YOUR-ORG \
    --dataset out/dataset.json --state out/state-dec.json \
    --participant-map out/participants.csv --dry-run

# 4. The real build: about 45-60 minutes
$PY -m harborpoint.provision --org https://dev.azure.com/YOUR-ORG \
    --dataset out/dataset.json --state out/state-dec.json \
    --participant-map out/participants.csv --yes 2>&1 | tee out/provision-dec.log
```

- **It prints progress** every 25 work items. Leave it running; don't close the laptop.
- **If it stops** (network drop, Ctrl-C, an error you've fixed), run step 4 again. It remembers what it finished in `out/state-dec.json` and picks up from there.
- **Always use the new state file**, `out/state-dec.json`. The old `state.json` belongs to the November project.

## After the build

<div class="hp-checklist" markdown>

- [ ] **Lab 1 screenshots** are already in the repo (captured from a P03 sandbox on Dec 5). Recapture only if the backlog UI has changed: as `student41`, open **Boards › Backlogs**, team `P41 Sandbox`, level **Epics**, add the columns the lab lists, and capture the expanded Epic before you fix anything, the Stories backlog with **Parents** on, and the Epic again after all nine fixes. Save each with `tools/shot.py` as `lab01-sandbox-epic-before`, `lab01-sandbox-feature-b-greyed` and `lab01-sandbox-epic-after`, run `python tools/embed_shots.py`, and commit. Then use P42 for class, since P41 is no longer pristine.
- [ ] The log ends with `Done in … min` and a **MANUAL FOLLOW-UPS** list. Open `out/provision-dec.log` and work through the list:
    - **Shared Queries › Training › Security:** `[HarborPoint]\Contributors` has **Contribute: Allow**. Students save their queries here, so this one matters most.
    - **Delivery Plans › HarborPoint Program Plan:** the three markers show (PI 4 System Demo, PI 5 Planning, Regulatory exam fieldwork). If not, add them under **Settings › Markers**.
    - **Member Support - Delivery Health** dashboard: add the Sprint Burndown widget for **Sprint 13**, as the log describes. Lab 11 depends on it.
    - **Team administrators:** skip. The in-class routes don't need them.
- [ ] Wait 30 minutes, then open **Boards › Backlogs › Mobile Banking › Analytics › Velocity**: Sprints 9 to 13 show bars
- [ ] Open any closed story's **History**: the dates are in past sprints, not today
- [ ] **Project settings › Boards › Project configuration › Areas**: `Training` holds P01 to P42
- [ ] **Organization settings › Users**: all 41 accounts show **Basic**
- [ ] Run the [smoke test](test.md#smoke-test-10-minutes) as `student41`

</div>

## If something goes wrong

| What you see | What it means | Fix |
|---|---|---|
| `HTTP 401` | The token is missing, expired, or for another organization | Make a new token for your organization and save it again |
| `HTTP 403` | The token is missing a scope | Make a new token with every scope in the table |
| `TF400733` or `429`, then it slows down | Azure DevOps is rate-limiting | Nothing. The tool waits and retries on its own |
| `dataset 'now' is … days old` | You made the data on an earlier day | Run step 1 again, then step 4 |
| `Project already contains work items` | Wrong state file | Use `--state out/state-dec.json` |
| The participants step fails | Adding users by API hasn't been tried live | Add students by hand ([how](students.md#4-give-them-basic-access-in-azure-devops)). Everything else is built |
| Velocity is empty | Analytics hasn't caught up | Wait 15 more minutes |
| History shows today's date, not past dates | Backdating didn't work | Stop and check before teaching: the charts will be wrong |

The [setup guide](https://github.com/varoonsahgal/ado-for-managers/blob/main/environment/README.md#troubleshooting) has the full list.

!!! reef "Never change dates after the build"
    Editing iteration dates or deleting areas after the build breaks every history chart, and there's no undo. If the build is wrong, rename the broken project, then build again with a new state file.
