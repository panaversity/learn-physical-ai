# Class 24: When the connection is weak

**Steps:** [Step 24](../../step-24-when-the-connection-is-weak/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The bakery's internet drops for two hours, from 16:00 to 18:00. The site must keep running safely, keep every reading, and come back without running anything stale or storing anything twice.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 24:** [45.2 Store and forward: a site that survives a weak connection](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/store-and-forward/); [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/); [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/); [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/); [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/).

**New words:** **store and forward**, keep each message locally until the other side confirms it, then send it once; **site rule**, a rule the twin gives the gateway in advance to run alone, inside every device's limits; **reconcile**, bring the twin and the site back into agreement after a gap, by evidence, not by guesswork; **time warp**, running a long scenario at speed with a fake clock, so a two-hour outage tests in minutes.

**What you will learn:**

- How to store and forward readings with ids so none is lost or doubled
- Which rules a gateway may run alone, and where they come from
- How to reconcile the twin and the site after a long gap
- How to test a two-hour outage in minutes

**Your design call:** step 24, which rules may the site run alone, and for how long? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md), your own terminal for keys and long-running jobs (QEMU, the serial monitor) and the Raspberry Pi Zero 2 W, or your laptop on the Virtual track.

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 24, instruction 1 |
| 0:30 | Make your design call and commit it | Step 24, instruction 2 |
| 0:55 | Build the buffer | Step 24, instruction 3 |
| 1:20 | Send site rules from the twin | Step 24, instruction 4 |
| 1:45 | Reconcile after the gap | Step 24, instruction 5 |
| 2:10 | Play the two-hour outage | Step 24, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 24: When the Connection Is Weak

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-24-when-the-connection-is-weak/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

A two-hour outage in which the site stays safe on rules agreed in advance, no reading is lost or stored twice, no command runs late, and the twin, the books and the audit afterwards match what really happened.

#### The architecture

- `gateway/src/buffer/`: SQLite with `node:sqlite`; each reading stored with its id and sent in order when the link is up; deleted only when the twin confirms the id; a size limit with the oldest low-value readings summarised first, never safety events.
- `gateway/src/site-rules/`: rules in data, sent by the twin as a revisioned set; checked against each device's limits; the gateway refuses a rule outside them.
- The twin: a reconcile handler that takes buffered readings (stored once by id), the gateway's local actions and the devices' reported state, and records the gap in the audit.
- `sim/outage.ts`: a fake clock that plays 16:00 to 18:00 in minutes, with the router reboot, a power cut at the gateway at 16:40 and a cold-room door left open at 17:05.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Commands are never queued for later; anything that expires during the gap is gone.
- Site rules come only from the twin, inside every device's limits; the gateway never invents one.
- Safety events are never dropped from the buffer to make room.
- Nothing the site did alone is hidden: every local action is reported and audited.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 24. Copy step 23 into `step-24-when-the-connection-is-weak/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-24`.

```text
This is step 24 of the Physical AI Workers bootcamp. Read AGENTS.md and step-24-when-the-connection-is-weak/README.md first. Then copy step-23-devices-that-cant-use-wifi/ into step-24-when-the-connection-is-weak/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-23 to pai-step-24; set compatibilityDate to today's date in UTC. Start step-24-when-the-connection-is-weak/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which rules may the site run alone, and for how long?** Choose the site rules the gateway may run without the twin (and which stay on each board), and how long the site may run alone before it puts every device into its safe state. The sharp question for Claude: which of your site rules could do harm if the gap lasts ten hours instead of two? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 24 in the Decisions table of step-24-when-the-connection-is-weak/NOTES.md. The question is: Which rules may the site run alone, and for how long? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Build the buffer.

```text
Write gateway/src/buffer/ with SQLite through node:sqlite: store each reading with its id before acknowledging it to the device, send in order when the link is up, delete only when the twin confirms the id, and survive a restart. Add a size limit that summarises the oldest low-value readings first and never drops a safety event. Write tests for a restart mid-send, a confirmation lost on the way and a full buffer, and run them.
```

**4.** Send site rules from the twin.

```text
Add site rules to the twin as a revisioned set of rules in data (start with: the cold-room door open more than five minutes sounds the buzzer), changed only through the gate with the owner's approval, and sent to the gateway. In the gateway, check each rule against the devices' limits and refuse any rule outside them. Write tests, including a rule that would hold the cold room above its limit, and run them.
```

**5.** Reconcile after the gap.

```text
Write the twin's reconcile handler: it takes the buffered readings (stored once by id), the gateway's local actions with their times, and each device's reported state; updates the twin's state; records the gap and every local action in the audit; and wakes the worker once with a summary. Commands that expired during the gap must not run. Write tests for each and run them.
```

**6.** Play the two-hour outage.

```text
Write sim/outage.ts with a fake clock that plays 16:00 to 18:00 in a few minutes: the link drops at 16:00, the gateway loses power at 16:40 and restarts at 16:45, a cold-room door is left open at 17:05, and the link returns at 18:00. Run it with the whole reference day and show me: every reading stored once, the buzzer at 17:10, no command run late, and the audit of the gap.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: connect to their broker without a password, publish on another device's topic, or replay an old message after their link comes back, and see whether the gateway refuses it. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 24: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 24 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 24 before I commit.
```

## Home work after class 24

Plan about 3 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 24: instructions 7 to 10, word for word

**7.** Check the books after the gap.

```text
After the outage run, compare the records for Imran (stock at risk, spoilage, the crates) with what the simulation really did. Show me any reading missing, doubled or out of order, and any record the worker wrote before reconciliation finished. Then run my eval cases for the outage on two models.
```

**8. Go further (optional, not graded).** Push it further.

```text
Run the outage again for ten hours instead of two. Show me what my site rules did, whether the buffer's limit was reached and what it summarised, and whether every device went to its safe state when my time limit from the design call passed. Tell me which result should change my design call, and don't change it for me.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-24-when-the-connection-is-weak. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-24-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 24.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 25](class-25.md)'s page.

---

← [Class 23](class-23.md) · [All classes](README.md) · [Class 25](class-25.md) →
