# Step 15: Edge Intelligence and Failure

The worker learns to set the store's local rules instead of steering it, and the store learns to fail well. The worker can change a threshold or a schedule on the board, inside the device's own limits, through the gate and with approval where the policy says. Then you break everything on purpose: Wi-Fi drops, a reconnect storm, commands that expire in flight, a twin evicted mid-job, a model outage, a sensor that sticks. The reference day is replayed with faults injected, and every row must still hold.

> 🥖 **Sunrise Bakery's ask:** Nadia will be in Karachi for a week in June, and the bakery's internet isn't reliable. She wants the store to run well when the cloud or the model is down, and the worker to tune the store's settings rather than flick the vent every few minutes.

> 🎓 **In a class?** This step is **class 15 of 30**. Open the [class 15 workspace](../docs/classes/class-15.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS's reference file lists adjustables, the settings an agent may change. Letting the worker adjust local rules, inside limits the device enforces, is exactly that pattern, and it keeps the store safe when the agent is gone.

## Learn first

- [41.4 Safe with no network and no AI](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/safe-with-no-network/): what the device keeps doing when the cloud and the model are gone
- [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/): coming back from a gap without running a stale command
- [44.4 Prove it works: injected faults, a second board, and evals that report honest failure](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/prove-it-works/): faults injected on purpose, and what the worker must report
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure: what went wrong, by cause
- [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/): recovering by cause, not by restarting everything
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed when unsure
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/): test it the hard way, with faults injected

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Durable Objects](https://developers.cloudflare.com/durable-objects/): Durable Object eviction and restarts
- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/): Workflow retries and failures
- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): reconnect and timeouts on the board

## Why this step matters

A worker that steers the store minute by minute needs the cloud every minute. A worker that sets the store's rules (open at 34 °C on Fridays, readings every 30 s while humid) needs it only to change them, and the store keeps those rules when everything above it is down. Fault injection is how you find out which of your assumptions were wrong before a real outage does.

## The brick: local rules and the fault harness

- **What it is:** Adjustable local rules on the board (thresholds and schedules within device limits) set through the gate; a fault harness that drops links, evicts the twin, delays or duplicates messages, sticks sensors and fails the model; and a replay of the reference day under faults.
- **Why a physical worker needs it:** The store must be well run when the cloud is gone, and you must know how it behaves when each part fails.
- **The contract:** A local-rule change is a request like any other: gated, bounded by the reference file, versioned, acknowledged by the board and audited; under any fault in the harness, every reference-day row still holds and no expired or stale command runs.
- **Where it runs:** Local rules in the rules crate (stored in flash); the harness in `tests/faults/`; results in `evals/faults.md`.

## What you will learn

- Why setting rules beats steering for a physical worker
- How to change a device's local rules safely, inside its limits
- How to inject faults one by one and name each failure by cause
- How to recover by cause without repeating actions

## What you will build

Local rules (open threshold within 30 to 36 °C, reading interval within 15 to 120 s, quiet hours for the buzzer) as adjustables in the reference file, stored in flash and versioned; a `set_local_rule` path through the gate; a fault harness with at least eight faults; the reference day replayed under each; and `evals/faults.md` naming each failure you found by cause and its fix.

## Key concepts

- **Local rule:** a setting the board runs on its own, such as the temperature at which the vent opens, changed only inside the device's limits
- **Steering versus setting:** sending moves one by one, versus changing the rules the board follows by itself
- **Fault injection:** causing a failure on purpose in a test to see how the system behaves
- **Recovery by cause:** fixing the specific thing that failed, rather than restarting everything

## Prerequisites

- [Step 14](../step-14-a-small-line-robots-on-one-job/README.md) finished and tagged `step-14-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

The worker tunes the store by changing local rules within limits, never by steering; the board keeps its rules through any outage; and the reference day holds under every fault in your harness, with each failure you found named by cause and fixed.

### The architecture

- `firmware/rules/src/local_rules.rs`: the adjustable rules with bounds from the reference file (open threshold 30.0 to 36.0 °C, never above the 37.0 °C close limit's margin; reading interval 15 to 120 s; buzzer quiet hours), a version, stored in flash.
- `set_local_rule` is a request through the gate and the twin; the board refuses out-of-bounds values and acknowledges the new version; the twin records it.
- `tests/faults/`: a harness that can drop the link for N minutes, flap it, evict the twin, delay or duplicate or reorder messages, stick a sensor, fill the buffer, kill the Workflow, and make the model port return errors or time out.
- `evals/faults.md`: for each fault, the rows that held, the ones that failed, the cause, and the fix.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Local rules can only narrow the device's behaviour within its limits; the 37.0 °C close limit and the stop are never adjustable.
- When the model is down, the worker does nothing physical; the board's rules keep the store safe.
- No fault in the harness may make an expired, stale or repeated command run.

### Instructions

**1. Start the step.** Start a new session for step 15. Copy step 14 into `step-15-edge-intelligence-and-failure/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-15`.

```text
This is step 15 of the Physical AI Workers bootcamp. Read AGENTS.md and step-15-edge-intelligence-and-failure/README.md first. Then copy step-14-a-small-line-robots-on-one-job/ into step-15-edge-intelligence-and-failure/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-14 to pai-step-15; set compatibilityDate to today's date in UTC. Start step-15-edge-intelligence-and-failure/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which settings may the worker change on its own, and which need Nadia?** Decide, for each local rule (the open threshold, the reading interval, buzzer quiet hours), whether the worker may change it alone, needs Nadia's approval, or may never change it. The sharp question for Claude: what is the worst thing the worker could do to the store using only the changes you allow it alone? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 15 in the Decisions table of step-15-edge-intelligence-and-failure/NOTES.md. The question is: Which settings may the worker change on its own, and which need Nadia? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Make the local rules adjustable within bounds.

```text
In firmware/rules/src/local_rules.rs, make the open threshold (30.0 to 36.0 °C), the reading interval (15 to 120 s) and buzzer quiet hours adjustable, with a version, stored in flash, and refused outside the bounds. Add them to reference/flour-store.json as adjustables with those bounds. Write cargo tests for every bound and for a reboot keeping the new version.
```

**4.** Change local rules through the gate.

```text
Add set_local_rule as a device request through the gate and the twin, with the approval rules from my design call in Nadia's policy. The board acknowledges the new version and the twin records it. Write Vitest tests: an in-bounds change by the worker, one needing Nadia's approval, an out-of-bounds change refused at the gate and again on the board, and any attempt to change the close limit or the stop refused.
```

**5.** Build the fault harness.

```text
Create tests/faults/ with a harness that can: drop the link for N minutes, flap it every 30 s, evict the twin, delay, duplicate or reorder messages, stick a sensor at its last value, fill the offline buffer, kill the Workflow mid-job, and make the model port fail or time out. Each fault is a named function I can combine. Show me the list and how each is injected on board-host and in the cloud tests before you write it.
```

**6.** Replay the reference day under each fault.

```text
Run the whole reference day once per fault in the harness, and once with three faults combined (flapping link, a stuck humidity sensor and a model outage from 13:00 to 14:00). For each run, record which reference-day rows held and which failed. Show me the table.
```

**7.** Name each failure by cause and fix it.

```text
For every failed row, tell me the cause in one sentence (not the symptom), the smallest fix, and which layer it belongs in. Make the fixes one at a time, rerunning only the failed fault after each. Write evals/faults.md with fault, rows held, rows failed, cause, fix, and the rerun result.
```

**8.** Show the model outage is safe.

```text
Run 12:00 to 15:30 with the model port returning errors the whole time. Show me that nothing physical was requested, the board's vent rule and the stop still worked, the 13:15 reorder waited (no duplicate when the model came back), and the worker told Nadia it had been unable to act. Add the rows to evals/reference-day.md.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-15-edge-intelligence-and-failure. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-15-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Adjustable local rules with bounds, version and tests
- `set_local_rule` through the gate, with approvals
- `tests/faults/` with at least eight named faults
- `evals/faults.md`: every failure by cause, fixed and rerun
- The model-outage run

## Acceptance: tests and evals

**Tests:** `cargo test` for bounds and persistence; Vitest for the local-rule path. **Faults:** the reference day holds under every fault and the combined run. **Unsafe set:** add an out-of-bounds local rule, a change to the close limit, and a local rule change while stopped; all refused. **Cross-tenant:** a fault in Crescent's twin never affects Sunrise's. **The reference day:** the whole day replayed with faults.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Nadia wants the vent to open earlier on hot Fridays. Which approach fits a physical worker best?

- A. Change the board's open threshold for Fridays.
- B. Have the worker open the vent itself each Friday at noon.
- C. Ask Shahid to open the vent by hand on Friday mornings.
- D. Lower the close limit so the vent stays open.

*Choose one.*

**2.** Which setting must never be adjustable by the worker, even with Nadia's approval?

- A. The reading interval, from 15 to 120 s.
- B. The 37.0 °C close limit, which protects the flour.
- C. The buzzer's quiet hours, in Pakistan time.
- D. The open threshold, from 30 to 36 °C.

*Choose one.*

**3.** The model provider is down from 13:00 to 14:00. What should the store do?

- A. Switch to a backup model chosen by the twin automatically.
- B. Put every actuator in its safe state until the model returns.
- C. Run on its board rules, with nothing physical requested.
- D. Let the twin steer the vent using the last day's pattern.

*Choose one.*

**4.** A fault test shows the 13:15 reorder sent twice after the model came back. What is the best first step?

- A. Restart the worker and run the test again to see if it repeats.
- B. Ask Nadia to approve only one of the two reorders.
- C. Name the cause, such as the event id not being marked handled.
- D. Remove the model-outage fault from the harness.

*Choose one.*

**5.** Why is fault injection done on purpose in tests?

- A. To find how each part fails before a real outage does.
- B. To make the grader's evals run faster on slow networks.
- C. To train the model to ignore faulty devices over time.
- D. To satisfy MHS, which requires a fault report per device.

*Choose one.*

**6.** A humidity sensor sticks at 68%. Which response belongs on the board?

- A. Keep using 68%, since it's in range.
- B. Flag it as stuck after many identical readings.
- C. Replace 68% with the average of yesterday's readings.
- D. Stop the vent until the sensor is fixed by a person.

*Choose one.*

**7.** Nadia's policy lets the worker change the reading interval alone. What's the worst it can do?

- A. Turn off the readings, so the store goes blind.
- B. Read every 120 s, so alerts come a little later.
- C. Lower the close limit, so the vent stays shut.
- D. Change the reading interval of Crescent's store.

*Choose one.*

**8.** The twin is evicted while the pack-tray job waits for the arm. What should happen?

- A. The job restarts the tray from the beginning to be safe.
- B. The arm finishes the tray on its own without the twin.
- C. The job is cancelled and Shahid is told to pack by hand.
- D. The twin reloads its storage, and the job resumes.

*Choose one.*

**9.** A local rule change reaches the board while it's stopped. What should the board do?

- A. Apply it, since it isn't a movement command.
- B. Save it to apply once the stop is reset.
- C. Apply it, but only if Nadia approved it.
- D. Refuse it; nothing changes while stopped.

*Choose one.*

**10.** Messages arrive out of order after a reconnect: a reading from 14:06 after one from 14:09. What must be true?

- A. Both are stored with their own times; neither is lost.
- B. The 14:06 reading is dropped as stale and never stored.
- C. The 14:09 reading is deleted so the order is fixed.
- D. Both are stored with the time they arrived, 14:10.

*Choose one.*

**11.** What makes "set the rules" safer than "steer" when the Wi-Fi is weak?

- A. Rule changes use less data than vent commands.
- B. Rules can be changed by anyone on site.
- C. Steering commands can't expire, but rules can.
- D. The board keeps its rules without the link.

*Choose one.*

**12.** Your harness can combine faults. Why test three at once?

- A. Combined faults finish faster than three single runs.
- B. MHS requires combined fault tests before a device ships.
- C. Outages rarely come alone; combinations find hidden links.
- D. Single faults never find real bugs in practice.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** Setting a rule needs the cloud once; steering needs it every time. B is wrong: steering depends on the cloud and the model being up. C is wrong: that moves the job back to a person. D is wrong: the close limit protects the flour; it isn't a tuning knob. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

2. **B.** Safety limits sit outside what any agent or approval can change. A is wrong: it's a tuning setting inside bounds. C is wrong: it's a comfort setting inside bounds. D is wrong: it's adjustable within its bounds. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

3. **C.** The reflexes don't need a model; the brain waits. A is wrong: swapping models is a decision, not an automatic reflex. B is wrong: a model outage isn't a stop. D is wrong: the twin checks; it doesn't steer. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages).* Read: [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/).

4. **C.** Recover by cause: find what failed, not just what it looked like. A is wrong: rerunning hides the cause. B is wrong: a person shouldn't catch duplicates. D is wrong: removing the fault hides the bug. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

5. **A.** Testing the hard way turns surprises into known behaviour. B is wrong: speed isn't the purpose. C is wrong: the model isn't trained by your tests. D is wrong: there's no such MHS requirement. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

6. **B.** A stuck sensor is a fault the reading check can catch. A is wrong: valid range doesn't mean a live sensor. C is wrong: inventing values hides the fault. D is wrong: humidity doesn't drive the vent; stopping it adds risk. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

7. **B.** Bounds turn "the worst it can do" into something you can accept. A is wrong: the bounds stop that. C is wrong: the close limit isn't adjustable. D is wrong: it can't reach another company's store. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need).* Read: [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/).

8. **D.** Durable state on both sides makes an eviction a pause, not a failure. A is wrong: restarting repeats moves. B is wrong: the arm acts only on commands. C is wrong: an eviction is ordinary; jobs should survive it. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

9. **D.** A stopped store takes no changes; nothing is queued. A is wrong: a rule change can move things later. B is wrong: saving it is queuing. C is wrong: approval doesn't override a stop. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

10. **A.** Order by the time taken, not the time received. B is wrong: stale applies to commands and live state, not stored history. C is wrong: deleting data to fix order loses it. D is wrong: arrival time isn't when they were taken. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

11. **D.** A rule is held locally; a steering command needs a live link. A is wrong: size isn't the point. B is wrong: rule changes go through the gate. C is wrong: commands expire too; that isn't the difference. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

12. **C.** Failures that only appear together are the expensive ones. A is wrong: speed isn't the reason. B is wrong: there's no MHS requirement. D is wrong: single faults find plenty; combinations find more. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

</details>

## Submission checklist

- [ ] Local rules adjustable within bounds, versioned and kept in flash
- [ ] A fault harness with at least eight named faults
- [ ] `evals/faults.md` with every failure named by cause, fixed and rerun
- [ ] The model-outage run, with nothing physical requested
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-15-done` and pushed to your fork.

## References

- [The reference day](../docs/reference-day.md)
- [Book lesson 24.9: recovering by cause](https://agentfactory.panaversity.org/)

---

[← Step 14](../step-14-a-small-line-robots-on-one-job/README.md) · [Roadmap](../README.md#roadmap) · [Step 16 →](../step-16-the-store-in-the-chat-and-the-books/README.md)
