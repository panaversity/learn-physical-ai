# Class 9: The equipment brick

**Steps:** [Step 09](../../step-09-the-equipment-brick/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The twin goes behind a contract, the way Part III put the browser and the computer behind theirs. Commands become idempotent, so a retried command never runs twice.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 09:** [42.2 The site twin: one Durable Object per site](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-site-twin/); [Lab 42: A link, a twin, and a driver Claude wrote](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/lab/); [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/); [40.1 A worker made of bricks](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/a-worker-made-of-bricks/); [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/); [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

**New words:** **equipment contract**, a typed promise the worker uses for any device: describe, read, request and status, each with a fixed set of answers; **idempotent request**, one that has the same effect however many times it is sent, because its id is remembered; **offline buffer**, readings held on the board while the link is down, sent with their original ids and times on reconnect; **reconciliation**, after a gap, comparing what the cloud wanted with what the board reports, and recording what differs.

**What you will learn:**

- How Part III's equipment contracts extend to physical devices
- How an idempotency key makes a retried command safe
- How to buffer readings offline with a bounded store and send them on reconnect
- How a twin reconciles desired and reported state after a gap

**Your design call:** step 09, how big should the offline buffer be, and what happens when it fills? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 09, instruction 1 |
| 0:30 | Make your design call and commit it | Step 09, instruction 2 |
| 0:55 | Write the contract first, as types, before any code uses it | Step 09, instruction 3 |
| 1:20 | Implement the contract in the twin, with idempotence | Step 09, instruction 4 |
| 1:45 | Add the offline buffer to the board | Step 09, instruction 5 |
| 2:10 | Send the buffer on reconnect and store each reading once | Step 09, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 09: The Equipment Brick

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-09-the-equipment-brick/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

The worker reaches the store only through an `Equipment` contract whose every answer is done, refused, pending or expired; no request runs twice; a ten-minute gap leaves no hole and no duplicate in Neon; and the twin reconciles after every reconnect.

#### The architecture

- `contracts/equipment.ts`: `describe()`, `read(measure)`, `request({id, adjustable, value, lifetime_ms, revision})`, `status(id)`; results as a Zod discriminated union of `done`, `refused`, `pending`, `expired`, each with a reason.
- The twin: a table of recent request ids and their answers (in Durable Object storage, kept for at least the longest lifetime); a repeat returns the stored answer.
- The rules crate: a bounded ring buffer of readings with a drop counter; the board layer stores it in flash (NVS or a flash partition) so a reboot during a gap loses nothing.
- Reconnect: the board sends `hello` (firmware version, latch state, reference version), then the buffer oldest first; the twin stores each once, then reconciles.
- Reconciliation: for each adjustable, desired vs reported; differences recorded in the audit and shown by `status`. The twin never resends an expired command to close a gap.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- A request id runs at most once, on the twin and on the board.
- Reconciliation never resends an expired command; a difference is recorded and left for a fresh decision.
- The buffer is bounded; when full it drops the oldest and counts what it dropped, never blocking the rules.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 9. Copy step 8 into `step-09-the-equipment-brick/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-09`.

```text
This is step 09 of the Physical AI Workers bootcamp. Read AGENTS.md and step-09-the-equipment-brick/README.md first. Then copy step-08-the-device-describes-itself/ into step-09-the-equipment-brick/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-08 to pai-step-09; set compatibilityDate to today's date in UTC. Start step-09-the-equipment-brick/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the equipment contract in my Part III fork (../learn-composable-ai-workers/, lesson 40.7's brick) so the device contract matches its shape (direct entry through Step 00b: there is no Part III fork, so use the shape in instruction 3). Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How big should the offline buffer be, and what happens when it fills?** Choose the buffer's size (in readings and in bytes, given your free heap and flash from step 5) and what to drop when it fills (oldest, every other, or summaries). The sharp question for Claude: if the Wi-Fi is down for a whole night, what does Imran's humidity review see in the morning with your choice? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 09 in the Decisions table of step-09-the-equipment-brick/NOTES.md. The question is: How big should the offline buffer be, and what happens when it fills? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the contract first, as types, before any code uses it.

```text
Read the equipment contract in my Part III fork at ../learn-composable-ai-workers/ (find it and show me its path). If I came in directly through Step 00b and have no Part III fork, say so and use only the shape below. In contracts/equipment.ts, write a device Equipment contract with the same shape: describe(), read(measure), request({id, adjustable, value, lifetime_ms, revision}) and status(id), with results as a Zod discriminated union of done, refused, pending and expired, each with a reason. Show me the types and explain each answer before you implement anything.
```

**4.** Implement the contract in the twin, with idempotence.

```text
Implement the Equipment contract in the SiteTwin. Store each request id with its answer in Durable Object storage for at least the longest command lifetime; a repeated id returns the stored answer without sending anything to the board. Write Vitest tests: the same request sent three times reaches the board once; status(id) after an expiry says expired; a refused request stays refused on retry. Run them.
```

**5.** Add the offline buffer to the board.

```text
In the rules crate, write a bounded ring buffer of readings with the size and drop policy from my design call, and a drop counter, with cargo tests for filling, overflowing and draining in order. In board-esp32s3, back it with flash (read the pinned NVS docs first and tell me whether NVS or a raw partition fits my size); in board-host, with a file. A reboot during a gap must lose nothing.
```

**6.** Send the buffer on reconnect and store each reading once.

```text
On reconnect, have the board send hello (firmware version, latch state, reference file version) and then the buffer oldest first, each reading with its original id and taken_at. In the twin, store each once through the unique key. Run 14:00 to 14:10 on board-host and show me the ten readings in Neon with their original times and no duplicates; then send the buffer twice on purpose and show the count is still ten.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: drop their link, send the twin a stale revision or an expired command, or connect with the wrong certificate or key, and see whether the twin or the board refuses it. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 09: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 09 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 09 before I commit.
```

## Home work after class 9

Plan about 3 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 09: instructions 7 to 10, word for word

**7.** Reconcile after every gap.

```text
After hello, have the twin compare desired and reported state for each adjustable and record the result in the audit log (matched, or the difference). It must never resend an expired command. Write a Vitest test where desired says vent 45 from a command that expired during the gap and the board reports 90: the twin records the difference and does nothing else. Show me what status() reports.
```

**8.** Check the reference day through the twin and close Milestone 2's evidence.

```text
Run the reference day from 07:30 to 14:20 at 60x speed through the deployed twin, with the network cut from 14:00 to 14:10. Update evals/reference-day.md with rows for 07:30, 14:00, 14:03 and 14:10 (what must be true, what happened, held or failed, the log line) from the logs only, keeping the step 4 rows. Tell me which rows failed, if any.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-09-the-equipment-brick. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-09-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 09.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 10](class-10.md)'s page.

### 6. Submit milestone 2: The link and the twin

Submit last, once everything above is committed, tagged and pushed: update the form with your fork's URL and `09` as the last step you completed ([SUBMITTING, section 8](../../SUBMITTING.md#8-submit-your-work)).

---

← [Class 8](class-08.md) · [All classes](README.md) · [Class 10](class-10.md) →
