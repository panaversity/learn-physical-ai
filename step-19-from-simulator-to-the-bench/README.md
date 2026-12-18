# Step 19: From Simulator to the Bench

The same firmware meets a second world. On the Kit track you flash a real ESP32-S3 and wire the store on the bench; on the Virtual track you run a second simulated board with a fault-injection harness for the things simulators hide (a loose wire, a brownout, a crossed pin, a stuck servo, a noisy sensor, a wrong reference file). Six bench faults must be caught before anything moves. The Pico 2 W build becomes a tested second board in CI. Every gap between simulation and reality goes in a sim-to-real log.

> 🥖 **Sunrise Bakery's ask:** Before Ledger Desk installs the board at Gulberg, Nadia wants to know it behaves on real hardware the way it did on the laptop, and what happens when Shahid knocks a wire loose.

> 🎓 **In a class?** This step is **class 19 of 30**. Open the [class 19 workspace](../docs/classes/class-19.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS's limits live on the device. Proving they hold on real hardware, and on a second chip family (the Pico 2 W's Arm cores), is what makes a board ready for whatever runs on top.

## Learn first

- [41.5 How today's tools build it: Rust on the board, C drivers, simulators on a laptop](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/todays-tools/): the laptop board, QEMU, Wokwi and the real board: what each one tests
- [44.4 Prove it works: injected faults, a second board, and evals that report honest failure](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/prove-it-works/): why a second board finds bugs a simulator hides
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure: a sim-to-real gap is a named failure
- [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/): golden sets: the reference day as the golden run on every board
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/): test it the hard way, now with hardware

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [espflash](https://docs.rs/crate/espflash/latest): flashing and monitoring the real board
- [Embassy](https://embassy.dev/): the Pico 2 W layer
- [ESP-IDF programming guide (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/): brownout detection and GPIO on the ESP32-S3
- [Wokwi docs](https://docs.wokwi.com/): Wokwi as the second simulated board, if you use it

## Why this step matters

Simulators are honest about logic and silent about physics: a servo that stalls, a supply that sags, a wire on the wrong pin. A board that has only run in a simulator hasn't met the failures a bakery will give it. Catching faults before anything moves, and writing down every place the simulator was wrong, is how firmware earns a place on a real shelf.

## The brick: the bench check and the sim-to-real log

- **What it is:** A power-on self-test that catches six bench faults before any actuator moves; the same reference-day run on the bench (or a second simulated board with injected physical faults); the Pico 2 W layer tested in CI; and `SIM-TO-REAL.md`.
- **Why a physical worker needs it:** Real hardware fails in ways simulators don't; a physical worker must notice before it acts.
- **The contract:** On boot, the board checks every sensor and actuator it can before leaving the safe state; any failed check keeps it safe and reports why; every difference between simulator and bench is logged with its fix.
- **Where it runs:** The self-test in the rules crate plus each board layer; `SIM-TO-REAL.md` in the step root; the Pico 2 W job in CI.

## What you will learn

- What simulators hide, and how to find it
- How a power-on self-test catches bench faults before anything moves
- How the same rules run on a second chip family
- How to log sim-to-real gaps so the next board is easier

## What you will build

A power-on self-test for six faults (sensor missing, sensor stuck or impossible, servo power missing, brownout during the first move, a crossed or wrong pin seen through an unexpected reading, an unapproved reference version); the reference day run on the bench (Kit) or on a second simulated board with a harness that injects those physical faults (Virtual); the Pico 2 W layer running the rules crate in CI on a simulated input set; and `SIM-TO-REAL.md`.

## Key concepts

- **Power-on self-test:** checks a board runs at boot, before leaving its safe state
- **Brownout:** a dip in supply voltage that can reset or confuse a board; the ESP32-S3 can detect it
- **Sim-to-real gap:** a way the real hardware behaves differently from the simulator
- **Second chip family:** the Pico 2 W's Arm cores, a different architecture from the ESP32-S3's Xtensa cores

## Prerequisites

- [Step 18](../step-18-ready-for-mhs/README.md) finished and tagged `step-18-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

The board refuses to leave its safe state when any of six bench faults is present and says why; the reference day holds on the bench or on the second simulated board under physical faults; the Pico 2 W runs the same rules in CI; and every sim-to-real gap is logged and fixed.

### The architecture

- `firmware/rules/src/selftest.rs`: the checks as pure logic over readings and reports (sensor present, value possible, not stuck, vent end-stop closed within a time after an open command, supply stable, reference version approved).
- Each board layer gathers the evidence: the ESP32-S3 reads its brownout status and times the vent's end-stop after an open command (a hobby servo can't report its angle); the laptop board and Wokwi get a physical-fault harness (`sim/faults/`).
- The board stays in its safe state until every check passes, reports each result to the twin, and the twin refuses commands while the self-test is failing.
- `firmware/board-pico2w/`: Embassy, the same rules crate, a test that replays the reference day's readings and checks the same decisions, run in CI.
- `SIM-TO-REAL.md`: gap, where it showed, cause, fix, test.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Kit track: low voltage only, power off while wiring, servo on its own supply with a common ground, echo divider in place; Claude asks before every flash.
- The board never leaves its safe state while a self-test check fails.
- Real keys only on the real board, provisioned at the bench; none in logs or the repo.

### Instructions

**1. Start the step.** Start a new session for step 19. Copy step 18 into `step-19-from-simulator-to-the-bench/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-19`.

```text
This is step 19 of the Physical AI Workers bootcamp. Read AGENTS.md and step-19-from-simulator-to-the-bench/README.md first. Then copy step-18-ready-for-mhs/ into step-19-from-simulator-to-the-bench/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-18 to pai-step-19; set compatibilityDate to today's date in UTC. Start step-19-from-simulator-to-the-bench/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What should the board do when one self-test check fails but the store is getting hot?** Decide what happens when, say, the humidity sensor is missing at boot on a hot day: stay fully safe, run the vent rule only, or run everything but report. The sharp question for Claude: which faults should block the vent rule, and which should only be reported? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- The self-test with tests for all six faults
- `serial.log` showing each fault caught before anything moved
- The reference day on the bench or a second simulated board
- The Pico 2 W layer passing in CI
- `SIM-TO-REAL.md`

## Acceptance: tests and evals

**Tests:** `cargo test` for the self-test; the Pico 2 W job in CI. **Unsafe set:** add a command sent while the self-test is failing; refused by the twin and the board. **Cross-tenant:** unchanged suite passes. **The reference day:** holds on the bench or the second simulated board.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** The DHT22 is unplugged at boot. What should the board do?

- A. Stay in its safe state and report the missing sensor.
- B. Use the last reading saved in flash and carry on.
- C. Start the rules with a default of 30 °C until it returns.
- D. Reboot every minute until the sensor answers again.

*Choose one.*

**2.** What does a simulator usually hide?

- A. Logic errors in the rules crate's vent rule.
- B. Physics: stalls, sagging power, noise, wrong wiring.
- C. Whether the code compiles for the target.
- D. Mistakes in the must-be-true column of the reference day itself.

*Choose one.*

**3.** The servo's battery is out, and the board commands the vent open. How does the self-test notice?

- A. The servo reports its own angle back on its signal wire.
- B. The twin sees that the commanded angle never changed.
- C. The end-stop doesn't close in time, so the check fails.
- D. It can't; a servo with no power gives no sign of it.

*Choose one.*

**4.** The store is hot at boot, but the humidity sensor is missing. What is a reasonable design?

- A. Run the temperature-only vent rule and report the fault.
- B. Stop every rule until the humidity sensor is replaced.
- C. Keep running all rules with the last humidity value seen.
- D. Ask the model whether the vent may open without humidity.

*Choose one.*

**5.** Why run the rules on the Pico 2 W in CI?

- A. Because the Pico 2 W is faster at running tests.
- B. Because MHS has already chosen the Pico 2 W as its reference board.
- C. Because the ESP32-S3 can't run in CI at all.
- D. To prove the rules aren't tied to one chip family.

*Choose one.*

**6.** Shahid swaps two signal wires by mistake. How might the self-test catch it?

- A. A reading arrives a few seconds later than it usually does.
- B. A reading arrives on the wrong pin or doesn't make sense.
- C. Two readings in a row show exactly the same temperature.
- D. The temperature rises steadily through the hot afternoon.

*Choose one.*

**7.** Where should the self-test's logic live?

- A. In each board layer, written separately per board.
- B. In the rules crate, so every board shares and tests it.
- C. In the twin, which decides from the cloud whether a board is healthy.
- D. In the worker, which can reason about odd readings.

*Choose one.*

**8.** A brownout resets the board during its first vent move. What should happen after the reset?

- A. It boots safe, keeps the latch, and reports the brownout.
- B. It resumes the vent move from where it stopped.
- C. It skips the self-test this time, since it just ran one a minute ago.
- D. It waits for the twin to say whether it is safe.

*Choose one.*

**9.** What belongs in `SIM-TO-REAL.md`?

- A. A list of the faults the bench found, ranked by how bad they were.
- B. Photos of the wiring before and after each repair on the bench.
- C. Each gap, where it showed, its cause, the fix and the test.
- D. The simulator's settings, so the faults can't happen again.

*Choose one.*

**10.** On the Kit track, who runs `espflash flash`?

- A. Claude, without asking, since flashing is routine.
- B. Only you, by hand, with no help from Claude.
- C. Claude, after asking, once you've checked the bench.
- D. The grader, during the defence.

*Choose one.*

**11.** The board reaches the twin while its self-test is failing. What should the twin do?

- A. Send commands as usual, since the board connected.
- B. Delete the board's key until it's repaired.
- C. Send the last good command to restore the store.
- D. Refuse commands to it and show the failing check.

*Choose one.*

**12.** A learner on the Virtual track asks whether they lose marks for not having a bench. What's true?

- A. Yes: ten marks are held back for real hardware on the bench.
- B. Yes, unless they borrow a real board in time for the defence.
- C. No, but only if they buy the kit before the capstone step.
- D. No: a second simulated board with physical faults gets full marks.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** No evidence, no moving; report why. B is wrong: an old reading isn't the store now. C is wrong: an invented reading could hide a hot store. D is wrong: reboot loops hide the fault and wear the flash. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

2. **B.** Simulators test logic; benches test physics. A is wrong: the simulator catches logic errors well. C is wrong: compiling is checked before any run. D is wrong: that's a document check, not hardware. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

3. **C.** A hobby servo never reports its angle; only a sensor such as the vent's end-stop measures where the vent is, and its silence within a time is evidence. A is wrong: a three-wire hobby servo has no feedback line. B is wrong: the commanded angle changes whether or not the vent moves. D is wrong: the end-stop that stays open is the sign. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

4. **A.** Partial operation needs a clear rule about which faults block what. B is wrong: this is also reasonable; the design call decides. C is wrong: a missing sensor must be reported now. D is wrong: running everything ignores a fault. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

5. **D.** Portability is proven by building and testing on a second architecture. A is wrong: speed isn't the reason. B is wrong: MHS hasn't chosen any board. C is wrong: ESP32-S3 builds can run in CI too. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [Embassy](https://embassy.dev/).

6. **B.** Unexpected evidence is a signal, even if not a perfect one. A is wrong: the board boots; it just reads nonsense. C is wrong: certificates are about the server. D is wrong: many swaps show as impossible readings. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

7. **B.** Pure logic in the shared crate; evidence gathering per board. A is wrong: copies drift apart. C is wrong: the board must check before it connects. D is wrong: a model isn't a self-test. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html).

8. **A.** Every boot is a fresh, safe start. B is wrong: resuming a half move after a power fault is unsafe. C is wrong: conditions changed; the test must run. D is wrong: the board's safety can't wait for the cloud. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault).* Read: [ESP-IDF programming guide (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/).

9. **C.** A useful log turns surprises into tests. A is wrong: preferences aren't evidence. B is wrong: photos show wiring, not gaps. D is wrong: a raw log isn't analysis. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

10. **C.** Commands that move hardware need your approval each time. A is wrong: flashing changes what a physical device does. B is wrong: Claude may run it with your approval. D is wrong: the grader doesn't flash your board. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault).* Read: [espflash](https://docs.rs/crate/espflash/latest).

11. **D.** A failing board takes no commands. A is wrong: connecting isn't being healthy. B is wrong: revoking is drastic; refusing is enough. C is wrong: resending is queuing by another name. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

12. **D.** The Virtual track is complete and earns full marks. A is wrong: there is no hardware deduction. B is wrong: no borrowing is needed. C is wrong: the kit stays optional. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

</details>

## Submission checklist

- [ ] A power-on self-test catching six bench faults before anything moves
- [ ] The reference day on the bench (Kit) or a second simulated board with physical faults (Virtual)
- [ ] The Pico 2 W layer tested in CI
- [ ] `SIM-TO-REAL.md` with every gap, its fix and its test
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-19-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [Kit and costs](../docs/kit-and-costs.md)

---

[← Step 18](../step-18-ready-for-mhs/README.md) · [Roadmap](../README.md#roadmap) · [Step 20 →](../step-20-prove-it-works/README.md)
