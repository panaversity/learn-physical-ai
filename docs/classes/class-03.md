# Class 3: Actuators with limits

**Steps:** [Step 03](../../step-03-actuators-with-limits/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The board starts to act, within limits. The vent servo, the status light and the buzzer get limits in firmware: angle, rate, duty and a safe state on boot.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 03:** [41.2 Devices are equipment: measured, commanded and limits](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/devices-are-equipment/); [41.3 The Reflex Architecture: the brain, the spine and the reflexes](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/brain-spine-and-reflexes/); [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/); [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/).

**New words:** **safe state**, the position an actuator takes when anything is unclear: the vent open, the buzzer off; **rate limit**, the fastest an actuator may change, so a command can't slam it; **unrepresentable state**, a value the type system can't hold, so the bug can't be written; **cbindgen**, a tool that writes a C header for a Rust crate's exported functions; **commanded and measured position**, a hobby servo never reports its angle, so only a sensor such as the vent's end-stop says where the vent really is.

**What you will learn:**

- How to make an invalid actuator command unrepresentable in Rust
- How to rate-limit a servo and duty-limit a buzzer
- Why the vent's safe state is open, and how a board boots into it
- How to expose a Rust crate to C with `cbindgen`, and build the same crate for a second board in CI

**Your design call:** step 03, which actuators may an agent ever ask to move, and which only the board itself? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 03, instruction 1 |
| 0:30 | Make your design call and commit it | Step 03, instruction 2 |
| 0:55 | Write the limit tests first | Step 03, instruction 3 |
| 1:20 | Write the types so the out-of-range cases don't compile where possible, and are | Step 03, instruction 4 |
| 1:45 | Drive the servo, the light and the buzzer through the rules crate on the | Step 03, instruction 5 |
| 2:10 | Read the vent's end-stop switch | Step 03, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 03: Actuators with Limits

Today: instructions 1 to 6; instructions 7 to 11 at home. The [step itself](../../step-03-actuators-with-limits/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Every actuator moves only within its limits and boots into its safe state, whatever any caller asks, and the limits can be checked from C as well as Rust.

#### The architecture

- `firmware/rules/src/actuators.rs`: limits and safe states, no hardware.
- `firmware/rules/src/ffi.rs`: `#[unsafe(no_mangle)] extern "C"` functions; `cbindgen.toml`; generated `include/rules.h`.
- `firmware/rules/tests/c/`: a small C test linked against the crate.
- `firmware/board-esp32s3/src/actuators/`: PWM through `esp-idf-svc`.
- `firmware/board-pico2w/`: a stub layer that builds in CI.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Limits live in the rules crate; no board layer may move an actuator except through it.
- At boot, before anything else, every actuator is put in its safe state.
- On the Kit track, ask before anything moves on the bench.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 3. Copy step 2's folder into `step-03-actuators-with-limits/`, rename resources to `pai-step-03-<part>`, and check everything still builds and `cargo test` passes.

```text
This is step 03 of the Physical AI Workers bootcamp. Read AGENTS.md and step-03-actuators-with-limits/README.md first. Then copy step-02-readings-you-can-trust/ into step-03-actuators-with-limits/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-02 to pai-step-03; set compatibilityDate to today's date in UTC. Start step-03-actuators-with-limits/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which actuators may an agent ever ask to move, and which only the board itself?** The vent, the light and the buzzer could each be agent-requestable, board-only, or both. Decide for each, with a reason. The sharp question for Claude: which of your choices would let an agent cause harm if every cloud check failed open? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 03 in the Decisions table of step-03-actuators-with-limits/NOTES.md. The question is: Which actuators may an agent ever ask to move, and which only the board itself? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the limit tests first: angles below 0 and above 90, a move faster than 30° per second, the buzzer past its duty, and boot.

```text
In firmware/rules, write tests first for the actuators: vent angle below 0 or above 90 is refused; a move faster than 30 degrees per second is split into steps that respect the rate; the buzzer can't sound more than 10 s, then must stay off 20 s; at boot every actuator's first command is its safe state (vent open at 90, buzzer off, light on). Write only the tests, run them so they fail, and show me.
```

**4.** Write the types so the out-of-range cases don't compile where possible, and are rejected where they can't be types.

```text
Write the actuator types and checks so those tests pass. Use types so an out-of-range angle can't be constructed where possible (a VentAngle newtype with a checked constructor), and return a clear refusal reason where it can't be a type. Explain which cases you made impossible by type and which you check at run time.
```

**5.** Drive the servo, the light and the buzzer through the rules crate on the ESP32-S3 layer, and print the same moves on the laptop board.

```text
In board-esp32s3, drive the servo with LEDC PWM, and the light and buzzer with GPIO, only through the rules crate's checked commands. Read the pinned esp-idf-svc LEDC docs first. In board-host, print the same moves with timestamps instead. Show me one move from 0 to 90 degrees and its steps on the host.
```

**6.** Read the vent's end-stop switch (closed when the vent is fully open) and report the vent as measured, not as commanded: open only when the end-stop says so. On the laptop board, simulate the end-stop, including one that never closes.

```text
Add the vent's end-stop switch: in the rules crate, a VentPosition that is Open only when the end-stop reports closed contact, Unknown when it doesn't agree with the command after the move time, and tests for both. In board-esp32s3, read the switch on its own GPIO with the internal pull-up; in board-host, simulate it, with a fault switch for an end-stop that never closes. Report position as measured, not commanded, and show me the host log for a normal open and for a stuck vent.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: send their board's rules a reading or command they should refuse (a reading out of range, a stale reading, a vent angle past the limit, a stop that should latch) and see whether the rules crate refuses it. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 03: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 03 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 03 before I commit.
```

## Home work after class 3

Plan about 3 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 03: instructions 7 to 11, word for word

**7.** Export `check_vent_command` with `cbindgen`, and call it from the C test.

```text
Expose check_vent_command from the rules crate with a C ABI (#[unsafe(no_mangle)] extern "C", repr(C) types), generate rules.h with cbindgen, and write a small C test in firmware/c-test/ that calls it with an allowed and a refused angle. Run the C test and show me the output.
```

**8. Go further (optional, not graded).** Add a CI job that builds the rules crate for the Pico 2 W target.

```text
Add a CI job (GitHub Actions) that builds the rules crate for thumbv8m.main-none-eabihf, the Pico 2 W's target, with no_std, and runs cargo test on the host. Don't add the Pico board layer yet. Show me the workflow file before you write it.
```

**9.** Boot the board (laptop, QEMU or Wokwi; on the bench, with your approval) and show the vent going to open first.

```text
Boot the board on <the laptop board | QEMU | Wokwi | the bench> and show in the log that the vent goes to open, the buzzer stays off and the light comes on before anything else runs. If on the bench, tell me what to watch before you flash, and ask me before you run espflash.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-03-actuators-with-limits. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-03-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 03.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 4](class-04.md)'s page.

---

← [Class 2](class-02.md) · [All classes](README.md) · [Class 4](class-04.md) →
