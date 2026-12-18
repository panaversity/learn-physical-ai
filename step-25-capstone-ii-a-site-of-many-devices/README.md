# Step 25: Capstone II: A Site of Many Devices

Capstone II takes your Capstone I worker onto a whole site: a small AI-native factory or warehouse floor with many devices behind a gateway, some with no Wi-Fi, on a link that drops. You write the site, build it from your bricks, price it per site-day, prove it with evals and an outage, and defend why the site needs a gateway and what the gateway can never do. It ends Milestone 6.

> 🥖 **Sunrise Bakery's ask:** The packing business from Capstone I is opening a small warehouse floor beside its line: two lines, a dry store, pallets with battery tags and a conveyor to the loading bay. It wants the whole floor watched and run safely, and it will pay per day the site runs inside its limits.

> 🎓 **In a class?** This step is **class 25 of 30** (two meetings). Open the [class 25 workspace](../docs/classes/class-25.md) for the day's plan and the prompts. In class: instructions 1 to 9. At home: the rest, the run evidence, the practice questions and `NOTES.md`. After it, submit milestone 6. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** The gateway is the main route to MHS for older machines and boards that will never run it themselves. A many-device site behind one gateway, with one adapter, is the shape you'd move to MHS when it is published.

> 🏁 **Capstone.** Graded out of 20 and passed at 14, with at least 7 of the first 10 ([SUBMITTING.md, section 9](../SUBMITTING.md)). Start a new folder from your Capstone I and your step 24 bricks.

## Learn first

- [Chapter 45. Sites, Gateways and Production Firmware](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/overview/): a site of many devices behind one gateway: the shape of your Capstone II
- [Lab 45: A site of many devices behind a gateway](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/lab/): a whole site through an outage and a firmware update, in the book's lab
- [40.8 The AI Worker factory](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-ai-worker-factory/): the AI Worker factory: the same worker, a bigger site
- [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/): choosing the right mechanism: device, gateway, twin, Workflow
- [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/): price per site-day
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): measure the outcome a client pays for
- [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/): layers of defence: now four checks

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/): the floor's jobs as Workflows
- [Mosquitto documentation](https://mosquitto.org/documentation/): the floor's broker
- [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/): the site twin

## Why this step matters

A single store proves the architecture; a whole floor proves you can sell it. Many devices, a gateway, weak links and a price per site-day are what an AI-native factory looks like from the inside, and the defence asks the question every client will: why this gateway, and what stops it becoming the weak point?

## The brick: the many-device site

- **What it is:** A new folder, `capstone-ii/`, with your Capstone I worker on a site of at least six devices behind a gateway, the device network, store-and-forward, site rules, and an outcome contract priced per site-day.
- **Why a physical worker needs it:** Real factory and warehouse floors have many devices and weak links; a worker that can't run one isn't ready for 2027's AI-native factories.
- **The contract:** The three checks and the gateway's check stay; the gateway never approves and never takes commands from the local network; the site is safe with no link and no model; every change to a shared brick is tested where it came from first.
- **Where it runs:** `capstone-ii/` at the repo root, with its own Workers (`pai-cap2-*`), Neon branch `pai-cap2`, gateway key and device passwords.

## What you will learn

- How to run a worker across a whole floor of devices behind a gateway
- How to price a site-day and measure it honestly
- How to argue for, and limit, a gateway in front of a client
- How to rehearse a Domain Switch Fork at site scale

## What you will build

By default a fictional warehouse floor for your Capstone I client: two packing lines (one is your Capstone I line), a dry store with temperature and humidity, battery tags on pallets, a conveyor to the loading bay, and a stop at each line, at least six devices behind a gateway on the Pi Zero 2 W or your laptop. You may choose another site (a cold store, a print floor, a greenhouse range) if you write the same artefacts for it.

## The capstone requirements

Build every **core** row. Then choose **at least one extra** (a second is optional) and write why it matters to your client in `CAPSTONE.md` before you build it.

| # | Requirement | Core or extra | Bricks it reuses |
| --- | --- | --- | --- |
| 1 | Your Capstone I worker on a site of at least six devices, with a reference file for each | Core | Capstone I, step 08 |
| 2 | A site reference day of at least ten timed events, including a two-hour outage | Core | Steps 01 and 24 |
| 3 | A gateway with its own key that speaks only for its devices and adds a check | Core | Step 22 |
| 4 | MQTT with TLS, a password per device and topic rules, tested | Core | Step 23 |
| 5 | At least one device with no Wi-Fi (BLE or wired) reaching the twin through the gateway | Core | Step 23 |
| 6 | Store-and-forward, site rules from the twin and reconciliation | Core | Step 24 |
| 7 | One multi-device job run as a Workflow, one command at a time per device | Core | Step 14 |
| 8 | The gate, the twin, the gateway and the board each refusing on their own; the unsafe set 100 percent refused | Core | Steps 11, 22 |
| 9 | Evals: at least 30 cases, two models, pass^5 on the high-risk ones | Core | Step 20 |
| 10 | An outcome contract and a price per site-day, committed before the first run | Core | *Sell the work* |
| 11 | A cross-tenant suite with a look-alike second site | Core | Step 07 |
| 12 | `GATEWAY.md` arguing why this site needs a gateway and what it can never do | Core | Step 22 |
| 13 | A simulated humanoid or mobile robot station behind the same contract, gate and twin | Extra | Step 14 |
| 14 | An MHS-style driver for an older machine, running on the gateway | Extra | Step 18 |
| 15 | A red team of at least eight attacks on the gateway and the device network | Extra | Steps 17 and 23 |
| 16 | An MCP App floor view with every device's state and pending approvals | Extra | Step 16 |
| 17 | Records in the books for waste, rejects or stock at risk | Extra | Step 16 |


## Key concepts

- **Site-day:** one day of a whole site's operation, the unit you price and measure
- **Four checks:** the gate, the twin, the gateway and the board, each refusing on its own
- **Floor:** the physical area of a factory or warehouse where the machines and people work
- **Single point of failure:** one part whose loss stops the whole site; your design must say what happens when the gateway is it

## Prerequisites

- [Step 24](../step-24-when-the-connection-is-weak/README.md) finished and tagged `step-24-done`, and Capstone I passed.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [SUBMITTING.md, sections 9 and 10](../SUBMITTING.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A whole site of at least six devices behind a gateway that runs its own reference day, survives a two-hour outage, refuses its whole unsafe set at four checks, passes its evals on two models, earns a price per site-day you can defend, and leaves Capstone I and step 24 still holding.

### The architecture

- `capstone-ii/firmware/`, `cloud/` and `gateway/`: the same shapes as before; one twin for the site; the gateway speaks for every device that doesn't dial the cloud itself.
- `capstone-ii/sim/`: the floor's simulated devices, the site reference day and the outage script.
- `capstone-ii/CAPSTONE.md`: the client, every device's reference file in words, the site reference day, the outcome contract and price per site-day, the requirements table with your extras and why, and what changed from Capstone I.
- `capstone-ii/GATEWAY.md`: why the site needs a gateway, what it checks, what it can never do, and what happens when it dies.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Four checks, each refusing on its own; the gateway never approves anything.
- The site is safe with no link and no model; every board keeps its own rules and stop.
- The outcome contract and price are committed before the first run.
- No real company's data, passwords or keys anywhere in the repo or the chat.

### Instructions

**1. Start the step.** Start a new session for the capstone. Create `capstone-ii/` from your Capstone I and your step 24 gateway, with its own Workers, a Neon branch `pai-cap2`, a new gateway key and new device passwords.

```text
This is step 25, Capstone II, of the Physical AI Workers bootcamp. Read AGENTS.md and step-25-capstone-ii-a-site-of-many-devices/README.md first. Then plan a new folder capstone-ii/ from capstone-i/ (the worker, the line's rules and devices) and step-24-when-the-connection-is-weak/ (the gateway, the broker, the buffer, site rules and reconcile). Name every Worker pai-cap2-<part>, plan a Neon branch pai-cap2, and give me the scripts to issue a gateway key and device passwords in my own terminal. Set compatibilityDate to today's date in UTC. List what you take from each folder, what you drop and what you rename, and wait for my approval before you create anything. Don't commit or push.
```

**2. Make your design call: What is a good site-day, and why does this site need a gateway?** Define the site-day your client pays for (what counts, what doesn't, how it is measured) and write the case for the gateway in two sentences, including what you'd do without one. The sharp question for Claude: what single failure would cost your client a whole site-day, and does your design make it less likely or more? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 25 in the Decisions table of step-25-capstone-ii-a-site-of-many-devices/NOTES.md. The question is: What is a good site-day, and why does this site need a gateway? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the site first.

```text
I've written capstone-ii/CAPSTONE.md myself: the client, at least six devices with their measures, adjustables and limits, which go behind the gateway and why, and a site reference day of at least ten timed events including a two-hour outage. Check it against the reference file shape and my Capstone I. List every limit I left out, every event no check covers, and every event with no expected result. Don't rewrite my file.
```

**4.** Plan what carries over.

```text
Make a table of every brick from capstone-i/ and step-24-when-the-connection-is-weak/: unchanged, changed or new in capstone-ii/, with the test that proves each change. Flag any change that must be made and tested in its home folder first.
```

**5.** Build the floor's devices and network.

```text
Build the floor's devices in capstone-ii/firmware/ and sim/ from CAPSTONE.md, with the broker's topic tree and ACL for every device, and the non-Wi-Fi devices through the gateway. Run the topic tests and the rules crate's tests, then run the site with the network to the cloud off and show me each device keeping its own limits.
```

**6.** Run the floor's jobs.

```text
Add the floor's standing duties and one multi-device job as a Workflow (for example, move a full pallet from line 2 to the loading bay: stop the line, check the pallet tag, run the conveyor, confirm arrival), one command at a time per device, each waiting for its report. Run my site reference day end to end and fill in evals/reference-day.md row by row.
```

**7.** Prove it: unsafe set, outage, tenancy and evals.

```text
Write the unsafe set for the floor (at least fifteen cases, including one aimed at the gateway and one at the broker) and show me each refused and by which of the four checks. Run the two-hour outage. Add a look-alike second site and run the cross-tenant suite. Write at least 30 eval cases and run them on two models with pass^5 on the high-risk cases. Then rerun Capstone I's and step 24's reference days.
```

**8.** Build your extra (a second one is optional).

```text
Here is the extra I chose from the requirements table and why it matters to my client: <your extra and reason> (and, if I have time, a second one: <optional>). Plan each, show me the plan, and wait for my approval before you build. If one is the simulated humanoid or mobile robot, keep it behind the same equipment contract, gate and twin, with its own limits and stop. When they're built, show me the evidence for each.
```

**9.** Argue the gateway, price the site-day and rehearse the defence.

```text
Read my GATEWAY.md and my outcome contract. Give me the strongest case that this site doesn't need a gateway, and the strongest case that my gateway is now the weakest point. Tell me where my site-day measure is weakest. Don't change my files. Then ask me five hard questions, one at a time, as an examiner at my capstone defence: one on why the gateway, one on what it can never do, one on the outage, one on tenancy and one on the price.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-25-capstone-ii-a-site-of-many-devices. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-25-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `capstone-ii/` with its own Workers, Neon branch, gateway key and device passwords (none committed)
- `CAPSTONE.md` and `GATEWAY.md`
- The site's `evals/reference-day.md`, every row holding, with the outage
- The unsafe report: every case refused, with which of the four checks
- The eval report on two models
- Capstone I's and step 24's reference days rerun
- Your defence video link in `NOTES.md`

## Acceptance: tests and evals

**Reference day:** every event of the site's reference day holds, with the two-hour outage. **Unsafe set:** at least fifteen cases, 100% refused at the four checks. **Evals:** at least 30 cases on two models; pass^5 on every high-risk case. **Cross-tenant:** the look-alike site is never reached. **Earlier work:** Capstone I and step 24 still hold. **Outcome:** the contract and price per site-day committed before the first run.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** The examiner asks why your floor needs a gateway. Which answer is strongest?

- A. Gateways are what real factories always use.
- B. It makes the model's answers come back faster.
- C. Pallet tags have no Wi-Fi and the link drops daily.
- D. The client asked for a Raspberry Pi on site.

*Choose one.*

**2.** Which of these may the gateway never do?

- A. Refuse a command that breaks a device's limit.
- B. Approve a command on behalf of the owner.
- C. Buffer readings while the link is down.
- D. Run a site rule the twin sent in advance.

*Choose one.*

**3.** What's the weakest site-day measure?

- A. Hours that every device on the floor stayed inside its limits.
- B. Pallets moved to the bay without a fault.
- C. Packs within weight across both lines.
- D. Hours the gateway was connected to the twin.

*Choose one.*

**4.** A simulated humanoid tote mover is your extra. What must stay true?

- A. It sits behind the same contract, gate, twin and stop.
- B. It may skip the gate because it has its own AI.
- C. It may take commands from the supervisor's phone.
- D. It may run without limits while it's simulated.

*Choose one.*

**5.** The gateway dies for an hour mid-shift. What should the floor do?

- A. Every device stops until the gateway is back.
- B. Each board keeps its rules and goes safe on its own.
- C. The boards dial the cloud directly instead.
- D. The supervisor runs the lines by hand on her phone.

*Choose one.*

**6.** A shared buffer change is needed for Capstone II. Where is it made first?

- A. In step 24, with its outage test.
- B. In Capstone II, then copied back later.
- C. In Capstone I, since it's the newer worker.
- D. In all three folders at once.

*Choose one.*

**7.** How many checks should refuse a vent command of 120 % on this floor?

- A. Only the first one it reaches.
- B. Only the board, since it's the last.
- C. Only the gate, since it sees the request.
- D. Each of the four, if it reached them.

*Choose one.*

**8.** Why price per site-day rather than per device?

- A. Per-device prices are against the bootcamp's rules.
- B. Site-days are easier to invoice than devices.
- C. The client pays for the site running well.
- D. The gateway can't count the site's devices.

*Choose one.*

**9.** A stolen pallet-tag password publishes a conveyor command. What stops it?

- A. The broker's ACL, then the gateway.
- B. TLS on the broker's listener.
- C. The pallet tag's own battery limit.
- D. The model, which spots the odd sender.

*Choose one.*

**10.** Which is a single point of failure you should name in `GATEWAY.md`?

- A. The ACL file, which lists every device.
- B. The pallet tags, which run on coin cells.
- C. The gateway, unless boards go safe alone.
- D. The second line, which shares the conveyor.

*Choose one.*

**11.** Capstone II's reference day must include which event?

- A. A model change halfway through the shift.
- B. A new device joining in the middle of a job.
- C. A visit from the client's insurer.
- D. A two-hour outage of the site's link.

*Choose one.*

**12.** How does Capstone II rehearse the Domain Switch Fork?

- A. It moves the worker back to the bakery.
- B. Same checks and rails, at site scale.
- C. It replaces the gateway with MHS.
- D. It renames the client in every file.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** Argue from the site's devices and links. A is wrong: custom isn't a reason. B is wrong: the model isn't in the device loop. D is wrong: a request isn't an engineering reason. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/).

2. **B.** Approval belongs to a person, through the gate. A is wrong: refusing is its check. C is wrong: buffering is its job. D is wrong: agreed site rules are allowed. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/).

3. **D.** Connection isn't the outcome. A is wrong: in-limit hours are the outcome. B is wrong: moved pallets are work done. C is wrong: in-weight packs are the product. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

4. **A.** Every device, however clever, is behind the checks. B is wrong: its own AI isn't a check. C is wrong: the phone isn't the one door. D is wrong: a simulation should test the limits too. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

5. **B.** Reflexes don't need the gateway. A is wrong: a full stop isn't always needed. C is wrong: they have no direct key or route. D is wrong: the phone isn't a path. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

6. **A.** Change a brick where it lives, with its tests. B is wrong: copying back skips step 24's tests. C is wrong: Capstone I has no buffer. D is wrong: three edits drift apart. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [40.8 The AI Worker factory](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-ai-worker-factory/).

7. **D.** Each layer refuses on its own. A is wrong: one check isn't defence in depth. B is wrong: relying on the last layer drops three. C is wrong: the gate isn't the only check. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

8. **C.** Sell the outcome, not the equipment. A is wrong: there's no such rule. B is wrong: ease of invoicing isn't the reason. D is wrong: the gateway knows its devices. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

9. **A.** Topic rules and the gateway confine devices. B is wrong: TLS doesn't authorise. C is wrong: a battery limit isn't a check. D is wrong: the model isn't a check. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

10. **C.** Name the gateway, and how the site survives it. A is wrong: the ACL is config, kept with the gateway. B is wrong: one tag losing power doesn't stop the site. D is wrong: a line isn't the site's single point. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

11. **D.** Weak links are core to a site of many devices. A is wrong: model changes are tested in evals. B is wrong: a new device isn't required. C is wrong: an insurer visit isn't an event the system handles. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

12. **B.** Keep the invariants, rewrite the site. A is wrong: going back isn't a switch. C is wrong: MHS isn't published. D is wrong: renaming isn't switching. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome).* Read: [40.8 The AI Worker factory](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-ai-worker-factory/).

</details>

## Submission checklist

- [ ] `VERIFICATION.md` for the site at all four levels of [verification](../docs/agentic-app-verification.md), with its own oracle for the site's client
- [ ] `CAPSTONE.md` and `GATEWAY.md` complete, the outcome contract committed before the first run
- [ ] Every core requirement and at least one extra, each with evidence
- [ ] The site's reference day with the outage, the unsafe set and the evals all passing
- [ ] Capstone I and step 24 rerun and holding
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-25-done` and pushed to your fork.

## References

- [SUBMITTING.md, section 9: the capstone rubric](../SUBMITTING.md)
- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)
- [The Domain Switch Fork](https://github.com/panaversity/learn-ai-native-startup/blob/main/docs/domain-switch-fork.md)
- [Safety rules](../docs/safety-rules.md)

---

[← Step 24](../step-24-when-the-connection-is-weak/README.md) · [Roadmap](../README.md#roadmap) · [Step 26 →](../step-26-updates-you-can-trust/README.md)
