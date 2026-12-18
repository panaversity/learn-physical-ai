# Step 09: The Equipment Brick

The twin goes behind a contract, the way Part III put the browser and the computer behind theirs. Commands become idempotent, so a retried command never runs twice. Readings taken while the link was down are buffered on the board with their ids and original times, sent on reconnect and stored once each. The twin reconciles desired and reported state after every gap, and Milestone 2 closes with the reference day checked through the twin.

> 🥖 **Sunrise Bakery's ask:** At 14:10, when the Wi-Fi comes back, Imran will want the ten readings from the gap for his humidity review, each once and with its real time. And Nadia wants the worker to use the store the way it uses the bank: through one contract that says what it may do, not through a tangle of special cases.

> 🎓 **In a class?** This step is **class 9 of 30**. Open the [class 9 workspace](../docs/classes/class-09.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. After it, submit milestone 2. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS will reach devices through its own drivers. Putting the twin behind one equipment contract now means the worker never changes when an MHS driver arrives; only what sits behind the contract does.

> ⚠️ **What has been tested, and what is still owed.** On 17 December 2026 the maintainers ran the board side in Rust in QEMU on a Mac: `esp-idf-svc` 0.54.2 on ESP-IDF v5.5.5 opened a secure WebSocket with certificate checking on (ESP-IDF's certificate bundle), refused a server with the wrong certificate, reconnected with backoff after a 60-second drop, and held steady memory (about 44 KB for the TLS link). The Durable Object side was tried locally. Still owed: the board against a deployed Durable Object over the internet, in Wokwi, and on a real ESP32-S3, and QEMU on Windows. If the WebSocket won't hold on your board, use the fallback and record why in `NOTES.md`: **plain HTTPS polls to the same twin** (the board posts readings and asks for commands every few seconds, with the same envelopes, keys, expiries and certificate checks). It earns full marks; only the latency changes.

## Learn first

- [42.2 The site twin: one Durable Object per site](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-site-twin/): what the twin refuses, and why a retried command never runs twice
- [Lab 42: A link, a twin, and a driver Claude wrote](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/lab/): a link, a twin and a driver Claude wrote, end to end in the book's lab
- [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/): the equipment contracts: browser, computer and now devices
- [40.1 A worker made of bricks](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/a-worker-made-of-bricks/): a worker made of bricks, each behind a contract
- [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/): the handoff that can go wrong: retries and duplicates
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/): test it the hard way: drops, repeats and reorderings

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Durable Objects](https://developers.cloudflare.com/durable-objects/): Durable Object storage and alarms for reconciliation
- [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html): buffering readings in flash on the board
- [Neon docs](https://neon.com/docs): inserting once with a unique key

## Why this step matters

A link that drops will drop in the middle of something. Without idempotence a retried command moves the vent twice; without a buffer the gap is a hole in Imran's records; without reconciliation the twin believes a desired state the board never reached. The equipment contract is what lets the worker treat a flaky store like any other dependable tool.

## The brick: the equipment brick for devices

- **What it is:** An `Equipment` contract (`describe`, `read`, `request`, `status`) implemented by the twin; idempotent requests keyed by command id; the board's offline buffer; reconciliation after reconnect.
- **Why a physical worker needs it:** The worker shouldn't know about WebSockets, revisions or buffers. It asks for an outcome through a contract and gets a clear answer: done, refused (why), pending or expired.
- **The contract:** Every request has an id and runs at most once; every answer is one of done, refused, pending or expired, with a reason; buffered readings arrive with their ids and original times and are stored once; after a gap the twin reconciles and records what it found.
- **Where it runs:** The contract in `contracts/equipment`; the implementation in the twin; the buffer in the rules crate with a flash-backed store on the board.

## What you will learn

- How Part III's equipment contracts extend to physical devices
- How an idempotency key makes a retried command safe
- How to buffer readings offline with a bounded store and send them on reconnect
- How a twin reconciles desired and reported state after a gap

## What you will build

The `Equipment` contract and the twin's implementation; request ids remembered so a repeat returns the first answer; a bounded offline buffer on the board (oldest dropped first, with a count of drops) sent on reconnect; reconciliation that compares desired and reported state and records the result; and `evals/reference-day.md` updated with 07:30 and 14:00 to 14:10 through the twin.

## Key concepts

- **Equipment contract:** a typed promise the worker uses for any device: describe, read, request and status, each with a fixed set of answers
- **Idempotent request:** one that has the same effect however many times it is sent, because its id is remembered
- **Offline buffer:** readings held on the board while the link is down, sent with their original ids and times on reconnect
- **Reconciliation:** after a gap, comparing what the cloud wanted with what the board reports, and recording what differs

## Prerequisites

- [Step 08](../step-08-the-device-describes-itself/README.md) finished and tagged `step-08-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

The worker reaches the store only through an `Equipment` contract whose every answer is done, refused, pending or expired; no request runs twice; a ten-minute gap leaves no hole and no duplicate in Neon; and the twin reconciles after every reconnect.

### The architecture

- `contracts/equipment.ts`: `describe()`, `read(measure)`, `request({id, adjustable, value, lifetime_ms, revision})`, `status(id)`; results as a Zod discriminated union of `done`, `refused`, `pending`, `expired`, each with a reason.
- The twin: a table of recent request ids and their answers (in Durable Object storage, kept for at least the longest lifetime); a repeat returns the stored answer.
- The rules crate: a bounded ring buffer of readings with a drop counter; the board layer stores it in flash (NVS or a flash partition) so a reboot during a gap loses nothing.
- Reconnect: the board sends `hello` (firmware version, latch state, reference version), then the buffer oldest first; the twin stores each once, then reconciles.
- Reconciliation: for each adjustable, desired vs reported; differences recorded in the audit and shown by `status`. The twin never resends an expired command to close a gap.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- A request id runs at most once, on the twin and on the board.
- Reconciliation never resends an expired command; a difference is recorded and left for a fresh decision.
- The buffer is bounded; when full it drops the oldest and counts what it dropped, never blocking the rules.

### Instructions

**1. Start the step.** Start a new session for step 9. Copy step 8 into `step-09-the-equipment-brick/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-09`.

```text
This is step 09 of the Physical AI Workers bootcamp. Read AGENTS.md and step-09-the-equipment-brick/README.md first. Then copy step-08-the-device-describes-itself/ into step-09-the-equipment-brick/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-08 to pai-step-09; set compatibilityDate to today's date in UTC. Start step-09-the-equipment-brick/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the equipment contract in my Part III fork (../learn-composable-ai-workers/, lesson 40.7's brick) so the device contract matches its shape (direct entry through Step 00b: there is no Part III fork, so use the shape in instruction 3). Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How big should the offline buffer be, and what happens when it fills?** Choose the buffer's size (in readings and in bytes, given your free heap and flash from step 5) and what to drop when it fills (oldest, every other, or summaries). The sharp question for Claude: if the Wi-Fi is down for a whole night, what does Imran's humidity review see in the morning with your choice? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 09 in the Decisions table of step-09-the-equipment-brick/NOTES.md. The question is: How big should the offline buffer be, and what happens when it fills? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the contract first, as types, before any code uses it.

```text
Read the equipment contract in my Part III fork at ../learn-composable-ai-workers/ (find it and show me its path). If I came in directly through Step 00b and have no Part III fork, say so and use only the shape below. In contracts/equipment.ts, write a device Equipment contract with the same shape: describe(), read(measure), request({id, adjustable, value, lifetime_ms, revision}) and status(id), with results as a Zod discriminated union of done, refused, pending and expired, each with a reason. Show me the types and explain each answer before you implement anything.
```

**4.** Implement the contract in the twin, with idempotence.

```text
Implement the Equipment contract in the SiteTwin. Store each request id with its answer in Durable Object storage for at least the longest command lifetime; a repeated id returns the stored answer without sending anything to the board. Write Vitest tests: the same request sent three times reaches the board once; status(id) after an expiry says expired; a refused request stays refused on retry. Run them.
```

**5.** Add the offline buffer to the board.

```text
In the rules crate, write a bounded ring buffer of readings with the size and drop policy from my design call, and a drop counter, with cargo tests for filling, overflowing and draining in order. In board-esp32s3, back it with flash (read the pinned NVS docs first and tell me whether NVS or a raw partition fits my size); in board-host, with a file. A reboot during a gap must lose nothing.
```

**6.** Send the buffer on reconnect and store each reading once.

```text
On reconnect, have the board send hello (firmware version, latch state, reference file version) and then the buffer oldest first, each reading with its original id and taken_at. In the twin, store each once through the unique key. Run 14:00 to 14:10 on board-host and show me the ten readings in Neon with their original times and no duplicates; then send the buffer twice on purpose and show the count is still ten.
```

**7.** Reconcile after every gap.

```text
After hello, have the twin compare desired and reported state for each adjustable and record the result in the audit log (matched, or the difference). It must never resend an expired command. Write a Vitest test where desired says vent 45 from a command that expired during the gap and the board reports 90: the twin records the difference and does nothing else. Show me what status() reports.
```

**8.** Check the reference day through the twin and close Milestone 2's evidence.

```text
Run the reference day from 07:30 to 14:20 at 60x speed through the deployed twin, with the network cut from 14:00 to 14:10. Update evals/reference-day.md with rows for 07:30, 14:00, 14:03 and 14:10 (what must be true, what happened, held or failed, the log line) from the logs only, keeping the step 4 rows. Tell me which rows failed, if any.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-09-the-equipment-brick. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-09-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `contracts/equipment.ts` and the twin's implementation
- Tests for idempotence, expiry and reconciliation
- Neon rows for the 14:00 to 14:10 gap, ten readings, original times, no duplicates
- `evals/reference-day.md` with the twin's rows

## Acceptance: tests and evals

**Tests:** Vitest for the contract's four answers, idempotence and reconciliation; `cargo test` for the buffer (fill, overflow, order, reboot). **Cross-tenant:** a Sunrise request id reused by Crescent Sweets can't read or replay Sunrise's answer. **The reference day:** 07:30 and 14:00 to 14:10 hold through the twin, and every earlier row still holds.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** The worker sends a vent request, the link stalls and the worker retries with the same id. What should the twin do?

- A. Return the first request's answer and send nothing new.
- B. Send the request again, since the first one may have been lost.
- C. Refuse it, since repeated ids are a sign of an attack.
- D. Ask Nadia to confirm the retry before sending it.

*Choose one.*

**2.** Which answers should a device request be able to return through the equipment contract?

- A. True or false, so the worker's logic stays simple.
- B. Done, refused, pending or expired, with a reason.
- C. A free-text message from the board, passed through.
- D. Done, or an exception that the worker must catch.

*Choose one.*

**3.** The Wi-Fi is down from 14:00 to 14:10. What should Imran's humidity records show afterwards?

- A. One reading at 14:10, since the latest value already covers the whole gap.
- B. Ten readings, all timed 14:10 when they arrived.
- C. Ten readings with their original times, each stored once.
- D. A gap, since readings taken offline can't be trusted.

*Choose one.*

**4.** After a gap, desired state says vent 45° from a command that expired at 14:04, and the board reports 90°. What does reconciliation do?

- A. Resends the command, since desired and reported state must always match.
- B. Changes desired to 90°, since the board's report is always right.
- C. Restarts the board, so the mismatch clears and both sides start fresh.
- D. Records the difference for a fresh decision; it never resends the expired command.

*Choose one.*

**5.** The board's offline buffer fills during an all-night outage. Which policy keeps the rules safe?

- A. Drop the oldest and count the drops, never blocking the rules.
- B. Stop taking readings until the link returns, to save the buffer.
- C. Pause the vent rule for a while to free memory for the buffer.
- D. Grow the buffer into the heap until the board has to restart.

*Choose one.*

**6.** Why does the board send `hello` before its buffered readings on reconnect?

- A. Because the twin can't accept any readings before a hello.
- B. So the twin can delete readings older than the hello's time.
- C. To ask the twin which of the buffered readings it wants.
- D. So the twin knows the firmware, latch and reference version first.

*Choose one.*

**7.** Why does the twin keep request ids for at least the longest command lifetime?

- A. Because Durable Object storage can't delete keys any sooner than an hour after writing.
- B. A retry can come any time before expiry and must find the first answer.
- C. So the books can show every command the worker ever sent, forever.
- D. Because the board resends recent command ids every hour as a check.

*Choose one.*

**8.** What does the equipment contract hide from the worker?

- A. The store's limits, so the worker isn't tempted past them.
- B. Refusals, so the worker isn't confused by them.
- C. The link, revisions, buffers and retries.
- D. Which company the device belongs to, so nothing leaks.

*Choose one.*

**9.** A test sends the same buffered batch twice after a reconnect. What should it assert?

- A. Each reading is in Neon once; the second send changes nothing.
- B. The second batch is refused with an error the board must handle.
- C. The board crashes and restarts, then sends the batch again.
- D. Neon holds both copies, with the second marked as a duplicate.

*Choose one.*

**10.** A reboot happens at 14:05, in the middle of the gap. What must be true at 14:10?

- A. Readings before 14:05 are lost, which is acceptable after a reboot.
- B. The board resends its whole history since 07:30 to be on the safe side.
- C. Readings from before the reboot are still sent, since the buffer is in flash.
- D. The board won't reconnect until a person resets it on site.

*Choose one.*

**11.** Crescent Sweets' worker sends a request with an id that Sunrise used earlier. What should happen?

- A. It gets Sunrise's stored answer, because the request ids match.
- B. It is refused outright, because request ids must be unique across all the companies.
- C. It cancels Sunrise's request, since the newer request wins.
- D. It's a new request in Crescent's twin; it can't reach Sunrise's answer.

*Choose one.*

**12.** Which part of the system decides whether to try the vent again after reconciliation finds a difference?

- A. The twin, automatically and repeatedly, until desired and reported state match.
- B. The worker, as a fresh request through the gate, or a person.
- C. The board, which retries until the vent obeys.
- D. Neon, through a trigger on the readings table.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** An idempotency key makes a retry safe: one effect, however many sends. B is wrong: sending again could move the vent twice. C is wrong: retries are normal; refusing breaks honest callers. D is wrong: a retry isn't a new decision. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

2. **B.** A fixed set of answers lets the worker act on each one clearly. A is wrong: true or false hides why. C is wrong: free text is hard to act on and may carry injected text. D is wrong: an exception doesn't say refused versus expired. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

3. **C.** Buffered readings keep their ids and the times they were taken. A is wrong: a single value hides two hours of humidity history. B is wrong: arrival time isn't when the reading was taken. D is wrong: the board's own readings are as trustworthy offline. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

4. **D.** Expired means expired; reconciliation reports, a person or the worker decides anew. A is wrong: resending an expired command is queuing by another name. B is wrong: silently rewriting desired hides what happened. C is wrong: a restart doesn't resolve a disagreement about intent. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

5. **A.** A bounded buffer with an honest drop count protects the reflexes and tells Imran what's missing. B is wrong: the rules need fresh readings. C is wrong: the rules must never give way to the buffer. D is wrong: running out of memory is a crash. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html).

6. **D.** State first, then history, then reconciliation. A is wrong: that's a design choice here, not a platform limit. B is wrong: old readings are kept, not deleted. C is wrong: the board sends all it has; the twin dedupes. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

7. **B.** The idempotency window must cover the whole life of a command. A is wrong: storage can delete any time. C is wrong: the audit, not the id table, is the permanent record. D is wrong: boards don't resend on a timer. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [Durable Objects](https://developers.cloudflare.com/durable-objects/).

8. **C.** A contract hides mechanics and keeps what the caller needs to decide. A is wrong: limits are part of describe, so the worker can explain them. B is wrong: refusals must be visible and explained. D is wrong: the company is fixed by identity; hiding it isn't the contract's job. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command).* Read: [40.1 A worker made of bricks](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/a-worker-made-of-bricks/).

9. **A.** Idempotent storage makes a resend harmless. B is wrong: a resend is normal and shouldn't error. C is wrong: nothing about a resend should crash anything. D is wrong: keeping duplicates pollutes Imran's records. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

10. **C.** A flash-backed buffer survives a reboot, like the stop latch. A is wrong: losing them leaves a hole Imran will see. B is wrong: the twin already has the earlier ones. D is wrong: a reboot isn't a stop. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html).

11. **D.** Request ids live inside each twin, which is chosen by verified identity. A is wrong: returning another company's answer is a leak. B is wrong: ids only need to be unique within a twin. C is wrong: one company can't touch another's commands. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.13 Proving the sign-in keeps companies apart](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/proving-the-sign-in-keeps-companies-apart/).

12. **B.** Deciding is the brain's job; the spine reports. A is wrong: automatic retries would revive expired intent. C is wrong: the board obeys only fresh, valid commands. D is wrong: the database records; it doesn't act. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

</details>

## Submission checklist

- [ ] The `Equipment` contract in `contracts/` with four answers
- [ ] Idempotent requests on the twin, with tests
- [ ] A bounded, flash-backed offline buffer with a drop counter
- [ ] Reconciliation recorded after every reconnect, never resending an expired command
- [ ] `evals/reference-day.md` with 07:30 and 14:00 to 14:10 through the twin
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-09-done` and pushed to your fork.

## References

- [Book lesson 40.7: the equipment contracts](https://agentfactory.panaversity.org/)
- [The reference day](../docs/reference-day.md)

---

[← Step 08](../step-08-the-device-describes-itself/README.md) · [Roadmap](../README.md#roadmap) · [Step 10 →](../step-10-devices-on-the-mcp-server/README.md)
