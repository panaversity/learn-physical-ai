# Class 15: Edge intelligence and failure

**Steps:** [Step 15](../../step-15-edge-intelligence-and-failure/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The worker learns to set the store's local rules instead of steering it, and the store learns to fail well. The worker can change a threshold or a schedule on the board, inside the device's own limits, through the gate and with approval where the policy says.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 15:** [41.4 Safe with no network and no AI](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/safe-with-no-network/); [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/); [44.4 Prove it works: injected faults, a second board, and evals that report honest failure](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/prove-it-works/); [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/); [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/); [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

**New words:** **local rule**, a setting the board runs on its own, such as the temperature at which the vent opens, changed only inside the device's limits; **steering versus setting**, sending moves one by one, versus changing the rules the board follows by itself; **fault injection**, causing a failure on purpose in a test to see how the system behaves; **recovery by cause**, fixing the specific thing that failed, rather than restarting everything.

**What you will learn:**

- Why setting rules beats steering for a physical worker
- How to change a device's local rules safely, inside its limits
- How to inject faults one by one and name each failure by cause
- How to recover by cause without repeating actions

**Your design call:** step 15, which settings may the worker change on its own, and which need Nadia? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 15, instruction 1 |
| 0:30 | Make your design call and commit it | Step 15, instruction 2 |
| 0:55 | Make the local rules adjustable within bounds | Step 15, instruction 3 |
| 1:20 | Change local rules through the gate | Step 15, instruction 4 |
| 1:45 | Build the fault harness | Step 15, instruction 5 |
| 2:10 | Replay the reference day under each fault | Step 15, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 15: Edge Intelligence and Failure

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-15-edge-intelligence-and-failure/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

The worker tunes the store by changing local rules within limits, never by steering; the board keeps its rules through any outage; and the reference day holds under every fault in your harness, with each failure you found named by cause and fixed.

#### The architecture

- `firmware/rules/src/local_rules.rs`: the adjustable rules with bounds from the reference file (open threshold 30.0 to 36.0 °C, never above the 37.0 °C close limit's margin; reading interval 15 to 120 s; buzzer quiet hours), a version, stored in flash.
- `set_local_rule` is a request through the gate and the twin; the board refuses out-of-bounds values and acknowledges the new version; the twin records it.
- `tests/faults/`: a harness that can drop the link for N minutes, flap it, evict the twin, delay or duplicate or reorder messages, stick a sensor, fill the buffer, kill the Workflow, and make the model port return errors or time out.
- `evals/faults.md`: for each fault, the rows that held, the ones that failed, the cause, and the fix.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Local rules can only narrow the device's behaviour within its limits; the 37.0 °C close limit and the stop are never adjustable.
- When the model is down, the worker does nothing physical; the board's rules keep the store safe.
- No fault in the harness may make an expired, stale or repeated command run.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 15. Copy step 14 into `step-15-edge-intelligence-and-failure/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-15`.

```text
This is step 15 of the Physical AI Workers bootcamp. Read AGENTS.md and step-15-edge-intelligence-and-failure/README.md first. Then copy step-14-a-small-line-robots-on-one-job/ into step-15-edge-intelligence-and-failure/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-14 to pai-step-15; set compatibilityDate to today's date in UTC. Start step-15-edge-intelligence-and-failure/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which settings may the worker change on its own, and which need Nadia?** Decide, for each local rule (the open threshold, the reading interval, buzzer quiet hours), whether the worker may change it alone, needs Nadia's approval, or may never change it. The sharp question for Claude: what is the worst thing the worker could do to the store using only the changes you allow it alone? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 15 in the Decisions table of step-15-edge-intelligence-and-failure/NOTES.md. The question is: Which settings may the worker change on its own, and which need Nadia? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Make the local rules adjustable within bounds.

```text
In firmware/rules/src/local_rules.rs, make the open threshold (30.0 to 36.0 °C), the reading interval (15 to 120 s) and buzzer quiet hours adjustable, with a version, stored in flash, and refused outside the bounds. Add them to reference/flour-store.json as adjustables with those bounds. Write cargo tests for every bound and for a reboot keeping the new version.
```

**4.** Change local rules through the gate.

```text
Add set_local_rule as a device request through the gate and the twin, with the approval rules from my design call in Nadia's policy. The board acknowledges the new version and the twin records it. Write Vitest tests: an in-bounds change by the worker, one needing Nadia's approval, an out-of-bounds change refused at the gate and again on the board, and any attempt to change the close limit or the stop refused.
```

**5.** Build the fault harness.

```text
Create tests/faults/ with a harness that can: drop the link for N minutes, flap it every 30 s, evict the twin, delay, duplicate or reorder messages, stick a sensor at its last value, fill the offline buffer, kill the Workflow mid-job, and make the model port fail or time out. Each fault is a named function I can combine. Show me the list and how each is injected on board-host and in the cloud tests before you write it.
```

**6.** Replay the reference day under each fault.

```text
Run the whole reference day once per fault in the harness, and once with three faults combined (flapping link, a stuck humidity sensor and a model outage from 13:00 to 14:00). For each run, record which reference-day rows held and which failed. Show me the table.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: as another company or an agent the owner didn't allow, ask their MCP server for their store's readings or to move their vent, and see whether the gate refuses. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 15: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 15 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 15 before I commit.
```

## Home work after class 15

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 15: instructions 7 to 10, word for word

**7.** Name each failure by cause and fix it.

```text
For every failed row, tell me the cause in one sentence (not the symptom), the smallest fix, and which layer it belongs in. Make the fixes one at a time, rerunning only the failed fault after each. Write evals/faults.md with fault, rows held, rows failed, cause, fix, and the rerun result.
```

**8.** Show the model outage is safe.

```text
Run 12:00 to 15:30 with the model port returning errors the whole time. Show me that nothing physical was requested, the board's vent rule and the stop still worked, the 13:15 reorder waited (no duplicate when the model came back), and the worker told Nadia it had been unable to act. Add the rows to evals/reference-day.md.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-15-edge-intelligence-and-failure. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-15-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 15.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 16](class-16.md)'s page.

---

← [Class 14](class-14.md) · [All classes](README.md) · [Class 16](class-16.md) →
