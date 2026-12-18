# Step 28: A Fleet You Can Watch

One board you can watch on a serial log. Twenty boards across three sites you can't. Each board now sends its health to the twin (version, uptime, free memory, reset reason, signal strength, rollbacks) and a crash report from the last crash, saved to flash by ESP-IDF's core dump. A fleet view shows every board at a glance, and a staged rollout runs as a Workflow that goes from one board to a tenth to all, and stops itself when crashes, rollbacks or missing heartbeats pass a limit.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk now has boards at Gulberg, Johar Town and the packing business. Nadia's question is simple: are all my devices healthy right now? Ledger Desk's is harder: can we update twenty boards on a Friday without anyone watching?

> 🎓 **In a class?** This step is **class 28 of 30**. Open the [class 28 workspace](../docs/classes/class-28.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS describes devices that agents can discover and query. A board that reports its own health in a fixed shape is discoverable in the same spirit, and a rollout that stops itself is the owner keeping control when agents act at scale.

> 🔒 **Production firmware.** Milestone 7 makes the board fit for a real site. On the Virtual track the update, rollback and lock-down logic is a state machine in the `rules` crate (tested with `cargo test`) and runs for real in Espressif's QEMU, which emulates the flash and, with ESP-IDF's virtual eFuses, the security settings. On the Kit track you may also run it on a board you are willing to lock.

## Learn first

- [45.4 Locked-down boards and a fleet you can watch](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/locked-down-boards-and-a-fleet/): a fleet you can watch: health, crash reports and what the view shows
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): metrics you can defend: health a client can read
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure: crash reports by cause
- [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/): checks in CI and in the rollout
- [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/): the rollout as a durable Workflow

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF core dump](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/core_dump.html): ESP-IDF core dumps
- [ESP-IDF watchdogs](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/wdts.html): watchdogs and reset reasons
- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/): the staged rollout as a Workflow
- [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview): the fleet view as an MCP App

## Why this step matters

Fleets fail quietly: a slow memory leak, a board that reboots every night, an update that works on nineteen boards and loops on the twentieth. Without health you only learn from the client. With health, crash reports and a rollout that stops itself, you learn first, and a bad update reaches one board, not all of them.

## The brick: fleet health and staged rollout

- **What it is:** A health message in a fixed Zod schema from every board; the last crash's core dump sent on the next boot; a fleet view tool and MCP App; and a rollout Workflow with stages and automatic halt rules.
- **Why a physical worker needs it:** Many boards on many sites must be watched without someone reading logs, and updated without one bad image reaching them all.
- **The contract:** Every board reports health on a schedule and after every boot; a missing heartbeat is a finding; a rollout advances only when the stage's boards are healthy for a set time; it halts and stays halted on any limit, until a person resumes it through the gate.
- **Where it runs:** The board's health and core-dump modules, the twin's health store, a fleet tool and App in the MCP server, and the rollout Workflow.

## What you will learn

- What health a board should send, and how often
- How to capture, send and read a crash report from a board
- How to run a staged rollout that stops itself
- How to show a fleet's state to an owner and to the worker

## What you will build

Health messages from every board, a core-dump partition and the upload of the last crash on boot, a twin store for health with missing-heartbeat findings, a `fleet_status` tool and a fleet view App, and a rollout Workflow (one board, then a tenth, then all) with halt rules; tested on a simulated fleet of twenty boards on your laptop with one board given a bad build that crashes every few minutes.

## Key concepts

- **Heartbeat:** a small health message a board sends on a schedule, so silence itself is a signal
- **Core dump:** a copy of the board's memory at the moment it crashed, saved to flash and read later
- **Reset reason:** why the board last restarted: power on, watchdog, crash, brownout or an update
- **Staged rollout:** updating a few boards, checking them, then more, so a bad image stops early
- **Halt rule:** a limit (crashes, rollbacks, silence) that stops a rollout on its own

## Prerequisites

- [Step 27](../step-27-locked-down-boards/README.md) finished and tagged `step-27-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Every board's health and last crash visible in one place; a missing board noticed within minutes; and a rollout that reaches one board, then a tenth, then all, and halts on its own when a stage goes bad, staying halted until a person resumes it.

### The architecture

- Board: a health module that sends version, uptime, free heap and its low-water mark, reset reason, signal strength, rollbacks and the last command id, every five minutes and after each boot; a core-dump partition and an upload of the last dump, once, on boot.
- `contracts/health.ts`: the health schema in Zod, shared by the twin and the simulated fleet.
- The twin: the latest health per board, a finding for a heartbeat missed twice, and a daily summary per site.
- The MCP server: a `fleet_status` tool (by company, read-only) and a fleet view App.
- `cloud/src/rollout/`: a Workflow with stages, wait times and halt rules; resume goes through the gate.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- A rollout halts on its own and stays halted; only a person resumes it, through the gate.
- Health and crash reports carry no secrets: no keys, passwords or command contents.
- Fleet views are per company; Crescent never sees Sunrise's boards.
- A health message is untrusted input, checked by the schema.

### Instructions

**1. Start the step.** Start a new session for step 28. Copy step 27 into `step-28-a-fleet-you-can-watch/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-28`.

```text
This is step 28 of the Physical AI Workers bootcamp. Read AGENTS.md and step-28-a-fleet-you-can-watch/README.md first. Then copy step-27-locked-down-boards/ into step-28-a-fleet-you-can-watch/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-27 to pai-step-28; set compatibilityDate to today's date in UTC. Start step-28-a-fleet-you-can-watch/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What stops a rollout, and how long must a stage be healthy before the next?** Set the halt rules (crash count, rollbacks, missed heartbeats, free-memory floor) and the wait at each stage. The sharp question for Claude: which slow failure would get past your wait times and reach every board? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 28 in the Decisions table of step-28-a-fleet-you-can-watch/NOTES.md. The question is: What stops a rollout, and how long must a stage be healthy before the next? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Send health from every board.

```text
Write the board's health module: version, uptime, free heap and its low-water mark, reset reason, signal strength, rollbacks and the last command id, every five minutes and after each boot, in the schema in contracts/health.ts. Add it to the laptop board and QEMU. Show me a health message and check it carries no secret.
```

**4.** Capture and send crash reports.

```text
Add a core-dump partition and turn on ESP-IDF's core dump to flash. On boot, if there's a dump, send it to the twin once and clear it. Plant a crash in QEMU (a deliberate panic behind a test command that only the bench tool can send), then show me the dump decoded with the right tool, pointing at the line that crashed.
```

**5.** Watch for silence.

```text
In the twin, keep the latest health per board and raise a finding when a board misses two heartbeats, once, not every five minutes. Add a daily summary per site for Nadia. Write tests and run them with a board that stops sending.
```

**6.** Show the fleet.

```text
Add a read-only fleet_status tool and a fleet view MCP App: every board for the caller's company with its site, version, health, last crash and any finding. Test that a Crescent user sees none of Sunrise's boards. Show it in Claude and in ChatGPT.
```

**7.** Build the staged rollout.

```text
Write cloud/src/rollout/ as a Workflow: one board, wait; a tenth of the fleet, wait; then the rest. Before each stage it checks my halt rules from the design call; if any is broken, it halts, records why, tells the owner, and stays halted until a person resumes it through the gate. Write tests for each halt rule and run them.
```

**8.** Roll a bad build across a simulated fleet.

```text
Start a simulated fleet of twenty boards on my laptop across three sites. Roll out a good build, then a bad build that crashes every few minutes on one board model only. Show me the rollout halting, how many boards got the bad build, the crash reports, and the rollbacks. Then try to resume as a viewer and as the owner, and show me what happens.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-28-a-fleet-you-can-watch. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-28-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The health module and schema
- A decoded crash report from QEMU
- Missed-heartbeat findings and the daily summary
- `fleet_status` and the fleet view in Claude and ChatGPT
- The rollout Workflow with its halt-rule tests
- The twenty-board run with a bad build, halted

## Acceptance: tests and evals

**Health:** every board, on schedule and after boot, no secrets. **Silence:** a missing board found within two heartbeats, once. **Rollout:** halts on every halt rule, stays halted, resumes only through the gate; the bad build reaches no more than the first stage. **Tenant isolation:** the fleet view is per company. **The reference day:** holds while health is sent.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why is a missed heartbeat a finding in itself?

- A. Heartbeats carry the board's readings.
- B. The twin can't send commands without them.
- C. It means the model has stopped working.
- D. Silence can mean a dead or stolen board.

*Choose one.*

**2.** What should a health message never carry?

- A. The firmware version the board is currently running.
- B. Keys, passwords or command contents.
- C. The board's last reset reason.
- D. The free heap's low-water mark.

*Choose one.*

**3.** A rollout halts at the first stage. Who can resume it?

- A. A person with the right, through the gate.
- B. The Workflow, once the board has rebooted.
- C. The worker, after checking the crash report.
- D. Anyone who can see the fleet view.

*Choose one.*

**4.** Which failure might pass short wait times and reach every board?

- A. A slow memory leak that crashes after two days.
- B. A crash on the first boot of the new image.
- C. A failed self-test that rolls back at once.
- D. An image the board refuses as unsigned.

*Choose one.*

**5.** The board crashed last night. Where is the evidence?

- A. In the serial log, on the board's USB port, if anyone looked.
- B. In the model's memory of the store.
- C. In the core dump sent to the twin on boot.
- D. In the last command the twin sent.

*Choose one.*

**6.** Why send the last crash once and then clear it?

- A. Because the flash can store only one byte of a dump at a time.
- B. Because the twin rejects any second message.
- C. So the board can't crash the same way again.
- D. So one crash isn't counted again on each boot.

*Choose one.*

**7.** A Crescent user calls `fleet_status`. What should they see?

- A. Every board on every site, but with Sunrise's names hidden.
- B. Every board's version, but no health.
- C. Nothing, since fleets are admin-only.
- D. Only Crescent's own boards, nothing else.

*Choose one.*

**8.** The bad build crashes only one board model. What should a good first stage include?

- A. Only the newest board, since it's the fastest.
- B. At least one board of every model in the fleet.
- C. Only the board at the owner's home site.
- D. Whichever board is online first that day.

*Choose one.*

**9.** A board sends a health message with an unknown field. What happens?

- A. The twin stores it, since more data helps.
- B. The worker reads the extra field to learn.
- C. The schema check refuses it and records why.
- D. The board is revoked at once.

*Choose one.*

**10.** How often should the twin raise the missing-board finding?

- A. Every five minutes, for as long as the board stays missing.
- B. Once a day, in the site's daily summary.
- C. Once, when the board misses two heartbeats.
- D. Only when the owner opens the fleet view.

*Choose one.*

**11.** Which belongs in a rollout's halt rules?

- A. The model's opinion of the new version.
- B. Rollbacks above a set number in a stage.
- C. How long the build took on your laptop.
- D. The number of lines changed in the release.

*Choose one.*

**12.** Why run the rollout as a Workflow?

- A. It waits for days and survives restarts.
- B. Workflows send updates faster than the twin.
- C. Only a Workflow may talk to boards.
- D. It removes the need for the gate.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** Silence is a signal. A is wrong: readings travel separately. B is wrong: commands don't depend on heartbeats. C is wrong: the model isn't involved. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

2. **B.** Health is for watching, not secrets. A is wrong: versions belong in health. C is wrong: reset reasons belong in health. D is wrong: memory belongs in health. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

3. **A.** Halts stay until a person decides. B is wrong: auto-resume defeats the halt. C is wrong: the worker proposes; a person resumes. D is wrong: viewing isn't authority. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/).

4. **A.** Slow failures need longer stages or memory floors. B is wrong: first-boot crashes halt stage one. C is wrong: rollbacks are caught at once. D is wrong: refusals never install. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

5. **C.** Core dumps survive the crash. A is wrong: nobody was reading the serial port. B is wrong: the model doesn't see crashes. D is wrong: a command isn't a crash report. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

6. **D.** Count each crash once. A is wrong: the partition holds a full dump. B is wrong: the twin takes many messages. C is wrong: clearing doesn't fix the bug. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

7. **D.** Fleet views are per company. A is wrong: hidden names still leak boards. B is wrong: versions still leak boards. C is wrong: Crescent may see its own. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.13 Proving the sign-in keeps companies apart](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/proving-the-sign-in-keeps-companies-apart/).

8. **B.** Stage one should cover the fleet's variety. A is wrong: one model can miss the bug. C is wrong: the owner's site isn't representative. D is wrong: chance coverage isn't a plan. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/).

9. **C.** Health is untrusted input. A is wrong: unknown fields aren't trusted. B is wrong: the model never reads raw health. D is wrong: revoking is too strong for one message. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/).

10. **C.** Alert once, clearly. A is wrong: repeats become noise. B is wrong: a day is too slow. D is wrong: nobody may open it. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

11. **B.** Halt on evidence from the boards. A is wrong: opinion isn't evidence. C is wrong: build time doesn't show health. D is wrong: size doesn't show health. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

12. **A.** Long, ordered jobs belong in a Workflow. B is wrong: speed isn't the reason. C is wrong: the twin talks to boards. D is wrong: the gate still applies. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device).* Read: [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/).

</details>

## Submission checklist

- [ ] Health from every board in the shared schema, no secrets
- [ ] A crash report captured, sent and decoded
- [ ] The fleet view per company, in Claude and ChatGPT
- [ ] A staged rollout that halted on a bad build in a twenty-board run
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-28-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)

---

[← Step 27](../step-27-locked-down-boards/README.md) · [Roadmap](../README.md#roadmap) · [Step 29 →](../step-29-ready-for-production/README.md)
