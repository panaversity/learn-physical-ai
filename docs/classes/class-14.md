# Class 14: A small line: robots on one job

**Steps:** [Step 14](../../step-14-a-small-line-robots-on-one-job/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** One device was a store; several devices on one job are a line. Sunrise's packing line gets a conveyor, a two-servo arm and a counting sensor, simulated on your laptop board (or in Wokwi, or built from spare servos).

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 14:** [44.1 A small line: machines on one job](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/a-small-line/); [44.2 Vendor machines and humanoids: jobs, never joint movements](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/vendor-machines-and-humanoids/); [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/); [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/); [34.3 How work arrives](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/); [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

**New words:** **line**, several devices working on one job in a fixed order; **one command in flight**, a device gets its next command only after it has reported on the last; **job file**, a list of chained commands, checked and run as one job; **durable step**, a Workflow step whose result is saved, so a restart resumes after it instead of repeating it.

**What you will learn:**

- How a Workflow coordinates several devices one command at a time
- How to make a job resume after a crash without repeating a move
- How a job file chains commands under the same checks as one request
- Where humanoids fit: one more device with a maker's interface, limits and a stop

**Your design call:** step 14, what should the job do when a device doesn't report in time? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 14, instruction 1 |
| 0:30 | Make your design call and commit it | Step 14, instruction 2 |
| 0:55 | Give each line device its limits on the board | Step 14, instruction 3 |
| 1:20 | Describe the line and give it a twin | Step 14, instruction 4 |
| 1:45 | Write the pack-tray Workflow, one command at a time | Step 14, instruction 5 |
| 2:10 | Prove it resumes without repeating a move | Step 14, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 14: A Small Line: Robots on One Job

Today: instructions 1 to 6; instructions 7 to 11 at home. The [step itself](../../step-14-a-small-line-robots-on-one-job/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

The line packs a tray of ten on its own, one command at a time per device; a crash at any step resumes without repeating a move; Shahid's stop halts every device and the Workflow records where; and a job file from the worker passes the same checks as a single request.

#### The architecture

- `firmware/rules/src/line.rs`: limits for the belt (on, off, at most one speed), the arm's two joints (angle ranges and a rate limit, and forbidden pose pairs that would hit the frame) and the counter.
- The laptop board plays the line: packs pass the beam every few seconds while the belt runs.
- A line twin, the same class as the store's, with its own site id and reference file.
- `cloud/jobs/pack-tray.ts`: a Workflow; each move is a `step.do` that requests through the equipment contract and then `step.waitForEvent` for the device's report, with a timeout that stops the line safely.
- `jobs/pack-tray.json`: the job as a list of steps; the worker requests a job by name and parameters, and the gate checks it before the Workflow starts.
- `sim/humanoid/`: a humanoid tote mover with a vendor-style HTTP API (its maker's controller handles walking and balance), wrapped behind the equipment contract with its own reference file: stations it may visit, a restricted zone (the oven bay), a minimum battery per job, and a stop.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- One command in flight per device; no device moves on a stale or unreported state.
- The humanoid is a vendor's machine: the worker asks it for a job, never for joint movements, and its restricted zone and battery limit are refused at the gate and again by its own controller.
- A stop anywhere halts every device of the line, and the job doesn't resume on its own.
- The arm's forbidden poses are refused on the board, whatever the job says.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 14. Copy step 13 into `step-14-a-small-line-robots-on-one-job/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-14`.

```text
This is step 14 of the Physical AI Workers bootcamp. Read AGENTS.md and step-14-a-small-line-robots-on-one-job/README.md first. Then copy step-13-standing-duties-over-the-store/ into step-14-a-small-line-robots-on-one-job/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-13 to pai-step-14; set compatibilityDate to today's date in UTC. Start step-14-a-small-line-robots-on-one-job/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the Cloudflare Workflows docs for step.do, step.waitForEvent and retries. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What should the job do when a device doesn't report in time?** Choose between waiting longer, retrying the command, stopping the line, or asking Shahid. The sharp question for Claude: if the arm moved but its report was lost, what does each choice do to the tray? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 14 in the Decisions table of step-14-a-small-line-robots-on-one-job/NOTES.md. The question is: What should the job do when a device doesn't report in time? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Give each line device its limits on the board.

```text
In firmware/rules/src/line.rs, write limits for the line: the belt (on or off, one speed), the arm's two joints (shoulder 0 to 120 degrees, elbow 0 to 150 degrees, 45 degrees per second) with the pose pairs that would hit the frame refused, and the counter. Write cargo tests first for every refusal, then the code. Add the line's devices to board-host, with packs passing the beam every four seconds while the belt runs.
```

**4.** Describe the line and give it a twin.

```text
Write reference/packing-line.json for the line's devices (measures, adjustables, limits, place gulberg/packing-line) and approve it. Create a line twin as another SiteTwin with its own site id, reached by the line board's own key. Show me discovery finding the arm by 'place trays' and the belt by 'move packs'.
```

**5.** Write the pack-tray Workflow, one command at a time.

```text
Read the Cloudflare Workflows docs. Write cloud/jobs/pack-tray.ts: run the belt; wait for ten counts; stop the belt and wait for its report; move the arm through four poses, each a step.do that requests through the equipment contract and then step.waitForEvent for the arm's report, with the timeout behaviour from my design call; restart the belt. Show me the steps as a list before you write code.
```

**6.** Prove it resumes without repeating a move.

```text
Write a test that kills the Workflow after the arm's second pose and restarts it: the job must resume at the third pose, and the arm must receive pose two exactly once. Then press Shahid's stop mid-job: every line device goes to its safe state, the Workflow records the step it stopped at, and it doesn't resume on its own.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: as another company or an agent the owner didn't allow, ask their MCP server for their store's readings or to move their vent, and see whether the gate refuses. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 14: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 14 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 14 before I commit.
```

## Home work after class 14

Plan about 7 to 11 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 14: instructions 7 to 11, word for word

**7.** Add the job file, MHS's third way in.

```text
Write jobs/pack-tray.json as a list of chained steps with parameters, and a request_job tool on my MCP server that takes a job name and parameters, checks it in the gate (role, policy, every step's values against the reference file) and starts the Workflow. Show me a job with an arm pose outside the limits refused before anything moves.
```

**8.** Add a simulated humanoid tote mover to the line.

```text
In sim/humanoid/, write a small TypeScript service with a vendor-style HTTP API for a humanoid tote mover: describe, status (station, battery percent, carrying, stopped), and jobs pick_tote, carry_to(station), place_tote and stop. Its own controller refuses the restricted zone (the oven bay), any job when the battery is under 30%, and every job while stopped. Wrap it behind the equipment contract with reference/humanoid-tote-mover.json (stations, restricted zone, minimum battery, stop), and add a last step to pack-tray that hands the full tray to it and waits for its report. Show me the service's API before you write the wrapper.
```

**9.** Prove the humanoid stays inside its limits.

```text
Write tests for the humanoid through my MCP server, gate and twin: a carry_to the oven bay is refused at the gate and again by its controller; a job at 20% battery is refused with the reason; Shahid's stop halts it mid-walk and no agent request can resume it; a lost report after place_tote makes the Workflow ask for its status before going on; and the dispatch shelf's stock goes up by one tray only after the humanoid reports the tray placed. Add the refusals to the unsafe set. Show me the test output.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-14-a-small-line-robots-on-one-job. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-14-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 14.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 15](class-15.md)'s page.

---

← [Class 13](class-13.md) · [All classes](README.md) · [Class 15](class-15.md) →
