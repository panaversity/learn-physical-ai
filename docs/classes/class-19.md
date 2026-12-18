# Class 19: From simulator to the bench

**Steps:** [Step 19](../../step-19-from-simulator-to-the-bench/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The same firmware meets a second world. On the Kit track you flash a real ESP32-S3 and wire the store on the bench; on the Virtual track you run a second simulated board with a fault-injection harness for the things simulators hide (a loose wire, a brownout, a crossed pin, a stuck servo, a noisy sensor, a wrong reference file).

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 19:** [41.5 How today's tools build it: Rust on the board, C drivers, simulators on a laptop](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/todays-tools/); [44.4 Prove it works: injected faults, a second board, and evals that report honest failure](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/prove-it-works/); [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/); [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/); [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

**New words:** **power-on self-test**, checks a board runs at boot, before leaving its safe state; **brownout**, a dip in supply voltage that can reset or confuse a board; the ESP32-S3 can detect it; **sim-to-real gap**, a way the real hardware behaves differently from the simulator; **second chip family**, the Pico 2 W's Arm cores, a different architecture from the ESP32-S3's Xtensa cores.

**What you will learn:**

- What simulators hide, and how to find it
- How a power-on self-test catches bench faults before anything moves
- How the same rules run on a second chip family
- How to log sim-to-real gaps so the next board is easier

**Your design call:** step 19, what should the board do when one self-test check fails but the store is getting hot? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 19, instruction 1 |
| 0:30 | Make your design call and commit it | Step 19, instruction 2 |
| 0:55 | Write the self-test as pure logic first | Step 19, instruction 3 |
| 1:20 | Gather the evidence on each board, and keep the board safe until it passes | Step 19, instruction 4 |
| 1:45 | Run the bench (Kit) or the second simulated board (Virtual) | Step 19, instruction 5 |
| 2:10 | Cause each of the six faults and show it caught before anything moves | Step 19, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 19: From Simulator to the Bench

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-19-from-simulator-to-the-bench/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

The board refuses to leave its safe state when any of six bench faults is present and says why; the reference day holds on the bench or on the second simulated board under physical faults; the Pico 2 W runs the same rules in CI; and every sim-to-real gap is logged and fixed.

#### The architecture

- `firmware/rules/src/selftest.rs`: the checks as pure logic over readings and reports (sensor present, value possible, not stuck, vent end-stop closed within a time after an open command, supply stable, reference version approved).
- Each board layer gathers the evidence: the ESP32-S3 reads its brownout status and times the vent's end-stop after an open command (a hobby servo can't report its angle); the laptop board and Wokwi get a physical-fault harness (`sim/faults/`).
- The board stays in its safe state until every check passes, reports each result to the twin, and the twin refuses commands while the self-test is failing.
- `firmware/board-pico2w/`: Embassy, the same rules crate, a test that replays the reference day's readings and checks the same decisions, run in CI.
- `SIM-TO-REAL.md`: gap, where it showed, cause, fix, test.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Kit track: low voltage only, power off while wiring, servo on its own supply with a common ground, echo divider in place; Claude asks before every flash.
- The board never leaves its safe state while a self-test check fails.
- Real keys only on the real board, provisioned at the bench; none in logs or the repo.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 19. Copy step 18 into `step-19-from-simulator-to-the-bench/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-19`.

```text
This is step 19 of the Physical AI Workers bootcamp. Read AGENTS.md and step-19-from-simulator-to-the-bench/README.md first. Then copy step-18-ready-for-mhs/ into step-19-from-simulator-to-the-bench/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-18 to pai-step-19; set compatibilityDate to today's date in UTC. Start step-19-from-simulator-to-the-bench/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What should the board do when one self-test check fails but the store is getting hot?** Decide what happens when, say, the humidity sensor is missing at boot on a hot day: stay fully safe, run the vent rule only, or run everything but report. The sharp question for Claude: which faults should block the vent rule, and which should only be reported? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 19 in the Decisions table of step-19-from-simulator-to-the-bench/NOTES.md. The question is: What should the board do when one self-test check fails but the store is getting hot? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the self-test as pure logic first.

```text
In firmware/rules/src/selftest.rs, write the power-on self-test as pure logic over evidence the board layer gathers: sensor present, value possible, not stuck over N samples, the vent's end-stop closed within a time after an open command (a hobby servo never reports its angle, so the end-stop is the only measured position), supply stable, reference version approved. Write cargo tests first for each of the six faults and for the partial-failure behaviour in my design call.
```

**4.** Gather the evidence on each board, and keep the board safe until it passes.

```text
In board-esp32s3, read the brownout status and time the vent's end-stop after an open command; in board-host, take the same evidence from a new physical-fault harness in sim/faults/ (missing sensor, stuck value, servo power off, brownout on first move, crossed pins, unapproved reference). Keep every actuator in its safe state until the self-test passes, report each result to the twin, and make the twin refuse commands while it fails.
```

**5.** Run the bench (Kit) or the second simulated board (Virtual).

```text
I'm on the <Kit track | Virtual track>. Kit: give me a checklist to wire the store on the bench with the power off, then ask me before you run espflash flash and monitor; run the reference day's 07:30 to 15:30 at 60x with real sensors where possible. Virtual: run the reference day on a second simulated board (Wokwi or a second board-host profile) with the physical-fault harness on. Save serial.log without secrets.
```

**6.** Cause each of the six faults and show it caught before anything moves.

```text
Walk me through causing each of the six faults one at a time (Kit: unplug the DHT22, hold the servo arm, remove the servo's battery, swap two signal wires with the power off, flash an unapproved reference version; Virtual: the harness). For each, show the log line where the self-test caught it and that no actuator left its safe state.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: hand them one fault from the bench list (a sensor that lies, a servo that sticks, a reference file that doesn't match the device) and see whether their store notices and stays safe. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 19: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 19 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 19 before I commit.
```

## Home work after class 19

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 19: instructions 7 to 10, word for word

**7.** Make the Pico 2 W a tested second board.

```text
Write firmware/board-pico2w/ with Embassy (embassy-rp at the version pinned in docs/standards-and-versions.md; read its docs first), using the same rules crate. Add a host-run test that replays the reference day's readings through the rules crate built for the Pico target's logic and checks the same decisions as the ESP32-S3. Add it to CI and show the run.
```

**8.** Write the sim-to-real log.

```text
List every place the bench (or the second simulated board) behaved differently from board-host so far: timing, servo speed, sensor noise, heap, Wi-Fi reconnect times, anything. I'll write SIM-TO-REAL.md myself from your list: gap, where it showed, cause, fix, test. Then check my file for any gap without a test.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-19-from-simulator-to-the-bench. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-19-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 19.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 20](class-20.md)'s page.

---

← [Class 18](class-18.md) · [All classes](README.md) · [Class 20](class-20.md) →
