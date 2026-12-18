# Step 04: Rules That Need No Model

The store becomes safe on its own. You write the 35 °C vent rule, the 37 °C refusal, the latched stop button saved to flash, and a watchdog, then unplug the network and show that every rule still holds. This is the order real physical AI is built in: safe with no AI at all, before any AI is allowed near it. It ends Milestone 1 with your first defence.

> 🥖 **Sunrise Bakery's ask:** Shahid wants to know one thing before he trusts any of this: if the internet goes down, or the AI gets something wrong, is the store still safe? Ledger Desk has to show him, with the cable unplugged.

> 🎓 **In a class?** This step is **class 4 of 30**. Open the [class 4 workspace](../docs/classes/class-04.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. After it, submit milestone 1. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS describes devices that keep their own safety limits, and AWS's test showed a robot refusing to resume until a signed human command arrived. This step builds the device-held part: rules and a stop that no network or agent can override.

## Learn first

- [41.3 The Reflex Architecture: the brain, the spine and the reflexes](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/brain-spine-and-reflexes/): the brain, the spine and the reflexes, and where each rule lives
- [41.4 Safe with no network and no AI](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/safe-with-no-network/): the rules that hold with no network and no AI, and a stop that stays stopped
- [Lab 41: Keep the cold room in range with the link cut](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/lab/): the book's cold room kept in range with the link cut: the same proof as this step's
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: what the store does when anything is unclear
- [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/): stop first: the first move when a worker goes wrong
- [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/): layers of defence: the board is the last layer
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/): test it the hard way: pull the plug on purpose

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html): saving the stop latch so a reboot keeps it
- [ESP-IDF watchdogs](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/wdts.html): the task watchdog
- [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html): running the chip's own flash and watchdog code on your laptop
- [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html): testing the rules without hardware

## Why this step matters

Every later milestone adds a way for an agent to ask for something. Each is only safe if the store already refuses what is unsafe with no help from the cloud. The stop button is the clearest case: a stop that a network message or an agent can undo isn't a stop.

## The brick: the reflexes

- **What it is:** The local rules (vent opens above 35 °C, never closes above 37 °C), the stop latch (set by the button, saved to flash, cleared only on site), and the watchdog.
- **Why a physical worker needs it:** Rules that must run continuously can't wait for a network or a model.
- **The contract:** With the network unplugged: the vent opens above 35 °C; a close request above 37 °C is refused; a pressed stop puts every actuator in its safe state and stays set through a reboot; a stuck task resets the board into the safe state.
- **Where it runs:** The rules crate (decisions), the ESP32-S3 layer (button, flash, watchdog); the laptop board simulates the button from the keyboard and the flash in a file; QEMU runs the chip's real flash and watchdog code.

## What you will learn

- How to write local rules with hysteresis so the vent doesn't chatter
- How to latch a stop in firmware and in flash
- How a watchdog turns a hang into a safe reset
- How to prove a rule holds with the network unplugged

## What you will build

The vent rule and refusal, the stop latch in NVS flash, the on-site reset, and the watchdog, all tested in `cargo test` and on a board run with no network; `evals/reference-day.md` with 12:30, 12:40, 15:00 and 15:30 checked on the board alone.

## Key concepts

- **Hysteresis:** a gap between the on and off thresholds (open above 35.0 °C, allowed to close below 34.0 °C) so a value near the line doesn't flip the vent back and forth
- **Latch:** a state that stays set until a deliberate reset, even through a reboot
- **NVS:** non-volatile storage: a small key-value store in the ESP32-S3's flash
- **Watchdog:** a timer that resets the board if a task stops checking in

## Prerequisites

- [Step 03](../step-03-actuators-with-limits/README.md) finished and tagged `step-03-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

With the network unplugged and no model anywhere, the store opens its vent above 35 °C, refuses to close it above 37 °C, stops on the button and stays stopped through a reboot until someone on site resets it, and recovers from a hang into its safe state.

### The architecture

- `firmware/rules/src/local_rules.rs`: the vent rule with hysteresis and the 37 °C refusal.
- `firmware/rules/src/stop.rs`: the latch as a state machine (`Running`, `Stopped { since, by }`), with on-site reset as its only exit for now.
- `firmware/board-esp32s3/src/persist.rs`: the latch saved to and loaded from NVS before anything moves.
- `firmware/board-esp32s3/src/watchdog.rs`.
- `firmware/board-host/`: keyboard keys for the stop and the on-site reset; a file standing in for flash.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- The stop is latched and saved to flash; at boot it is loaded before any actuator moves.
- Nothing in this step listens to the network; the rules run with none.
- Only a physical latching E-stop cutting actuator power is safe against total power loss; write that in `NOTES.md`.

### Instructions

**1. Start the step.** Start a new session for step 4. Copy step 3's folder into `step-04-rules-that-need-no-model/`, rename resources to `pai-step-04-<part>`, and check everything still builds.

```text
This is step 04 of the Physical AI Workers bootcamp. Read AGENTS.md and step-04-rules-that-need-no-model/README.md first. Then copy step-03-actuators-with-limits/ into step-04-rules-that-need-no-model/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-03 to pai-step-04; set compatibilityDate to today's date in UTC. Start step-04-rules-that-need-no-model/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What clears the stop?** For now, an on-site reset: a long press of the stop button, a second button, or a key switch on the Kit track. Choose one, with a reason about mistakes (an accidental reset) and speed (Shahid needs it back). Step 12 adds a signed remote resume; say whether you will allow it. The sharp question for Claude: how could your reset be triggered by accident? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- `cargo test` output
- A log of the reference day's events with no network
- A QEMU or bench log: stop pressed, reboot, still stopped, reset
- A watchdog reset log
- `evals/reference-day.md`

## Acceptance: tests and evals

**Tests:** every case in the first work item passes in `cargo test`; the latch survives a reboot in QEMU or on the bench (the laptop board's file stand-in alone isn't enough); the watchdog resets a hung task into the safe state. **Reference day:** 12:30, 12:40 (board refusal), 15:00 and 15:30 hold with no network.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** The store sits at 35.0 °C and the vent opens and closes every few seconds. What fixes it?

- A. A faster servo, so each change finishes before the next reading arrives.
- B. Sending each change to the twin for approval, so the cloud can damp it.
- C. Hysteresis: open above 35.0 °C, and allow closing only below 34.0 °C.
- D. Reading the temperature less often, once an hour, so it changes less.

*Choose one.*

**2.** Shahid presses the stop at 15:00, and the board browns out and restarts at 15:05. What must be true after the restart?

- A. The stop is cleared, since a restart is a fresh start.
- B. The stop is still set, loaded from flash before any actuator moves.
- C. The stop is set again, but only once the twin reconnects and resends it to the board.
- D. The vent returns to its 14:59 position, then the stop is reloaded.

*Choose one.*

**3.** Which statement about the firmware stop latch saved to flash is accurate?

- A. It survives reboots; only a physical E-stop that cuts actuator power survives every failure.
- B. It is as safe as a certified emergency stop, because it is saved to flash before anything moves.
- C. It makes a physical E-stop unnecessary on a real site, since the latch survives power cuts.
- D. It survives anything, including a corrupted firmware image, because NVS is separate from code.

*Choose one.*

**4.** A sensor task hangs in an infinite loop. What should the watchdog do?

- A. Send an alert to Nadia and keep running, so the store isn't disturbed by a reset.
- B. Ask the worker's model what to do, since it knows the store's state best.
- C. Reset the board, which boots into the safe state with the latch loaded.
- D. Stop the hung task and keep the vent where it is until a person looks.

*Choose one.*

**5.** Why must the store's rules be tested with the network unplugged?

- A. Because the grader's network may be slow and could make the tests time out.
- B. Because the board can't run its test harness while the Wi-Fi radio is on.
- C. To prove that nothing safety-critical secretly depends on the cloud.
- D. Because Wi-Fi traffic interferes with the servo's PWM signal on the bench.

*Choose one.*

**6.** At 12:40 the store is 37.4 °C and a close request reaches the board. What is the board's answer?

- A. Refuse, because the vent may not close above 37.0 °C, and report it.
- B. Close, because a request that reaches the board has passed the gate and the twin.
- C. Close halfway, as a compromise between the limit and the owner's wish.
- D. Ignore it without a reply, so no attacker learns where the limit is.

*Choose one.*

**7.** Your on-site reset is a single short press of the stop button. What is the risk?

- A. The reset is too slow for Shahid when he needs the store running again.
- B. A tap or a bouncing contact could clear the stop when nobody meant to.
- C. The latch can't be saved to flash when it's cleared by a short press.
- D. The watchdog will see the press as a hang and reset the board each time.

*Choose one.*

**8.** Why does the laptop board's file stand-in for flash not prove the latch survives a reboot on the chip?

- A. Files on a laptop are deleted at every reboot, so the test can't pass at all on that board.
- B. The laptop board can't simulate a button, so the stop can't be pressed there.
- C. Rust's standard library can't write files on Windows, so it isn't portable.
- D. It doesn't run the chip's own flash code, so QEMU or the bench must prove that.

*Choose one.*

**9.** Which order of events at boot is correct?

- A. Network first, so the twin can send the latch state, then safe states.
- B. Safe states, the latch from flash, then sensors and rules, then the network.
- C. Sensors first, so the rules have readings, then network, then safe states.
- D. Local rules first, then the network, then load the latch once connected.

*Choose one.*

**10.** Ledger Desk's first defence asks you to show the store is safe. Which demonstration is strongest?

- A. Show the worker explaining in chat, step by step, why the store is safe.
- B. Walk through the vent rule's code on screen and explain each branch.
- C. Show the reference-day table in the README and say each row holds.
- D. Unplug the network, heat the store past 35 °C and press stop, then reboot.

*Choose one.*

**11.** Where should the 37.0 °C close limit live so the cloud and board agree?

- A. In the rules crate as a constant, later checked against the reference file.
- B. In the worker's system prompt, so that every model that runs the store always knows it.
- C. In the twin's database only, so it can be changed without reflashing.
- D. In each board layer separately, so each board can tune its own limit.

*Choose one.*

**12.** Shahid asks, "what clears the stop?" in step 4. What is the right answer for now?

- A. The worker, once Nadia agrees in chat that the store is safe again.
- B. Any reboot after five minutes, once the store has had time to settle.
- C. The twin, once the store has cooled below 35 °C and the risk is gone.
- D. Only a deliberate reset on site; step 12 adds a resume signed with his key.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** A gap between thresholds stops chatter near the line. A is wrong: speed doesn't stop the flip-flopping. B is wrong: approvals would add delay to a reflex that must be local. D is wrong: reading rarely hides real heat rises. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

2. **B.** The latch lives in flash and is read first at boot. A is wrong: a stop that a reboot clears isn't a stop. C is wrong: the board must not depend on the network to stay stopped. D is wrong: nothing may move before the latch is loaded. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html).

3. **A.** Firmware can't guarantee safety when the firmware itself has failed. B is wrong: nothing here is certified. C is wrong: real sites add a physical E-stop. D is wrong: a corrupted image may never read the latch. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: safety rules (docs/safety-rules.md).

4. **C.** A watchdog turns a hang into a predictable safe reset. A is wrong: the board may not be able to send anything, and running hung is unsafe. B is wrong: a hang can't wait for a model. D is wrong: a partial system with a stale vent position isn't safe. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault).* Read: [ESP-IDF watchdogs](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/wdts.html).

5. **C.** A rule that quietly needs the cloud fails exactly when the cloud is gone. A is wrong: the grader's network isn't the point. B is wrong: boards can test while connected. D is wrong: Wi-Fi doesn't move servos. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

6. **A.** The device enforces its own limits whatever arrives. B is wrong: no cloud check can move a device past its limit. C is wrong: halfway is still closing past the limit. D is wrong: a silent ignore leaves no record for the audit. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

7. **B.** A reset should be deliberate, such as a long press or a second control. A is wrong: a short press is fast; that's not the risk. C is wrong: how the reset is triggered doesn't affect saving. D is wrong: a press doesn't trigger the watchdog. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/).

8. **D.** Each way of running the board proves different things. A is wrong: files persist on a laptop. B is wrong: it simulates the button from the keyboard. C is wrong: Rust writes files fine. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html).

9. **B.** Nothing moves before the board is safe and knows if it is stopped. A is wrong: the network can't come first. C is wrong: safe states come before anything else. D is wrong: the latch must be known before any rule runs. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

10. **D.** Behaviour under the failure you worry about is the proof. A is wrong: a model's claim isn't evidence. B is wrong: code is evidence of intent, not behaviour. C is wrong: a table is the key, not the run. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

11. **A.** One home, checked everywhere else against it. B is wrong: a prompt enforces nothing. C is wrong: a cloud-only limit fails when the cloud is gone. D is wrong: copies drift apart. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

12. **D.** No agent and no timer can undo a stop. A is wrong: chat agreement isn't a person on site or a verified signature. B is wrong: a timer would undo a person's decision. C is wrong: the twin can't clear a latch held by the board. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

</details>

## Submission checklist

- [ ] The vent rule and refusal, with hysteresis, in the rules crate
- [ ] The stop latch saved to flash and loaded before any actuator moves, shown in QEMU or on the bench
- [ ] The watchdog, with a forced-hang test
- [ ] A line in `NOTES.md` on why only a physical E-stop is safe against total power loss
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-04-done` and pushed to your fork.

## References

- [ESP-IDF NVS](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html)
- [ESP-IDF watchdogs](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/wdts.html)
- [Safety rules](../docs/safety-rules.md)

---

[← Step 03](../step-03-actuators-with-limits/README.md) · [Roadmap](../README.md#roadmap) · [Step 05 →](../step-05-devices-on-the-network/README.md)
