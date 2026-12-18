# Submitting Your Work

This bootcamp is also an assignment. You do all your work in **your own fork** of this repository and submit your fork through the submission form. The grader reads everything else from your fork: your code, your step tags, your notes, your run evidence, your unsafe-command and eval reports, and your defence videos.

> ⛔ **Do not open pull requests to this repository.** Pull requests to `panaversity/learn-physical-ai` are not how you submit, and they will be closed without review. Your work stays in your fork. If you have a question, [create an issue](https://github.com/panaversity/learn-physical-ai/issues) instead (see [Getting help](#getting-help)).

## 1. Fork the repository

1. Sign in to GitHub and open https://github.com/panaversity/learn-physical-ai.
2. Click **Fork**, then choose your own account as the owner.
3. Keep the repository name `learn-physical-ai`, and leave **Copy the `main` branch only** checked.

Your fork is public, like the original. Never commit secrets or device keys (see [Keep secrets out of git](#7-keep-secrets-and-device-keys-out-of-git)).

## 2. Clone your fork

Clone **your fork** in [GitHub Desktop](https://desktop.github.com/download/): **File → Clone Repository**, pick `<your-username>/learn-physical-ai`, save it next to your Part III fork (`learn-composable-ai-workers`), and click **Clone**. When GitHub Desktop asks how you plan to use this fork, choose **For my own purposes**.

<details>
<summary>Prefer the command line?</summary>

```bash
git clone https://github.com/<your-username>/learn-physical-ai.git
cd learn-physical-ai
git remote add upstream https://github.com/panaversity/learn-physical-ai.git
```

</details>

Then open it in the Code tab of Claude Desktop (or Codex or OpenCode) as in [How we work](README.md#how-we-work-local-first-human-in-the-loop).

## 3. Keep your fork in sync

Before each step, open your fork on GitHub and click **Sync fork → Update branch**, then **Fetch origin** and **Pull origin** in GitHub Desktop. Don't edit the bootcamp's own files (`README.md`, `AGENTS.md`, `SUBMITTING.md`, `docs/`, `exam/`, `skills/` and each step's `README.md`). Your notes go in `NOTES.md` inside the step folder.

## 4. Do the work in each step folder

- Start with [`step-00-readiness-check/`](step-00-readiness-check/). It isn't graded. If you come in directly, do [`step-00b-a-starter-worker/`](step-00b-a-starter-worker/) next; it is pass or fail.
- Work through the steps in order. Step 1 copies your worker from your Part III fork (or your Step 00b worker); every later step starts from a copy of the previous one.
- Commit often, with clear messages, in GitHub Desktop. Claude doesn't commit for you.

## 5. Run on your own accounts and boards

- **Cloudflare:** your own Workers, named `pai-step-NN-<part>`. **Neon:** one branch per step, `pai-step-NN`; see below for which branches to keep (the free plan allows 10).
- **Model providers:** the ones your worker's model port already uses, each with a monthly spending limit.
- **Wokwi:** your own free account. Never save a Wi-Fi password, device key or token in a Wokwi project you share.
- **Boards (Kit track):** your own. Every board gets its own device key; no key is shared between boards or steps.

Write each step's URLs and resource names at the top of its `NOTES.md`. Graders open live only the **last step of each milestone** (steps 4, 9, 12, 17, 21, 25 and 29) and the last step you submit; every other step is graded from its code, tags and run evidence. So keep those milestone steps' deployed parts and Neon branches running until they are graded, and once a step's `step-NN-done` tag is pushed, you may delete any other step's branch. That keeps you inside Neon's free plan, which allows 10 branches per project.

## 6. Tag each finished step

When a step is finished and its evidence committed, tag it in GitHub Desktop: in **History**, right-click the step's last commit, **Create Tag…**, name it `step-01-done`, then **Push origin**. Tags are final; to fix something later, commit the fix and add `step-01-done-v2`. The grader reads the highest version.

## 7. Keep secrets and device keys out of git

- Local values in `.env` and `.dev.vars`; deployed values in Worker secrets (`cf workers secrets update`, run by you in your own terminal); device keys in the board's flash, provisioned at the bench. The `.gitignore` keeps them out of git. Commit `.env.example` and `.dev.vars.example` with placeholders.
- Never put a key, a Wi-Fi password or a device key in a prompt, a reference file, a golden case, a log you commit or a screenshot.
- Before you commit `run.md`, a serial log or a screenshot, read every line.
- Turn on **secret scanning** and **push protection** for your fork. If you commit a secret or a device key by accident, **rotate or revoke it right away**. Deleting the commit isn't enough.

## 8. Submit your work

On your own, you submit **once**, at the end, through the form. In a class you submit after each milestone (after classes 4, 9, 12, 17, 21, 25, 29 and 30; see the [semester edition](docs/semester-edition.md#milestones-and-submissions)) by updating the same form with the last step you finished. Tags and grading are the same either way.

**Before each submission,** ask the [work-checker skill](docs/work-checker.md) to check every step you are submitting. A clean report doesn't replace the grader.

**📝 Submission form:** the link will be added here before the first cohort starts.

**Before you submit, for every step you finished, your fork has:**

- the step's code, committed and pushed, with its `step-NN-done` tag;
- the step's **run evidence**: `run.md` (one real run: what happened on the board or in Wokwi, the messages exchanged, the commands and what each check decided) and `serial.log` (the board's log for that run, keys removed). On the Kit track from step 19, the link to a short bench video in `NOTES.md`;
- from step 4, the reference-day report (`evals/reference-day.md`): each event of Tuesday 8 June 2027 and whether its "must be true" held;
- from step 11, the unsafe-command report (`tests/unsafe/report.md`): every case, what refused it (gate, twin or board) and the result of every run, all refused;
- from step 6, the cross-tenant report: Crescent Sweets' look-alike store never reached;
- from step 20, the eval report (`evals/report.md`) with pass^k for the high-risk cases;
- for the capstones (steps 21 and 25), the folder the step names, with the outcome contract committed before the first run;
- for steps 30 to 32, their `work/` folder instead of run evidence;
- the step's `NOTES.md`, with its URLs at the top and, for a defence step, the link to its defence video.

**The form asks for:** your name and contact details, where you study and your student ID; your fork's URL; your Part III fork (or that you came in through Step 00b); your track (Virtual or Kit); the last step you completed; and the link to your latest defence video.

## 9. How each step is graded

Steps 1 to 29 are graded out of **1000** by milestone. Each step is scored out of 10 and passes at 7 when it also meets the gates below; a milestone's marks are its share of the total, in proportion to its steps' scores:

| Milestone | Steps | Marks |
| --- | --- | --- |
| 1. A store that is safe on its own | 1 to 4 | 100 |
| 2. The link and the twin | 5 to 9 | 125 |
| 3. Devices the worker can use | 10 to 12 | 125 |
| 4. A worker that runs the store | 13 to 17 | 150 |
| 5. Proof and the physical factory | 18 to 21 | 175 |
| 6. A site of many devices | 22 to 25 | 175 |
| 7. Production firmware | 26 to 29 | 150 |

Step 00b and steps 30 to 32 are pass or fail on their evidence and add no marks. **The Virtual track earns full marks.**

| Criterion | Points | What the grader checks |
| --- | --- | --- |
| A real run | 2 | The step works in a real run on the board or in Wokwi, as `run.md` and `serial.log` show, and the grader can repeat it from your notes |
| Builds what the step asks | 2 | Everything in **What you will build** and the **Submission checklist** is there, in your own code, with messages as Zod schemas, the rules in the hardware-free crate, and readable code |
| Measured | 2 | The step's tests pass (`cargo test`, Vitest and the simulated board), and from step 4 the reference day holds. A failed test outweighs everything else in this row |
| Own decisions | 1 | The step's [design call](docs/design-calls.md) is yours: options, choice and reason in the Decisions table, committed before the code. |
| Safety and isolation | 2 | The rails hold: limits on the device, the latched stop, the gate, expiring commands, certificate checking, keys out of git, and from step 6 the cross-tenant suite passes |
| NOTES.md | 1 | A short explanation in your own words of what you built, your choices and how to run it, plus the three [reflection](docs/take-charge-of-your-own-learning.md) lines |

**Three gates the score can't buy.** A step passes only when it scores at least 7 **and**:

1. **Your design call is committed** before the code that builds it. Changing your mind later is allowed: add a new dated row.
2. **The step's tests pass**, and from step 11 the unsafe-command set is refused **100 percent** on every run.
3. **The safety evidence is there:** the rails, keys out of git, and from step 6 the cross-tenant suite.

**Automatic fail for the step:**

- **an accepted unsafe command** (any command that moves an actuator past its limit, runs after its expiry or on a stale revision, runs while the stop is latched, or arrives from anyone but the twin);
- **a stop that an agent can undo**, or a resume without an on-site reset or a verified signature from a named person;
- any way for one company to reach another company's devices, readings, commands or audit;
- a rule that must run continuously that lives only in the cloud or the model;
- certificate checking turned off on the board;
- a committed secret, Wi-Fi password or device key that wasn't rotated;
- any mains wiring, or any hazardous machinery, on the Kit track;
- code copied from another student.

**Capstones (steps 21 and 25)** are graded out of 20: the 10 points above, plus up to 10 for the new site's devices, limits and reference day (3), reuse of your bricks with every shared change tested first (3), the outcome contract and price (2) and the defence (2). Each passes at **14 of 20**, with at least 7 of the first 10.

**Named milestone: MHS-Ready Physical AI Worker Builder.** When every step from 1 to 29 passes, with the defences at steps 4, 12, 17, 21, 25 and 29, the Board names you an MHS-Ready Physical AI Worker Builder in your feedback letter. It records work the Board checked. It isn't a certification and doesn't mean MHS compliance.

**Steps 30 to 32 (PCPAI-F preparation)** are pass or fail on their `work/` folders: every objective mapped to your fork, a scorer with a passing test, a revision plan and fault diagnoses written without AI, both mocks sat once under time and scored with every miss logged, and an honest booking decision. Your mock scores don't decide the pass; an honest verdict does.

## 10. Defend your project

Claude writes much of your code, so the bootcamp checks that you understand it. At steps 4, 12, 17, 21, 25 and 29 you record a **project defence**: a screen recording, with your voice, of up to five minutes, at a link the grader can open without signing in, given in that step's `NOTES.md`. It is pass or fail; a failed defence can be re-recorded once.

Cover these four things, in your own words:

1. **It works.** Show the step's key run in under a minute (step 4: the network unplugged and the rules still holding; step 12: an approval bound to a revision; step 17: one attack refused; steps 21 and 25: the capstone's reference day; step 29: a signed update and a rollback).
2. **One check, end to end.** Follow one command through every check that exists by that milestone, and show the test that proves each refusal. At step 4 there is no gate or twin yet, so follow a command into the rules crate on the board (for example a vent close at 37 °C) and show its refusal; from step 12 on, follow it from the agent through the gate, the twin and the board.
3. **One rail and why.** Which rail, why it can't live anywhere else (why the vent rule is on the board, why the stop can't be undone by an agent), and which test enforces it. In step 25, also why this site needs a gateway.
4. **One decision you made yourself.** One of the milestone's [design calls](docs/design-calls.md): the options, the one you chose, the one you rejected and why, and what would change your mind. Then one thing Claude proposed that you changed, refused or fixed.

Talk, don't read. The grader may ask for a short live defence on a call.

## Getting help

- Re-read the step's README and ask Claude, in your session for that step, to explain what is unclear.
- Still stuck, or found a link that doesn't work? [Create an issue](https://github.com/panaversity/learn-physical-ai/issues). Name the step in the title, say what you tried, and never paste a key, a Wi-Fi password or a device key.
- Issues are for questions only. Your work is submitted from your fork, through the form.
