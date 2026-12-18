# Class 29: Ready for production

**Steps:** [Step 29](../../step-29-ready-for-production/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The last build step turns everything into something you could ship to a real site and support for years: a release process with a pinned toolchain and a build you can repeat, a software bill of materials, release notes, and measured budgets (flash, memory, boot to safe, reconnect, command time and power) that CI fails when they're broken. The defence argues that the board and the site are ready for a real client, and what would still worry you.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 29:** [45.5 Ready for production: a release process with measured budgets](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/ready-for-production/); [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/); [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/); [33.7 Deploy and read the bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/deploy-and-read-the-bill/); [40.8 The AI Worker factory](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-ai-worker-factory/); [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

**New words:** **pinned toolchain**, fixing the exact versions of the compiler, ESP-IDF and every dependency, so a build next year matches this one; **reproducible build**, building the same source twice gives the same image, byte for byte; **budget**, a measured limit, such as free memory or time to reach a safe state, that a change may not break; **software bill of materials**, a list of every component and version in what you ship, so you can answer "are we affected?" when a flaw is found.

**What you will learn:**

- How to pin a Rust and ESP-IDF toolchain so the same source builds the same image
- How to set and measure budgets for flash, memory, timing and power
- How to write a release process a client and an insurer can follow
- How to argue that a physical system is ready, and say honestly what isn't

**Your design call:** step 29, which budgets matter most for Sunrise, and what are their limits? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md), your own terminal for keys and long-running jobs (QEMU, the serial monitor) and the Raspberry Pi Zero 2 W, or your laptop on the Virtual track.

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 29, instruction 1 |
| 0:30 | Make your design call and commit it | Step 29, instruction 2 |
| 0:55 | Pin everything | Step 29, instruction 3 |
| 1:20 | Make the build repeatable | Step 29, instruction 4 |
| 1:45 | Measure the budgets | Step 29, instruction 5 |
| 2:10 | Write the bill of materials and the notes | Step 29, instruction 6 |
| 2:35 | 🎙️ Defence rehearsal in pairs | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 29: Ready for Production

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-29-ready-for-production/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

One release, v1.0.0, that anyone with the repo could rebuild to the same hash, that meets every measured budget, carries its bill of materials and notes, and went out signed through a staged rollout; and a defence that argues it is ready for a real site and says what still worries you.

#### The architecture

- `rust-toolchain.toml`, the ESP-IDF version in the board's config, `Cargo.lock` and npm lockfiles: all pinned and committed; ESP-IDF shared in one global folder, not a copy per step.
- CI: build the firmware twice in clean jobs and compare hashes; build the gateway and cloud; run every test, the unsafe set, the evals' high-risk cases and the budget checks.
- `BUDGETS.md`: flash used, free heap and its low-water mark, boot to safe state, reconnect after a drop, command to report, and the crate tag's battery life; each with a limit, how it's measured and the last value.
- `RELEASE.md`: tag, build, check, sign (in your own terminal), notes, bill of materials, staged rollout, record.
- `releases/v1.0.0/`: notes, bill of materials, image hash, budget results and rollout record (never the key).

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Every toolchain and dependency version is pinned and committed.
- A budget changes only by a recorded decision, never to make CI pass.
- Signing stays in your own terminal; the key never enters CI, the repo or a chat.
- A release goes out only through the staged rollout and its halt rules.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 29. Copy step 28 into `step-29-ready-for-production/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-29`.

```text
This is step 29 of the Physical AI Workers bootcamp. Read AGENTS.md and step-29-ready-for-production/README.md first. Then copy step-28-a-fleet-you-can-watch/ into step-29-ready-for-production/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-28 to pai-step-29; set compatibilityDate to today's date in UTC. Start step-29-ready-for-production/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which budgets matter most for Sunrise, and what are their limits?** Choose the budgets you'll hold (at least five) and set each limit from what you measured, with a margin, and why it matters to the store. The sharp question for Claude: which budget, if broken slowly over ten releases, would hurt Sunrise first, and would your CI catch it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 29 in the Decisions table of step-29-ready-for-production/NOTES.md. The question is: Which budgets matter most for Sunrise, and what are their limits? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Pin everything.

```text
Pin the toolchain: rust-toolchain.toml for the ESP Rust channel and the host's stable Rust, the ESP-IDF version in the board's config, Cargo.lock and the npm lockfiles, all committed. Set ESP-IDF to install once in a shared global folder rather than inside each step, and tell me how much disk that saves. Then show me how a classmate would rebuild my firmware on a clean machine, step by step.
```

**4.** Make the build repeatable.

```text
Add a CI job that builds the firmware twice in clean jobs and compares the image hashes. Turn on ESP-IDF's reproducible-build setting and remove anything that puts a time, a path or a random value into the image. Show me the two hashes matching, and explain each change you made.
```

**5.** Measure the budgets.

```text
I've written BUDGETS.md with my budgets and limits from the design call. Write a check for each (flash used from the build's size report, free heap and its low-water mark from health, boot to safe and reconnect times from QEMU and the laptop board, command to report from the twin's audit, and the tag's battery life estimated from its wake pattern), run them in CI and record the last values. Then make one change that breaks a budget and show CI failing.
```

**6.** Write the bill of materials and the notes.

```text
Generate a software bill of materials for the firmware, the gateway and the cloud from the lockfiles, and release notes from the commits since the last tag, grouped by what changed for Sunrise. Show me any dependency that is unmaintained or pre-1.0, and tell me what I'd do if a flaw were found in it.
```

### 🎙️ Defence rehearsal

In pairs, take turns with this milestone's defence in your own words ([SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-project)): show the step's key run, walk one command through all three checks, and say which rail can't live anywhere else and why. Your partner asks one question a grader would ask. Record the real defence at home.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 29: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 29 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] You rehearsed your defence, and your partner asked you a grader's question
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 29 before I commit.
```

## Home work after class 29

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 29: instructions 7 to 10, word for word

**7.** Write the release process and ship v1.0.0.

```text
I've written RELEASE.md: tag, build, check, sign, notes, bill of materials, staged rollout and record. Check it against what my repo really does and list every step that isn't automated or isn't written down. Then walk me through releasing v1.0.0: I tag it in GitHub Desktop, CI builds and checks it, I sign it in my own terminal, and you start the staged rollout on my simulated fleet. Record everything in releases/v1.0.0/ except the key.
```

**8.** Rehearse the defence.

```text
Read my RELEASE.md, BUDGETS.md and releases/v1.0.0/. Tell me the three things a sceptical client or insurer would still worry about, and which of them I can fix and which I can only disclose. Don't change my files. Then ask me five hard questions, one at a time, as an examiner at my final defence: one on a budget, one on rebuilding the image, one on a bad release, one on MHS and one on what I'd do differently for my own domain.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-29-ready-for-production. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-29-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 29.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Record your defence

Record your defence for step 29 ([SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-project)) and put its link in that step's `NOTES.md`.

### 6. Read for the next class

Read the lessons under **Before class** on [class 30](class-30.md)'s page.

### 7. Submit milestone 7: Production firmware

Submit last, once everything above is committed, tagged and pushed: update the form with your fork's URL and `29` as the last step you completed ([SUBMITTING, section 8](../../SUBMITTING.md#8-submit-your-work)).

---

← [Class 28](class-28.md) · [All classes](README.md) · [Class 30](class-30.md) →
