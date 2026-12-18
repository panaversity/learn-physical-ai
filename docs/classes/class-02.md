# Class 2: Readings you can trust

**Steps:** [Step 02](../../step-02-readings-you-can-trust/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The board starts to sense. You read the DHT22 and the HC-SR04 in Rust, and you make every reading carry its unit, its time and its age in its type, so a stale or impossible value can't be used by mistake.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 02:** [41.2 Devices are equipment: measured, commanded and limits](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/devices-are-equipment/); [41.5 How today's tools build it: Rust on the board, C drivers, simulators on a laptop](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/todays-tools/); [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/); [17.6 Specify, generate, verify](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/specify-generate-verify/).

**New words:** **monotonic clock**, a clock that only counts forward from boot, so readings can be ordered even before the board knows the date; **stale reading**, a reading older than its allowed age; kept for the record, never acted on; **FFI**, the foreign function interface: how Rust calls code written in C; **bindgen**, a tool that generates Rust declarations from a C header.

**What you will learn:**

- How to hold a unit, a range and an age in Rust types
- How to read a DHT22 and an HC-SR04 on the ESP32-S3, and simulate them on the laptop board
- How to call a C driver from Rust with `bindgen`, and keep `unsafe` in one small place
- How to test reading rules with `cargo test`, without hardware

**Your design call:** step 02, how old can a reading be before the store treats it as stale? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 02, instruction 1 |
| 0:30 | Make your design call and commit it | Step 02, instruction 2 |
| 0:55 | Write the reading types and their tests first | Step 02, instruction 3 |
| 1:20 | Make the laptop board produce readings from `sim/reference-day.csv`, with a | Step 02, instruction 4 |
| 1:45 | Write the vendor-style C driver for the DHT22 in `vendor/`, generate its | Step 02, instruction 5 |
| 2:10 | Read the HC-SR04 in Rust, converting echo time to distance and distance to a | Step 02, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 02: Readings You Can Trust

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-02-readings-you-can-trust/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Every reading the store produces carries its unit, time, age and validity, and an impossible or stale value can't reach a rule as if it were good.

#### The architecture

- `firmware/rules/src/reading.rs`: the types and `check`, with no hardware imports.
- `firmware/board-esp32s3/src/sensors/`: one module per sensor; `vendor/` holds a small C driver (`dht.h`, `dht.c`) with a `build.rs` that runs `bindgen`; all `unsafe` lives in one wrapper module.
- `firmware/board-host/src/sensors.rs`: simulated sensors reading `sim/reference-day.csv`, with injectable faults (stuck at 0%, out of range, missing).

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Impossible values are rejected in the rules crate, not only in the driver.
- `unsafe` appears only in the C wrapper module, with a comment saying why each block is sound.
- Low voltage only; the HC-SR04 echo divider stays in place.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 2. Copy step 1's folder into `step-02-readings-you-can-trust/` with the copy rules in `AGENTS.md`, rename resources to `pai-step-02-<part>`, and check everything still builds.

```text
This is step 02 of the Physical AI Workers bootcamp. Read AGENTS.md and step-02-readings-you-can-trust/README.md first. Then copy step-01-the-flour-store-and-its-day/ into step-02-readings-you-can-trust/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-01 to pai-step-02; set compatibilityDate to today's date in UTC. Start step-02-readings-you-can-trust/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How old can a reading be before the store treats it as stale?** The default is 180 s with a reading every 60 s. Choose your own value for temperature and for the bin, with a reason grounded in how fast each changes. The sharp question for Claude: what goes wrong at 12:40 on the reference day if your temperature limit is too long? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 02 in the Decisions table of step-02-readings-you-can-trust/NOTES.md. The question is: How old can a reading be before the store treats it as stale? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the reading types and their tests first: valid, out of range (−40 to 80 °C, 0 to 100%), stale, and missing.

```text
In firmware/rules, write the tests first for a Reading type: temperature valid from -40 to 80 °C, humidity 0 to 100%, bin level 0 to 100%; every reading carries a unit, a value, when it was taken (monotonic ms) and its source; a reading older than my stale limit from the Decisions table is stale; a missing reading is its own case, not zero. Write only the tests, run them so they fail, and show me.
```

**4.** Make the laptop board produce readings from `sim/reference-day.csv`, with a fault switch for each sensor.

```text
Now write the Reading types so those tests pass. Use newtypes so a temperature can't be passed where a humidity is expected, and constructors that return a Result. Then make board-host produce readings from sim/reference-day.csv with a fault switch per sensor (stuck, out of range, missing) set from the command line. Run cargo test and one minute of board-host with the humidity sensor faulted, and show me the output.
```

**5.** Write the vendor-style C driver for the DHT22 in `vendor/`, generate its bindings with `bindgen`, and wrap them in one safe Rust function.

```text
Write a small vendor-style C driver for the DHT22 in firmware/vendor/dht22/ (a header and a .c file with dht22_read(int pin, float *t, float *h) returning an error code; on the host it returns values from a test hook). Generate Rust bindings with bindgen in a build.rs, keep every unsafe call in one module firmware/board-esp32s3/src/dht22_ffi.rs, and wrap it in one safe function that returns my Reading type. Explain each unsafe block and why it is sound before you write it.
```

**6.** Read the HC-SR04 in Rust, converting echo time to distance and distance to a bin percentage with your bin's depth.

```text
Write the HC-SR04 read in Rust for board-esp32s3: trigger a 10 µs pulse, time the echo with a timeout, convert to distance (cm), then to a bin percentage from the bin depth in WIRING.md. Put the conversion maths in the rules crate with tests (empty, full, half, no echo). Remind me where the echo divider is and why.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: send their board's rules a reading or command they should refuse (a reading out of range, a stale reading, a vent angle past the limit, a stop that should latch) and see whether the rules crate refuses it. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 02: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 02 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 02 before I commit.
```

## Home work after class 2

Plan about 3 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 02: instructions 7 to 10, word for word

**7.** Run the board (laptop board first, then QEMU with readings fed over the console, or Wokwi with its virtual sensors) and log a minute of readings, including one injected fault.

```text
Run the board for one minute: first board-host, then <QEMU with readings fed over the serial console | Wokwi with its virtual DHT22 and HC-SR04>. Inject one fault from the fault switch. Save the output as serial.log, remove anything secret, and summarise which readings were rejected or stale and why.
```

**8.** Write in `NOTES.md` where `unsafe` is, and why it is sound.

```text
List every unsafe block in firmware/, with the file and line, what could go wrong, and the invariant that makes it sound. I'll write the NOTES.md section myself from your list; flag any block you can't justify.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-02-readings-you-can-trust. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-02-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 02.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 3](class-03.md)'s page.

---

← [Class 1](class-01.md) · [All classes](README.md) · [Class 3](class-03.md) →
