# Step 01: The Flour Store and Its Day

You meet the flour store before you control it. You copy your worker in from Part III, wire the store on the laptop board (and in Wokwi or on the bench), read the reference day until you can say what must be true at each event, and write the architecture you will build: the brain, the spine and the reflexes. You also meet the Model Hardware Standard, the shape every later step builds toward. Nothing moves yet.

> 🥖 **Sunrise Bakery's ask:** Nadia wants the Gulberg flour store kept in range and the bin never run dry. Before Ledger Desk promises that, it needs a store it can see: every part on a known pin, every reading with a meaning, and a day that says what good looks like.

> 🎓 **In a class?** This step is **class 1 of 30**. Open the [class 1 workspace](../docs/classes/class-01.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** This step introduces MHS as Anthropic and Arm describe it (a driver with read and write, a reference file of measures, adjustables and safety limits, three ways in, limits on the device) and the honest line you keep all bootcamp: ready for MHS, never built on it.

## Learn first

- [Part V. Physical AI Workers](https://agentfactory.panaversity.org/physical-ai-workers/overview/): what this part of the book covers, and how it follows the bootcamp's order
- [Chapter 41. Physical AI Workers and the Reflex Architecture](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/overview/): the chapter's reference day, the book's cold room, read the way you read the flour store's
- [41.1 Why physical AI now, and what software must never be trusted to do](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/why-physical-ai-now/): why physical AI now, and what software must never be trusted to do
- [41.2 Devices are equipment: measured, commanded and limits](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/devices-are-equipment/): a device as equipment: what it measures, what it can be told, and its limits
- [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/): physical devices become the worker's third kind of equipment, behind a contract like the browser and the computer
- [2.3 Worker, runtime, channel](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/worker-runtime-channel/): the worker, its runtime and its channels are separate; a body is one more channel
- [40.1 A worker made of bricks](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/a-worker-made-of-bricks/): a worker made of bricks: the device side becomes bricks too
- [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/): the outcome you sell is a store kept in range, not sensors

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Anthropic: MHS research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview): what Anthropic says MHS is
- [Arm newsroom: MHS](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard): what Arm adds: small chips and fleets
- [ESP-IDF programming guide (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/): the ESP32-S3's pins and peripherals
- [Wokwi docs](https://docs.wokwi.com/): wiring the store in the browser, if you use it

## Why this step matters

Every later check is measured against the reference day. If you can't say what must be true at 12:40, you can't test that the vent refuses to close. And every later step puts code in one of three places; deciding now which job belongs where keeps the model away from the rules that must never wait for it.

## The brick: the flour store's map

- **What it is:** `WIRING.md` (every part, its pin, its power and its job), `ARCHITECTURE.md` (the brain, the spine and the reflexes, and which may call which) and your own reading of the reference day.
- **Why a physical worker needs it:** A physical worker acts on real parts. A wrong pin or an unclear owner for a rule becomes a vent that moves when nobody meant it to.
- **The contract:** Each part has one pin and one job; each rule has one home; `ARCHITECTURE.md` states boundaries a script can check.
- **Where it runs:** In your fork; the laptop board and the simulator read `WIRING.md`.

## What you will learn

- What the Reflex Architecture puts in the brain, the spine and the reflexes, and why
- What MHS is today, and what it isn't
- How to read a reference day as an answer key
- How the ESP32-S3's pins, power and boot work, enough to wire a store safely

## What you will build

Your worker copied in under `cloud/`; the flour store wired on the laptop board (simulated sensors on named pins) and, if you choose, in Wokwi or on the bench; `WIRING.md`; `ARCHITECTURE.md`; and `REFERENCE-DAY.md`, your own words for what must be true at each event.

## Key concepts

- **Reflex Architecture:** the brain (the worker and the policy gate) thinks, the spine (the site twin) checks, and the reflexes (the board) act on their own
- **Reference day:** Tuesday 8 June 2027 at the Gulberg flour store: the answer key for every milestone
- **Model Hardware Standard:** a shared way, in research preview, for agents to discover and safely operate devices through a driver and a reference file
- **Strapping pin:** a pin the ESP32-S3 reads at boot to choose how to start; wiring a part to it can stop the board booting
- **Microcontroller or computer:** the ESP32-S3 runs one firmware image on a real-time operating system for a fixed job (the reflexes); a Raspberry Pi runs Linux you can change while it runs (the gateway, from step 22); [compared here](../docs/rust-on-the-board.md#a-microcontroller-or-a-raspberry-pi)

## Prerequisites

- [Step 00](../step-00-readiness-check/README.md) finished (and [Step 00b](../step-00b-a-starter-worker/README.md) if you came in directly).
- The [README](../README.md), [Safety rules](../docs/safety-rules.md), [the reference day](../docs/reference-day.md) and [What MHS is today](../docs/what-mhs-is-today.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A store you can see and a plan you can defend: every part wired on a pin you chose, a board that boots, the reference day in your own words, and an architecture that says where each rule lives.

### The architecture

- `cloud/`: your worker, unchanged apart from names.
- `firmware/`: a Cargo workspace with an empty `rules` crate (no hardware imports), `board-host/` (the laptop board) and `board-esp32s3/`.
- `sim/`: the reference-day sensor script the laptop board plays, and (optional) the Wokwi `diagram.json`.
- `WIRING.md`: part, pin, power, job, and why that pin (not a strapping or USB pin).
- `ARCHITECTURE.md`: brain, spine, reflexes; which part may call which; one line per rule saying where it lives.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Low voltage only; the servo on its own supply with a common ground; the HC-SR04's echo pin protected.
- Nothing moves in this step: no actuator code.
- MHS is described from primary sources only, and nothing claims to be built on it.

### Instructions

**1. Start the step.** Start a new session for step 1. Copy your worker and its MCP server from your last Part III step (or your Step 00b worker) into `step-01-the-flour-store-and-its-day/cloud/`, with the copy rules in `AGENTS.md`: renamed resources (`pai-step-01-<part>`), a fresh `.dev.vars`, a Neon branch `pai-step-01`, today's date in UTC, and every test passing before you change anything. [Write your own brief](../docs/writing-your-own-brief.md#a-worked-example-step-1) works this start through as an example.

```text
This is step 01 of the Physical AI Workers bootcamp. Read AGENTS.md and step-01-the-flour-store-and-its-day/README.md first. Then copy my worker and its MCP server from <path to my last Part III step, or my Step 00b worker> into step-01-the-flour-store-and-its-day/cloud/, following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource to pai-step-01-<part>; make a fresh .dev.vars from .dev.vars.example with a newly generated secret; plan a Neon branch pai-step-01 from my last branch; set compatibilityDate to today's date in UTC. Show me the plan and wait for my approval before you create anything. After the copy, run npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which rules belong on the board, and which in the cloud?** List every rule the reference day implies (open the vent above 35 °C, never close above 37 °C, one alert per bin crossing, stock at risk after two hours above 70%, the stop latch, reorders). For each, say whether it lives in the reflexes, the spine or the brain, and why. The sharp question for Claude: which of your rules would fail if the Wi-Fi dropped for ten minutes? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- `REFERENCE-DAY.md`, `WIRING.md`, `ARCHITECTURE.md`
- The laptop board printing the 07:30 readings (and the Wokwi or bench boot, if you use one)
- `NOTES.md` with the MHS section

## Acceptance: tests and evals

**Tests:** your worker's own tests still pass after the copy; `cargo test` runs (no rules yet); the laptop board prints the 07:30 readings with units and time. No evals yet.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Shahid says the vent must open above 35 °C even when the bakery's Wi-Fi is down. Where should that rule live?

- A. In the worker's standing duties, which wake on every reading and can act within a second.
- B. In the site twin, which sees every reading the board sends and never needs the model to act.
- C. In the policy gate, which already checks every vent command against the owner's limits.
- D. On the board, in the rules crate, so it runs with no network, no cloud and no model at all.

*Choose one.*

**2.** Which statement about the Model Hardware Standard is accurate on 17 December 2026?

- A. A driver and a reference file have been described, but no specification or SDK is published.
- B. Version 1.0 of the specification is published, and the ESP32-S3 is among the certified boards.
- C. MHS replaces OPC UA, so factory devices should plan to drop OPC UA once MHS arrives.
- D. MHS is a Python SDK from Arm that every device must run, starting with Arm-based chips.

*Choose one.*

**3.** A classmate writes "our firmware is MHS-compliant" in their capstone pitch. What should you tell them?

- A. Say "ready for MHS": no MHS specification is published yet to comply with.
- B. Keep it: building to Anthropic's published description of the driver counts as compliance.
- C. Change it to "MHS-certified", which is the accurate term while the standard is in preview.
- D. Keep it, if the reference file follows the W3C Thing Description.

*Choose one.*

**4.** In the Reflex Architecture, what is the site twin's job?

- A. The brain: it decides what the store needs and plans the day's standing duties.
- B. The spine: it holds the board's link and checks each command against state.
- C. The reflexes: it opens the vent when the store gets hot, even with the model down.
- D. The records: it is the source of truth for readings and the books, beside Neon.

*Choose one.*

**5.** You wire the HC-SR04 bought in a local market to the ESP32-S3. It runs on 5 V. What must you add?

- A. A second USB cable to the sensor, so it has its own 5 V supply and can't load the board.
- B. A voltage divider on its echo pin, since the board's inputs take 3.3 V, not 5 V.
- C. A resistor in series with the trigger pin, because that is where the 5 V pulse enters.
- D. Nothing extra: the ESP32-S3's inputs tolerate 5 V signals as long as the current is small.

*Choose one.*

**6.** Why does the vent servo get its own 4 x AA supply instead of the board's 3.3 V pin?

- A. A servo's current spikes can brown out the board, so it shares only ground with it.
- B. The servo needs about 12 V to move under load, which the board's pins can't supply.
- C. The board's 3.3 V pin is an input only, so it can't power a servo or anything else.
- D. A separate supply lets the servo hold its position when the board's commands are wrong.

*Choose one.*

**7.** You are choosing a pin for the stop button. Claude suggests GPIO0. What is the problem?

- A. GPIO0 is output-only on the ESP32-S3, so it can drive a light but can't read a button.
- B. GPIO0 is reserved for the Wi-Fi radio on modules with PSRAM, so it can't be used at all.
- C. GPIO0 is a strapping pin: holding it at boot can put the board into download mode.
- D. Nothing: any free pin works for a button as long as it has a pull-up resistor.

*Choose one.*

**8.** Which part of the reference day should be checked without any network at all?

- A. 13:15, when the worker prepares a reorder for Nadia from Metro Flour's terms.
- B. 14:10, when the readings from the Wi-Fi gap are sent and reconciled by the twin.
- C. 07:30, when the morning readings are stored and the line for the brief is written.
- D. 12:30, when the board opens the vent above 35 °C on its own, with no network and no model.

*Choose one.*

**9.** Ledger Desk prices the flour store service. Which unit fits outcome as a service best?

- A. Per sensor installed in the store.
- B. Per model call the worker makes.
- C. Per store-day kept inside Nadia's limits.
- D. Per hour of Claude's time spent on the firmware.

*Choose one.*

**10.** Why does `ARCHITECTURE.md` state its boundaries so a script can check them?

- A. The grader runs the script instead of reading the code, so it saves marking time.
- B. Cargo refuses to build a workspace whose members don't declare their boundaries.
- C. Agents write most of the code, so checks, not reading each line, govern it.
- D. MHS requires an architecture file in this format.

*Choose one.*

**11.** Arm says MHS can run on constrained chips. What has Arm not said?

- A. That fleets of devices can be operated across a network, not only one at a time.
- B. Which chips it runs on, so on-chip ESP32-S3 support is still unknown today.
- C. That each device keeps its own safety limits, whatever an agent asks of it.
- D. That it contributed Device Connect, its Python framework, to the effort.

*Choose one.*

**12.** Your teammate wants the worker's model to decide when the vent opens, "because it understands context". What is the best answer?

- A. Agree, and give the model a fast path that skips the gate for urgent vent commands.
- B. Agree, as long as the model comes from a provider with strong spatial reasoning.
- C. Agree, but only during working hours, when Shahid is on site to watch the store.
- D. The model may propose; the board decides, and opens the vent with the model down.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** A rule that must run continuously belongs in the reflexes, which keep working when the link is down. A is wrong: the worker needs the network to receive readings, so it can't act during the drop. B is wrong: the twin is in the cloud and loses the board when the Wi-Fi drops. C is wrong: the gate only checks commands; it never starts an action on its own. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

2. **A.** It is a research preview; the shape has been described, nothing more. B is wrong: no specification is published and no board is certified. C is wrong: MHS is described as a layer over existing standards, not a replacement. D is wrong: Device Connect is Arm's Python contribution, not MHS itself, and nothing says every device runs it. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [Anthropic: MHS research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview).

3. **A.** Compliance needs a published standard; the honest claim is readiness behind an adapter. B is wrong: a description isn't a specification you can be checked against. C is wrong: there is no certification either; that claim is worse. D is wrong: the Thing Description is a model for the file, not MHS itself. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [Anthropic and Arm on MHS](https://www.anthropic.com/news/model-hardware-standard-arm).

4. **B.** The twin is check 2, between the worker's gate and the board's limits. A is wrong: deciding is the worker's job, in the brain. C is wrong: the board's own rule opens the vent; the twin isn't on the board. D is wrong: the books live in Neon, not in the twin. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

5. **B.** The echo pin sends 5 V back; a divider brings it to a safe level. A is wrong: power isn't the problem; the echo signal's voltage is. C is wrong: the trigger is an output from the board; the risk is on the echo input. D is wrong: the ESP32-S3's inputs are 3.3 V and can be damaged by 5 V. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs).* Read: [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/).

6. **A.** Separate power with a common ground keeps the board stable and the signal meaningful. B is wrong: a micro servo runs on about 5 V, not 12 V. C is wrong: pins can be outputs; the issue is current, not direction. D is wrong: the supply doesn't give the servo its own will; it still follows the signal. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs).* Read: [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/).

7. **C.** Strapping pins change how the board boots, so a held stop button could stop it starting. A is wrong: GPIO0 can read inputs; its boot role is the issue. B is wrong: Wi-Fi doesn't reserve GPIO0. D is wrong: boot, USB and flash pins aren't safe choices for every part. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs).* Read: [ESP-IDF programming guide (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/).

8. **D.** The 12:30 event is a reflex and must not depend on the link. A is wrong: the reorder needs the books and Nadia's approval, both in the cloud. B is wrong: reconciliation happens in the twin after reconnect. C is wrong: the brief is written by the worker in the cloud. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

9. **C.** Nadia buys a store kept in range, so the price follows that outcome. A is wrong: sensors are inputs, not the outcome. B is wrong: model calls are Ledger Desk's cost, not the client's value. D is wrong: build time is a cost, not what the client gets. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome).* Read: [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

10. **C.** Architecture is the control when nobody reads every line. A is wrong: graders read your code and evidence too; the script supports, not replaces. B is wrong: Cargo doesn't read it. D is wrong: MHS publishes no such requirement. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [40.1 A worker made of bricks](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/a-worker-made-of-bricks/).

11. **B.** No chips are named; the chip partners named are Arm-based. A is wrong: Arm did describe fleets across a network. C is wrong: device-held limits are part of the described shape. D is wrong: Arm did contribute Device Connect. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [Arm newsroom: MHS](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard).

12. **D.** The model proposes; three checks and the device decide. Reflexes can't wait for a model. A is wrong: skipping the gate breaks a rail and leaves no audit. B is wrong: no model is a substitute for a reflex; Anthropic itself says physical reasoning needs oversight. C is wrong: heat doesn't follow working hours, and the rule must run with nobody there. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

</details>

## Submission checklist

- [ ] `WIRING.md` with every part, pin, power and job; no strapping or USB pin used
- [ ] `ARCHITECTURE.md` with a home for every rule of the reference day
- [ ] `REFERENCE-DAY.md` in your own words
- [ ] An MHS section in `NOTES.md`, from primary sources
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-01-done` and pushed to your fork.

## References

- [What MHS is today](../docs/what-mhs-is-today.md)
- [The reference day](../docs/reference-day.md)
- [ESP32-S3 DevKitC-1](https://www.espressif.com/en/products/devkits/esp32-s3-devkitc-1)

---

[← Step 00b](../step-00b-a-starter-worker/README.md) · [Roadmap](../README.md#roadmap) · [Step 02 →](../step-02-readings-you-can-trust/README.md)
