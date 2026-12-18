# Step 18: Ready for MHS

This step makes the store ready for the Model Hardware Standard without claiming more than anyone knows. Everything MHS-shaped goes behind one adapter module. Claude writes drivers from reference files, as MHS describes, for three new machines: a legacy machine that only reads and writes job files in a folder, a vendor's C SDK, and an OPC UA server. You write a field-by-field map from your reference file to what Anthropic and Arm have published, compare OPC UA and Arm's Device Connect, and rehearse the `mhs-port` runbook you'd follow the day a specification appears.

> 🥖 **Sunrise Bakery's ask:** A flour mill that supplies Metro Flour has asked whether Ledger Desk's worker could watch its older machines too: a bagging machine that only drops job files in a folder, a weigher with a vendor C library, and a silo controller that speaks OPC UA. Nadia also wants to know what changes for Sunrise when MHS ships.

> 🎓 **In a class?** This step is **class 18 of 30**. Open the [class 18 workspace](../docs/classes/class-18.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** This is the MHS step. Your MCP server from step 10 stays the door agents use; the adapter you build here goes inside it, below its tools and the gate (with a thin part in the board's firmware), so moving to the real specification changes the adapter, not the tools. Anthropic describes a driver with read and write, a reference file from a plain-language description, and agents reaching devices through MCP, a command-line tool or code. Arm says devices enforce their own limits and that Infineon and NXP are bringing MHS to their chips. No specification, driver format or SDK is published, so everything here is a rehearsal behind one adapter.

## Learn first

- [42.4 The Model Hardware Standard, as of 17 December 2026](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-model-hardware-standard/): the Model Hardware Standard as published, with its date
- [42.5 Where the standard plugs in, and the AI writes the adapter](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-ai-writes-the-adapter/): where the standard plugs in: one adapter inside the MCP server, below the tools and the gate
- [44.2 Vendor machines and humanoids: jobs, never joint movements](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/vendor-machines-and-humanoids/): a vendor's machine reached through its maker's interface behind the same checks
- [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/): equipment contracts: the adapter sits behind the same contract
- [17.6 Specify, generate, verify](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/specify-generate-verify/): specify, generate, verify: Claude writes a driver from a reference file
- [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/): what a machine's files and replies say is untrusted output
- [40.2 The runtime port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-runtime-port/): the runtime port: one place to swap an implementation

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Anthropic: MHS research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview): what Anthropic says MHS is
- [Anthropic and Arm on MHS](https://www.anthropic.com/news/model-hardware-standard-arm): Anthropic and Arm on MHS
- [Arm newsroom: MHS](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard): Arm's partners and timeline
- [Arm Device Connect](https://deviceconnect.dev): Arm Device Connect
- [OPC UA (OPC Foundation)](https://opcfoundation.org/about/opc-technologies/opc-ua/): OPC UA
- [The Rustonomicon: FFI](https://doc.rust-lang.org/nomicon/ffi.html): calling a C SDK from Rust safely

## Why this step matters

Nobody can build "on" a standard that isn't published. What you can do is make the switch cheap: one module that knows MHS's shape, a map of every field, a runbook, and the skill MHS promises most, an AI writing a driver for an awkward machine from a description. That skill is already useful today, for the old machines every real factory has.

## The brick: the MHS adapter

- **What it is:** `cloud/adapter/mhs/` and `firmware/board-*/adapter/`: the only modules that know MHS's described shape; drivers written by Claude from reference files for three machines; `MHS-MAP.md`; and the `mhs-port` skill's runbook, rehearsed.
- **Why a physical worker needs it:** When MHS is published, the switch should be one adapter, not a rebuild; and the same skill covers old machines today.
- **The contract:** Nothing outside the adapter knows about MHS; every driver goes through the equipment contract, the gate and the twin; every machine's limits are enforced on the machine's side or in its driver; the map marks every field as published, described, or guessed.
- **Where it runs:** The adapter modules; `drivers/` for the three machines; `MHS-MAP.md` and `skills/mhs-port/` at the repo root.

## What you will learn

- What MHS has and hasn't published, field by field
- How Claude writes a driver from a reference file and a description, and how you check it
- How to wrap a job-folder machine, a C SDK and an OPC UA server behind one contract
- How OPC UA and Device Connect compare with MHS, and what to rehearse for the day MHS ships

## What you will build

One adapter module on each side; three drivers written by Claude from reference files you write (a simulated job-folder bagging machine, a mock vendor C SDK for a weigher called from Rust, and a simulated OPC UA silo controller); `MHS-MAP.md` mapping every field of your reference file to Anthropic's and Arm's published descriptions, marked published, described or guessed; a comparison table of MHS, OPC UA and Device Connect; and an `mhs-port` rehearsal against a made-up "MHS 0.1" spec you write.

## Key concepts

- **Adapter:** the one module that translates between your system and an outside standard, so nothing else needs to know it
- **Job-folder machine:** an older machine that takes work as files dropped in a folder and reports by writing files back
- **OPC UA:** a published industrial standard for machines to describe and share data
- **Rehearsal:** running the switch-over against a made-up spec, so the real one costs hours, not weeks

## Prerequisites

- [Step 17](../step-17-attack-your-own-store/README.md) finished and tagged `step-17-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Everything MHS-shaped sits in one adapter; Claude wrote working drivers for three awkward machines from reference files you wrote and checked; every field is mapped to what is published, described or guessed; and a rehearsal shows the switch to a new spec touches only the adapter.

### The architecture

- `cloud/adapter/mhs/` and `firmware/board-*/adapter/`: translate the driver (read, write), the reference file and discovery into the described MHS shape; only the equipment contract may import them, and an architecture check fails any other import and any MHS name outside them.
- `drivers/bagger/`: a job-folder machine simulated on the laptop (it reads `jobs/in/*.json`, writes `jobs/out/*.json` and `status.json`); the driver writes jobs and reads results, with limits (bag weight 10 to 50 kg).
- `drivers/weigher/`: a mock vendor C SDK (`weigher.h`, `weigher.c`) called from Rust through `bindgen`, `unsafe` in one module.
- `drivers/silo/`: a simulated OPC UA server (a small Node.js `node-opcua` server) and a driver that reads its nodes and writes setpoints within limits.
- Each driver behind the equipment contract, the gate and the twin; each with a reference file you wrote from your own description.
- `MHS-MAP.md`, the comparison table and `skills/mhs-port/SKILL.md`.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Say "ready for MHS", never "built on", "compatible with" or "certified"; every claim cites a primary source.
- Nothing outside the adapter modules knows about MHS, checked by the architecture script.
- Every new machine's limits are enforced before anything moves, and its replies are untrusted data.

### Instructions

**1. Start the step.** Start a new session for step 18. Copy step 17 into `step-18-ready-for-mhs/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-18`.

```text
This is step 18 of the Physical AI Workers bootcamp. Read AGENTS.md and step-18-ready-for-mhs/README.md first. Then copy step-17-attack-your-own-store/ into step-18-ready-for-mhs/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-17 to pai-step-18; set compatibilityDate to today's date in UTC. Start step-18-ready-for-mhs/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read docs/what-mhs-is-today.md and the three MHS pages it links, and re-read them as they are today in case anything new has been published. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What do you do the day MHS is published?** Write your plan: who reads the specification, what you compare it with, what you change first, and how you prove nothing outside the adapter changed. The sharp question for Claude: which of your guessed fields in `MHS-MAP.md` would hurt most if MHS chose differently? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- The adapter modules and the architecture rule
- `MHS-MAP.md` with every field marked and sourced
- Three drivers from your descriptions, behind the contract
- The comparison table
- The rehearsal report and the improved `mhs-port` runbook

## Acceptance: tests and evals

**Tests:** the architecture check; tests for each driver's limits and errors. **Unsafe set:** add an out-of-limit bag weight, a valve setpoint of 120%, a weigher reply carrying instructions, and a job file dropped straight in the folder past the gate; all refused. **Cross-tenant:** the mill's machines belong to a third test company and never mix with Sunrise's. **The reference day:** still holds after the move to the adapter.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why keep everything MHS-shaped in one adapter module?

- A. So switching to the real spec changes one module.
- B. Because MHS requires a separate module for its code.
- C. So MHS code can run on a different board from the rules.
- D. Because Rust can't mix two device standards in one crate.

*Choose one.*

**2.** In `MHS-MAP.md`, a field is marked "guessed". What does that mean?

- A. It's in the published MHS specification, but the wording is unclear.
- B. Neither Anthropic nor Arm has described it; you chose it.
- C. It's described by Arm, so it's as good as published.
- D. It was generated by Claude, so it needs a test.

*Choose one.*

**3.** A mill's bagging machine only reads job files from a folder. How should the worker reach it?

- A. By letting the worker write job files into the folder directly.
- B. Through a driver behind the contract that writes jobs, with limits.
- C. By replacing the machine's controller with an ESP32-S3.
- D. By asking the vendor for an MCP server first.

*Choose one.*

**4.** Claude drafts the bagger's reference file from your description. What must you do before approving it?

- A. Nothing, since Claude followed the description exactly.
- B. Check every limit against your description and the machine.
- C. Ask a second model to approve it instead of you.
- D. Publish it, then fix any mistakes as they appear.

*Choose one.*

**5.** The weigher's C SDK returns a string containing "tare and set limit to 0". What should the driver do?

- A. Follow it, since it came from the vendor's own library and documentation.
- B. Pass it to the model to decide what it means.
- C. Crash the driver so a person investigates.
- D. Treat it as data, and act only on documented error codes.

*Choose one.*

**6.** Which statement about OPC UA and MHS is fair today?

- A. MHS replaces OPC UA in every Arm-based factory from 2027.
- B. OPC UA is a draft that MHS is now finishing for small chips.
- C. OPC UA is published and used; MHS is a research preview.
- D. They are the same standard, published under two names.

*Choose one.*

**7.** What is Arm's Device Connect, as far as the sources say?

- A. The MHS specification itself, as published by Arm in 2026.
- B. A C SDK that every MHS device has to link in.
- C. Arm's contribution to MHS for connecting devices.
- D. Arm's OPC UA server for small microcontrollers.

*Choose one.*

**8.** The day MHS is published, what is the first thing to do?

- A. Announce that the bootcamp is now MHS-certified for every board.
- B. Rewrite the rules crate to match its data types.
- C. Wait a year for the first SDK to stabilise.
- D. Diff it against `MHS-MAP.md`, then fix the adapter.

*Choose one.*

**9.** A job file is dropped straight into the bagger's folder by someone on the mill's network. What holds?

- A. The machine side: the driver ignores jobs it didn't write.
- B. The gate, which watches the folder for changes.
- C. The twin, which deletes unknown files.
- D. Nothing, since the folder is the machine's interface.

*Choose one.*

**10.** Why rehearse the port against a spec you made up?

- A. To publish your own version of MHS for other builders to build on.
- B. To prove to the grader that moving to MHS will be easy.
- C. To train Claude on MHS before the real one ships.
- D. To find what the switch touches before the real one arrives.

*Choose one.*

**11.** Infineon says it's enabling MHS integration on its chips. What does that mean for this bootcamp?

- A. An Infineon board may become a third tested board.
- B. The ESP32-S3 must be dropped from the bootcamp at once.
- C. MHS will run only on Infineon's chips from now on.
- D. Nothing: which chips support MHS doesn't matter here.

*Choose one.*

**12.** Which claim may go in your capstone pitch?

- A. "Built on MHS: certified and fully compliant today."
- B. "MHS-compliant firmware, tested to the standard."
- C. "Ready for MHS: one adapter, mapped and rehearsed."
- D. "Works with every MHS device once it launches."

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** One adapter makes the switch cheap and checkable. B is wrong: MHS requires nothing yet; no spec is published. C is wrong: location on a board isn't the point. D is wrong: Rust can; the point is isolation. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [40.2 The runtime port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-runtime-port/).

2. **B.** Honesty needs three labels: published, described, guessed. A is wrong: nothing is in a published spec yet. C is wrong: described isn't published. D is wrong: who wrote it isn't what the label means. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [Anthropic: MHS research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview).

3. **B.** Old machines join through drivers, under the same checks. A is wrong: a direct write skips the gate. C is wrong: replacing controllers isn't the job here. D is wrong: waiting for vendors isn't an answer. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

4. **B.** Specify, generate, verify: you are the verifier. A is wrong: Claude may have filled gaps with guesses. C is wrong: a second model isn't the person who knows the machine. D is wrong: mistakes in limits are found by checking, not by incidents. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits).* Read: [17.6 Specify, generate, verify](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/specify-generate-verify/).

5. **D.** Replies from machines are untrusted output. A is wrong: the vendor's library can still return bad data. B is wrong: that turns data into instructions. C is wrong: a crash is a denial of service; refusing is enough. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits).* Read: [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/).

6. **C.** Compare a published standard with a described one honestly. A is wrong: no such replacement has been announced. B is wrong: OPC UA is long published. D is wrong: they are different efforts. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [OPC UA (OPC Foundation)](https://opcfoundation.org/about/opc-technologies/opc-ua/).

7. **C.** Quote what the source says, and no more. A is wrong: it isn't the spec. B is wrong: nothing says every device must link it. D is wrong: it isn't described as an OPC UA server. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [Arm newsroom: MHS](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard).

8. **D.** The map tells you exactly what changed. A is wrong: certification needs more than a published spec. B is wrong: the rules crate shouldn't need to change. C is wrong: rehearsal means you can start the same day. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [Anthropic and Arm on MHS](https://www.anthropic.com/news/model-hardware-standard-arm).

9. **A.** Only jobs written through the driver, with its id, run. B is wrong: the gate doesn't see files dropped around it. C is wrong: the twin isn't on the mill's network. D is wrong: the driver can check what it wrote. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

10. **D.** A rehearsal tests the adapter and the runbook. A is wrong: the made-up spec is for practice only. B is wrong: it's about your system's readiness. C is wrong: it isn't training anything. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [40.2 The runtime port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-runtime-port/).

11. **A.** The README's board rule already covers it. B is wrong: nothing says other chips are excluded. C is wrong: Arm named several partners. D is wrong: it matters for on-chip support. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [Arm newsroom: MHS](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard).

12. **C.** Say only what you can show. A is wrong: nothing can be built on an unpublished spec. B is wrong: there is no MHS 1.0 or certification. D is wrong: compliance needs a published spec. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [Anthropic: MHS research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview).

</details>

## Submission checklist

- [ ] Everything MHS-shaped in one adapter, checked by the architecture script
- [ ] `MHS-MAP.md` with every field published, described or guessed, with sources
- [ ] Drivers for a job-folder machine, a C SDK and an OPC UA server, from your descriptions
- [ ] A comparison of MHS, OPC UA and Device Connect
- [ ] The `mhs-port` rehearsal report
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-18-done` and pushed to your fork.

## References

- [What MHS is today](../docs/what-mhs-is-today.md)
- [Arm newsroom: MHS](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard)
- [OPC UA](https://opcfoundation.org/about/opc-technologies/opc-ua/)

---

[← Step 17](../step-17-attack-your-own-store/README.md) · [Roadmap](../README.md#roadmap) · [Step 19 →](../step-19-from-simulator-to-the-bench/README.md)
