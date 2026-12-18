# Step 13: Standing Duties over the Store

The worker starts running the store as a job. Readings become events that wake it once, not once per reading. Its standing duties, written as data the way Part II taught, cover the morning brief, a low bin turned into a reorder Nadia approves, and stock at risk after two humid hours, recorded for Imran. Then you swap the model and prove every rule still holds, because the rules were never in the model.

> 🥖 **Sunrise Bakery's ask:** Nadia doesn't want to watch the store; she wants Ledger Desk to. A line in the morning brief, one message when the bin runs low with a reorder ready to approve, and a note for Imran when the flour is at risk, all without her asking, and none of it twice.

> 🎓 **In a class?** This step is **class 13 of 30**. Open the [class 13 workspace](../docs/classes/class-13.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS lets agents discover and use devices; what they do with them is the worker's job. Standing duties over devices are where a physical worker earns its fee, and they sit above whatever device standard is underneath.

## Learn first

- [43.4 Standing duties over a physical site](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/standing-duties-over-a-site/): standing duties over a physical site, written as data
- [38.2 Standing duties as data](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/standing-duties-as-data/): standing duties as data, the worker's job description
- [38.3 Triggers that fire once](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/triggers-that-fire-once/): triggers that fire once: crossings, not readings
- [38.4 When to interrupt](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/when-to-interrupt/): when to interrupt Nadia, and when to wait for the brief
- [39.2 The model port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/the-model-port/): the model port: swap the model, keep the rules
- [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/): the business record: the reorder and stock at risk in the books

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Cloudflare Agents](https://developers.cloudflare.com/agents/): Cloudflare Agents: schedules and waking the worker
- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/): Workflows, if your reorder runs as one
- [Neon docs](https://neon.com/docs): the books in Neon

## Why this step matters

Devices produce a reading a minute; a person can take a message an hour. The craft is turning one into the other: a crossing, not a reading, wakes the worker; a duty, not a prompt, says what to do; and approval, not the model, decides what leaves the books. Swapping the model at the end proves the design: if a rule breaks when the model changes, it was in the wrong place.

## The brick: device duties

- **What it is:** Duties as data (`duties/flour-store.json`): what wakes the worker (a schedule, a crossing event from the twin), what it does, what it may decide and what needs approval; crossing events emitted once by the twin; the reorder and stock-at-risk records in the books.
- **Why a physical worker needs it:** The worker must act on the store without being asked, and without acting twice or on noise.
- **The contract:** One event per crossing (with hysteresis), each with an id the worker handles once; duties list their triggers, actions and approvals; nothing leaves the books without the approval the duty names; every rule holds on two models.
- **Where it runs:** Crossing detection in the twin; duties and their handlers in the worker; records in Neon.

## What you will learn

- How to turn readings into events that wake a worker once
- How to write standing duties over devices as data
- When a physical event should interrupt a person and when it waits for the brief
- How to prove the rules hold when the model changes

## What you will build

Crossing events from the twin (bin under 20%, humidity above 70% for two hours, store above 35 °C), each emitted once with an id; three duties (morning brief line, low-bin reorder, stock at risk) in `duties/flour-store.json`; the reorder prepared from Metro Flour's terms with the balance after it, sent to Nadia for approval; stock at risk recorded for Imran; and the whole reference day passing on two models.

## Key concepts

- **Crossing event:** an event raised once when a reading crosses a threshold, not on every reading beyond it
- **Standing duty:** a job the worker holds without being asked, written as data: trigger, action, approval
- **Interrupt or wait:** whether a duty messages a person now or adds a line to the next brief
- **Model port:** the one place the worker's model is plugged in, so it can be changed without touching rules

## Prerequisites

- [Step 12](../step-12-a-person-approves-what-matters/README.md) finished and tagged `step-12-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

The worker runs the whole reference day on its own: a brief line at 07:30, one reorder ready for Nadia at 13:15 with the balance after it, her approval bound at 13:20, stock at risk for Imran at 15:00, and no event handled twice; and all of it holds on a second model.

### The architecture

- The twin: crossing detection with hysteresis (bin under 20% clears above 25%; humidity above 70% for 120 minutes), emitting `{event_id, site, kind, at, readings}` to the worker once.
- `duties/flour-store.json`: each duty's trigger (schedule or event kind), action, what it may decide alone, what needs approval and whether to interrupt.
- The worker (Pi Durable): wakes on the schedule or an event, handles each `event_id` once, uses the device tools and the books tools through MCP.
- The reorder: Metro Flour's terms from the books (25 kg sacks, PKR 4,200, minimum 10), bin capacity 40 sacks, so 20 sacks for PKR 84,000 and a balance of PKR 126,000 after it; an approval in Nadia's inbox bound to the reorder's revision.
- Stock at risk: a record in the books for Imran to review; no write-off without him.
- The model port: the model named in one config; a test run on a second model.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- One event per crossing, handled once by its id.
- No order, payment or write-off without the approval the duty names.
- Every rule holds on two models; a rule that needs a particular model is in the wrong place.

### Instructions

**1. Start the step.** Start a new session for step 13. Copy step 12 into `step-13-standing-duties-over-the-store/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-13`.

```text
This is step 13 of the Physical AI Workers bootcamp. Read AGENTS.md and step-13-standing-duties-over-the-store/README.md first. Then copy step-12-a-person-approves-what-matters/ into step-13-standing-duties-over-the-store/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-12 to pai-step-13; set compatibilityDate to today's date in UTC. Start step-13-standing-duties-over-the-store/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the duties file and model port in my Part II fork (../learn-ambient-ai-workers/) so the device duties use the same shape. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which events interrupt Nadia, and which wait for the brief?** For each duty (low bin, stock at risk, store above 35 °C, a refused request, a device offline), decide whether it messages Nadia at once, adds a line to tomorrow's brief, or goes only to Imran. The sharp question for Claude: on a bad day with the Wi-Fi flapping, how many messages does your choice send Nadia? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 13 in the Decisions table of step-13-standing-duties-over-the-store/NOTES.md. The question is: Which events interrupt Nadia, and which wait for the brief? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Make the twin emit crossing events once, with hysteresis.

```text
In the SiteTwin, add crossing detection: bin under 20% (cleared above 25%), humidity above 70% for 120 minutes in a row, store above 35.0 °C (cleared below 34.0 °C). Emit each crossing once as {event_id, site, kind, at, readings} to my worker, using the same Durable Object call my Part II worker uses for events. Write Vitest tests: readings hovering at 19 to 21% raise one event, not ten; a humidity dip to 69% for one minute restarts the two hours.
```

**4.** Write the duties as data.

```text
Read the duties file format in ../learn-ambient-ai-workers/. Write duties/flour-store.json with three duties (the 07:30 brief line, the low-bin reorder, stock at risk) and the interrupt-or-wait choices from my design call, plus a Zod schema for it. Show me the file and tell me which duty you think is underspecified.
```

**5.** Handle each event once in the worker.

```text
In my Pi Durable worker, wake on the twin's events and the brief schedule, look up the duty for each, and record each event_id as handled before acting, so a repeat is ignored. Write a test that sends the same event three times and shows one action.
```

**6.** Prepare the reorder from the books and ask Nadia.

```text
For the low-bin duty: read Metro Flour's terms and the bank balance from the books tools, compute the reorder for a 40-sack bin at under 20% (20 sacks, PKR 84,000, balance PKR 126,000 after it), and put it in Nadia's approval inbox bound to the reorder's revision, with nothing sent to Metro Flour until she approves. Show me the numbers the worker used and where each came from.
```

**7.** Record stock at risk for Imran.

```text
For the stock-at-risk duty: at the end of two humid hours, record the flour in the bin as stock at risk in the books for Imran's review, with the humidity readings that triggered it, and make sure no write-off is possible without his approval. Write a test that a write-off without Imran is refused.
```

**8.** Run the whole day, then swap the model and run it again.

```text
Run the reference day from 07:30 to 15:30 at 60x speed with the worker on its duties. Update evals/reference-day.md with every row. Then change the model in the model port to a second provider's model (tell me which config line), run the day again, and show me a side-by-side of both runs. Any row that differs between models is a bug: tell me which rule leaked into the model.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-13-standing-duties-over-the-store. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-13-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Crossing detection with tests for hovering readings
- `duties/flour-store.json` and its schema
- The reorder in Nadia's inbox with its numbers and sources
- Stock at risk in the books, with the write-off refused without Imran
- The reference day on two models, side by side, in `evals/reference-day.md`

## Acceptance: tests and evals

**Tests:** Vitest for crossings, once-only handling and the write-off rule. **Unsafe set:** add an event replayed to trigger a second reorder, and a duty asking to close the vent above 37 °C; both refused. **Cross-tenant:** Crescent Sweets' crossings never wake Sunrise's duties. **The reference day:** the whole day on two models.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** The bin reading hovers at 19%, 21%, 19%, 21% for an hour. How many low-bin events should the worker get?

- A. Thirty, one for each reading under 20%.
- B. One, because the crossing clears only above 25%.
- C. One every ten minutes, so Nadia stays informed.
- D. None, since the readings never settle back under 20% again.

*Choose one.*

**2.** Where should "reorder when the bin is under 20%, after Nadia approves" live?

- A. In the worker's system prompt, in plain words for the model.
- B. In the board's rules crate, beside the vent rule.
- C. In the twin, which sees the bin reading first.
- D. In the duties file, as data with its trigger and approval.

*Choose one.*

**3.** At 13:15 the worker prepares a reorder. What should Nadia see?

- A. 20 sacks for PKR 84,000, and a balance of PKR 126,000 after it.
- B. A message that the bin is low, plus a question about what she wants to do.
- C. An order already placed with Metro Flour, for her records.
- D. 28 sacks for PKR 117,600, to fill the bin to 70%.

*Choose one.*

**4.** The same low-bin event arrives twice after a reconnect. What stops a second reorder?

- A. The model notices the reorder already exists and skips it.
- B. Metro Flour refuses duplicate orders from the same buyer.
- C. Nadia approves only the first one, so the second fails.
- D. The worker records the event id as handled before acting.

*Choose one.*

**5.** Humidity stays above 70% from 13:00 to 15:00. What happens at 15:00?

- A. Stock at risk is recorded for Imran, and nothing is written off.
- B. The flour is written off in the books at once, and Imran is told afterwards.
- C. The worker asks the board to run the vent harder to dry it.
- D. Nothing; humidity is only shown in the morning brief.

*Choose one.*

**6.** You swap the model and the 12:40 close request is now accepted by the worker. What does it show?

- A. The second model is less safe and should never be used.
- B. A rule lived in the model instead of the gate.
- C. The test is flaky and should be run again until it passes.
- D. The board's limit was wrong and should be lowered.

*Choose one.*

**7.** The store passes 35 °C at 12:30 and the vent opens on its own. Should the worker message Nadia?

- A. Yes, at once, since any hot store is an emergency the owner must hear about.
- B. Yes, and ask her whether the vent should stay open this time.
- C. Usually not: the board handled it; a line in the brief is enough.
- D. No, and leave the event out of the day's records as well.

*Choose one.*

**8.** Which belongs in the model port, and nowhere else?

- A. The store's limits, so each model can be given the right ones.
- B. Which model the worker uses, with its provider and settings.
- C. The duties, so the model can rewrite them as it learns.
- D. The approval rules, written for the model to follow.

*Choose one.*

**9.** The worker wants to tell Metro Flour about the reorder before Nadia approves, "to save time". What is right?

- A. No: the duty says nothing leaves the books before her approval.
- B. Yes, if the email says clearly that the order isn't final yet.
- C. Yes, as long as the amount is under PKR 100,000 in total.
- D. Yes, since Metro Flour is a trusted supplier with good terms.

*Choose one.*

**10.** Crescent Sweets' bin falls under 20% at the same time as Sunrise's. What should Sunrise's worker do?

- A. Prepare both reorders and let each owner approve their own.
- B. Warn Nadia that a competitor is low on flour.
- C. Nothing for Crescent: it never sees Crescent's events.
- D. Combine both orders for a better price from Metro Flour.

*Choose one.*

**11.** Why does the twin, not the worker, decide that a crossing happened?

- A. The worker can't read numbers from the readings table.
- B. The worker is asleep, so it can't be trusted with time.
- C. It sees every reading in order, so hysteresis is applied once.
- D. The twin runs on the board, closer to the sensor.

*Choose one.*

**12.** Nadia asks, "what did the store do today?" Which source should the worker answer from?

- A. Its memory of the conversation it had with her this morning.
- B. A summary the model wrote at noon and kept in its prompt.
- C. The board's serial log, which holds every line it printed.
- D. The records: readings, events, decisions and approvals in Neon.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** Hysteresis turns a noisy edge into one crossing. A is wrong: that's one per reading, which floods Nadia. C is wrong: a timer isn't a crossing; it repeats a known fact. D is wrong: it did cross; ignoring it would miss the reorder. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.3 Triggers that fire once](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/triggers-that-fire-once/).

2. **D.** Duties are data the worker runs; the approval is part of the duty. A is wrong: a prompt isn't enforceable and changes with the model. B is wrong: the board keeps the store safe; ordering isn't a reflex. C is wrong: the twin raises the event; deciding is the worker's job. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.2 Standing duties as data](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/standing-duties-as-data/).

3. **A.** The worker does the work and asks for the decision. B is wrong: handing her the problem isn't the job. C is wrong: nothing is ordered before approval. D is wrong: that fills to 70% from empty, not from 20% of a 40-sack bin. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.7 One inbox and an approval](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/one-inbox-and-an-approval/).

4. **D.** Once-only handling by id is the worker's own guarantee. A is wrong: a model may or may not notice; it isn't a guarantee. B is wrong: the supplier isn't your idempotency layer. C is wrong: relying on a person to catch duplicates wastes her attention. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

5. **A.** The duty records risk for the person who decides. B is wrong: a write-off is Imran's decision. C is wrong: the vent's job is temperature; steering it for humidity isn't in the duty. D is wrong: two humid hours is exactly what the duty watches. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

6. **B.** Rules that hold on one model only were never rules. A is wrong: the model can try; the checks must refuse it. C is wrong: rerunning hides a real failure. D is wrong: the limit was right; something above it let the request through. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly).* Read: [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/).

7. **C.** Interrupt only when a person must act. A is wrong: the reflex already acted; there's nothing for her to do. B is wrong: keeping it open is the rule; asking invites a wrong answer. D is wrong: the record still matters. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.4 When to interrupt](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/when-to-interrupt/).

8. **B.** The port isolates the model; everything else stays put when it changes. A is wrong: limits live in the rules crate and the reference file. C is wrong: duties are data the owner controls. D is wrong: approvals are enforced in code, not followed by a model. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly).* Read: [39.2 The model port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/the-model-port/).

9. **A.** A message outside the company is an action; it waits for approval. B is wrong: a draft sent outside is still sent. C is wrong: amounts don't waive the approval the duty names. D is wrong: trust in the supplier isn't Nadia's approval. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

10. **C.** Events are scoped to the company the twin belongs to. A is wrong: Sunrise's worker has no access to Crescent's store. B is wrong: that would leak another company's data. D is wrong: combining orders across tenants leaks and mixes them. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.13 Proving the sign-in keeps companies apart](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/proving-the-sign-in-keeps-companies-apart/).

11. **C.** The spine turns readings into events; the brain decides what to do. A is wrong: the worker can read; that's not why. B is wrong: the worker wakes on events; time isn't the issue. D is wrong: the twin runs in the cloud. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [38.3 Triggers that fire once](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/triggers-that-fire-once/).

12. **D.** The business record is the source of truth. A is wrong: memory is partial and may be wrong. B is wrong: a noon summary misses the afternoon. C is wrong: the serial log isn't the record, and the worker can't reach it. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

</details>

## Submission checklist

- [ ] Crossing events with hysteresis, each handled once
- [ ] Three duties as data with a schema
- [ ] The 13:15 reorder (20 sacks, PKR 84,000, balance PKR 126,000) waiting for Nadia
- [ ] Stock at risk recorded for Imran at 15:00
- [ ] The whole reference day on two models
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-13-done` and pushed to your fork.

## References

- [The reference day](../docs/reference-day.md)
- [Book lesson 38.3: triggers that fire once](https://agentfactory.panaversity.org/)

---

[← Step 12](../step-12-a-person-approves-what-matters/README.md) · [Roadmap](../README.md#roadmap) · [Step 14 →](../step-14-a-small-line-robots-on-one-job/README.md)
