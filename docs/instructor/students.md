---
title: Add Students
description: Get 40 students into the HarborPoint project with Basic access, signed in before the first session.
---

<div class="hp-guidehead">
  <span class="hp-chip hp-chip--glass">Instructor guide</span>
  <span class="hp-chip hp-chip--glass">Do this Friday to Monday</span>
  <h1>Add students</h1>
  <p>Seven steps: choose how students sign in, number everyone, create the accounts, give them Basic access, send the welcome note, check who's ready, and clean up after class.</p>
</div>

## 1 · Choose how students sign in

Students need a Microsoft account that your Azure DevOps organization accepts. There are two ways to give them one.

=== "Training accounts (recommended)"

    You create one account per student in your own Microsoft directory, such as `student07@<your-domain>.onmicrosoft.com`. You set a temporary password and hand it out.

    | Good | Watch for |
    |---|---|
    | No invite emails to get lost in spam | Company laptops may block sign-in to an outside directory |
    | Guest access stays off | Turn off **security defaults** for the week, or every student has to set up Microsoft Authenticator at first sign-in ([how](#two-step-sign-in-security-defaults)) |
    | You can reset a password in seconds | Students juggle a second account. A private browser window keeps it separate |
    | You don't need anyone's email address | |

=== "Guest invites (their work email)"

    You invite each student's work email. They sign in with their normal work account.

    | Good | Watch for |
    |---|---|
    | No new password to remember | Their employer can block guest access to outside directories |
    | Works if company laptops block outside accounts | Invites come from `AzureDevOps@microsoft.com` and can land in spam |
    | | You must turn on **External guest access** for the organization |
    | | You need 40 correct email addresses |

!!! tip "One real test settles it"
    By Monday, ask **one** student to sign in from a work laptop on the work network. If a training account works there, use training accounts. If it's blocked but a guest invite works, use guest invites. If both are blocked, students need personal laptops, or the client's IT team must allow it.

## 2 · Give everyone a number

Each student gets a participant ID. It names their sandbox, their queries, their dashboards and their wiki pages. Match the account number to the ID so nobody has to look it up.

| ID | Account | Who |
|:-:|---|---|
| P01–P20 | `student01` … `student20` | Morning cohort |
| P21–P40 | `student21` … `student40` | Afternoon cohort |
| P41 | `student41` | You, as a test student |
| P42 | `student42` | Spare: a late joiner, or a replacement if someone's account breaks |

Keep the roster (ID, name, cohort, account, signed in yet?) in a private spreadsheet. **Never put names, emails or passwords on this site.**

## 3 · Create the accounts

=== "Training accounts"

    1. Open the [Microsoft Entra admin center](https://entra.microsoft.com) › **Users** › **All users** › **Bulk operations** › **Bulk create**, and select **Download** to get the CSV template.
    2. Fill in one row per account, `student01` to `student42`:

        - **Name:** `HarborPoint Student 01`
        - **User name:** `student01@<your-domain>.onmicrosoft.com`. Your domain is on the Entra **Overview** page.
        - **Initial password:** a temporary password. Use a different one for each student.
        - **Block sign in:** `No`
    3. Upload the file and wait until **Bulk operation results** says it's done. 42 accounts take about a minute.
    4. Copy the passwords into your private roster. At first sign-in, each student picks a new password.

    Accounts in your directory are free. Only Azure DevOps access costs money (step 7).

    !!! tip "Azure CLI does the same thing"
        If the bulk-upload form gives you trouble, `az rest` against `https://graph.microsoft.com/v1.0/users` creates one account per call, with the same fields. That's how the December accounts were made.

=== "Guest invites"

    1. In Azure DevOps, open **Organization settings › Policies** and turn **External guest access** on. While you're there, turn **Allow team and project administrators to invite new users** off, so only you can invite.
    2. In the Entra admin center, open **External Identities › External collaboration settings** and confirm you're allowed to invite guests. Today the setting allows anyone in your directory to invite.
    3. Invite everyone in step 4. Tick **Send email invites**.
    4. Each student opens the email, selects **Join now** and accepts the permissions page. Resend from the Users page if an invite goes missing.

## 4 · Give them Basic access in Azure DevOps

Every student needs **Basic** access. The free Stakeholder level can't use query charts, forecasting or Analytics, so several labs would fail. Your organization gives new users **Stakeholder** by default, so always pick Basic.

=== "With the setup tool (fastest)"

    The setup tool adds everyone during Monday's rebuild. It gives each person Basic access, adds them to the HarborPoint project as a Contributor, and puts them on their sandbox team. Make the list once:

    ```bash
    cd environment
    ( echo "participant,email"
      for i in $(seq -w 1 41); do echo "P$i,student$i@YOUR-DOMAIN.onmicrosoft.com"; done
    ) > out/participants.csv
    ```

    Replace `YOUR-DOMAIN`. For guest invites, put each student's work email in the second column instead. The `out/` folder is never committed, so the list stays on your laptop. Then pass `--participant-map out/participants.csv` to the build ([commands](rebuild.md#run-the-build)).

    !!! reef "Not yet tried on a live organization"
        The step that adds students hasn't been run against a real organization yet. If it fails, everything else is already built: add students by hand (the other tab). Then check **Organization settings › Users**: every account should say **Basic**.

=== "By hand"

    1. Open **Organization settings › Users** › **Add users**.
    2. Paste the accounts, separated by commas or semicolons. Doing 10 at a time makes typos easy to spot.
    3. **Access level:** **Basic**. **Add to projects:** `HarborPoint`. **Azure DevOps Groups:** **Project Contributors**.
    4. **Send email invites:** off for training accounts, on for guest invites. Then select **Add**.

    Joining each student's sandbox team is optional. The in-class routes work without it.

!!! insight "No team-admin rights needed"
    The old setup made every student an administrator of their sandbox team, by hand, 40 times. In the 9-hour course, only one optional Extra knot needs it, so skip that step.

## 5 · Send the welcome note

Send this on Monday after the rebuild. Send each password **separately** (a second message, or on paper), never in the same email as the account name.

```text
Subject: HarborPoint course: please sign in before Wednesday

Hi <name>,

You're in the <morning 9:00-12:00 / afternoon 1:00-4:00> Eastern cohort
of "Lead Smarter with Azure DevOps", Wednesday to Friday.

Your participant ID:  P<NN>
Your account:         student<NN>@<your-domain>.onmicrosoft.com
Your password:        sent in a separate message

Please do this by Tuesday 5 PM (10 minutes):
1. Open a private browser window and go to
   https://dev.azure.com/<your-org>/HarborPoint
2. Sign in with the temporary password. Choose a new one when asked.
3. Open the course site: https://varoonsahgal.github.io/ado-for-managers/
   Select "Crew" at the top and enter your ID, then tick the
   checklist on the "Start Here" page.
4. New to Azure DevOps, or rusty? Read "Azure DevOps basics"
   under Start Here (15 minutes).
5. Reply "done", or tell me what went wrong.

Bring a laptop. Two screens help but aren't required.
```

For guest invites, replace the account and password lines with: *"You'll get an invitation from AzureDevOps@microsoft.com. Select Join now and sign in with your work account."*

## 6 · Check who's ready

On Tuesday afternoon, open **Organization settings › Users** and sort by **Last accessed**. Anyone with no date hasn't signed in. Follow up with them that evening, not on Wednesday morning.

## 7 · Cost and clean-up

Azure DevOps charges by the day for each Basic user, starting when you add them.

| Who | Access | Cost |
|---|---|---|
| You | Your Visual Studio subscription | Already covered |
| The first 5 other users | Basic | Free |
| Every Basic user after that | Basic | $6 a month, charged daily |

With 41 accounts (40 students and `student41`), 36 are paid: about **$216 a month, or about $7 a day**. Monday to Friday costs about **$35**. Nothing is charged until you add the 6th Basic user.

**After the last session** (Friday after 4 PM):

<ol class="hp-steps" markdown>
<li markdown>**Organization settings › Users**: select all students › **Remove from organization**. To let them keep reading the project for free, choose **Change access level › Stakeholder** instead. Either way, charges stop that day.</li>
<li markdown>In the Entra admin center, select the training accounts › **Edit** › **Block sign in: Yes**. Delete them a week later.</li>
<li markdown>Turn **security defaults** back on: Entra › **Properties** › **Manage security defaults** › **Enabled** ([why](#two-step-sign-in-security-defaults)).</li>
</ol>

## Two-step sign-in (security defaults)

The training directory is **Entra ID Free** with **security defaults**, Microsoft's all-or-nothing baseline. While it's on, every user must register Microsoft Authenticator (or another code app) within 14 days of first sign-in, and the Free tier has no per-user exception. For a one-week course with throwaway accounts, that's 42 phone setups for nothing.

**Before students sign in:** Entra admin center › **Overview** › **Properties** › **Manage security defaults** › **Disabled**, pick a reason, **Save**, **Disable**. Students then sign in with a password only. *(Done Dec 5 for the December cohorts.)*

**After the last session:** the same page › **Enabled**. Do it the same day you block the accounts.

!!! reef "What's exposed while it's off"
    The training accounts and your admin account are protected by passwords alone. Keep the temporary passwords unique and long, and block the accounts on Friday. Your own sign-ins to the Entra and Azure portals still get Microsoft's mandatory MFA; that's separate and stays on.

## When sign-in fails

| What the student sees | Likely cause | Fix |
|---|---|---|
| "You can't get there from here", or a page from their employer | Their company blocks outside directories on its laptops or network | Try the other sign-in option, a personal laptop, or ask the client's IT team |
| Signed in, but "You need access" or "401" | They signed in with the wrong account (often their work account) | Sign out everywhere, or use a private window |
| No **Charts** tab on a saved query | Stakeholder access | **Users** › the student › **Change access level › Basic**, then refresh |
| The page never loads | The site is blocked by a web filter | Send IT the list below |
| Invite never arrived | Spam filter | Check junk mail, then **Resend invite** from the Users page |
| Asked to set up Microsoft Authenticator | Security defaults are back on | Entra › **Properties** › **Manage security defaults** › **Disabled** ([why](#two-step-sign-in-security-defaults)). Until then they can select **Skip for now** |

### A note for the client's IT team

Send this on Friday so there's time to fix things before Wednesday:

```text
Hi <name>,

Next week (Wed Dec 9 to Fri Dec 11) your staff attend hands-on
Azure DevOps training. Could you confirm two things by Monday?

1. Staff can reach these sites from work laptops:
   dev.azure.com and *.dev.azure.com
   login.microsoftonline.com
   *.vssps.visualstudio.com and aex.dev.azure.com
   *.vsassets.io, aadcdn.msauth.net, aadcdn.msftauth.net
   varoonsahgal.github.io (the course site)
   Microsoft's full list: https://learn.microsoft.com/azure/devops/organizations/security/allow-list-ip-url

2. Staff can sign in to a training directory outside your company
   (accounts like student01@<your-domain>.onmicrosoft.com), or accept
   a guest invitation to it from AzureDevOps@microsoft.com.
   Your tenant restrictions or cross-tenant access settings decide this.

Thanks!
```
