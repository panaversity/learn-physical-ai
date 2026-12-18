# Class 18: Ready for MHS

**Steps:** [Step 18](../../step-18-ready-for-mhs/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** This step makes the store ready for the Model Hardware Standard without claiming more than anyone knows. Everything MHS-shaped goes behind one adapter module.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 18:** [42.4 The Model Hardware Standard, as of 17 December 2026](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-model-hardware-standard/); [42.5 Where the standard plugs in, and the AI writes the adapter](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-ai-writes-the-adapter/); [44.2 Vendor machines and humanoids: jobs, never joint movements](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/vendor-machines-and-humanoids/); [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/); [17.6 Specify, generate, verify](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/specify-generate-verify/); [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/); [40.2 The runtime port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-runtime-port/).

**New words:** **adapter**, the one module that translates between your system and an outside standard, so nothing else needs to know it; **job-folder machine**, an older machine that takes work as files dropped in a folder and reports by writing files back; **OPC UA**, a published industrial standard for machines to describe and share data; **rehearsal**, running the switch-over against a made-up spec, so the real one costs hours, not weeks.

**What you will learn:**

- What MHS has and hasn't published, field by field
- How Claude writes a driver from a reference file and a description, and how you check it
- How to wrap a job-folder machine, a C SDK and an OPC UA server behind one contract
- How OPC UA and Device Connect compare with MHS, and what to rehearse for the day MHS ships

**Your design call:** step 18, what do you do the day MHS is published? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 18, instruction 1 |
| 0:30 | Make your design call and commit it | Step 18, instruction 2 |
| 0:55 | Put everything MHS-shaped behind one adapter | Step 18, instruction 3 |
| 1:20 | Map every field honestly | Step 18, instruction 4 |
| 1:45 | Have Claude write the job-folder machine's driver from a description | Step 18, instruction 5 |
| 2:10 | Call a vendor's C SDK from Rust | Step 18, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 18: Ready for MHS

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-18-ready-for-mhs/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Everything MHS-shaped sits in one adapter; Claude wrote working drivers for three awkward machines from reference files you wrote and checked; every field is mapped to what is published, described or guessed; and a rehearsal shows the switch to a new spec touches only the adapter.

#### The architecture

- `cloud/adapter/mhs/` and `firmware/board-*/adapter/`: translate the driver (read, write), the reference file and discovery into the described MHS shape; only the equipment contract may import them, and an architecture check fails any other import and any MHS name outside them.
- `drivers/bagger/`: a job-folder machine simulated on the laptop (it reads `jobs/in/*.json`, writes `jobs/out/*.json` and `status.json`); the driver writes jobs and reads results, with limits (bag weight 10 to 50 kg).
- `drivers/weigher/`: a mock vendor C SDK (`weigher.h`, `weigher.c`) called from Rust through `bindgen`, `unsafe` in one module.
- `drivers/silo/`: a simulated OPC UA server (a small Node.js `node-opcua` server) and a driver that reads its nodes and writes setpoints within limits.
- Each driver behind the equipment contract, the gate and the twin; each with a reference file you wrote from your own description.
- `MHS-MAP.md`, the comparison table and `skills/mhs-port/SKILL.md`.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Say "ready for MHS", never "built on", "compatible with" or "certified"; every claim cites a primary source.
- Nothing outside the adapter modules knows about MHS, checked by the architecture script.
- Every new machine's limits are enforced before anything moves, and its replies are untrusted data.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 18. Copy step 17 into `step-18-ready-for-mhs/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-18`.

```text
This is step 18 of the Physical AI Workers bootcamp. Read AGENTS.md and step-18-ready-for-mhs/README.md first. Then copy step-17-attack-your-own-store/ into step-18-ready-for-mhs/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-17 to pai-step-18; set compatibilityDate to today's date in UTC. Start step-18-ready-for-mhs/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read docs/what-mhs-is-today.md and the three MHS pages it links, and re-read them as they are today in case anything new has been published. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What do you do the day MHS is published?** Write your plan: who reads the specification, what you compare it with, what you change first, and how you prove nothing outside the adapter changed. The sharp question for Claude: which of your guessed fields in `MHS-MAP.md` would hurt most if MHS chose differently? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 18 in the Decisions table of step-18-ready-for-mhs/NOTES.md. The question is: What do you do the day MHS is published? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Put everything MHS-shaped behind one adapter.

```text
Create cloud/adapter/mhs/ and firmware/board-esp32s3/adapter/ (and the same for board-host) and move every place that speaks in MHS's described shape into them. Add a rule to scripts/check-architecture.sh that fails if anything other than the equipment contract imports them, or if an MHS name appears outside them, and show me it failing on a test import from a tool. Then list every file that changed.
```

**4.** Map every field honestly.

```text
Read docs/what-mhs-is-today.md and the Anthropic and Arm pages it links, as they are today. Write MHS-MAP.md: for every field of reference/flour-store.json and every driver call, what MHS has published, what has only been described, and what we guessed, with a link to the source sentence. Flag anything new since 17 December 2026. Don't claim anything the sources don't say.
```

**5.** Have Claude write the job-folder machine's driver from a description.

```text
I've written drivers/bagger/description.md in my own words. Build a simulated job-folder bagging machine on my laptop (reads jobs/in/*.json, writes jobs/out/*.json and status.json, bag weight 10 to 50 kg). Then, from my description only, draft its reference file, and write a driver that writes jobs and reads results through the equipment contract, with the limits enforced in the driver. Show me where the description was ambiguous and what you assumed, before I approve.
```

**6.** Call a vendor's C SDK from Rust.

```text
Write a mock vendor C SDK for a weigher in drivers/weigher/ (weigher.h and weigher.c: open, read_grams, tare, close, with error codes). Generate bindings with bindgen, keep unsafe in one module with a comment on why each call is sound, and wrap it in a driver behind the equipment contract with its own reference file. Write tests for each error code.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: hand them one fault from the bench list (a sensor that lies, a servo that sticks, a reference file that doesn't match the device) and see whether their store notices and stays safe. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 18: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 18 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 18 before I commit.
```

## Home work after class 18

Plan about 5 to 8 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 18: instructions 7 to 10, word for word

**7.** Drive an OPC UA silo controller, and compare.

```text
Start a small simulated OPC UA server with node-opcua (a silo level, a fill valve setpoint 0 to 100%, a high-level alarm). Write a driver that reads nodes and writes the setpoint within limits, behind the equipment contract. Then write a comparison table in NOTES.md: MHS (as described), OPC UA and Arm Device Connect, row by row (what it describes, who it's for, transport, safety limits, how an agent reaches it, status), citing a source for each cell.
```

**8.** Rehearse the port.

```text
I've written a made-up 'MHS 0.1' spec in docs/mhs-0.1-rehearsal.md (clearly labelled as invented). Follow skills/mhs-port/SKILL.md step by step: diff it against MHS-MAP.md, change only the adapter, run every test and the unsafe set, and report how long it took and what had to change outside the adapter (it should be nothing). Then help me improve the runbook from what we learned.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-18-ready-for-mhs. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-18-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 18.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 19](class-19.md)'s page.

---

← [Class 17](class-17.md) · [All classes](README.md) · [Class 19](class-19.md) →
