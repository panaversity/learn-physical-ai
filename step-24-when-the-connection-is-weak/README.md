# Step 24: When the Connection Is Weak

The bakery's internet drops for two hours, from 16:00 to 18:00. The site must keep running safely, keep every reading, and come back without running anything stale or storing anything twice. The gateway stores and forwards readings in a small database, runs a few site-wide rules the twin gave it in advance, and reconciles with the twin when the link returns, with every local action in the audit.

> 🥖 **Sunrise Bakery's ask:** In June the bakery's line goes down most afternoons when the area's power is cut and the backup router reboots. Nadia doesn't want to lose the afternoon's records, and she wants the cold room and the store looked after while nobody can reach them.

> 🎓 **In a class?** This step is **class 24 of 30**. Open the [class 24 workspace](../docs/classes/class-24.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS says devices keep their own safety limits. A site that keeps its rules and its records with no link above it is the same promise for a whole site, and it is what any standard will expect of a real factory floor.

> 🍞 **The site from here on.** Sunrise's Gulberg outlet now has a back kitchen beside the flour store: a proofing room with its own board, a cold-room door switch, and two battery temperature tags that ride in the delivery crates. That is too many devices, on too weak a link, for every one to dial the cloud alone. Steps 22 to 24 put a gateway at the site; the flour store's board moves behind it.

## Learn first

- [45.2 Store and forward: a site that survives a weak connection](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/store-and-forward/): store and forward: a site that keeps every reading through an outage
- [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/): time on a weak link: readings keep their own time
- [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/): two kinds of durability: the gateway's buffer and the twin's state
- [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/): the handoff that can go wrong: reconciling after a gap
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: what the site does when it can't ask
- [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/): recovering by cause

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/): the twin's WebSocket and reconnects
- [MQTT 5 (OASIS)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html): MQTT 5 sessions and message expiry

## Why this step matters

Most physical-AI demos assume the network is always there. Real sites lose it for hours. The difference between a toy and a product is what happens then: no reading lost, no reading stored twice, no command run late, the site kept safe by rules agreed in advance, and a clean account afterwards of what the site did alone.

## The brick: store-and-forward and site rules

- **What it is:** A buffer on the gateway (SQLite through Node.js's built-in `node:sqlite`) that keeps every reading with its id until the twin confirms it; a small set of site rules the twin gives the gateway in advance; and a reconciliation run when the link returns.
- **Why a physical worker needs it:** A site that loses its link must keep safe and keep its records, and come back without a gap or a double count.
- **The contract:** Readings are kept until confirmed and stored once; commands expire and are never queued; site rules are only those the twin sent, inside every device's limits; every local action is reported and audited on reconnect.
- **Where it runs:** `gateway/src/buffer/`, `gateway/src/site-rules/` and the twin's reconcile handler.

## What you will learn

- How to store and forward readings with ids so none is lost or doubled
- Which rules a gateway may run alone, and where they come from
- How to reconcile the twin and the site after a long gap
- How to test a two-hour outage in minutes

## What you will build

A buffer on the gateway that survives a restart and a power cut; site rules sent by the twin (the cold-room door open more than five minutes sounds the buzzer; the flour store's own rules stay on its board); a reconcile handler in the twin that takes the buffered readings and the gateway's local actions and updates reported state; and the reference day with a two-hour outage from 16:00 to 18:00, run at speed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-gateway-site-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-gateway-site-light.png">
  <img src="../assets/diagram-gateway-site-light.png" alt="One gateway for a site of many devices. The worker, MCP server and gate (check 1) and the site twin (check 2) are unchanged. The gateway, on a Pi Zero 2 W or your laptop, holds one secure WebSocket to the twin with its own revocable key, checks every command against each device's reference file, runs a Mosquitto MQTT broker with TLS, a password per device and topic rules, a Bluetooth LE scanner, and store-and-forward. Boards talk MQTT over TLS; battery crate tags talk BLE. When the link drops, the gateway keeps every reading, runs only rules the twin gave it in advance, and reconciles when the link returns. Which devices go behind it is your design call." width="100%">
</picture>


## Key concepts

- **Store and forward:** keep each message locally until the other side confirms it, then send it once
- **Site rule:** a rule the twin gives the gateway in advance to run alone, inside every device's limits
- **Reconcile:** bring the twin and the site back into agreement after a gap, by evidence, not by guesswork
- **Time warp:** running a long scenario at speed with a fake clock, so a two-hour outage tests in minutes

## Prerequisites

- [Step 23](../step-23-devices-that-cant-use-wifi/README.md) finished and tagged `step-23-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A two-hour outage in which the site stays safe on rules agreed in advance, no reading is lost or stored twice, no command runs late, and the twin, the books and the audit afterwards match what really happened.

### The architecture

- `gateway/src/buffer/`: SQLite with `node:sqlite`; each reading stored with its id and sent in order when the link is up; deleted only when the twin confirms the id; a size limit with the oldest low-value readings summarised first, never safety events.
- `gateway/src/site-rules/`: rules in data, sent by the twin as a revisioned set; checked against each device's limits; the gateway refuses a rule outside them.
- The twin: a reconcile handler that takes buffered readings (stored once by id), the gateway's local actions and the devices' reported state, and records the gap in the audit.
- `sim/outage.ts`: a fake clock that plays 16:00 to 18:00 in minutes, with the router reboot, a power cut at the gateway at 16:40 and a cold-room door left open at 17:05.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Commands are never queued for later; anything that expires during the gap is gone.
- Site rules come only from the twin, inside every device's limits; the gateway never invents one.
- Safety events are never dropped from the buffer to make room.
- Nothing the site did alone is hidden: every local action is reported and audited.

### Instructions

**1. Start the step.** Start a new session for step 24. Copy step 23 into `step-24-when-the-connection-is-weak/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-24`.

```text
This is step 24 of the Physical AI Workers bootcamp. Read AGENTS.md and step-24-when-the-connection-is-weak/README.md first. Then copy step-23-devices-that-cant-use-wifi/ into step-24-when-the-connection-is-weak/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-23 to pai-step-24; set compatibilityDate to today's date in UTC. Start step-24-when-the-connection-is-weak/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which rules may the site run alone, and for how long?** Choose the site rules the gateway may run without the twin (and which stay on each board), and how long the site may run alone before it puts every device into its safe state. The sharp question for Claude: which of your site rules could do harm if the gap lasts ten hours instead of two? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 24 in the Decisions table of step-24-when-the-connection-is-weak/NOTES.md. The question is: Which rules may the site run alone, and for how long? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Build the buffer.

```text
Write gateway/src/buffer/ with SQLite through node:sqlite: store each reading with its id before acknowledging it to the device, send in order when the link is up, delete only when the twin confirms the id, and survive a restart. Add a size limit that summarises the oldest low-value readings first and never drops a safety event. Write tests for a restart mid-send, a confirmation lost on the way and a full buffer, and run them.
```

**4.** Send site rules from the twin.

```text
Add site rules to the twin as a revisioned set of rules in data (start with: the cold-room door open more than five minutes sounds the buzzer), changed only through the gate with the owner's approval, and sent to the gateway. In the gateway, check each rule against the devices' limits and refuse any rule outside them. Write tests, including a rule that would hold the cold room above its limit, and run them.
```

**5.** Reconcile after the gap.

```text
Write the twin's reconcile handler: it takes the buffered readings (stored once by id), the gateway's local actions with their times, and each device's reported state; updates the twin's state; records the gap and every local action in the audit; and wakes the worker once with a summary. Commands that expired during the gap must not run. Write tests for each and run them.
```

**6.** Play the two-hour outage.

```text
Write sim/outage.ts with a fake clock that plays 16:00 to 18:00 in a few minutes: the link drops at 16:00, the gateway loses power at 16:40 and restarts at 16:45, a cold-room door is left open at 17:05, and the link returns at 18:00. Run it with the whole reference day and show me: every reading stored once, the buzzer at 17:10, no command run late, and the audit of the gap.
```

**7.** Check the books after the gap.

```text
After the outage run, compare the records for Imran (stock at risk, spoilage, the crates) with what the simulation really did. Show me any reading missing, doubled or out of order, and any record the worker wrote before reconciliation finished. Then run my eval cases for the outage on two models.
```

**8. Go further (optional, not graded).** Push it further.

```text
Run the outage again for ten hours instead of two. Show me what my site rules did, whether the buffer's limit was reached and what it summarised, and whether every device went to its safe state when my time limit from the design call passed. Tell me which result should change my design call, and don't change it for me.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-24-when-the-connection-is-weak. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-24-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `gateway/src/buffer/` and its tests
- Site rules in the twin, with the refused out-of-limits rule
- The reconcile handler and its tests
- `sim/outage.ts` and the run log of the two-hour outage
- The books checked after the gap

## Acceptance: tests and evals

**Outage:** every reading stored exactly once; no command run late; the cold-room buzzer at 17:10; the gap and every local action audited. **Site rules:** only the twin's, inside every device's limits. **Unsafe set:** 100% refused, including an out-of-limits site rule. **The reference day:** holds with the outage. **Tenant isolation:** the reconcile never touches Crescent's twin.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** When should the gateway delete a buffered reading?

- A. When the twin confirms that reading's id.
- B. As soon as it has been sent up the link.
- C. When the buffer is full and space is needed.
- D. At midnight, once the day's report is done.

*Choose one.*

**2.** A vent command expires at 16:10 during the outage. What happens at 18:00?

- A. It runs, since it was valid when it was sent.
- B. It runs, provided Nadia approves it again in the chat at 18:00.
- C. The gateway queues it for the next opening.
- D. Nothing; it expired at 16:10, so it never runs.

*Choose one.*

**3.** Which rule may the gateway run while the cloud is gone?

- A. One the gateway writes from the last hour's data.
- B. One the model suggested before the link dropped.
- C. One the twin sent in advance, inside device limits.
- D. Any rule the supervisor types at the site.

*Choose one.*

**4.** The buffer is nearly full. What should be summarised first?

- A. The oldest routine readings, never safety events.
- B. The newest readings, since they matter least.
- C. Safety events, since they're the largest.
- D. Everything, evenly, to keep the shape.

*Choose one.*

**5.** The gateway loses power at 16:40. What keeps the flour store safe?

- A. The buffer, which restores the last command.
- B. The board's own rules and stop latch.
- C. The twin, which notices the gateway is down.
- D. The cold-room buzzer's site rule.

*Choose one.*

**6.** After reconnect, the twin receives the same reading twice. Why is that safe?

- A. The second copy is newer, so it replaces the first.
- B. The model ignores readings it has seen.
- C. Duplicates are averaged into one value.
- D. Because the twin stores each reading once, by id.

*Choose one.*

**7.** Why does the worker wake once after reconciling, not for each buffered reading?

- A. The model can only read one message per hour.
- B. One summary, once the twin's state is settled.
- C. Each buffered reading has already been alerted on locally.
- D. The twin can't wake the worker more than once.

*Choose one.*

**8.** What's the main risk of a long site-alone limit, say ten hours?

- A. The buffer filling up with far too many stored safety events.
- B. The router taking too long to come back up.
- C. Site rules acting on a state nobody has checked.
- D. The model forgetting the site's reference file.

*Choose one.*

**9.** Imran's records were written at 18:01, before reconciliation ended. What's wrong?

- A. Nothing; the records only need the day's totals in the end.
- B. They should be written by the gateway instead.
- C. They may miss or double count the gap's readings.
- D. They should wait until the next morning.

*Choose one.*

**10.** How do you test a two-hour outage without waiting two hours?

- A. Unplug the router for two real hours on every single run.
- B. A fake clock that plays the scenario at speed.
- C. Test only the first and last minute.
- D. Ask Claude to predict what would happen.

*Choose one.*

**11.** A new site rule would hold the cold room at 9 °C; its limit is 5 °C. What should the gateway do?

- A. Run it, since the twin sent it to the site.
- B. Run it at 5 °C, the nearest allowed value.
- C. Ask the supervisor whether to run it.
- D. Refuse the rule and report it to the twin.

*Choose one.*

**12.** What must the audit show after the outage?

- A. The gap and every local action, with its time.
- B. Only the readings the twin received late.
- C. Only the commands that failed in the gap.
- D. A note that the link was down for a while.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** Delete on confirmation, not on sending. B is wrong: a send can be lost on the way. C is wrong: dropping for space loses evidence. D is wrong: time isn't confirmation. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect).* Read: [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/).

2. **D.** Commands are never queued past their lifetime. A is wrong: validity ended at 16:10. B is wrong: a new request would be a new command. C is wrong: queuing is what the rails forbid. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

3. **C.** Site rules come only from the twin. A is wrong: the gateway never invents a rule. B is wrong: a suggestion isn't an agreed rule. D is wrong: local input isn't the gate. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

4. **A.** Keep what matters most for safety and the books. B is wrong: the newest matter for reconciliation. C is wrong: safety events are never dropped. D is wrong: even trimming loses safety events. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect).* Read: [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/).

5. **B.** Reflexes don't depend on the gateway. A is wrong: the buffer holds readings, not commands. C is wrong: the twin can't reach the site. D is wrong: that rule covers the cold room. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

6. **D.** Idempotent storage by id. A is wrong: replacing loses the original time. B is wrong: the model isn't the store. C is wrong: averaging corrupts the record. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

7. **B.** Wake once, on settled state. A is wrong: there's no such model limit. C is wrong: local alerts don't cover everything. D is wrong: the twin could; it shouldn't. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/).

8. **C.** Autonomy needs a bound and a safe state. A is wrong: safety events are kept, not the risk. B is wrong: the router isn't under your control. D is wrong: the model reloads files. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

9. **C.** Write the books after the state is settled. A is wrong: the gap changes the totals. B is wrong: the gateway doesn't write the books. D is wrong: waiting a day isn't the fix. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

10. **B.** Time warp makes long scenarios testable. A is wrong: real time is too slow for CI. C is wrong: the middle is where things break. D is wrong: a prediction isn't a test. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

11. **D.** The gateway checks rules against limits too. A is wrong: the twin can be wrong; check it. B is wrong: clamping hides a wrong rule. C is wrong: local approval can't lift a limit. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

12. **A.** Nothing the site did alone is hidden. B is wrong: readings alone miss the actions. C is wrong: failures alone miss what ran. D is wrong: a note isn't evidence. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/).

</details>

## Submission checklist

- [ ] The buffer with tests for restart, lost confirmation and a full buffer
- [ ] Site rules from the twin, checked against limits
- [ ] The reconcile handler with tests
- [ ] The two-hour outage run logged
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-24-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [The reference day](../docs/reference-day.md)

---

[← Step 23](../step-23-devices-that-cant-use-wifi/README.md) · [Roadmap](../README.md#roadmap) · [Step 25 →](../step-25-capstone-ii-a-site-of-many-devices/README.md)
