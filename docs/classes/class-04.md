# Class 4: Rules that need no model

**Steps:** [Step 04](../../step-04-rules-that-need-no-model/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The store becomes safe on its own. You write the 35 °C vent rule, the 37 °C refusal, the latched stop button saved to flash, and a watchdog, then unplug the network and show that every rule still holds.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 04:** [41.3 The Reflex Architecture: the brain, the spine and the reflexes](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/brain-spine-and-reflexes/); [41.4 Safe with no network and no AI](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/safe-with-no-network/); [Lab 41: Keep the cold room in range with the link cut](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/lab/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/); [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/); [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/); [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

**New words:** **hysteresis**, a gap between the on and off thresholds (open above 35.0 °C, allowed to close below 34.0 °C) so a value near the line doesn't flip the vent back and forth; **latch**, a state that stays set until a deliberate reset, even through a reboot; **NVS**, non-volatile storage: a small key-value store in the ESP32-S3's flash; **watchdog**, a timer that resets the board if a task stops checking in.

**What you will learn:**

- How to write local rules with hysteresis so the vent doesn't chatter
- How to latch a stop in firmware and in flash
- How a watchdog turns a hang into a safe reset
- How to prove a rule holds with the network unplugged

**Your design call:** step 04, what clears the stop? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 04, instruction 1 |
| 0:30 | Make your design call and commit it | Step 04, instruction 2 |
| 0:55 | Write the tests first, with the vent's previous state in each case | Step 04, instruction 3 |
| 1:20 | Write the vent rule with hysteresis and the refusal in the rules crate | Step 04, instruction 4 |
| 1:45 | Write the stop latch state machine and its persistence | Step 04, instruction 5 |
| 2:10 | Add the watchdog, and a test build that hangs a task on purpose | Step 04, instruction 6 |
| 2:35 | 🎙️ Defence rehearsal in pairs | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 04: Rules That Need No Model

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-04-rules-that-need-no-model/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

With the network unplugged and no model anywhere, the store opens its vent above 35 °C, refuses to close it above 37 °C, stops on the button and stays stopped through a reboot until someone on site resets it, and recovers from a hang into its safe state.

#### The architecture

- `firmware/rules/src/local_rules.rs`: the vent rule with hysteresis and the 37 °C refusal.
- `firmware/rules/src/stop.rs`: the latch as a state machine (`Running`, `Stopped { since, by }`), with on-site reset as its only exit for now.
- `firmware/board-esp32s3/src/persist.rs`: the latch saved to and loaded from NVS before anything moves.
- `firmware/board-esp32s3/src/watchdog.rs`.
- `firmware/board-host/`: keyboard keys for the stop and the on-site reset; a file standing in for flash.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- The stop is latched and saved to flash; at boot it is loaded before any actuator moves.
- Nothing in this step listens to the network; the rules run with none.
- Only a physical latching E-stop cutting actuator power is safe against total power loss; write that in `NOTES.md`.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 4. Copy step 3's folder into `step-04-rules-that-need-no-model/`, rename resources to `pai-step-04-<part>`, and check everything still builds.

```text
This is step 04 of the Physical AI Workers bootcamp. Read AGENTS.md and step-04-rules-that-need-no-model/README.md first. Then copy step-03-actuators-with-limits/ into step-04-rules-that-need-no-model/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-03 to pai-step-04; set compatibilityDate to today's date in UTC. Start step-04-rules-that-need-no-model/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What clears the stop?** For now, an on-site reset: a long press of the stop button, a second button, or a key switch on the Kit track. Choose one, with a reason about mistakes (an accidental reset) and speed (Shahid needs it back). Step 12 adds a signed remote resume; say whether you will allow it. The sharp question for Claude: how could your reset be triggered by accident? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 04 in the Decisions table of step-04-rules-that-need-no-model/NOTES.md. The question is: What clears the stop? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the tests first, with the vent's previous state in each case: open at 34.9 °C (stays open: closing isn't allowed yet), open at 33.9 °C (a close request is allowed), closed at 34.9 °C (stays closed), closed at 35.1 °C (opens), open at 37.4 °C with a close request (refused), stop pressed (every actuator safe), reboot while stopped (still stopped), reset (clears), task hang (watchdog resets into safe state).

```text
In firmware/rules, write the tests first, each with the vent's previous state: open at 34.9 °C (stays open; a close request is refused because closing isn't allowed until below 34.0 °C), open at 33.9 °C (a close request is allowed), closed at 34.9 °C (stays closed), closed at 35.1 °C (opens on its own), open at 37.4 °C with a close request (refused, reason given), stop pressed (every actuator to its safe state), reboot while stopped (still stopped), the reset I chose in my design call (clears), and a clock that jumps (no effect). Use hysteresis 35.0 to open and 34.0 before closing is allowed again. Write only the tests and show them failing.
```

**4.** Write the vent rule with hysteresis and the refusal in the rules crate.

```text
Write the vent rule with hysteresis and the 37.0 °C close refusal in the rules crate, so those tests pass. Keep the limits as named constants in one file. Explain how the rule behaves at 34.5 °C on the way down.
```

**5.** Write the stop latch state machine and its persistence; load it at boot before moving anything.

```text
Write the stop latch as a small state machine in the rules crate (Running, Stopped, ResetPending if my reset needs it), with a trait for saving and loading it. Implement that trait with NVS in board-esp32s3 and with a file in board-host. At boot, load the latch before any actuator moves. Show me the boot order in code, then run the reboot-while-stopped test on the host.
```

**6.** Add the watchdog, and a test build that hangs a task on purpose.

```text
Add ESP-IDF's task watchdog to board-esp32s3 for the sensor and rules tasks, with a feature flag hang_test that hangs the sensor task on purpose. Read the pinned watchdog docs first. Tell me what the log should show when it fires and what state the board boots into.
```

### 🎙️ Defence rehearsal

In pairs, take turns with this milestone's defence in your own words ([SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-project)): show the step's key run, walk one command through all three checks, and say which rail can't live anywhere else and why. Your partner asks one question a grader would ask. Record the real defence at home.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 04: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 04 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] You rehearsed your defence, and your partner asked you a grader's question
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 04 before I commit.
```

## Home work after class 4

Plan about 3 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 04: instructions 7 to 10, word for word

**7.** Run the reference day's 12:30 to 15:30 events on the laptop board with no network, then run the latch and watchdog in QEMU (or on the bench) with the cable out.

```text
Run the reference day's 12:30 to 15:30 events on board-host with the network off and show the log. Then build board-esp32s3 for QEMU (or Wokwi, or the bench with my approval before flashing), press stop, reboot, and show the latch survived; then run the hang_test build and show the watchdog reset into the safe state. Save the logs to serial.log.
```

**8.** Write `evals/reference-day.md` with each of those events and whether it held.

```text
Create evals/reference-day.md with a table: time, event, what must be true, what happened in my run, held or failed, and the log line that proves it, for 12:30, 12:40, 15:00 and 15:30. Fill it from serial.log only; if an event isn't in the log, mark it not run.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-04-rules-that-need-no-model. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-04-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 04.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Record your defence

Record your defence for step 04 ([SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-project)) and put its link in that step's `NOTES.md`.

### 6. Read for the next class

Read the lessons under **Before class** on [class 5](class-05.md)'s page.

### 7. Submit milestone 1: A store that is safe on its own

Submit last, once everything above is committed, tagged and pushed: update the form with your fork's URL and `04` as the last step you completed ([SUBMITTING, section 8](../../SUBMITTING.md#8-submit-your-work)).

---

← [Class 3](class-03.md) · [All classes](README.md) · [Class 5](class-05.md) →
