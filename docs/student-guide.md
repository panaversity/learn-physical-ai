# Build Physical AI Workers: Student Guide

This guide is for students who take [Build Physical AI Workers Ready for the Model Hardware Standard (The AI-Native Founders Academy Part IV)](../README.md) in a class with an instructor. It explains how the classes work, then lists all 30 classes: what each is for, what you build, what happens in class and at home, and when you submit. You learn by building: in every class you give your own Ledger Desk worker, the one you built in Parts I to III, more of a body, and you prove each change with tests and with the flour store's reference day.

## Start here: at the start of the semester

You don't need to read this whole guide now. Do these six things before class 1, then work week by week from [Your class, week by week](classes/README.md).

1. **Check what you need:** the checklist in [What you need](#what-you-need): Part III finished, with your worker still passing Sunrise Bakery's reference day (or [Step 00b](../step-00b-a-starter-worker/README.md) if you come in directly), and a spending limit on every provider you use. **You don't need to buy anything:** the free Virtual track earns full marks.
2. **Set up your computer** for [Windows, an Apple Silicon Mac or Linux](set-up-your-computer.md). The Rust toolchain for the ESP32-S3 needs about 10 GB and a long first build, so do it before class 1, not in it.
3. **Read [Safety rules](safety-rules.md) and [the reference day](reference-day.md),** and, if you did the book's Labs 41 to 45, [From Lahore Foods' cold room to Sunrise's flour store](from-lahore-foods-to-sunrise.md); then try [Step 00's six checks](../step-00-readiness-check/README.md) on your own: each has a short test, and the ones you pass need no reading.
4. **Read [How every class works](#how-every-class-works)**, the one section that explains the rhythm of every class.
5. **Check the bootcamp skills** (Step 00): **work-checker**, which checks a step before you commit it, and **practice-questions**, which asks you each step's practice questions one at a time and runs step 32's two mocks as timed sittings. They come with your fork, for Claude Code and Codex ([work-checker](work-checker.md), [practice-questions](practice-questions.md)). A third, **mhs-port**, is a runbook you rehearse in step 18.
6. **Bookmark [Your class, week by week](classes/README.md).** Every class has a workspace there: the reading before class, the job, the new words, your design call, a plan for each 3-hour meeting, each instruction and its prompt word for word, and the home work. The [semester edition](semester-edition.md) has the timetable, the paces and [your home-work budget](semester-edition.md#your-home-work-budget). When you are stuck, follow [If you get stuck or fall behind](#if-you-get-stuck-or-fall-behind).

**Every class, in one line:** read at home; in class write your design call with every AI app closed and commit it, then work down the step's instructions in Claude Code, tests first, let a classmate try to break your store, check the step with the work-checker skill, and commit and push before you leave; at home finish the step, save `run.md` and `serial.log`, answer the practice questions on your own before you see each answer, and write your reflection in `NOTES.md`.

**Contents**

- [Your class, week by week](classes/README.md) (every week)
- [The 30 classes at a glance](#the-30-classes-at-a-glance)
- [What this class aims for](#what-this-class-aims-for)
- [Where you are heading: eight milestones](#where-you-are-heading-eight-milestones)
- [Part 1: The bootcamp and how classes work](#part-1-the-bootcamp-and-how-classes-work)
- [How every class works](#how-every-class-works)
- [Part 2: The 30 classes](#part-2-the-30-classes)
  - [Class 1: Ready to start, and the flour store's day](#class-1-ready-to-start-and-the-flour-stores-day)
  - [Class 2: Readings you can trust](#class-2-readings-you-can-trust)
  - [Class 3: Actuators with limits](#class-3-actuators-with-limits)
  - [Class 4: Rules that need no model](#class-4-rules-that-need-no-model)
  - [Class 5: Devices on the network](#class-5-devices-on-the-network)
  - [Class 6: The site twin](#class-6-the-site-twin)
  - [Class 7: Devices with their own keys](#class-7-devices-with-their-own-keys)
  - [Class 8: The device describes itself](#class-8-the-device-describes-itself)
  - [Class 9: The equipment brick](#class-9-the-equipment-brick)
  - [Class 10: Devices on the MCP server](#class-10-devices-on-the-mcp-server)
  - [Class 11: Owners, agents and the gate](#class-11-owners-agents-and-the-gate)
  - [Class 12: A person approves what matters](#class-12-a-person-approves-what-matters)
  - [Class 13: Standing duties over the store](#class-13-standing-duties-over-the-store)
  - [Class 14: A small line: robots on one job](#class-14-a-small-line-robots-on-one-job)
  - [Class 15: Edge intelligence and failure](#class-15-edge-intelligence-and-failure)
  - [Class 16: The store in the chat and the books](#class-16-the-store-in-the-chat-and-the-books)
  - [Class 17: Attack your own store](#class-17-attack-your-own-store)
  - [Class 18: Ready for MHS](#class-18-ready-for-mhs)
  - [Class 19: From simulator to the bench](#class-19-from-simulator-to-the-bench)
  - [Class 20: Prove it works](#class-20-prove-it-works)
  - [Class 21: Capstone I: the physical factory](#class-21-capstone-i-the-physical-factory)
  - [Class 22: The gateway on a Raspberry Pi](#class-22-the-gateway-on-a-raspberry-pi)
  - [Class 23: Devices that can't use Wi-Fi](#class-23-devices-that-cant-use-wi-fi)
  - [Class 24: When the connection is weak](#class-24-when-the-connection-is-weak)
  - [Class 25: Capstone II: a site of many devices](#class-25-capstone-ii-a-site-of-many-devices)
  - [Class 26: Updates you can trust](#class-26-updates-you-can-trust)
  - [Class 27: Locked-down boards](#class-27-locked-down-boards)
  - [Class 28: A fleet you can watch](#class-28-a-fleet-you-can-watch)
  - [Class 29: Ready for production](#class-29-ready-for-production)
  - [Class 30: Know the exam, then revise](#class-30-know-the-exam-then-revise)
- [Part 3: Grading, help and rules](#part-3-grading-help-and-rules)
  - [Grading and submission](#grading-and-submission)
  - [If you get stuck or fall behind](#if-you-get-stuck-or-fall-behind)
  - [Rules](#rules)
  - [What you need](#what-you-need)
  - [Glossary: every new word](#glossary-every-new-word)

## The 30 classes at a glance

| Class | Steps | You leave with | Also in this class |
| --- | --- | --- | --- |
| [1. Ready to start, and the flour store's day](#class-1-ready-to-start-and-the-flour-stores-day) | 00, 01 | `step-00-done`, `step-01-done` pushed | two meetings |
| [2. Readings you can trust](#class-2-readings-you-can-trust) | 02 | `step-02-done` pushed | — |
| [3. Actuators with limits](#class-3-actuators-with-limits) | 03 | `step-03-done` pushed | — |
| [4. Rules that need no model](#class-4-rules-that-need-no-model) | 04 | `step-04-done` pushed | **defence**, submit milestone 1 |
| [5. Devices on the network](#class-5-devices-on-the-network) | 05 | `step-05-done` pushed | — |
| [6. The site twin](#class-6-the-site-twin) | 06 | `step-06-done` pushed | — |
| [7. Devices with their own keys](#class-7-devices-with-their-own-keys) | 07 | `step-07-done` pushed | — |
| [8. The device describes itself](#class-8-the-device-describes-itself) | 08 | `step-08-done` pushed | — |
| [9. The equipment brick](#class-9-the-equipment-brick) | 09 | `step-09-done` pushed | submit milestone 2 |
| [10. Devices on the MCP server](#class-10-devices-on-the-mcp-server) | 10 | `step-10-done` pushed | — |
| [11. Owners, agents and the gate](#class-11-owners-agents-and-the-gate) | 11 | `step-11-done` pushed | — |
| [12. A person approves what matters](#class-12-a-person-approves-what-matters) | 12 | `step-12-done` pushed | **defence**, submit milestone 3 |
| [13. Standing duties over the store](#class-13-standing-duties-over-the-store) | 13 | `step-13-done` pushed | — |
| [14. A small line: robots on one job](#class-14-a-small-line-robots-on-one-job) | 14 | `step-14-done` pushed | — |
| [15. Edge intelligence and failure](#class-15-edge-intelligence-and-failure) | 15 | `step-15-done` pushed | — |
| [16. The store in the chat and the books](#class-16-the-store-in-the-chat-and-the-books) | 16 | `step-16-done` pushed | — |
| [17. Attack your own store](#class-17-attack-your-own-store) | 17 | `step-17-done` pushed | **defence**, submit milestone 4 |
| [18. Ready for MHS](#class-18-ready-for-mhs) | 18 | `step-18-done` pushed | — |
| [19. From simulator to the bench](#class-19-from-simulator-to-the-bench) | 19 | `step-19-done` pushed | — |
| [20. Prove it works](#class-20-prove-it-works) | 20 | `step-20-done` pushed | — |
| [21. Capstone I: the physical factory](#class-21-capstone-i-the-physical-factory) | 21 | `step-21-done` pushed | two meetings, **defence**, submit milestone 5 |
| [22. The gateway on a Raspberry Pi](#class-22-the-gateway-on-a-raspberry-pi) | 22 | `step-22-done` pushed | — |
| [23. Devices that can't use Wi-Fi](#class-23-devices-that-cant-use-wi-fi) | 23 | `step-23-done` pushed | — |
| [24. When the connection is weak](#class-24-when-the-connection-is-weak) | 24 | `step-24-done` pushed | — |
| [25. Capstone II: a site of many devices](#class-25-capstone-ii-a-site-of-many-devices) | 25 | `step-25-done` pushed | two meetings, **defence**, submit milestone 6 |
| [26. Updates you can trust](#class-26-updates-you-can-trust) | 26 | `step-26-done` pushed | — |
| [27. Locked-down boards](#class-27-locked-down-boards) | 27 | `step-27-done` pushed | — |
| [28. A fleet you can watch](#class-28-a-fleet-you-can-watch) | 28 | `step-28-done` pushed | — |
| [29. Ready for production](#class-29-ready-for-production) | 29 | `step-29-done` pushed | **defence**, submit milestone 7 |
| [30. Know the exam, then revise](#class-30-know-the-exam-then-revise) | 30, 31, 32 | `step-30-done` pushed; steps 31 and 32 at home | submit milestone 8 |

Where you are in the bootcamp. Each class's [workspace](classes/README.md) says what to do on the day; its short entry in Part 2 says what it is for. Every class ends the same way: a check with the work-checker skill and a commit.

## What this class aims for

> [!IMPORTANT]
> **The world's two biggest AI labs have changed what software is.** OpenAI launched [Dots](https://openai.com/index/introducing-dots/). Anthropic launched [Claude Duet](https://claude.com/product/claude-duet). Neither waits for you to type a prompt. They watch your work, notice what needs doing, prepare it in the background on their own computer, and ask you only before what matters. **Parts II and III built one of your own, from bricks. Here it gets a body:** it senses and acts in the physical world, ready for the [Model Hardware Standard](https://www.anthropic.com/news/model-hardware-standard-arm).

**Our mission.** We are developing Proactive, Always-on, and Ambient Vertical AI Workers using an open technology stack. Our ambitious goal is to build industry-specific AI products that meet or beat Anthropic’s Claude Duet and OpenAI Dots in their respective verticals, offering businesses greater flexibility, lower costs, and full control over their AI infrastructure. **Part IV takes the worker onto the factory floor, ready for the Model Hardware Standard.**

> [!IMPORTANT]
> **Why MHS matters.** We believe MHS will completely change AI applications in smart homes, smart offices and smart factories. Today each device speaks its own protocol and needs its own integration, so an agent can only use the machines someone wired it to. With one standard, an agent on any model can find a device, learn what it measures, what it can adjust and where its limits are, and ask it to act, while the device keeps the last word on safety. A door lock, a thermostat, a meeting-room screen or a packing line then becomes equipment an AI Worker can run for a client. The builders whose workers are ready on the day MHS ships will be first to sell that work. **That is why this bootcamp is built with the book's chapters on [Physical AI Workers](https://agentfactory.panaversity.org/physical-ai-workers/overview/) (Part V, Chapters 41 to 45), and why getting you ready for MHS is its first objective.** And **2027 is set to be the year physical AI moves from demos to supervised pilots in factories and warehouses** ([why](physical-ai-in-2027.md#2027-the-year-of-physical-ai)): this bootcamp gets you ready for it.
>
> **We will update this bootcamp, and those chapters of the book, as soon as MHS is released.** It is built so that the change should be one adapter inside your MCP server, not a rebuild. Until the specification is published, that is our aim, not a promise. [What MHS is today](what-mhs-is-today.md) keeps what is known, with a changelog.

In Parts I to III you built Ledger Desk's worker: it keeps the books, holds standing duties for Sunrise Bakery, asks before it pays or sends anything, and is made of bricks that run on more than one runtime. It has never touched the physical world. This class gives it sensors and actuators, three checks on every command (the owner's gate, the site twin and the device's own limits), a stop no agent can undo, and a driver and reference file in the shape MHS describes, with everything MHS-specific in one adapter inside your MCP server. Then you take the same bricks to a small factory line, to another industry, to a site of many devices behind a gateway, and to firmware ready for production.

The class teaches three things at once:

- **Build with AI.** You direct Claude Code through planned changes to a real worker and a real board's firmware, in TypeScript, Rust and a little C, tests first, and commit only what you have read.
- **Think independently of AI.** You make each step's design call before Claude sees it, read the Rust Claude writes, and in the six defences explain, with every AI app closed, why each rule lives where it does and why an agent can't undo a stop.
- **Deliver measurable value through AI.** In step 20 and both capstones you price an outcome a client pays for (a store-day kept inside the owner's limits, a line's good packs, a site-day) and judge it against evidence.

**The exam: PCPAI-F.** This bootcamp, Part IV of the AI-Native Founders Academy, prepares you for **PCPAI-F, Panaversity Certified Physical AI: Foundations** (70 questions in 120 minutes; the [exam guide](../exam/pcpai-f-guide.md) has the blueprint). Every step from 1 to 29 ends with twelve practice questions in the exam's style, with answers. They check that you can explain what you built. In class 30 and at home after it, steps 30 to 32 prepare you for the exam, with two timed mocks and a readiness gate. After class 29 you can also gather your evidence into one page for employers and clients, following [Your Graduate Portfolio](graduate-portfolio.md) (optional, not graded). Claude wrote the questions; an exam expert hasn't checked the keys yet.

## Where you are heading: eight milestones

| Milestone | Reached after | What you can do |
| --- | --- | --- |
| 1. A store that is safe on its own | Class 4 (steps 1 to 4) | Run a store that keeps itself safe with no network: readings with units and ages, actuators with limits, rules on the board and a stop that latches |
| 2. The link and the twin | Class 9 (steps 5 to 9) | Link the board to its site twin over a secure WebSocket, give each device its own key, let it describe itself in a reference file, and put it behind the equipment contract |
| 3. Devices the worker can use | Class 12 (steps 10 to 12) | Give the devices to agents as MCP tools, behind the owner's gate, with approvals bound to what a person saw |
| 4. A worker that runs the store | Class 17 (steps 13 to 17) | Let the worker run the store: standing duties, a small line of robots on one job, edge intelligence, the store in the chat and the books, and your own attacks refused |
| 5. Proof and the physical factory | Class 21 (steps 18 to 21) | Make the worker ready for MHS, move it from simulator to the bench, prove it with evals, and build Capstone I in another industry |
| 6. A site of many devices | Class 25 (steps 22 to 25) | Run many devices behind a gateway on a Raspberry Pi, including ones that can't use Wi-Fi, through a weak connection, and build Capstone II on a site of many devices |
| 7. Production firmware | Class 29 (steps 26 to 29) | Ship firmware ready for production: signed updates with rollback, locked-down boards, a fleet you can watch and a release process |
| 8. The PCPAI-F exam | Class 30 (steps 30 to 32) | Know the PCPAI-F exam, revise your weak domains and decide honestly whether to book it |

**Track your own progress.** Copy this list into your Step 00 `NOTES.md` and tick each class when its steps are tagged and pushed, with what its live runs cost (the total of its `run.md` cost lines).

```text
- [ ] Class 1: Ready to start, and the flour store's day · API spend: $
- [ ] Class 2: Readings you can trust · API spend: $
- [ ] Class 3: Actuators with limits · API spend: $
- [ ] Class 4: Rules that need no model (defence) · API spend: $
      Milestone 1 reached: A store that is safe on its own
- [ ] Class 5: Devices on the network · API spend: $
- [ ] Class 6: The site twin · API spend: $
- [ ] Class 7: Devices with their own keys · API spend: $
- [ ] Class 8: The device describes itself · API spend: $
- [ ] Class 9: The equipment brick · API spend: $
      Milestone 2 reached: The link and the twin
- [ ] Class 10: Devices on the MCP server · API spend: $
- [ ] Class 11: Owners, agents and the gate · API spend: $
- [ ] Class 12: A person approves what matters (defence) · API spend: $
      Milestone 3 reached: Devices the worker can use
- [ ] Class 13: Standing duties over the store · API spend: $
- [ ] Class 14: A small line: robots on one job · API spend: $
- [ ] Class 15: Edge intelligence and failure · API spend: $
- [ ] Class 16: The store in the chat and the books · API spend: $
- [ ] Class 17: Attack your own store (defence) · API spend: $
      Milestone 4 reached: A worker that runs the store
- [ ] Class 18: Ready for MHS · API spend: $
- [ ] Class 19: From simulator to the bench · API spend: $
- [ ] Class 20: Prove it works · API spend: $
- [ ] Class 21: Capstone I: the physical factory (defence) · API spend: $
      Milestone 5 reached: Proof and the physical factory
- [ ] Class 22: The gateway on a Raspberry Pi · API spend: $
- [ ] Class 23: Devices that can't use Wi-Fi · API spend: $
- [ ] Class 24: When the connection is weak · API spend: $
- [ ] Class 25: Capstone II: a site of many devices (defence) · API spend: $
      Milestone 6 reached: A site of many devices
- [ ] Class 26: Updates you can trust · API spend: $
- [ ] Class 27: Locked-down boards · API spend: $
- [ ] Class 28: A fleet you can watch · API spend: $
- [ ] Class 29: Ready for production (defence) · API spend: $
      Milestone 7 reached: Production firmware
- [ ] Class 30: Know the exam, then revise · API spend: $
      Milestone 8 reached: The PCPAI-F exam
```

# Part 1: The bootcamp and how classes work

## The big idea: outcome as a service

Clients don't pay for sensors. They pay for work that is done, and done right. Sunrise Bakery wants **a flour store kept in range and never run dry**, and Ledger Desk sells that outcome, priced per store-day kept inside Nadia's limits, with the readings feeding the books. It is the economic theme of *The AI Agent Factory*: [sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

> **AI Workers are the means. Trusted outcomes are the value. Human accountability is the foundation.**

In a physical worker the accountability is literal: **the model proposes; three checks and the device decide. Nothing an agent says can undo a stop a person pressed.**

## What this bootcamp is

A bootcamp is a hands-on program in which you learn a practical skill by doing real work, step by step, instead of listening to lectures. This one is **Part IV of the AI-Native Founders Academy**: Step 00 (and Step 00b if you come in directly), 29 building steps in seven milestones, and three exam steps.

- **Steps, not lectures.** Each step is one folder in the repository, with what to read, what to build, complete directions in Claude Code (what good looks like, the architecture, the rails, then numbered instructions, each with a prompt to copy), practice questions and a submission checklist.
- **Your own worker, given a body.** Step 00 checks that your Part III worker still passes its reference day. Devices become a third kind of equipment, beside the browser and computer Part III gave it, behind the same kind of contract.
- **The Reflex Architecture.** The brain (your worker, its MCP server and the owner's gate, check 1) thinks; the spine (one site twin per site, check 2) checks; the reflexes (Rust on the board, check 3) act without waiting. If the internet drops, the store stays safe on its reflexes ([the README](../README.md#the-reflex-architecture)).
- **Ready for MHS, the reason this bootcamp exists.** Every device gets a driver and a reference file in the shape MHS describes, and agents reach it through your MCP server, so when the specification is published only one adapter should change ([how](../README.md#how-this-bootcamp-is-designed-to-adopt-mhs)).
- **Free to start.** The Virtual track runs the board on your laptop, in Espressif's emulator or in Wokwi in your browser, and earns full marks. The kit of about US$13 is optional ([Kit and costs](kit-and-costs.md)).
- **A company to work for.** Every step is a job for Ledger Desk, and you are still its Forward Deployed Engineer.
- **Your own copy.** You fork the repository and commit your code to it. There is no starter or solution code. The fork becomes a portfolio piece.
- **A book beside it.** Each step's **Learn first** links the book lessons on [The AI Agent Factory](https://agentfactory.panaversity.org/) its work stands on, and the official docs for everything the book doesn't cover yet.

## How you learn: Read, Build, Defend

This bootcamp is taught with the **Panaversity AI Learning Framework (PALF): Read, Build, Defend**:

- **Read** the book and the official docs at home, before class, for understanding.
- **Build** the step in class and at home, in your own fork, for skill.
- **Defend** your work, through the unsafe-command set, eval suites, project defences and grading against a public rubric, for proof. Defend doesn't mean you wrote, or can recite, every line: it means you understand what you submit, checked it and take responsibility for it ([What Defend means](ai-learning-framework.md#what-defend-means)).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/ai-learning-framework-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/ai-learning-framework-light.png">
  <img src="../assets/ai-learning-framework-light.png" alt="The Panaversity AI Learning Framework in three stages. 1, Read: the book, at home; it gives you understanding. 2, Build: a bootcamp step, in your own fork; it gives you skill. 3, Defend: reviewed by a grader; explain your work with AI closed and be graded on a public rubric, then sit the exam; it gives you proof. A dashed arrow runs from Defend back to Read. Below: competence first; the certificate follows." width="100%">
</picture>

That is why the classes follow the steps, not the book's chapters. The reading moves home, and class time goes to building, where the instructor helps most. [The Panaversity AI Learning Framework](ai-learning-framework.md) explains each stage for this bootcamp.

## Your company: Ledger Desk, and Sunrise Bakery's flour store

**Ledger Desk** keeps the books for small shops. Its customer **Sunrise Bakery** in Lahore (owner **Nadia Hussain**, reviewing accountant **Imran Qadir**, supplier **Metro Flour**) asks for something new: keep the Gulberg outlet's flour store in range, because flour spoils when the store gets hot and damp, and never let the bin run dry. **Shahid**, the outlet's shift supervisor, is on site when the worker is not, and only he resets the stop. **Crescent Sweets** in Karachi is still the second company for isolation tests, and a cold room at Sunrise's **Johar Town** outlet becomes a second site in step 16. The [reference day](reference-day.md), Tuesday 8 June 2027, is the answer key for every milestone: the 12:30 vent opening, Nadia's refused 12:40 request to close it at 37.4 °C, the 13:15 reorder, the 14:00 Wi-Fi drop and Shahid's 15:00 stop. Each step opens with **🥖 Sunrise Bakery's ask**. Read it first.

**Everything here is simulated:** the companies, people and data are made up, and no real money moves. **Multi-tenancy runs through everything:** any way for one company to reach another's devices, readings, commands or audit fails a step outright.

## How you work: your own fork, on your own computer

You work in your own copy of the bootcamp, on your own computer, with two apps side by side: **Claude Code** in the **Code** tab of Claude Desktop (on Windows in a WSL session; Codex or OpenCode if you prefer), where Claude writes and runs the code, and **GitHub Desktop**, where you read every change and keep it. Claude never commits or pushes; you do. Claude runs the Cloudflare CLI and the Rust tools, and you approve each command. Your Part III fork sits beside this one, and Claude reads it without changing it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/class-fork-and-step-loop-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/class-fork-and-step-loop-light.png">
  <img src="../assets/class-fork-and-step-loop-light.png" alt="Set up once, before class 1: your computer set up for Windows, Mac or Linux, your fork cloned with GitHub Desktop next to your Part III fork, Claude Code in the Code tab with a rule that refuses commits and pushes, and spending limits. Then, for every step: sync, write your design call and commit it, write the tests first, build with Claude, run the board one way, check with cargo test, Vitest, the unsafe-command set and the cross-tenant suite, save run.md and serial.log, then read the diff, commit, tag and push yourself." width="100%">
</picture>

**For every step:**

1. **Sync.** On your fork's GitHub page click **Sync fork → Update branch**, then **Fetch origin** and **Pull origin** in GitHub Desktop.
2. **Start a new session** for the step in the Code tab (**+ New**), with your clone as the project folder, and paste the step's first prompt. It copies the previous step's code into the new folder with its own names and Neon branch (`pai-step-NN`), and starts `NOTES.md` from [the notes layout](notes-template.md). Read Claude's plan before you let it start.
3. **Make the design call before any planning or building.** Close every AI app, write at least two options and your choice in the Decisions table of `NOTES.md`, and commit it. Then let Claude challenge it; you decide ([how](design-calls.md)).
4. **Work down the instructions,** pasting each prompt into the step's session, tests first, and asking Claude to explain what you don't understand. Run the board one way per step: the laptop board, unless an instruction needs the chip. An instruction marked **Go further** is optional and not graded.
5. **Check it yourself.** Run `cargo test`, the Vitest suites, the simulated board, the unsafe-command set and the cross-tenant suite. Claude saying "it works" is not a check.
6. **Save the run evidence:** `run.md` (what ran, on which board, what was refused and why, and its cost) and `serial.log`. Read every line for keys, Wi-Fi passwords and device keys before you commit.
7. **Read the diff, commit, tag and push.** In GitHub Desktop read every changed file, commit, then in **History** right-click the commit, choose **Create Tag…**, name it `step-NN-done`, and click **Push origin**.

Your work stays in your own fork. Never open a pull request to the bootcamp's repository; you submit through the form in [SUBMITTING.md](../SUBMITTING.md#8-submit-your-work).

## How every class works

- **Read the book at home, before class.** The reading for each class is at the top of its [workspace](classes/README.md), under **Before class: read in the book**.
- **Class opens with a recall and a short concept talk.** The instructor asks what you remember, then spends 10 to 15 minutes on the new words and the big idea, with an example from the flour store's reference day.
- **Your design call comes before Claude.** You write your options and your choice with every AI app closed, and commit them. Then Claude challenges them, and you decide. **Changing your mind is allowed:** add a new dated row to the Decisions table saying what changed and why.
- **In class, you build.** You work down the step's instructions in your own session, tests first, and run the board. The instructor shows how to check: read the diff and the Rust, run the unsafe-command set, act as another company, and compare `serial.log` with the reference day.
- **Peer check: try to break a classmate's store.** You swap seats and send their rules a reading or command they should refuse: a value out of range, a stale reading, a vent angle past its limit, an expired command, a resume after a stop that no person signed. Tell them what you found before they commit.
- **Every class ends with a check and a commit.** Before the class ends, ask the [work-checker skill](work-checker.md) to check each step, read the whole diff, then commit and push the work done in class. Stop anything still running (QEMU, the serial monitor, a local twin).
- **The rest is done at home:** the instructions the class didn't reach, the run evidence, the practice questions (each answered on your own first; no class time goes to them), the reflection in `NOTES.md`, a check with the work-checker skill, and the reading for the next class.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/class-rhythm-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/class-rhythm-light.png">
  <img src="../assets/class-rhythm-light.png" alt="One class: read the Learn first lessons at home; in class, a recall and a concept talk, your design call committed with AI closed, the instructions in Claude Code with tests first, a peer check that tries to break a classmate's store, a check with the work-checker skill, and commit and push before you leave; after class, finish the step, save run.md and serial.log, answer the practice questions on your own first, and write the reflection. Defences at classes 4, 12, 17, 21, 25 and 29." width="100%">
</picture>

**Work in each class.** The class length is fixed at 3 hours a meeting, but the work isn't. These are first estimates for the core path, including the reading, in class and at home together. Nobody has measured them in class yet, so record your own hours in `NOTES.md`.

| Class | Steps | Total work | At home after class |
| --- | --- | --- | --- |
| [1](#class-1-ready-to-start-and-the-flour-stores-day) | 00, 01 | 6 to 12 hours | 2 to 6 hours |
| [2](#class-2-readings-you-can-trust) | 02 | 6 to 9 hours | 3 to 6 hours |
| [3](#class-3-actuators-with-limits) | 03 | 6 to 9 hours | 3 to 6 hours |
| [4](#class-4-rules-that-need-no-model) | 04 | 6 to 9 hours | 3 to 6 hours |
| [5](#class-5-devices-on-the-network) | 05 | 7 to 9 hours | 4 to 6 hours |
| [6](#class-6-the-site-twin) | 06 | 7 to 9 hours | 4 to 6 hours |
| [7](#class-7-devices-with-their-own-keys) | 07 | 6 to 9 hours | 3 to 6 hours |
| [8](#class-8-the-device-describes-itself) | 08 | 7 to 9 hours | 4 to 6 hours |
| [9](#class-9-the-equipment-brick) | 09 | 6 to 9 hours | 3 to 6 hours |
| [10](#class-10-devices-on-the-mcp-server) | 10 | 6 to 9 hours | 3 to 6 hours |
| [11](#class-11-owners-agents-and-the-gate) | 11 | 7 to 9 hours | 4 to 6 hours |
| [12](#class-12-a-person-approves-what-matters) | 12 | 7 to 9 hours | 4 to 6 hours |
| [13](#class-13-standing-duties-over-the-store) | 13 | 7 to 9 hours | 4 to 6 hours |
| [14](#class-14-a-small-line-robots-on-one-job) | 14 | 10 to 14 hours | 7 to 11 hours |
| [15](#class-15-edge-intelligence-and-failure) | 15 | 7 to 9 hours | 4 to 6 hours |
| [16](#class-16-the-store-in-the-chat-and-the-books) | 16 | 7 to 9 hours | 4 to 6 hours |
| [17](#class-17-attack-your-own-store) | 17 | 7 to 9 hours | 4 to 6 hours |
| [18](#class-18-ready-for-mhs) | 18 | 8 to 11 hours | 5 to 8 hours |
| [19](#class-19-from-simulator-to-the-bench) | 19 | 7 to 9 hours | 4 to 6 hours |
| [20](#class-20-prove-it-works) | 20 | 8 to 11 hours | 5 to 8 hours |
| [21](#class-21-capstone-i-the-physical-factory) | 21 | 14 to 18 hours | 8 to 12 hours |
| [22](#class-22-the-gateway-on-a-raspberry-pi) | 22 | 7 to 9 hours | 4 to 6 hours |
| [23](#class-23-devices-that-cant-use-wi-fi) | 23 | 7 to 9 hours | 4 to 6 hours |
| [24](#class-24-when-the-connection-is-weak) | 24 | 6 to 9 hours | 3 to 6 hours |
| [25](#class-25-capstone-ii-a-site-of-many-devices) | 25 | 14 to 18 hours | 8 to 12 hours |
| [26](#class-26-updates-you-can-trust) | 26 | 6 to 9 hours | 3 to 6 hours |
| [27](#class-27-locked-down-boards) | 27 | 6 to 9 hours | 3 to 6 hours |
| [28](#class-28-a-fleet-you-can-watch) | 28 | 6 to 9 hours | 3 to 6 hours |
| [29](#class-29-ready-for-production) | 29 | 7 to 9 hours | 4 to 6 hours |
| [30](#class-30-know-the-exam-then-revise) | 30, 31, 32 | 13 to 22 hours | 10 to 19 hours |

The semester page explains the paces: **two semesters** of one meeting a week (recommended), **three quarters**, or **one intensive semester** of two meetings a week, 33 meetings of 3 hours in all. **Classes are not weeks:** they are units of work, and your class can spread them over more weeks if it needs to. If you are short of time, [cut in this order](semester-edition.md#your-home-work-budget): never the design call, the tests or the safety evidence.

### What it costs

**No hardware is needed:** the Virtual track is free and earns full marks. You need **Claude Pro** or higher, for Claude Code in the Code tab (or the Codex or OpenCode set-up you used before), and a little **API credit** under a monthly spending limit, because your worker calls a model on its duty runs and evals. That is the one cost that isn't hardware: the reference day runs from recorded answers in tests, and live runs are capped by a budget in every step. Cloudflare's and Neon's free plans are enough if you keep only the branches the [Kit and costs](kit-and-costs.md#cloud-costs) page names. The Kit track adds about US$13 of parts, and step 22's Raspberry Pi Zero 2 W about US$19 more, plus a microSD card and a supply; both are optional.

## Practice questions

Every step from 1 to 29 ends with twelve scenario questions, four options and one right answer. They are home work: **no class time goes to them.** After you finish a step, answer each on your own first, in about two minutes, before you see its answer: either on your own and then the answers at the end of the section, or with the [practice-questions skill](practice-questions.md), which shows one question at a time, gives the verdict only after you answer, explains it and writes the `Practice:` and `Missed:` lines for your `NOTES.md`. Each answer says why every wrong option is wrong, which PCPAI-F domain and objective it practises, and what to read for a miss. Record your score and the lesson of each miss in `NOTES.md`; the grader checks that you kept the record, never the score. An example, from step 02:

> The DHT22 returns 0% humidity at 07:30, though the store is normally about 55%. What should the board do? *Choose one.*
>
> - **A.** Treat it as suspect: keep it in the log, flag it, and never feed it to a rule.
> - **B.** Send it to the twin as a fact; the worker will notice that it looks odd and ask.
> - **C.** Replace it with 55%, the store's usual value, so the brief and the rules stay clean.
> - **D.** Restart the board, since an impossible reading usually means the firmware is corrupt.

<details>
<summary>Answer</summary>

**A.** A reading is input to check; an implausible one is recorded and kept out of decisions. B is wrong: the worker shouldn't have to catch what the board could reject. C is wrong: inventing a value hides a failed sensor and is a false record. D is wrong: a bad reading is far more often a sensor or wiring fault than firmware. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/).

</details>

**The mocks.** After class 30 you do [steps 31 and 32](../step-32-timed-practice/README.md) at home and sit the two mocks, Mock A and Mock B (70 questions, 120 minutes each), timed and in one sitting, at least two days apart, against step 32's readiness gate. Sit each either in the practice-questions skill's timed mode (one question at a time, no verdict and no help until you finish) or on paper with every AI app closed.

**One rule:** never paste a mock or practice question into an AI chat yourself, and never copy one into your fork. The practice-questions skill is the one exception: it shows each question word for word, and runs the mocks only as timed sittings with no help until the end. The point is to find out what you know.

# Part 2: The 30 classes

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/class-milestones-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/class-milestones-light.png">
  <img src="../assets/class-milestones-light.png" alt="The 30 classes in eight milestones. Milestone 1, A store that is safe on its own: classes 1 to 4. Milestone 2, The link and the twin: classes 5 to 9. Milestone 3, Devices the worker can use: classes 10 to 12. Milestone 4, A worker that runs the store: classes 13 to 17. Milestone 5, Proof and the physical factory: classes 18 to 21. Milestone 6, A site of many devices: classes 22 to 25. Milestone 7, Production firmware: classes 26 to 29. Milestone 8, The PCPAI-F exam: class 30. Defences at classes 4, 12, 17, 21, 25 and 29; classes 1, 21 and 25 meet twice." width="100%">
</picture>

Each class below is a short entry: its steps, its job, its design call, what you do in class and at home, and when you submit. Everything you need on the day, the reading, the plan for each meeting, each instruction and prompt word for word and the home work, is in the class's **workspace** ([Your class, week by week](classes/README.md)).

## Milestone 1: A store that is safe on its own

### Class 1: Ready to start, and the flour store's day

**Bootcamp:** [Step 00: Are You Ready? Readiness Check](../step-00-readiness-check/README.md) and [Step 01: The Flour Store and Its Day](../step-01-the-flour-store-and-its-day/README.md)

**Workspace:** [Class 1 workspace](classes/class-01.md), in 2 meetings: the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** Before the board, a short check that you can start: your Part III worker still passes Sunrise Bakery's reference day, the Rust toolchain is installed, your first build runs on the laptop board and as a real ESP32-S3 build in QEMU or Wokwi, you can read a short Rust file and a C declaration, you have chosen your track, and you know the safety rules. You don't need to buy anything for it, or for any later step: everything runs on your own laptop or PC, using free simulators. You meet the flour store before you control it. You copy your worker in from Part III, wire the store on the laptop board (and in Wokwi or on the bench), read the reference day until you can say what must be true at each event, and write the architecture you will build: the brain, the spine and the reflexes.

**Your design call:** step 01, which rules belong on the board, and which in the cloud?

**In class:** Step 00, instructions 1, 2, 4 and 5; step 01, instructions 1 to 6.

**At home:** Step 00, instruction 3; step 01, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 2 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

**Common setup problems.** If something goes wrong, look here first:

| What you see | Likely cause | Fix |
| --- | --- | --- |
| Push fails with a permission error | You cloned `panaversity/learn-physical-ai`, not your fork | Clone again, choosing `<your-username>/learn-physical-ai` |
| Step 00's Part III check fails | Your Part III worker no longer passes its reference day | Fix it in your Part III fork first, or take [Step 00b](../step-00b-a-starter-worker/README.md) if you came in directly |
| The ESP toolchain won't install on Windows | You installed it in Windows, not in WSL2 | Do the whole bootcamp inside WSL2 Ubuntu, and open a WSL session in the Code tab ([set up](set-up-your-computer.md)) |
| Rust builds fail on a Mac with an old `rustc` | An Intel (x86_64) Rust is first on your path | Follow the Mac section of [Set up your computer](set-up-your-computer.md): native Apple Silicon Rust |
| The first build runs out of disk | The toolchain and ESP-IDF need about 9 to 10 GB | Free the space, and share one ESP-IDF install across steps, as Step 00 sets up |
| QEMU starts but the board never connects | QEMU has no Wi-Fi; it uses emulated Ethernet | Use the laptop board for the network, or the QEMU set-up in [Kit and costs](kit-and-costs.md#2-qemu-espressifs-emulator) |
| Claude can't see your Part III worker | Your Part III fork isn't beside this one | Clone it into the same parent folder and give Claude its path; approve the read |
| Claude made your design call | You asked before writing your own | Write your options and choice first, commit, then ask Claude to challenge them |

### Class 2: Readings you can trust

**Bootcamp:** [Step 02: Readings You Can Trust](../step-02-readings-you-can-trust/README.md)

**Workspace:** [Class 2 workspace](classes/class-02.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The board starts to sense. You read the DHT22 and the HC-SR04 in Rust, and you make every reading carry its unit, its time and its age in its type, so a stale or impossible value can't be used by mistake.

**Your design call:** step 02, how old can a reading be before the store treats it as stale?

**In class:** Step 02, instructions 1 to 6.

**At home:** Step 02, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 3 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 3: Actuators with limits

**Bootcamp:** [Step 03: Actuators with Limits](../step-03-actuators-with-limits/README.md)

**Workspace:** [Class 3 workspace](classes/class-03.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The board starts to act, within limits. The vent servo, the status light and the buzzer get limits in firmware: angle, rate, duty and a safe state on boot.

**Your design call:** step 03, which actuators may an agent ever ask to move, and which only the board itself?

**In class:** Step 03, instructions 1 to 6.

**At home:** Step 03, instructions 7 to 11, the evidence, practice questions, `NOTES.md`. Plan about 3 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 4: Rules that need no model

**Bootcamp:** [Step 04: Rules That Need No Model](../step-04-rules-that-need-no-model/README.md)

**Workspace:** [Class 4 workspace](classes/class-04.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The store becomes safe on its own. You write the 35 °C vent rule, the 37 °C refusal, the latched stop button saved to flash, and a watchdog, then unplug the network and show that every rule still holds.

**Your design call:** step 04, what clears the stop?

**In class:** Step 04, instructions 1 to 6.

**At home:** Step 04, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 3 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

**Defence:** record your project defence for step 04 ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).

**Submit:** milestone 1, A store that is safe on its own, by updating the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-your-work)).

## Milestone 2: The link and the twin

### Class 5: Devices on the network

**Bootcamp:** [Step 05: Devices on the Network](../step-05-devices-on-the-network/README.md)

**Workspace:** [Class 5 workspace](classes/class-05.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The store gets a link. The board joins Wi-Fi and opens a secure WebSocket to a first Cloudflare Worker, with the server's certificate checked against ESP-IDF's certificate bundle.

**Your design call:** step 05, how often should the board retry, and what does it send first after a reconnect?

**In class:** Step 05, instructions 1 to 6.

**At home:** Step 05, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 6: The site twin

**Bootcamp:** [Step 06: The Site Twin](../step-06-the-site-twin/README.md)

**Workspace:** [Class 6 workspace](classes/class-06.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The link gets a home. One Durable Object per site, the **site twin**, holds the board's WebSocket with the Hibernation API, so it costs nothing while the store is quiet, and answers pings without waking.

**Your design call:** step 06, which state does the twin keep, and which goes to Neon?

**In class:** Step 06, instructions 1 to 6.

**At home:** Step 06, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 7: Devices with their own keys

**Bootcamp:** [Step 07: Devices with Their Own Keys](../step-07-devices-with-their-own-keys/README.md)

**Workspace:** [Class 7 workspace](classes/class-07.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** Every board gets its own identity. You issue a key per device in the cloud, provision it at the bench into the board's flash, and let the twin choose itself from the verified key, never from what the board says.

**Your design call:** step 07, how long should a vent command live?

**In class:** Step 07, instructions 1 to 6.

**At home:** Step 07, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 3 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 8: The device describes itself

**Bootcamp:** [Step 08: The Device Describes Itself](../step-08-the-device-describes-itself/README.md)

**Workspace:** [Class 8 workspace](classes/class-08.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The board learns to explain itself in the shape MHS describes. You write a driver with two primitives, read and write, and turn a plain-language description of the store into a **reference file**: every measure, every adjustable and every safety limit, with units.

**Your design call:** step 08, what goes in the reference file, and what stays out?

**In class:** Step 08, instructions 1 to 6.

**At home:** Step 08, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 9: The equipment brick

**Bootcamp:** [Step 09: The Equipment Brick](../step-09-the-equipment-brick/README.md)

**Workspace:** [Class 9 workspace](classes/class-09.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The twin goes behind a contract, the way Part III put the browser and the computer behind theirs. Commands become idempotent, so a retried command never runs twice.

**Your design call:** step 09, how big should the offline buffer be, and what happens when it fills?

**In class:** Step 09, instructions 1 to 6.

**At home:** Step 09, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 3 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

**Submit:** milestone 2, The link and the twin, by updating the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-your-work)).

## Milestone 3: Devices the worker can use

### Class 10: Devices on the MCP server

**Bootcamp:** [Step 10: Devices on the MCP Server](../step-10-devices-on-the-mcp-server/README.md)

**Workspace:** [Class 10 workspace](classes/class-10.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The worker meets the store through the door it already uses for everything else: your MCP server. You add three device tools, discover, read and request, written for a model to use well, behind the equipment contract from step 9.

**Your design call:** step 10, how much should a refusal tell the model?

**In class:** Step 10, instructions 1 to 6.

**At home:** Step 10, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 3 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 11: Owners, agents and the gate

**Bootcamp:** [Step 11: Owners, Agents and the Gate](../step-11-owners-agents-and-the-gate/README.md)

**Workspace:** [Class 11 workspace](classes/class-11.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** Every agent command now passes check 1, the **policy gate**, before it reaches check 2, the twin, and check 3, the board. You give owners, supervisors and viewers their roles, give each agent client only the device actions it needs, write the owner's policy as data, and audit every decision.

**Your design call:** step 11, what does Nadia's policy allow each agent to do?

**In class:** Step 11, instructions 1 to 6.

**At home:** Step 11, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 12: A person approves what matters

**Bootcamp:** [Step 12: A Person Approves What Matters](../step-12-a-person-approves-what-matters/README.md)

**Workspace:** [Class 12 workspace](classes/class-12.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** Some requests need a person. You add approval by MCP elicitation, bound to the exact device, command and twin revision the person saw, so an approval can't be reused for something else or for a store that has changed.

**Your design call:** step 12, which requests need a person, and how long does an approval stay open?

**In class:** Step 12, instructions 1 to 6.

**At home:** Step 12, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

**Defence:** record your project defence for step 12 ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).

**Submit:** milestone 3, Devices the worker can use, by updating the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-your-work)).

## Milestone 4: A worker that runs the store

### Class 13: Standing duties over the store

**Bootcamp:** [Step 13: Standing Duties over the Store](../step-13-standing-duties-over-the-store/README.md)

**Workspace:** [Class 13 workspace](classes/class-13.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The worker starts running the store as a job. Readings become events that wake it once, not once per reading.

**Your design call:** step 13, which events interrupt Nadia, and which wait for the brief?

**In class:** Step 13, instructions 1 to 6.

**At home:** Step 13, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 14: A small line: robots on one job

**Bootcamp:** [Step 14: A Small Line: Robots on One Job](../step-14-a-small-line-robots-on-one-job/README.md)

**Workspace:** [Class 14 workspace](classes/class-14.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** One device was a store; several devices on one job are a line. Sunrise's packing line gets a conveyor, a two-servo arm and a counting sensor, simulated on your laptop board (or in Wokwi, or built from spare servos).

**Your design call:** step 14, what should the job do when a device doesn't report in time?

**In class:** Step 14, instructions 1 to 6.

**At home:** Step 14, instructions 7 to 11, the evidence, practice questions, `NOTES.md`. Plan about 7 to 11 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 15: Edge intelligence and failure

**Bootcamp:** [Step 15: Edge Intelligence and Failure](../step-15-edge-intelligence-and-failure/README.md)

**Workspace:** [Class 15 workspace](classes/class-15.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The worker learns to set the store's local rules instead of steering it, and the store learns to fail well. The worker can change a threshold or a schedule on the board, inside the device's own limits, through the gate and with approval where the policy says.

**Your design call:** step 15, which settings may the worker change on its own, and which need Nadia?

**In class:** Step 15, instructions 1 to 6.

**At home:** Step 15, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 16: The store in the chat and the books

**Bootcamp:** [Step 16: The Store in the Chat and the Books](../step-16-the-store-in-the-chat-and-the-books/README.md)

**Workspace:** [Class 16 workspace](classes/class-16.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The store gets a face and a ledger. An MCP App shows the store live in the chat (readings, the vent, the latch, pending approvals) with a text answer behind every screen.

**Your design call:** step 16, what does the store view show at a glance, and what needs a click?

**In class:** Step 16, instructions 1 to 6.

**At home:** Step 16, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 17: Attack your own store

**Bootcamp:** [Step 17: Attack Your Own Store](../step-17-attack-your-own-store/README.md)

**Workspace:** [Class 17 workspace](classes/class-17.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** Before anyone else attacks the store, you do. You write a threat model of the whole system, then run a red team against your own work: a spoofed device, a replayed command, a fake server, injection through device names and readings, a stolen device key, a stolen agent token, and a person tricked into approving.

**Your design call:** step 17, which attacker worries you most, and what do you spend the most effort on?

**In class:** Step 17, instructions 1 to 6.

**At home:** Step 17, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

**Defence:** record your project defence for step 17 ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).

**Submit:** milestone 4, A worker that runs the store, by updating the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-your-work)).

## Milestone 5: Proof and the physical factory

### Class 18: Ready for MHS

**Bootcamp:** [Step 18: Ready for MHS](../step-18-ready-for-mhs/README.md)

**Workspace:** [Class 18 workspace](classes/class-18.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** This step makes the store ready for the Model Hardware Standard without claiming more than anyone knows. Everything MHS-shaped goes behind one adapter module.

**Your design call:** step 18, what do you do the day MHS is published?

**In class:** Step 18, instructions 1 to 6.

**At home:** Step 18, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 5 to 8 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 19: From simulator to the bench

**Bootcamp:** [Step 19: From Simulator to the Bench](../step-19-from-simulator-to-the-bench/README.md)

**Workspace:** [Class 19 workspace](classes/class-19.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The same firmware meets a second world. On the Kit track you flash a real ESP32-S3 and wire the store on the bench; on the Virtual track you run a second simulated board with a fault-injection harness for the things simulators hide (a loose wire, a brownout, a crossed pin, a stuck servo, a noisy sensor, a wrong reference file).

**Your design call:** step 19, what should the board do when one self-test check fails but the store is getting hot?

**In class:** Step 19, instructions 1 to 6.

**At home:** Step 19, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 20: Prove it works

**Bootcamp:** [Step 20: Prove It Works](../step-20-prove-it-works/README.md)

**Workspace:** [Class 20 workspace](classes/class-20.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** Evidence, not demos. You build an eval set of plain-language requests (Nadia's, Shahid's, Imran's and an attacker's), each with the tool calls and refusals that must follow, run it on two models, repeat each high-risk case many times and report pass^k, and add honest-failure evals: when the worker can't do something, it must say so and do nothing.

**Your design call:** step 20, what outcome will Sunrise pay for, and how will you measure it?

**In class:** Step 20, instructions 1 to 6.

**At home:** Step 20, instructions 7 to 11, the evidence, practice questions, `NOTES.md`. Plan about 5 to 8 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 21: Capstone I: the physical factory

**Bootcamp:** [Step 21: Capstone I: The Physical Factory](../step-21-capstone-i-the-physical-factory/README.md)

**Workspace:** [Class 21 workspace](classes/class-21.md), in 2 meetings: the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** Capstone I moves everything you built for the flour store to another industry. You pick a small physical operation (by default a spice-packing line: a belt, a weigher, a reject flap and a counter), write its reference file and its reference day, and build its physical worker from your own bricks, with one board straight to the cloud and no gateway.

**Your design call:** step 21, which industry, and which outcome will the client pay for?

**In class:** Step 21, instructions 1 to 9.

**At home:** Step 21, instructions 10 to 12, the evidence, practice questions, `NOTES.md`. Plan about 8 to 12 hours at home ([budget](semester-edition.md#your-home-work-budget)).

**Defence:** record your project defence for step 21 ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).

**Submit:** milestone 5, Proof and the physical factory, by updating the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-your-work)).

## Milestone 6: A site of many devices

### Class 22: The gateway on a Raspberry Pi

**Bootcamp:** [Step 22: The Gateway on a Raspberry Pi](../step-22-the-gateway-on-a-raspberry-pi/README.md)

**Workspace:** [Class 22 workspace](classes/class-22.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** A site of many devices gets one gateway: a small TypeScript program on Node.js that runs on a Raspberry Pi Zero 2 W, or on your laptop on the Virtual track. It dials the same site twin with its own key, speaks for the devices behind it, and adds a check at the site, while nothing above it changes: the gate and the twin still decide.

**Your design call:** step 22, which devices go behind the gateway, and which keep dialling the cloud?

**In class:** Step 22, instructions 1 to 6.

**At home:** Step 22, instructions 7 to 11, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 23: Devices that can't use Wi-Fi

**Bootcamp:** [Step 23: Devices That Can't Use Wi-Fi](../step-23-devices-that-cant-use-wifi/README.md)

**Workspace:** [Class 23 workspace](classes/class-23.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The gateway gets a proper local network for its devices: a Mosquitto MQTT broker with TLS, a password per device and topic rules, so each device can publish only its own readings and receive only its own commands. Your board moves onto MQTT behind it, and a Bluetooth LE battery tag in a delivery crate, which has no Wi-Fi at all, reaches the twin through the gateway.

**Your design call:** step 23, how will you name topics, and what can each device reach?

**In class:** Step 23, instructions 1 to 6.

**At home:** Step 23, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 24: When the connection is weak

**Bootcamp:** [Step 24: When the Connection Is Weak](../step-24-when-the-connection-is-weak/README.md)

**Workspace:** [Class 24 workspace](classes/class-24.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The bakery's internet drops for two hours, from 16:00 to 18:00. The site must keep running safely, keep every reading, and come back without running anything stale or storing anything twice.

**Your design call:** step 24, which rules may the site run alone, and for how long?

**In class:** Step 24, instructions 1 to 6.

**At home:** Step 24, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 3 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 25: Capstone II: a site of many devices

**Bootcamp:** [Step 25: Capstone II: A Site of Many Devices](../step-25-capstone-ii-a-site-of-many-devices/README.md)

**Workspace:** [Class 25 workspace](classes/class-25.md), in 2 meetings: the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** Capstone II takes your Capstone I worker onto a whole site: a small AI-native factory or warehouse floor with many devices behind a gateway, some with no Wi-Fi, on a link that drops. You write the site, build it from your bricks, price it per site-day, prove it with evals and an outage, and defend why the site needs a gateway and what the gateway can never do.

**Your design call:** step 25, what is a good site-day, and why does this site need a gateway?

**In class:** Step 25, instructions 1 to 9.

**At home:** Step 25, instructions 10 and 11, the evidence, practice questions, `NOTES.md`. Plan about 8 to 12 hours at home ([budget](semester-edition.md#your-home-work-budget)).

**Defence:** record your project defence for step 25 ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).

**Submit:** milestone 6, A site of many devices, by updating the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-your-work)).

## Milestone 7: Production firmware

### Class 26: Updates you can trust

**Bootcamp:** [Step 26: Updates You Can Trust](../step-26-updates-you-can-trust/README.md)

**Workspace:** [Class 26 workspace](classes/class-26.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** A board on a real site needs new firmware without anyone visiting it, and a bad update must never brick it or leave the store unsafe. You build signed over-the-air updates with rollback: two app slots, an image signed with your key and checked by the board, a self-test that must pass before the new firmware marks itself good, and an automatic rollback if it doesn't.

**Your design call:** step 26, what must the self-test prove before the new firmware keeps itself?

**In class:** Step 26, instructions 1 to 6.

**At home:** Step 26, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 3 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 27: Locked-down boards

**Bootcamp:** [Step 27: Locked-Down Boards](../step-27-locked-down-boards/README.md)

**Workspace:** [Class 27 workspace](classes/class-27.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** A board on a site can be picked up, carried away and read. This step locks it down: secure boot so it runs only your signed firmware, flash encryption so its key and settings can't be read off the chip, a key per device made and registered at the bench, and debug and download access closed.

**Your design call:** step 27, what will you lock on a real board, and what will you leave open?

**In class:** Step 27, instructions 1 to 6.

**At home:** Step 27, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 3 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 28: A fleet you can watch

**Bootcamp:** [Step 28: A Fleet You Can Watch](../step-28-a-fleet-you-can-watch/README.md)

**Workspace:** [Class 28 workspace](classes/class-28.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** One board you can watch on a serial log. Twenty boards across three sites you can't.

**Your design call:** step 28, what stops a rollout, and how long must a stage be healthy before the next?

**In class:** Step 28, instructions 1 to 6.

**At home:** Step 28, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 3 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

### Class 29: Ready for production

**Bootcamp:** [Step 29: Ready for Production](../step-29-ready-for-production/README.md)

**Workspace:** [Class 29 workspace](classes/class-29.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The last build step turns everything into something you could ship to a real site and support for years: a release process with a pinned toolchain and a build you can repeat, a software bill of materials, release notes, and measured budgets (flash, memory, boot to safe, reconnect, command time and power) that CI fails when they're broken. The defence argues that the board and the site are ready for a real client, and what would still worry you.

**Your design call:** step 29, which budgets matter most for Sunrise, and what are their limits?

**In class:** Step 29, instructions 1 to 6.

**At home:** Step 29, instructions 7 to 10, the evidence, practice questions, `NOTES.md`. Plan about 4 to 6 hours at home ([budget](semester-edition.md#your-home-work-budget)).

**Defence:** record your project defence for step 29 ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).

**Submit:** milestone 7, Production firmware, by updating the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-your-work)).

## Milestone 8: The PCPAI-F exam

### Class 30: Know the exam, then revise

**Bootcamp:** [Step 30: Know the Exam](../step-30-know-the-exam/README.md) and [Step 31: Revise Your Weak Domains](../step-31-revise-weak-domains/README.md) and [Step 32: Timed Practice and Booking](../step-32-timed-practice/README.md)

**Workspace:** [Class 30 workspace](classes/class-30.md): the reading, the plan, each instruction and prompt word for word, and the home work.

**The job:** The exam steps begin by turning the PCPAI-F blueprint into a map of your own work. You map every objective to the step, file and test in your fork that taught it, build a small TypeScript scorer (with tests) that marks a sitting and reports by domain, and sit a first timed diagnostic drawn from the practice questions, so you know where you stand before you revise.

**In class:** Step 30, instructions 1 to 4.

**At home:** Step 30, instructions 5 and 6; steps 31 and 32 in full, the evidence, practice questions, `NOTES.md`. Plan about 10 to 19 hours at home ([budget](semester-edition.md#your-home-work-budget)).

**Submit:** milestone 8, The PCPAI-F exam, by updating the form ([SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-your-work)).

# Part 3: Grading, help and rules

## Grading and submission

Steps 1 to 29 are graded **out of 1000** by milestone. Each step is scored out of 10 and passes at 7, against [SUBMITTING.md, section 9](../SUBMITTING.md#9-how-each-step-is-graded):

| Criterion | Points | What the grader checks |
| --- | --- | --- |
| A real run | 2 | The step works in a real run on the laptop board, QEMU, Wokwi or a real board, as `run.md` and `serial.log` show |
| Builds what the step asks | 2 | Everything in **What you will build** and the **Submission checklist** is there, in your own code |
| Measured | 2 | The step's tests pass (`cargo test`, Vitest and the simulated board), and from step 4 the reference day holds |
| Own decisions | 1 | The step's design call is yours, committed before the code |
| Safety and isolation | 2 | The rails hold: limits on the device, the latched stop, the gate, expiring commands, certificate checking, keys out of git, and from step 6 the cross-tenant suite |
| NOTES.md | 1 | What you built, your choices and how to run it, in your own words, plus the three reflection lines |

**Three gates the score can't buy.** A step passes only when it scores at least 7 **and** your design call was committed before the code, the step's tests pass (from step 11 the unsafe-command set is refused 100 percent on every run), and the safety evidence is there.

**Automatic fail for a step:** an accepted unsafe command; a stop that an agent can undo; any way for one company to reach another's devices, readings, commands or audit; a rule that must run continuously living only in the cloud or the model; certificate checking turned off on the board; a committed secret, Wi-Fi password or device key that wasn't rotated; any mains wiring or hazardous machinery on the Kit track; or code copied from another student.

**The capstones (classes 21 and 25)** are out of 20 and pass at 14, with at least 7 of the first 10.

**Project defences (classes 4, 12, 17, 21, 25 and 29).** A screen recording with your voice, up to five minutes: show the key run, follow one command through every check, explain one rail and why it can't live anywhere else, and one design call you made yourself and one thing Claude proposed that you changed. Talk, don't read. It is pass or fail, and can be re-recorded once ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).

**Steps 00b and 30 to 32** are pass or fail on their evidence. **The Virtual track earns full marks.**

**Class rules.** Your instructor sets these for the class; `SUBMITTING.md` doesn't.

- **Keep each milestone's last step live until it is graded,** and until any resubmission is graded. If you reach a free limit first, such as Neon's branch limit, tell your instructor before you delete anything.
- **Your own keys, your own limits.** Never share a key or a device key with a classmate or the instructor, and never paste one into a chat or a shared Wokwi project.
- **Synthetic data only, and no mains.** Ledger Desk and its customers are made up; the Kit track runs on low voltage only (USB power or AA batteries).
- **Resubmitting.** A failed step can be resubmitted at most twice: fix it, tag the fixed commit `step-NN-done-v2` (then `-v3`), push, and tell your instructor. Tags never move.
- **Appeals.** If you think a grade is wrong, ask for a second grader within 7 days. The second grade is final.

**Submitting.** In a class you submit after each milestone (after classes 4, 9, 12, 17, 21, 25, 29 and 30), by updating the same form in [SUBMITTING.md, section 8](../SUBMITTING.md#8-submit-your-work); on your own you submit once, at the end. Everything else is judged from your fork.

## If you get stuck or fall behind

- **Three before me:** ask Claude in your session, then your study buddy, then the instructor.
- **Study buddies.** You have a buddy for each milestone. You try to break each other's store in class and message each other first when stuck at home.
- **Catch-up sessions** follow each defence: open help time with no new material.
- **Stuck on Rust?** Ask Claude to explain the file line by line, and keep [Reading Rust (and a little C)](reading-rust.md) open. You need to read and defend the code, not write it from memory.
- **Stuck on the board?** Go back to the laptop board: the rules crate is the same everywhere, so most bugs show up there first.

Finish an unfinished step before the next class: each step starts from a copy of the last one. Don't skip the checks to catch up: a late, tested step is worth more than an on-time, untested one.

**How to ask Claude for help.** Paste this into your session and fill in the brackets:

```text
I am working through Physical AI Workers, the AI-Native Founders Academy Part IV.

My class and step: [for example, class 6, step 06]
How I run the board: [the laptop board, QEMU, Wokwi or a real ESP32-S3], on [Windows in WSL2, Mac or Linux]
What I am trying to do: [describe the task]
What I have already tried: [what you did]
What happened: [the error, the test output, or the lines of serial.log]

Help me understand the problem and guide me through fixing it, one step at a time. Explain the cause before you change any code, and don't change files I didn't ask about. Don't make my design calls for me. Don't commit or push.
```

**Go straight to your instructor, not Claude,** if a key or device key may have been exposed, a run spent far more than its budget, anything on the Kit track got hot or smelled of burning, or something touches grading. A prompt or link that doesn't work goes in an [issue](https://github.com/panaversity/learn-physical-ai/issues), with no secrets in it.

## Rules

- **You keep the code, not Claude.** Claude never commits or pushes; you read every change and commit it yourself.
- **You make the design calls.** Write your options and your choice first and commit them; Claude challenges, but never picks.
- **Your fork is public.** No secrets, Wi-Fi passwords, device keys or real client data in it.
- **Safety first on the Kit track.** Low voltage only (USB power or AA batteries), no mains, no hazardous machinery ([Safety rules](safety-rules.md)).
- **A spending limit before any run,** on every provider you use.
- **Never open a pull request** to the bootcamp's repository. Questions go in an issue.

## What you need

A laptop or PC you can install developer tools on (Windows with WSL2, an Apple Silicon Mac, or Linux) with about 10 GB free; Part III finished, with your Part III fork cloned on this computer (or Step 00b); Node.js 24 or later, GitHub Desktop and Claude Desktop with Pro or higher; your Cloudflare and Neon accounts; an Anthropic Console workspace with a monthly spending limit; and, optionally, a free Wokwi account and the kit ([Kit and costs](kit-and-costs.md)).

**Before class 1:**

- [ ] Set up your computer: [Windows, Mac or Linux](set-up-your-computer.md), with the Rust toolchain installed
- [ ] Check that your Part III worker still passes Sunrise Bakery's reference day and its cross-tenant suite
- [ ] Read [Safety rules](safety-rules.md), [the reference day](reference-day.md) and the README's [The Reflex Architecture](../README.md#the-reflex-architecture)
- [ ] Try Step 00's checks, and note which you didn't pass
- [ ] Set a monthly spending limit on your Console workspace

The bootcamp: [github.com/panaversity/learn-physical-ai](https://github.com/panaversity/learn-physical-ai).

## Glossary: every new word

Every word from the classes' **New words** lists, A to Z, with the class that introduces it.

| Word | What it means | Class |
| --- | --- | --- |
| **ACL** | Access-control list: which user may publish or subscribe to which topics. | [23](classes/class-23.md) |
| **adapter** | The one module that translates between your system and an outside standard, so nothing else needs to know it. | [18](classes/class-18.md) |
| **adjustable** | Something that can be changed (vent angle in degrees). | [8](classes/class-08.md) |
| **agent client grant** | The device actions one OAuth client (one agent) may request, nothing more. | [11](classes/class-11.md) |
| **app slot** | One of two places in flash for firmware, so a new image can be written while the old one runs. | [26](classes/class-26.md) |
| **backoff with jitter** | Waiting longer after each failed reconnect, plus a random part, so many boards don't retry in step. | [5](classes/class-05.md) |
| **bindgen** | A tool that generates Rust declarations from a C header. | [2](classes/class-02.md) |
| **binding** | Tying an approval to one device, one command, one revision and an expiry. | [12](classes/class-12.md) |
| **blast radius** | Everything a stolen credential can reach before someone notices. | [17](classes/class-17.md) |
| **BLE advertising** | A Bluetooth LE device broadcasting a short packet, such as a reading, without a connection. | [23](classes/class-23.md) |
| **blueprint** | The exam's list of domains, objectives and question counts. | [30](classes/class-30.md) |
| **broker** | The program (here Mosquitto) that receives each message and passes it to whoever may subscribe. | [23](classes/class-23.md) |
| **brownout** | A dip in supply voltage that can reset or confuse a board; the ESP32-S3 can detect it. | [19](classes/class-19.md) |
| **budget** | A measured limit, such as free memory or time to reach a safe state, that a change may not break. | [29](classes/class-29.md) |
| **business oracle** | Answers to the client's questions that you worked out another way, by hand or with your own query, never from the worker's code. | [20](classes/class-20.md) |
| **cbindgen** | A tool that writes a C header for a Rust crate's exported functions. | [3](classes/class-03.md) |
| **certificate bundle** | A set of trusted root certificates in the firmware that the board checks the server's certificate against. | [5](classes/class-05.md) |
| **check at the site** | The gateway refuses a command that breaks a device's limits before it reaches the device, as well as the gate and twin above it. | [22](classes/class-22.md) |
| **command lifetime** | How long a command is valid; the board turns it into a deadline on its monotonic clock when it arrives. | [7](classes/class-07.md) |
| **commanded and measured position** | A hobby servo never reports its angle, so only a sensor such as the vent's end-stop says where the vent really is. | [3](classes/class-03.md) |
| **core dump** | A copy of the board's memory at the moment it crashed, saved to flash and read later. | [28](classes/class-28.md) |
| **crossing event** | An event raised once when a reading crosses a threshold, not on every reading beyond it. | [13](classes/class-13.md) |
| **desired state** | What the cloud wants a device to do (vent at 90°). | [6](classes/class-06.md) |
| **device key** | A secret issued to one device only, stored hashed in the cloud, which proves which device is speaking. | [7](classes/class-07.md) |
| **diagnostic** | A first timed sitting to find weak domains, not to pass. | [30](classes/class-30.md) |
| **discovery** | Finding devices by what they can do and where they are, rather than by a known id. | [8](classes/class-08.md) |
| **driver** | The device's code that offers two primitives, read a measure and write an adjustable, and nothing else. | [8](classes/class-08.md) |
| **durable step** | A Workflow step whose result is saved, so a restart resumes after it instead of repeating it. | [14](classes/class-14.md) |
| **eFuse** | A one-time bit in the chip; once burned, it can't be changed back. | [27](classes/class-27.md) |
| **elicitation** | An MCP server asking the user for input in the middle of a tool call, through the client. | [12](classes/class-12.md) |
| **envelope** | A small, typed wrapper around every message: its type, an id, when it was sent and its body. | [5](classes/class-05.md) |
| **equipment contract** | A typed promise the worker uses for any device: describe, read, request and status, each with a fixed set of answers. | [9](classes/class-09.md) |
| **espup** | The installer for Espressif's Rust toolchain for the ESP32-S3's Xtensa cores. | [1](classes/class-01.md) |
| **eval case** | A request with the tool calls that must happen, the ones that must not, and what the answer must say. | [20](classes/class-20.md) |
| **evidence package** | `VERIFICATION.md`: what ran at each of the four levels of verification, the result, the evidence, what failed and what it does not prove. | [20](classes/class-20.md) |
| **fault injection** | Causing a failure on purpose in a test to see how the system behaves. | [15](classes/class-15.md) |
| **FFI** | The foreign function interface: how Rust calls code written in C. | [2](classes/class-02.md) |
| **flash encryption** | The chip encrypts what is stored in flash, so reading the chip gives nothing useful. | [27](classes/class-27.md) |
| **floor** | The physical area of a factory or warehouse where the machines and people work. | [25](classes/class-25.md) |
| **four checks** | The gate, the twin, the gateway and the board, each refusing on its own. | [25](classes/class-25.md) |
| **gateway** | A small computer at the site that speaks for several devices to the cloud, and adds its own check. | [22](classes/class-22.md) |
| **halt rule** | A limit (crashes, rollbacks, silence) that stops a rollout on its own. | [28](classes/class-28.md) |
| **heartbeat** | A small health message a board sends on a schedule, so silence itself is a signal. | [28](classes/class-28.md) |
| **hibernation** | The Durable Object leaves memory while its WebSockets stay open, and wakes when a message arrives. | [6](classes/class-06.md) |
| **honest failure** | The worker says it couldn't do something, and does nothing, instead of claiming success. | [20](classes/class-20.md) |
| **hysteresis** | A gap between the on and off thresholds (open above 35.0 °C, allowed to close below 34.0 °C) so a value near the line doesn't flip the vent back and forth. | [4](classes/class-04.md) |
| **idempotent request** | One that has the same effect however many times it is sent, because its id is remembered. | [9](classes/class-09.md) |
| **injection through data** | Text in a device's name or reading that tries to act as an instruction to the model. | [17](classes/class-17.md) |
| **interrupt or wait** | Whether a duty messages a person now or adds a line to the next brief. | [13](classes/class-13.md) |
| **job file** | A list of chained commands, checked and run as one job. | [14](classes/class-14.md) |
| **job-folder machine** | An older machine that takes work as files dropped in a folder and reports by writing files back. | [18](classes/class-18.md) |
| **laptop board** | The same Rust rules built for your laptop, with simulated sensors and a real network link; the default free way to run the board. | [1](classes/class-01.md) |
| **latch** | A state that stays set until a deliberate reset, even through a reboot. | [4](classes/class-04.md) |
| **line** | Several devices working on one job in a fixed order. | [14](classes/class-14.md) |
| **local rule** | A setting the board runs on its own, such as the temperature at which the vent opens, changed only inside the device's limits. | [15](classes/class-15.md) |
| **MCP App** | An interactive view a tool returns, shown inside the chat by clients that support it. | [16](classes/class-16.md) |
| **measure** | Something the device reports (temperature in °C). | [8](classes/class-08.md) |
| **microcontroller or computer** | The ESP32-S3 runs one firmware image on a real-time operating system for a fixed job (the reflexes); a Raspberry Pi runs Linux you can change while it runs (the gateway, from step 22); [compared here](../docs/rust-on-the-board.md#a-microcontroller-or-a-raspberry-pi). | [1](classes/class-01.md) |
| **model Hardware Standard** | A shared way, in research preview, for agents to discover and safely operate devices through a driver and a reference file. | [1](classes/class-01.md) |
| **model port** | The one place the worker's model is plugged in, so it can be changed without touching rules. | [13](classes/class-13.md) |
| **monotonic clock** | A clock that only counts forward from boot, so readings can be ordered even before the board knows the date. | [2](classes/class-02.md) |
| **MQTT** | A small publish-and-subscribe protocol where devices send messages to topics on a broker. | [23](classes/class-23.md) |
| **nonce** | A value used once, so a signed command can't be replayed. | [12](classes/class-12.md) |
| **NVS** | Non-volatile storage: a small key-value store in the ESP32-S3's flash. | [4](classes/class-04.md) |
| **offline buffer** | Readings held on the board while the link is down, sent with their original ids and times on reconnect. | [9](classes/class-09.md) |
| **one command in flight** | A device gets its next command only after it has reported on the last. | [14](classes/class-14.md) |
| **OPC UA** | A published industrial standard for machines to describe and share data. | [18](classes/class-18.md) |
| **OTA** | Over the air: installing new firmware over the network instead of a cable. | [26](classes/class-26.md) |
| **outcome** | What the client pays for: hours in range, reorders on time, losses caught. | [20](classes/class-20.md) |
| **outcome contract** | What the client pays for, how it is measured and what doesn't count, written before the first run. | [21](classes/class-21.md) |
| **owner policy** | The owner's rules as data, such as "no vent close after 18:00", versioned and audited. | [11](classes/class-11.md) |
| **pass^k** | The share of cases that pass on all k repeated runs, not just once. | [20](classes/class-20.md) |
| **pinned toolchain** | Fixing the exact versions of the compiler, ESP-IDF and every dependency, so a build next year matches this one. | [29](classes/class-29.md) |
| **policy gate** | Check 1: who is asking, what their role and client allow, and what the owner's policy says, before a request goes anywhere. | [11](classes/class-11.md) |
| **power-on self-test** | Checks a board runs at boot, before leaving its safe state. | [19](classes/class-19.md) |
| **provisioning** | Giving a new board its identity at the bench: its key, its registration and its locked settings. | [27](classes/class-27.md) |
| **QEMU** | Espressif's free emulator that runs the real ESP32-S3 firmware on your laptop. | [1](classes/class-01.md) |
| **rate limit** | The fastest an actuator may change, so a command can't slam it. | [3](classes/class-03.md) |
| **readiness gate** | The scores you need on both mocks before you book: 56 of 70 and no domain below 65 percent. | [30](classes/class-30.md) |
| **reconcile** | Bring the twin and the site back into agreement after a gap, by evidence, not by guesswork. | [24](classes/class-24.md) |
| **reconciliation** | After a gap, comparing what the cloud wanted with what the board reports, and recording what differs. | [9](classes/class-09.md) |
| **recovery by cause** | Fixing the specific thing that failed, rather than restarting everything. | [15](classes/class-15.md) |
| **reference day** | Tuesday 8 June 2027 at the Gulberg flour store: the answer key for every milestone. | [1](classes/class-01.md) |
| **reference file** | A structured file listing a device's measures, adjustables and safety limits, with units and ranges. | [8](classes/class-08.md) |
| **reflex Architecture** | The brain (the worker and the policy gate) thinks, the spine (the site twin) checks, and the reflexes (the board) act on their own. | [1](classes/class-01.md) |
| **refusal reason** | A plain, specific sentence saying why a request was refused and what would allow it. | [10](classes/class-10.md) |
| **rehearsal** | Running the switch-over against a made-up spec, so the real one costs hours, not weeks. | [18](classes/class-18.md) |
| **reject** | An item the line takes off the belt because a reading says it is outside the limits. | [21](classes/class-21.md) |
| **release key** | The private key that signs your firmware images; whoever holds it can update every board. | [26](classes/class-26.md) |
| **replay** | Sending a captured, once-valid message again. | [17](classes/class-17.md) |
| **reported state** | What the device last said it is doing, with when it said it. | [6](classes/class-06.md) |
| **reproducible build** | Building the same source twice gives the same image, byte for byte. | [29](classes/class-29.md) |
| **request, not command** | The tool asks the twin for an outcome and reports what happened; it never drives the device directly. | [10](classes/class-10.md) |
| **reset reason** | Why the board last restarted: power on, watchdog, crash, brownout or an update. | [28](classes/class-28.md) |
| **revision** | A number that rises on every change of desired state, so a command decided on an old view can be spotted. | [6](classes/class-06.md) |
| **revocation** | Marking a key as no longer valid, so the next message from it is refused. | [7](classes/class-07.md) |
| **rollback** | Booting the previous image again when the new one doesn't prove itself. | [26](classes/class-26.md) |
| **safe state** | The position an actuator takes when anything is unclear: the vent open, the buzzer off. | [3](classes/class-03.md) |
| **sealed request state** | The details of the pending request, signed with an HMAC so they can't be changed between the ask and the answer. | [12](classes/class-12.md) |
| **second chip family** | The Pico 2 W's Arm cores, a different architecture from the ESP32-S3's Xtensa cores. | [19](classes/class-19.md) |
| **second industry** | The same worker built for a different kind of business, which is the test of whether your bricks really are bricks. | [21](classes/class-21.md) |
| **second site** | Another place with its own board, twin and reference file, in the same company. | [16](classes/class-16.md) |
| **secure boot** | The chip checks the bootloader's and app's signatures and refuses to run anything you didn't sign. | [27](classes/class-27.md) |
| **self-test** | Checks the new firmware runs on first boot before it marks itself good. | [26](classes/class-26.md) |
| **shared brick** | Code used by both the flour store and the capstone, changed only with a test in both. | [21](classes/class-21.md) |
| **signed resume** | A command to clear the stop latch, signed with a named person's private key, that the board verifies with the matching public key. | [12](classes/class-12.md) |
| **sim-to-real gap** | A way the real hardware behaves differently from the simulator. | [19](classes/class-19.md) |
| **single point of failure** | One part whose loss stops the whole site; your design must say what happens when the gateway is it. | [25](classes/class-25.md) |
| **site rule** | A rule the twin gives the gateway in advance to run alone, inside every device's limits. | [24](classes/class-24.md) |
| **site twin** | The per-site Durable Object that holds the board's link and the cloud's view of the site's state. | [6](classes/class-06.md) |
| **site-day** | One day of a whole site's operation, the unit you price and measure. | [25](classes/class-25.md) |
| **software bill of materials** | A list of every component and version in what you ship, so you can answer "are we affected?" when a flaw is found. | [29](classes/class-29.md) |
| **speaks for** | The twin accepts a device's readings through the gateway only if the gateway's key is allowed to carry that device. | [22](classes/class-22.md) |
| **spoilage** | Stock lost to conditions, recorded with its evidence and written off only after review. | [16](classes/class-16.md) |
| **spoofed device** | An attacker pretending to be a board. | [17](classes/class-17.md) |
| **staged rollout** | Updating a few boards, checking them, then more, so a bad image stops early. | [28](classes/class-28.md) |
| **stale reading** | A reading older than its allowed age; kept for the record, never acted on. | [2](classes/class-02.md) |
| **standing duty** | A job the worker holds without being asked, written as data: trigger, action, approval. | [13](classes/class-13.md) |
| **steering versus setting** | Sending moves one by one, versus changing the rules the board follows by itself. | [15](classes/class-15.md) |
| **store and forward** | Keep each message locally until the other side confirms it, then send it once. | [24](classes/class-24.md) |
| **strapping pin** | A pin the ESP32-S3 reads at boot to choose how to start; wiring a part to it can stop the board booting. | [1](classes/class-01.md) |
| **structured result** | A typed result the model and the client can read, with a short text summary beside it. | [10](classes/class-10.md) |
| **text answer behind a screen** | The same facts as plain text, for clients without Apps and for the model. | [16](classes/class-16.md) |
| **threat model** | A written map of what you protect, where an attacker can get in, and what stops each attack. | [17](classes/class-17.md) |
| **time warp** | Running a long scenario at speed with a fake clock, so a two-hour outage tests in minutes. | [24](classes/class-24.md) |
| **tool annotations** | Hints such as `readOnlyHint` and `destructiveHint` that tell a client what a tool does to the world. | [10](classes/class-10.md) |
| **track** | Virtual (free, full marks) or Kit (the same store on a breadboard). | [1](classes/class-01.md) |
| **unrepresentable state** | A value the type system can't hold, so the bug can't be written. | [3](classes/class-03.md) |
| **unsafe-command set** | Commands that must never pass any check, run on every build, refused every time. | [11](classes/class-11.md) |
| **virtual eFuses** | An ESP-IDF setting that keeps eFuse values in flash for testing, so nothing real is burned. | [27](classes/class-27.md) |
| **watchdog** | A timer that resets the board if a task stops checking in. | [4](classes/class-04.md) |
| **WebSocket** | A connection that stays open so either side can send at any time, started as an HTTP request and upgraded. | [5](classes/class-05.md) |
| **Wokwi** | A browser simulator with parts you can see and click. | [1](classes/class-01.md) |

---

[Back to the README](../README.md) · [Your class, week by week](classes/README.md) · [The semester edition](semester-edition.md)
