# Class 1: Ready to start, and the flour store's day

**Steps:** [Step 00](../../step-00-readiness-check/README.md), [Step 01](../../step-01-the-flour-store-and-its-day/README.md) · **2 meetings of 3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Before the board, a short check that you can start: your Part III worker still passes Sunrise Bakery's reference day, the Rust toolchain is installed, your first build runs on the laptop board and as a real ESP32-S3 build in QEMU or Wokwi, you can read a short Rust file and a C declaration, you have chosen your track, and you know the safety rules. You don't need to buy anything for it, or for any later step: everything runs on your own laptop or PC, using free simulators. You meet the flour store before you control it. You copy your worker in from Part III, wire the store on the laptop board (and in Wokwi or on the bench), read the reference day until you can say what must be true at each event, and write the architecture you will build: the brain, the spine and the reflexes.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 00:** [41.5 How today's tools build it: Rust on the board, C drivers, simulators on a laptop](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/todays-tools/); [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/); [2.3 Worker, runtime, channel](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/worker-runtime-channel/).
- **Step 01:** [Part V. Physical AI Workers](https://agentfactory.panaversity.org/physical-ai-workers/overview/); [Chapter 41. Physical AI Workers and the Reflex Architecture](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/overview/); [41.1 Why physical AI now, and what software must never be trusted to do](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/why-physical-ai-now/); [41.2 Devices are equipment: measured, commanded and limits](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/devices-are-equipment/); [40.1 A worker made of bricks](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/a-worker-made-of-bricks/); [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).
- **Also:** [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and [what MHS is today](../what-mhs-is-today.md).

**New words:** **laptop board**, the same Rust rules built for your laptop, with simulated sensors and a real network link; the default free way to run the board; **QEMU**, Espressif's free emulator that runs the real ESP32-S3 firmware on your laptop; **Wokwi**, a browser simulator with parts you can see and click; **espup**, the installer for Espressif's Rust toolchain for the ESP32-S3's Xtensa cores; **track**, Virtual (free, full marks) or Kit (the same store on a breadboard); **reflex Architecture**, the brain (the worker and the policy gate) thinks, the spine (the site twin) checks, and the reflexes (the board) act on their own; **reference day**, Tuesday 8 June 2027 at the Gulberg flour store: the answer key for every milestone; **model Hardware Standard**, a shared way, in research preview, for agents to discover and safely operate devices through a driver and a reference file; **strapping pin**, a pin the ESP32-S3 reads at boot to choose how to start; wiring a part to it can stop the board booting; **microcontroller or computer**, the ESP32-S3 runs one firmware image on a real-time operating system for a fixed job (the reflexes); a Raspberry Pi runs Linux you can change while it runs (the gateway, from step 22); [compared here](../../docs/rust-on-the-board.md#a-microcontroller-or-a-raspberry-pi).

**What you will learn:**

- Whether your Part III worker is ready to gain a body
- How to install the ESP Rust toolchain and build for three targets: your laptop, QEMU and the ESP32-S3
- How to read a short Rust file and a C declaration
- Which track fits you, and the electrical safety rules
- What the Reflex Architecture puts in the brain, the spine and the reflexes, and why
- What MHS is today, and what it isn't
- How to read a reference day as an answer key
- How the ESP32-S3's pins, power and boot work, enough to wire a store safely

**Your design call:** step 01, which rules belong on the board, and which in the cloud? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 2 meetings

This class has two meetings, about a week apart. Before meeting 1, install the toolchain at home (Step 00, instruction 3): it downloads several gigabytes and takes an hour or more.

**Meeting 1: are you ready?**

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Check your fork and Claude's permissions | Step 00, instruction 1 |
| 0:50 | Check your Part III worker, read-only | Step 00, instruction 2 |
| 1:25 | Build "hello, flour store" for the laptop board and the ESP32-S3 | Step 00, instruction 4 |
| 2:00 | Check your Rust reading (after you have written your three sentences) | Step 00, instruction 5 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

**Meeting 2: the flour store and its day**

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall: what your store does now, and what is still open | — |
| 0:15 | Start the step | Step 01, instruction 1 |
| 0:30 | Make your design call and commit it | Step 01, instruction 2 |
| 0:55 | Read the reference day and write `REFERENCE-DAY.md` | Step 01, instruction 3 |
| 1:20 | Choose a pin for every part from the ESP32-S3's documentation, avoiding | Step 01, instruction 4 |
| 1:45 | Set up the Cargo workspace with an empty `rules` crate and the two board | Step 01, instruction 5 |
| 2:10 | On the Kit track, build the wiring on the breadboard with the power off, check | Step 01, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Meeting 1: are you ready?

#### Step 00: Are You Ready? Readiness Check

Today: instructions 1, 2, 4 and 5; instruction 3 at home. The [step itself](../../step-00-readiness-check/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

1. Check your fork and Claude's permissions.

```text
Read AGENTS.md. Then check my setup: this folder is my fork of learn-physical-ai, my Part III fork is beside it at ../learn-composable-ai-workers, and you can't commit or push. Prove a git push is refused with git push --dry-run, without pushing anything. Don't change any file. Write the result as check 1 in step-00-readiness-check/NOTES.md.
```

2. Check your Part III worker, read-only.

```text
In ../learn-composable-ai-workers, find my last completed build step. Without changing anything there, run its typecheck, its tests and its reference day from recorded answers, and show me the results. Don't call a model live. Write the result as check 2 in step-00-readiness-check/NOTES.md, with the step folder you used.
```

4. Build "hello, flour store" for the laptop board and the ESP32-S3.

```text
In step-00-readiness-check/hello/, make a tiny Cargo workspace: a hardware-free crate with one function that formats a reading (31.0 C, 55%, bin 70%), a laptop binary that prints it, and an ESP32-S3 std binary (esp-idf-svc, versions from docs/standards-and-versions.md) that prints it on the serial console. Read the pinned crates' docs first. Build both. Run the laptop one, then run the ESP32-S3 one in QEMU [or: give me a Wokwi diagram.json and wokwi.toml to run it in the browser]. Show me the output. Never commit or push.
```

5. Check your Rust reading (after you have written your three sentences).

```text
Read my three sentences about decide() in step-00-readiness-check/NOTES.md. Don't rewrite them. Tell me which are right, which are wrong and why, in one line each.
```

### Meeting 2: the flour store and its day

#### Step 01: The Flour Store and Its Day

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-01-the-flour-store-and-its-day/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

##### What good looks like

A store you can see and a plan you can defend: every part wired on a pin you chose, a board that boots, the reference day in your own words, and an architecture that says where each rule lives.

##### The architecture

- `cloud/`: your worker, unchanged apart from names.
- `firmware/`: a Cargo workspace with an empty `rules` crate (no hardware imports), `board-host/` (the laptop board) and `board-esp32s3/`.
- `sim/`: the reference-day sensor script the laptop board plays, and (optional) the Wokwi `diagram.json`.
- `WIRING.md`: part, pin, power, job, and why that pin (not a strapping or USB pin).
- `ARCHITECTURE.md`: brain, spine, reflexes; which part may call which; one line per rule saying where it lives.

##### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Low voltage only; the servo on its own supply with a common ground; the HC-SR04's echo pin protected.
- Nothing moves in this step: no actuator code.
- MHS is described from primary sources only, and nothing claims to be built on it.

##### The instructions for today, word for word

**1. Start the step.** Start a new session for step 1. Copy your worker and its MCP server from your last Part III step (or your Step 00b worker) into `step-01-the-flour-store-and-its-day/cloud/`, with the copy rules in `AGENTS.md`: renamed resources (`pai-step-01-<part>`), a fresh `.dev.vars`, a Neon branch `pai-step-01`, today's date in UTC, and every test passing before you change anything. [Write your own brief](../../docs/writing-your-own-brief.md#a-worked-example-step-1) works this start through as an example.

```text
This is step 01 of the Physical AI Workers bootcamp. Read AGENTS.md and step-01-the-flour-store-and-its-day/README.md first. Then copy my worker and its MCP server from <path to my last Part III step, or my Step 00b worker> into step-01-the-flour-store-and-its-day/cloud/, following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource to pai-step-01-<part>; make a fresh .dev.vars from .dev.vars.example with a newly generated secret; plan a Neon branch pai-step-01 from my last branch; set compatibilityDate to today's date in UTC. Show me the plan and wait for my approval before you create anything. After the copy, run npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which rules belong on the board, and which in the cloud?** List every rule the reference day implies (open the vent above 35 °C, never close above 37 °C, one alert per bin crossing, stock at risk after two hours above 70%, the stop latch, reorders). For each, say whether it lives in the reflexes, the spine or the brain, and why. The sharp question for Claude: which of your rules would fail if the Wi-Fi dropped for ten minutes? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 01 in the Decisions table of step-01-the-flour-store-and-its-day/NOTES.md. The question is: Which rules belong on the board, and which in the cloud? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Read the reference day and write `REFERENCE-DAY.md`: for each event, in your own words, what must be true and which part of the system makes it true. No AI for this one.

```text
I've written step-01-the-flour-store-and-its-day/REFERENCE-DAY.md myself. Compare it with docs/reference-day.md event by event. For each event, tell me if I missed what must be true or put the job in the wrong part (reflexes, spine or brain). Quote my line and the reference line. Don't rewrite my file.
```

**4.** Choose a pin for every part from the ESP32-S3's documentation, avoiding strapping and USB pins, and write `WIRING.md`.

```text
Read docs/kit-and-costs.md and the ESP32-S3 DevKitC-1 pin documentation. I need pins for: the DHT22 (temperature and humidity), the HC-SR04 (trigger and echo), the vent servo, the stop button, the approve button, the status light and the buzzer. Propose a pin for each that avoids the strapping pins (GPIO0, 3, 45 and 46), the USB pins (GPIO19 and 20) and the pins the module's octal PSRAM uses (GPIO35 to 37 on N16R8 and N8R8). For each, give one reason. Then show me the WIRING.md table (part, pin, power, job, why this pin) but don't write the file until I've chosen.
```

**5.** Set up the Cargo workspace with an empty `rules` crate and the two board layers, and make the laptop board play the reference day's 07:30 readings from `sim/`.

```text
Set up firmware/ as a Cargo workspace with three members: rules (a library with no hardware or std-only imports beyond core and alloc, empty for now), board-host (a binary for my laptop) and board-esp32s3 (the std ESP-IDF binary, from the esp-idf-template layout). Read the pinned esp-idf-svc version's docs before you write board-esp32s3. Make board-host read sim/reference-day.csv and print the 07:30 readings with units and the time. Show me the plan first, then run cargo test and cargo run -p board-host and show me the output.
```

**6.** On the Kit track, build the wiring on the breadboard with the power off, check it against `WIRING.md`, then boot. On Wokwi, draw the same wiring.

```text
I'm on the <Kit track | Virtual track with Wokwi> . Read WIRING.md. If Kit: give me a checklist to wire the breadboard with the power off, in order, with the servo on its own 4 x AA supply, a common ground, and the divider on the HC-SR04 echo pin; list the three checks I do with the multimeter before I plug in USB. If Wokwi: write sim/diagram.json with the same parts on the same pins, and tell me how to open it at wokwi.com. Don't put any key or Wi-Fi password in it.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: send their board's rules a reading or command they should refuse (a reading out of range, a stale reading, a vent angle past the limit, a stop that should latch) and see whether the rules crate refuses it. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 00: today's instructions 1, 2, 4 and 5 done, or you know exactly what is left
- [ ] Step 01: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 01 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 00 before I commit.
Use the work-checker skill to check my step 01 before I commit.
```

## Home work after class 1

Plan about 2 to 6 hours (Step 00's toolchain install comes before meeting 1). Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 00: instruction 3, word for word

3. Install the toolchain, asking before each install.

```text
I'm on <Windows inside WSL2 Ubuntu | a Mac with Apple Silicon | Linux, name the distribution>. Read docs/set-up-your-computer.md and docs/rust-on-the-board.md, and follow my system's part. First check what is already installed (on a Mac, check that rustc -vV says host aarch64-apple-darwin; an old Intel copy of Rust is common, and if you find one, tell me before you change the default). Set ESP-IDF to install once in a shared global folder, not a copy in every project, because each copy is over 4 GB. Then, asking me before each install: check rustup and cargo, install espup and run espup install, install ldproxy and espflash, and install Espressif's QEMU for the ESP32-S3 as the ESP-IDF QEMU guide says. Tell me how much disk each takes. Record every version in step-00-readiness-check/NOTES.md as check 3.
```

### 2. Step 01: instructions 7 to 10, word for word

**7.** Write `ARCHITECTURE.md`, with your design call's answer for every rule.

```text
Read my REFERENCE-DAY.md and my design call in NOTES.md. Draft ARCHITECTURE.md with three sections (brain, spine, reflexes), a 'who may call whom' table, and one line per rule of the reference day saying where it lives, using my design call's answers. Mark any rule where my design call and the rails in AGENTS.md disagree, and stop to ask me.
```

**8.** Write a short MHS section in `NOTES.md`: the shape Anthropic and Arm describe, what isn't published, and which later step builds each part.

```text
Read docs/what-mhs-is-today.md and the two Anthropic MHS pages it links. Ask me five questions, one at a time, to check I can explain MHS's shape (driver, reference file, three ways in, limits on the device), what isn't published, and why we say 'ready for MHS'. Then I'll write the MHS section of NOTES.md myself; after that, check it for any claim the sources don't support.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-01-the-flour-store-and-its-day. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-01-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 3. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 4. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 01.
```

### 5. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 6. Read for the next class

Read the lessons under **Before class** on [class 2](class-02.md)'s page.

---

[All classes](README.md) · [Class 2](class-02.md) →
