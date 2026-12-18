# Step 02: Readings You Can Trust

The board starts to sense. You read the DHT22 and the HC-SR04 in Rust, and you make every reading carry its unit, its time and its age in its type, so a stale or impossible value can't be used by mistake. You also read one sensor through a vendor-style C driver called from Rust, because many real devices come with a C SDK, and MHS may too.

> 🥖 **Sunrise Bakery's ask:** Nadia's brief starts with the 07:30 readings. If the humidity sensor fails and reports 0%, or the bin sensor reads an echo off the wall, she must never see it as a fact. Ledger Desk wants readings that say what they are, when they were taken and whether they can be trusted.

> 🎓 **In a class?** This step is **class 2 of 30**. Open the [class 2 workspace](../docs/classes/class-02.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** A reference file lists what a device can measure, with units and ranges. This step makes those units and ranges real in code, so step 8's reference file describes what the firmware already enforces.

## Learn first

- [41.2 Devices are equipment: measured, commanded and limits](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/devices-are-equipment/): measured values that carry their unit, time and age, as this step's readings do
- [41.5 How today's tools build it: Rust on the board, C drivers, simulators on a laptop](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/todays-tools/): a vendor's C driver called from Rust
- [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/): untrusted output: a sensor's value is input you check, not a fact
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: an impossible reading is rejected, not passed on
- [17.6 Specify, generate, verify](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/specify-generate-verify/): specify, generate, verify: write the reading's type first, then let Claude write the driver

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [The Rust Programming Language](https://doc.rust-lang.org/book/): enums, structs and `Result`, which carry a reading's meaning
- [The bindgen user guide](https://rust-lang.github.io/rust-bindgen/): calling a C driver from Rust
- [The Rustonomicon: FFI](https://doc.rust-lang.org/nomicon/ffi.html): what `unsafe` means at the C boundary
- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): GPIO and timers on the ESP32-S3
- [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html): testing the reading rules on your laptop

## Why this step matters

Everything later (the vent rule, the bin alert, the twin, the worker's brief) consumes readings. A reading without a unit, a time and an age is a guess. Rust's types let you make a guess impossible to pass on.

## The brick: the reading

- **What it is:** A `Reading` type in the rules crate: quantity, value, unit, time taken (on a monotonic clock and, once synced, wall time), and a check that says fresh, stale or rejected.
- **Why a physical worker needs it:** A worker that acts on a stale or impossible reading moves things for no reason.
- **The contract:** Readings outside the sensor's physical range are rejected; readings older than 180 s are stale; every reading has an id.
- **Where it runs:** The rules crate (shared by every board); the sensor drivers in each board layer; the laptop board's simulated sensors produce the same type.

## What you will learn

- How to hold a unit, a range and an age in Rust types
- How to read a DHT22 and an HC-SR04 on the ESP32-S3, and simulate them on the laptop board
- How to call a C driver from Rust with `bindgen`, and keep `unsafe` in one small place
- How to test reading rules with `cargo test`, without hardware

## What you will build

In the rules crate: `Reading`, `Quantity`, `Freshness` and a `check` function, with tests. In `board-esp32s3/`: the DHT22 and HC-SR04 drivers, one of them through a vendor-style C driver in `vendor/` called through `bindgen`. In `board-host/`: simulated sensors that produce the same readings from `sim/`, including bad ones.

## Key concepts

- **Monotonic clock:** a clock that only counts forward from boot, so readings can be ordered even before the board knows the date
- **Stale reading:** a reading older than its allowed age; kept for the record, never acted on
- **FFI:** the foreign function interface: how Rust calls code written in C
- **bindgen:** a tool that generates Rust declarations from a C header

## Prerequisites

- [Step 01](../step-01-the-flour-store-and-its-day/README.md) finished and tagged `step-01-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Every reading the store produces carries its unit, time, age and validity, and an impossible or stale value can't reach a rule as if it were good.

### The architecture

- `firmware/rules/src/reading.rs`: the types and `check`, with no hardware imports.
- `firmware/board-esp32s3/src/sensors/`: one module per sensor; `vendor/` holds a small C driver (`dht.h`, `dht.c`) with a `build.rs` that runs `bindgen`; all `unsafe` lives in one wrapper module.
- `firmware/board-host/src/sensors.rs`: simulated sensors reading `sim/reference-day.csv`, with injectable faults (stuck at 0%, out of range, missing).

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Impossible values are rejected in the rules crate, not only in the driver.
- `unsafe` appears only in the C wrapper module, with a comment saying why each block is sound.
- Low voltage only; the HC-SR04 echo divider stays in place.

### Instructions

**1. Start the step.** Start a new session for step 2. Copy step 1's folder into `step-02-readings-you-can-trust/` with the copy rules in `AGENTS.md`, rename resources to `pai-step-02-<part>`, and check everything still builds.

```text
This is step 02 of the Physical AI Workers bootcamp. Read AGENTS.md and step-02-readings-you-can-trust/README.md first. Then copy step-01-the-flour-store-and-its-day/ into step-02-readings-you-can-trust/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-01 to pai-step-02; set compatibilityDate to today's date in UTC. Start step-02-readings-you-can-trust/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How old can a reading be before the store treats it as stale?** The default is 180 s with a reading every 60 s. Choose your own value for temperature and for the bin, with a reason grounded in how fast each changes. The sharp question for Claude: what goes wrong at 12:40 on the reference day if your temperature limit is too long? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- `cargo test` output for the reading rules
- A log of a minute of readings with one rejected and one stale
- The C wrapper and its `unsafe` note

## Acceptance: tests and evals

**Tests:** `cargo test` covers valid, out-of-range, stale and missing readings for each quantity; the laptop board rejects an injected 0% humidity and an out-of-range bin echo; the C driver's wrapper has a test through the laptop build with a fake C function.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** The DHT22 returns 0% humidity at 07:30, though the store is normally about 55%. What should the board do?

- A. Treat it as suspect: keep it in the log, flag it, and never feed it to a rule.
- B. Send it to the twin as a fact; the worker will notice that it looks odd and ask.
- C. Replace it with 55%, the store's usual value, so the brief and the rules stay clean.
- D. Restart the board, since an impossible reading usually means the firmware is corrupt.

*Choose one.*

**2.** Why give every reading a time from a monotonic clock as well as wall time?

- A. Monotonic time is more accurate than wall time for the timing a temperature sensor needs.
- B. Wall time isn't available in Rust on ESP-IDF, so a monotonic count is the only choice.
- C. Readings stay ordered and aged right before the date is known or after a clock jump.
- D. The twin rejects any reading carrying a wall time, to stop boards faking their history.

*Choose one.*

**3.** Where should the rule "humidity outside 0 to 100% is impossible" live?

- A. Only in the DHT22 driver, since that is the sensor that produces humidity.
- B. Only in the twin, which sees readings from every board and every company.
- C. In the worker's prompt, so the model ignores them.
- D. In the rules crate's reading check, shared by every board layer.

*Choose one.*

**4.** You call a vendor's C driver from Rust. What is the right way to handle `unsafe`?

- A. Mark the whole firmware crate `unsafe`, so the C calls compile and nobody forgets they're there.
- B. Avoid `unsafe` altogether by rewriting the vendor's C driver in Rust before you use it.
- C. Put `unsafe` wherever a reading is used, so each caller checks the C driver's result itself.
- D. Keep every `unsafe` call in one small module that exposes a safe function, each one justified.

*Choose one.*

**5.** What does `bindgen` do in this step?

- A. It generates Rust declarations from the C driver's header for Rust to call.
- B. It compiles your Rust into C, so the vendor can read and support the code.
- C. It checks the C driver for memory errors before Rust is allowed to call it.
- D. It turns the DHT22's datasheet into Rust code that talks to the sensor.

*Choose one.*

**6.** Why might calling C from Rust matter for MHS?

- A. MHS has announced that its small-chip SDK will be written in C, with no Rust support.
- B. Rust can't speak MHS without a C library in between.
- C. If MHS ships a C library for small chips, the board can call it unchanged.
- D. C drivers are required for every ESP32-S3 sensor, so the rules must be callable from C.

*Choose one.*

**7.** The bin sensor reads 3% for one sample between two readings of 52%. What is the best handling?

- A. Alert Nadia immediately, since any reading under 20% means the bin is low.
- B. Treat one jump as suspect, and confirm with more samples before any alert.
- C. Delete the reading so it never appears in the log or confuses the worker.
- D. Average the three readings and report 36%, which smooths out the noise.

*Choose one.*

**8.** Your readings arrive every 60 s and your stale limit is 180 s. The DHT22 stops answering at 12:35. When must the vent rule stop trusting temperature?

- A. At 12:35 exactly, because one missed sample means stale.
- B. Never; the last reading stays valid until a new one arrives.
- C. At about 12:38, when the last good reading passes 180 s old.
- D. At 12:40, when Nadia asks about the vent.

*Choose one.*

**9.** Which test can run on your laptop with `cargo test`, without any board?

- A. That a humidity reading of 101% is refused by the rules crate's check.
- B. That the DHT22 answers on its pin with the timing its datasheet gives.
- C. That the board joins the bakery's Wi-Fi and keeps the link during readings.
- D. That the servo moves at its rate limit when a hot reading arrives.

*Choose one.*

**10.** A reading arrives at the board with no time because the clock isn't synced yet. What should the board do?

- A. Drop it, since a reading without a wall time can't be placed on the reference day.
- B. Stamp it with the monotonic clock and add wall time once synced; never invent it.
- C. Stamp it with 1 January 1970 and send it, so the twin can see the clock wasn't set.
- D. Hold every reading in memory until the clock is synced, then stamp them all at once.

*Choose one.*

**11.** Why do the laptop board's simulated sensors include fault switches?

- A. So the laptop board looks and behaves more like Wokwi, which also has fault switches.
- B. So the rejection and staleness rules meet faults a real sensor rarely shows.
- C. So the grader can switch off sensors during the defence to test the learner's nerve.
- D. So the worker learns over time to ignore faulty sensors without being told.

*Choose one.*

**12.** Where should the 180-second stale limit be written so step 8's reference file stays true?

- A. In the step folder's README, where every learner and grader can read it.
- B. In the worker's prompt to the model, so every agent knows the limit.
- C. In the DHT22's C driver, next to the sensor that measures it.
- D. As a named constant in the rules crate, checked against the reference.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** A reading is input to check; an implausible one is recorded and kept out of decisions. B is wrong: the worker shouldn't have to catch what the board could reject. C is wrong: inventing a value hides a failed sensor and is a false record. D is wrong: a bad reading is far more often a sensor or wiring fault than firmware. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/).

2. **C.** Ages and order must not depend on a wall clock that may be unset or corrected. A is wrong: accuracy of the sensor has nothing to do with the clock. B is wrong: wall time is available once synced. D is wrong: the twin accepts wall time; it needs a trustworthy order too. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/).

3. **D.** Shared rules belong in the hardware-free crate, tested once. A is wrong: a driver-only check is lost when the sensor or board changes. B is wrong: the twin can double-check, but the board must not act on it first. C is wrong: a prompt is not enforcement. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [28.5 Hooks as deterministic enforcement](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/hooks-as-deterministic-enforcement/).

4. **D.** A small, documented boundary keeps the rest of the code checked by the compiler. A is wrong: that throws away the compiler's checks everywhere. B is wrong: rewriting is sometimes fine but not required; calling C safely is the skill. C is wrong: spreading `unsafe` multiplies the places that can go wrong. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [The Rustonomicon: FFI](https://doc.rust-lang.org/nomicon/ffi.html).

5. **A.** bindgen reads C headers and writes the matching Rust `extern` declarations. B is wrong: the reverse direction is cbindgen. C is wrong: it doesn't analyse the C for safety. D is wrong: it reads headers, not datasheets. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [The bindgen user guide](https://rust-lang.github.io/rust-bindgen/).

6. **C.** Nobody knows MHS's language yet; C interop keeps one door open. A is wrong: no SDK or language has been announced. B is wrong: Rust speaks protocols natively. D is wrong: many sensors have Rust drivers too. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: what MHS is today (docs/what-mhs-is-today.md).

7. **B.** Ultrasonic sensors give stray echoes; a rule should need agreement, and the log keeps the odd value. A is wrong: one stray echo would wake Nadia for nothing. C is wrong: deleting hides evidence of a sensor problem. D is wrong: averaging a stray value with good ones gives a number that is wrong too. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

8. **C.** Staleness is measured from the last good reading's time. A is wrong: one missed sample is within the limit you chose. B is wrong: an old reading can't stand in for the current store forever. D is wrong: the limit doesn't depend on who asks. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

9. **A.** The rules crate has no hardware, so its checks test anywhere. B is wrong: that needs a sensor or a simulator. C is wrong: that needs a network and a board or emulator. D is wrong: that needs an actuator or a simulator. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html).

10. **B.** The monotonic stamp keeps order and age; wall time can be added later. A is wrong: it still has an order and an age. C is wrong: a fake date makes the record wrong. D is wrong: holding readings could lose them and delays the local rules. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/).

11. **B.** Faults you can inject are faults you can test every time. A is wrong: looks aren't the point; tests are. C is wrong: faults are for your tests, not the grader's demo. D is wrong: the rule is enforced in code, not learned by the model. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

12. **D.** One source for the limit lets a test confirm the reference file matches the firmware. A is wrong: a README isn't checked by code. B is wrong: a prompt doesn't enforce anything. C is wrong: the driver is one board's detail, not the shared rule. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

</details>

## Submission checklist

- [ ] `firmware/rules/src/reading.rs` with tests
- [ ] One sensor read through the C driver via `bindgen`, with `unsafe` in one module
- [ ] A log of readings, including a rejected and a stale one
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-02-done` and pushed to your fork.

## References

- [DHT22 datasheet (Adafruit)](https://www.adafruit.com/product/385)
- [The bindgen user guide](https://rust-lang.github.io/rust-bindgen/)
- [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/)

---

[← Step 01](../step-01-the-flour-store-and-its-day/README.md) · [Roadmap](../README.md#roadmap) · [Step 03 →](../step-03-actuators-with-limits/README.md)
