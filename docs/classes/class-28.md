# Class 28: A fleet you can watch

**Steps:** [Step 28](../../step-28-a-fleet-you-can-watch/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** One board you can watch on a serial log. Twenty boards across three sites you can't.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 28:** [45.4 Locked-down boards and a fleet you can watch](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/locked-down-boards-and-a-fleet/); [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/); [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/); [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/); [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/).

**New words:** **heartbeat**, a small health message a board sends on a schedule, so silence itself is a signal; **core dump**, a copy of the board's memory at the moment it crashed, saved to flash and read later; **reset reason**, why the board last restarted: power on, watchdog, crash, brownout or an update; **staged rollout**, updating a few boards, checking them, then more, so a bad image stops early; **halt rule**, a limit (crashes, rollbacks, silence) that stops a rollout on its own.

**What you will learn:**

- What health a board should send, and how often
- How to capture, send and read a crash report from a board
- How to run a staged rollout that stops itself
- How to show a fleet's state to an owner and to the worker

**Your design call:** step 28, what stops a rollout, and how long must a stage be healthy before the next? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md), your own terminal for keys and long-running jobs (QEMU, the serial monitor) and the Raspberry Pi Zero 2 W, or your laptop on the Virtual track.

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 28, instruction 1 |
| 0:30 | Make your design call and commit it | Step 28, instruction 2 |
| 0:55 | Send health from every board | Step 28, instruction 3 |
| 1:20 | Capture and send crash reports | Step 28, instruction 4 |
| 1:45 | Watch for silence | Step 28, instruction 5 |
| 2:10 | Show the fleet | Step 28, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 28: A Fleet You Can Watch

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-28-a-fleet-you-can-watch/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Every board's health and last crash visible in one place; a missing board noticed within minutes; and a rollout that reaches one board, then a tenth, then all, and halts on its own when a stage goes bad, staying halted until a person resumes it.

#### The architecture

- Board: a health module that sends version, uptime, free heap and its low-water mark, reset reason, signal strength, rollbacks and the last command id, every five minutes and after each boot; a core-dump partition and an upload of the last dump, once, on boot.
- `contracts/health.ts`: the health schema in Zod, shared by the twin and the simulated fleet.
- The twin: the latest health per board, a finding for a heartbeat missed twice, and a daily summary per site.
- The MCP server: a `fleet_status` tool (by company, read-only) and a fleet view App.
- `cloud/src/rollout/`: a Workflow with stages, wait times and halt rules; resume goes through the gate.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- A rollout halts on its own and stays halted; only a person resumes it, through the gate.
- Health and crash reports carry no secrets: no keys, passwords or command contents.
- Fleet views are per company; Crescent never sees Sunrise's boards.
- A health message is untrusted input, checked by the schema.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 28. Copy step 27 into `step-28-a-fleet-you-can-watch/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-28`.

```text
This is step 28 of the Physical AI Workers bootcamp. Read AGENTS.md and step-28-a-fleet-you-can-watch/README.md first. Then copy step-27-locked-down-boards/ into step-28-a-fleet-you-can-watch/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-27 to pai-step-28; set compatibilityDate to today's date in UTC. Start step-28-a-fleet-you-can-watch/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What stops a rollout, and how long must a stage be healthy before the next?** Set the halt rules (crash count, rollbacks, missed heartbeats, free-memory floor) and the wait at each stage. The sharp question for Claude: which slow failure would get past your wait times and reach every board? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 28 in the Decisions table of step-28-a-fleet-you-can-watch/NOTES.md. The question is: What stops a rollout, and how long must a stage be healthy before the next? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Send health from every board.

```text
Write the board's health module: version, uptime, free heap and its low-water mark, reset reason, signal strength, rollbacks and the last command id, every five minutes and after each boot, in the schema in contracts/health.ts. Add it to the laptop board and QEMU. Show me a health message and check it carries no secret.
```

**4.** Capture and send crash reports.

```text
Add a core-dump partition and turn on ESP-IDF's core dump to flash. On boot, if there's a dump, send it to the twin once and clear it. Plant a crash in QEMU (a deliberate panic behind a test command that only the bench tool can send), then show me the dump decoded with the right tool, pointing at the line that crashed.
```

**5.** Watch for silence.

```text
In the twin, keep the latest health per board and raise a finding when a board misses two heartbeats, once, not every five minutes. Add a daily summary per site for Nadia. Write tests and run them with a board that stops sending.
```

**6.** Show the fleet.

```text
Add a read-only fleet_status tool and a fleet view MCP App: every board for the caller's company with its site, version, health, last crash and any finding. Test that a Crescent user sees none of Sunrise's boards. Show it in Claude and in ChatGPT.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: give their board an unsigned image or one that fails its self-test, or read their emulated flash for a key, and see whether the board refuses or rolls back. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 28: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 28 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 28 before I commit.
```

## Home work after class 28

Plan about 3 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 28: instructions 7 to 10, word for word

**7.** Build the staged rollout.

```text
Write cloud/src/rollout/ as a Workflow: one board, wait; a tenth of the fleet, wait; then the rest. Before each stage it checks my halt rules from the design call; if any is broken, it halts, records why, tells the owner, and stays halted until a person resumes it through the gate. Write tests for each halt rule and run them.
```

**8.** Roll a bad build across a simulated fleet.

```text
Start a simulated fleet of twenty boards on my laptop across three sites. Roll out a good build, then a bad build that crashes every few minutes on one board model only. Show me the rollout halting, how many boards got the bad build, the crash reports, and the rollbacks. Then try to resume as a viewer and as the owner, and show me what happens.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-28-a-fleet-you-can-watch. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-28-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 28.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 29](class-29.md)'s page.

---

← [Class 27](class-27.md) · [All classes](README.md) · [Class 29](class-29.md) →
