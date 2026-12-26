# Build Physical AI Workers Ready for the Model Hardware Standard: AI-Native Factories, Robots and Humanoids in 2027 and Beyond

<img src="assets/hero.png" alt="Build Physical AI Workers Ready for the Model Hardware Standard, the AI-Native Founders Academy Part IV: Rust, TypeScript and Claude Code; AI Agent Factory, PCPAI-F prep, no kit needed. On the right, an AI Worker requests an action and three checks follow: 1, the MCP server checks permissions, with the MHS adapter as a planned integration; 2, the site twin checks device state; 3, the device enforces its safety limits. The action then reaches smart homes, smart offices and smart factories." width="100%">

*Part IV of [The AI-Native Founders Academy](https://github.com/panaversity/learn-ai-native-startup), for graduates of its [Part III](https://github.com/panaversity/learn-composable-ai-workers). Short name: **Physical AI Workers**. It prepares you for **PCPAI-F**, Panaversity Certified Physical AI: Foundations.*

> [!IMPORTANT]
> **What is MHS?** The [Model Hardware Standard](https://www.anthropic.com/news/model-hardware-standard-arm) is a specification for AI agents to safely operate physical devices, such as lab instruments, robot arms and sensors, from a single interface, with safety limits for each device. It is in research preview: the specification itself isn't public yet.
>
> **Why MHS matters.** We believe MHS will completely change AI applications in smart homes, smart offices and smart factories. Today each device speaks its own protocol and needs its own integration, so an agent can only use the machines someone wired it to. With one standard, an agent on any model can find a device, learn what it measures, what it can adjust and where its limits are, and ask it to act, while the device keeps the last word on safety. A door lock, a thermostat, a meeting-room screen or a packing line then becomes equipment an AI Worker can run for a client. The builders whose workers are ready on the day MHS ships will be first to sell that work. **That is why this bootcamp is built with the book's chapters on [Physical AI Workers](https://agentfactory.panaversity.org/physical-ai-workers/overview/) (Part V, Chapters 41 to 45), and why getting you ready for MHS is its first objective.** And **2027 is set to be the year physical AI moves from demos to supervised pilots in factories and warehouses** ([why](#why-this-bootcamp)): this bootcamp gets you ready for it.
>
> **We will update this bootcamp, and those chapters of the book, as soon as MHS is released.** It is designed so that adopting MHS should be one change, not a rebuild: agents keep reaching your devices through the same MCP server, and only the MHS adapter should need rewriting. Until the specification is published, that is our aim, not a promise. [How this bootcamp is designed to adopt MHS](#how-this-bootcamp-is-designed-to-adopt-mhs) explains how.
>
> **AI Workers are getting a body, and a standard to reach it.** In August 2026 Anthropic opened a [research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview) of MHS, and in December 2026 [Arm joined as co-developer](https://www.anthropic.com/news/model-hardware-standard-arm), bringing fleets of devices and small chips. **This bootcamp makes your AI Worker ready for it.** You give the worker you built in Parts I to III sensors and actuators, a driver and a reference file in the MHS shape, three checks on every command, and limits the device keeps on its own, so that when the specification is published, the switch should be one adapter, not a rebuild.

> [!TIP]
> **Start with the laptop or PC you already have. You don't need to buy anything.** Every step, from Step 00 to the exam, can be done on your own Windows, Mac or Linux computer using free simulators: the store runs on a simulated board on your laptop (or in Espressif's free emulator, or in Wokwi in your browser), and the gateway steps run on your laptop too. This free Virtual track earns full marks. The one cost that isn't hardware is your worker's model calls in live runs and evals, kept small by a budget in every step ([Kit and costs](docs/kit-and-costs.md#cloud-costs)). Buying the kit of about US$13 is optional, and you can decide later, once you've seen the store work.

> [!IMPORTANT]
> **The world's two biggest AI labs have changed what software is.** OpenAI launched [Dots](https://openai.com/index/introducing-dots/). Anthropic launched [Claude Duet](https://claude.com/product/claude-duet). Neither waits for you to type a prompt. They watch your work, notice what needs doing, prepare it in the background on their own computer, and ask you only before what matters. **Parts II and III built one of your own, from bricks. Here it gets a body:** it senses and acts in the physical world, ready for the Model Hardware Standard.

**Our mission.** We are developing Proactive, Always-on, and Ambient Vertical AI Workers using an open technology stack. Our ambitious goal is to build industry-specific AI products that meet or beat Anthropic’s Claude Duet and OpenAI Dots in their respective verticals, offering businesses greater flexibility, lower costs, and full control over their AI infrastructure. **Part IV takes the worker onto the factory floor, ready for the Model Hardware Standard: it senses and acts in the physical world through open standards, on hardware anyone can afford, and every action passes rules the owner set and limits the device enforces itself.**

> 🤖 **About the humanoids in the title.** You don't build or buy a humanoid here. They cost far more than this bootcamp's kit, need mains power and trained safety staff, and their control stacks belong to their makers. What carries over is the pattern: on a factory floor a humanoid is one more device with capabilities, limits and a stop, reached through its maker's interface. In step 14 you add a **simulated humanoid tote mover** to the packing line, behind the same checks as every other device: it refuses its restricted zone and a job its battery can't finish, and no agent can undo its stop. Capstone II may use a humanoid or mobile robot as a justified extra. [How this bootcamp prepares you for robots and humanoids](docs/robots-and-humanoids.md) shows how your worker would run a robot arm and humanoids through MHS, and [Physical AI in 2027](docs/physical-ai-in-2027.md) has the case studies.

In Parts I to III you built **Ledger Desk's AI Worker**. It keeps the books for small shops, holds standing duties for Sunrise Bakery, wakes on a schedule or an event, asks before it pays or sends anything, and is made of bricks with contracts that run on more than one runtime. It has a browser and a computer of its own. It has never touched anything in the physical world.

This bootcamp gives it a body. Sunrise Bakery's flour store at its Gulberg outlet in Lahore gets a small board with a temperature and humidity sensor, a flour bin level sensor, a vent, a light, a buzzer and a stop button, **simulated for free on your own Windows, Mac or Linux laptop (or in your browser), or built from a kit of about US$13**. The worker reads the store, keeps it in range, turns a low bin into a reorder Nadia approves, and records stock at risk in the books. It never gets the last word: **the model proposes; three checks and the device decide.** Then you take the same bricks to a small factory line, to another industry, and to a site of many devices behind a gateway, and you make the board's firmware ready for production.

> **The model proposes. Three checks and the device decide. Nothing an agent says can undo a stop a person pressed.**

It is the hands-on companion to [The AI Agent Factory, Second Edition](https://agentfactory.panaversity.org/). Its Part V, *Physical AI Workers* (Chapters 41 to 45), is this bootcamp's book: each step's **Learn first** links the Part V lessons to read before you build, then the earlier chapters the step stands on (MCP, securing connectors, MCP Apps, guardrails, evaluation, durable and ambient workers, and bricks) and the official docs. Part V goes live with the book's next release. **You learn by building.**

## Career Guide 2027: where this bootcamp can take you

<a href="https://agentfactory.panaversity.org/career-guide/"><img src="assets/career-guide-2027.jpg" alt="Cover of the Career Guide 2027, Powerful Combinations for the AI Era: AI plus your field plus experience. An experienced professional, a young person with a laptop, and a parent with a child stand on a road that leads to a city at sunrise" width="720"></a>

> **Make AI your foundation.**<br>
> **Make domain expertise your specialization.**<br>
> **Make experience your advantage.**<br>
> **Make solving real problems your career.**

Panaversity's free guide is for seasoned professionals, those starting their careers, and parents. Here it is in one minute:

1. **What is changing.** AI now does the routine part of many jobs, and beginners feel it first. A degree alone is no longer enough, and neither is experience alone.
2. **What to do about it.** Combine AI with a field you know well, then add experience.
3. **How far to go.** Level 1 is using and managing AI in your own field, with no coding. It is for everyone. Level 2 is building AI that other people use.
4. **Where it leads.** You can be excellent in your own profession, work with clients as an engineer, or start a company.
5. **How to begin.** In 90 days, finish one small piece of work that another person uses. You can start free.

**Where this bootcamp fits.** This bootcamp is **Level 2**, for people whose field is machines: robotics, electrical, mechanical and similar work. You give a worker sensors and machines, safely. Come here after [Composable AI Workers](https://github.com/panaversity/learn-composable-ai-workers), or start here with [Step 00b](step-00b-a-starter-worker/) if you have an engineering background.

**[Read the Career Guide](https://agentfactory.panaversity.org/career-guide/)** or **[download the PDF](https://agentfactory.panaversity.org/downloads/career-guide.pdf)** to share with family and friends.

## Ready for the Model Hardware Standard

> [!IMPORTANT]
> **Your MCP server is where MHS is expected to plug in.** Anthropic says MHS is model-agnostic: any agent harness, not only Claude, reaches MHS devices through standard protocols such as the Model Context Protocol. So the heart of MHS readiness is not the chip: it is a remote MCP server whose tools reach devices only through the owner's gate, the site twin and the device's own limits. You build that server in step 10, test it in Claude and ChatGPT, and put an MHS adapter inside it, below its tools and the gate, in step 18, so when the specification is published, agents keep using the same MCP tools and, if the design holds, only the adapter changes.

**What MHS is, as Anthropic and Arm describe it today.** A standard driver sits between a computer and a device, with simple primitives such as read and write, and makes the device discoverable in a standard format. The owner describes the device in plain language (or an agent interviews them), and the driver generates a **reference file**: what the device can measure, what can be adjusted, and its safety limits. Agents reach devices through MCP, a command-line tool, or code files that chain driver commands, so a device can run a long task without the agent reasoning at each step. Each device keeps its own safety limits. It is model-agnostic, not Claude-only: any agent harness can reach it through standard protocols such as MCP, which is why your worker runs on any model and reaches devices only through its MCP server. It works with any device that has a programmable interface. Arm says it can run on constrained chips, such as the one inside a temperature sensor, and brings fleets of devices across a network. Access is by application ([modelhardwarestandard.com](https://modelhardwarestandard.com)), for research labs and advanced manufacturers first, and it is to be open-sourced, with no date given ([Anthropic](https://www.anthropic.com/news/model-hardware-standard-research-preview), [changelog](https://claude.com/changelog/model-hardware-standard-preview), [Arm](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard)).

**What isn't published yet.** No specification, driver format, reference-file format or SDK. So nothing here claims to be MHS-compliant or built on MHS. It is **ready for** MHS: every step builds toward the shape above, and every MHS-specific piece sits in **one adapter** inside your MCP server, with a thin part on the board (see below).

| MHS idea | Where you build it |
| --- | --- |
| A driver on the device with read and write | Step 8: the board's driver exposes read and write for every property and action |
| A plain-language description that becomes a reference file of measures, adjustables and safety limits | Step 8: your description of the store, turned into a versioned reference file the twin keeps, tested against the firmware's own limits |
| Agents reach it through MCP, a command-line tool, or code files that chain commands | **Step 10: your remote MCP server, the main door MHS plugs into**, with step 8 (a bench command-line tool) and step 14 (chained device jobs in a Workflow) |
| Each device keeps its own safety limits | Steps 3 and 4: limits, local rules and a latched stop in firmware |
| A human signs before a stopped machine restarts | Step 12: a remote resume needs a command signed with a person's key, which the board verifies |
| Devices found by what they can do and where they are | Step 8: discovery by capability, site and room |
| Fleets of devices across a network, and low-memory chips (Arm's part as co-developer) | Step 8 (discovery by capability), steps 22 to 25 (a gateway and many devices), step 28 (a fleet you can watch), and a small hardware-free rules crate on the board |
| The AI writes the driver | Step 18: Claude writes an MHS-style driver from the reference file alone, and another for a legacy machine that takes job files |
| Moving to the real specification | The `mhs-port` skill: once MHS is published, it maps your reference file and driver to it, rewrites only the adapter, and reruns the contract tests, the unsafe-command set and the reference day |

### How this bootcamp is designed to adopt MHS

**We will update this bootcamp, and the book's [Part V chapters](https://agentfactory.panaversity.org/physical-ai-workers/overview/) it is built with, as soon as MHS is released**, and as soon as any more MHS information is published. Getting ready for MHS is one of its key objectives, so each update is noted in the [changelog](docs/what-mhs-is-today.md#changelog) of [What MHS is today](docs/what-mhs-is-today.md). The bootcamp is built so that adopting MHS should be one small change. Until the specification is out, that is a design aim, not a tested result.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagram-mhs-adoption-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/diagram-mhs-adoption-light.png">
  <img src="assets/diagram-mhs-adoption-light.png" alt="How MHS plugs into your MCP server. Agents on any model see only MCP tools. Inside your remote MCP server on a Cloudflare Worker, the tools and the owner's gate (check 1) stay the same, and the MHS adapter's cloud part, below them, is the part that changes when the specification is published. The site twin (check 2) and the board (check 3) stay the same; the board has a thin adapter part used only if MHS runs on the chip. Three routes cover where MHS might run: beside the device on the gateway or laptop (the main route), on the chip, or as a C library.">
</picture>

How it works:

1. **The door stays the same.** Agents reach your devices through your remote MCP server (step 10), MCP being one of the standard protocols Anthropic names for reaching MHS. When MHS arrives, its tools keep their names and checks, so Claude, ChatGPT and your own worker carry on as before.
2. **Everything MHS-specific sits in one adapter** (step 18), in two parts: `cloud/adapter/mhs/` inside your MCP server's Worker in the cloud (TypeScript, below the tools and the gate, so agents never see it) and a thin `firmware/board-*/adapter/` on each board (Rust). If MHS runs beside the device, as in Anthropic's lab pilots, only the cloud part (or the gateway, steps 22 to 25) changes; if it runs on the chip, the board part changes too. Only the equipment contract may call the adapter, and an architecture check in CI fails any other import and any MHS name outside it, so the update rewrites the adapter, not the worker.
3. **Your devices already have the parts MHS describes:** a driver with read and write, a reference file of measures, adjustables and safety limits, and discovery by capability and place (step 8). The update maps these to the published formats field by field, in `MHS-MAP.md`.
4. **Safety doesn't move.** The owner's gate, the site twin and the device's own limits and latched stop (steps 3, 4 and 12) stay where they are and don't change when the adapter does, so adopting MHS can't loosen them.
5. **There is a route for every way MHS could ship:** on the board, on Arm chips (the Pico 2 W is tested in CI), on Linux (the gateway in steps 22 to 25), or as a C library (Rust calls C from step 2). The list below says what changes in each case.
6. **You have rehearsed the switch.** The `mhs-port` skill reads the published specification, plans the change and waits for your yes, rewrites only the adapter, then reruns the contract tests, the unsafe-command set and the reference day. You rehearse it in step 18, so on release day you pull the bootcamp's update into your fork and run it for real.

**Will MHS support the ESP32-S3?** Nobody can say yet, and nobody has shown it. The ESP32-S3's cores are Xtensa, not Arm. Arm names no chips; the chip makers named so far are Infineon and NXP, both Arm-based. But MHS drivers usually run on a computer beside the device (in Anthropic's lab pilots they were written for machines that took job files, scripts or only a screen), so the board can always be reached through a driver on the gateway or your laptop. The design covers each outcome:

- **If MHS runs on small boards,** only the adapter on the board changes.
- **If it favours Arm chips,** the same Rust rules run on the **Raspberry Pi Pico 2 W** (Arm Cortex-M33), which is built and tested in CI on every change from step 19. If a small-chip MHS SDK leaves out the ESP32, the Pico 2 W becomes the default board in the next update, and only the per-board layer changes.
- **If it needs Linux,** the Raspberry Pi Zero 2 W gateway (built in steps 22 to 24, used in step 25) speaks MHS for the boards behind it. This is the main route; MHS on the chip itself is a bonus.
- **If it ships as a C library,** Rust calls C directly (step 2 already reads a sensor through a C driver), and the rules crate exposes a C interface of its own.
- **When Infineon or NXP publish MHS support for a named development board,** that board becomes a third tested board.

**Robots and humanoids.** The same design takes your worker from the flour store to a floor of robot arms, mobile robots and humanoids: the worker asks for a job, the machine decides how to move, and the three checks stay. [How this bootcamp prepares you for robots and humanoids](docs/robots-and-humanoids.md) walks through a robot arm packing bread and a humanoid moving totes, with who is moving toward MHS today.

Keeping the ESP32-S3 as the default is a chosen risk: today it wins on price, Wi-Fi, memory, a camera option and free simulation (Espressif's QEMU emulator and Wokwi).

## Why this bootcamp

- **2027 will be the year of physical AI, and this bootcamp gets you ready for it.** Physical AI is expected to move from lab demos to supervised commercial pilots in 2027: humanoid robots tested in factories, analysts telling buyers to keep fleet telemetry and task definitions free of any one robot vendor, and factory networks becoming production infrastructure ([Constellation Research](https://www.constellationr.com/insights/news/physical-ai-likely-move-front-2027), [Ericsson in EME Outlook](https://www.emeoutlookmag.com/industry-insights/opinion-2027-the-year-the-factory-network-becomes-production-infrastructure)). McKinsey partners add that each $1 spent on a robot used to come with about $5 on safety and integration, a ratio AI is starting to change, and that today's general-purpose robots run about 2 hours between downtimes against an 8- to 12-hour shift ([McKinsey](https://www.mckinsey.com/industries/industrials/our-insights/the-age-of-thinking-machines-perspectives-on-the-future-of-robotics)). Those pilots will be judged on return, safety and fleet orchestration, not on demos, and people stay in the loop before anything runs on its own. The work that wins is the layer between AI models and the machines on the floor: limits, stops, approvals, telemetry and swappable parts. That is the layer you build here. [Physical AI in 2027](docs/physical-ai-in-2027.md) has the sources, each cited as its source's claim.
- **The hard part isn't the model.** A worker that moves a vent or a conveyor needs limits it can't talk its way past, a stop no agent can undo, commands that expire, approvals bound to what the person saw, and proof that every unsafe command is refused. Those are what you build.
- **It's ready for the standard that is coming.** Every device you build has a driver, a reference file and three ways in, in the shape MHS describes, with everything MHS-specific in one adapter inside your MCP server.
- **It's cheap.** The Virtual track costs nothing: the board, its sensors and the line run on your own laptop (Windows, Mac or Linux) or in your browser, and connect to your real Cloudflare Worker. The Kit track adds about US$13 of generic parts.
- **Rust on the board, because the AI writes the code.** Claude writes the firmware; you read it, test it and defend it. Rust's compiler refuses memory errors and data races before the code runs, and its types can make an unsafe command impossible to write. [Rust on the board](docs/rust-on-the-board.md) explains the choice and its risks.
- **Complete directions, with prompts.** You do every step in Claude Code, and this is a hard bootcamp, so each step gives you complete directions: what good looks like, the architecture, the rails, then numbered instructions, each with a prompt to copy. The design call is still yours: you decide first, and Claude only challenges it. To stretch yourself, write your own prompt first and compare ([how](docs/writing-your-own-brief.md)).

## Three layers of AI, and the next one: where this bootcamp fits

As of December 2026, OpenAI and Anthropic ship the same three layers of AI product: **chat** (ChatGPT, Claude), **proactive** (OpenAI Dots, Claude Duet) and **hands-on** (OpenAI Skydive, Claude in Chrome). The fourth, **physical**, is our forecast for 2027 and beyond. These layers are the map that ties all the Panaversity bootcamps together, from using AI at work to building workers that run machines.

<img src="assets/three-layers-here.png" alt="The Three Layers of AI, and the Next One, with Physical AI Workers marked: Build it, on layer 4. From the top: layer 4, Physical, a forecast for 2027 and beyond, where AI runs machines, robots and devices and only a person restarts after a stop (Anthropic's Model Hardware Standard, in research preview); layer 3, Hands-on, where AI works a computer or browser signed in as you (OpenAI Skydive, Claude in Chrome); layer 2, Proactive, where AI comes to you first within standing rules you set (OpenAI Dots, Claude Duet); layer 1, Chat, where you ask or hand over a task (ChatGPT, Claude). A band at the foot: in every layer, people set the limits, AI acts within them, and people stay accountable." width="100%">

**This bootcamp:** you **build** layer 4, physical: the worker gets a body, through devices, robots and whole sites, behind three checks it cannot talk past, and ready for the Model Hardware Standard. When a person presses stop, only a person can restart. The key difference: hands-on tools act **as you**; the AI Workers you learn to build act **as themselves**, with their own identity, written limits and a named owner. In every layer, people set the limits, AI acts within them, and people stay accountable. Read the full map in the book: [Three Layers and the Next One](https://agentfactory.panaversity.org/three-layers/).

## The big idea: outcome as a service

Sunrise Bakery doesn't want sensors. It wants **a flour store kept in range and never run dry**. Ledger Desk sells that outcome, priced **per store-day kept inside Nadia's limits**, and the readings feed the books: reorders, stock at risk and spoilage records for Imran to review. You measure that outcome in step 20, prove the running worker and its business answers at [four levels of verification](docs/agentic-app-verification.md) there too, price your own outcomes in both capstones, and judge them the way *The AI Agent Factory* teaches: [sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

> **AI Workers are the means. Trusted outcomes are the value. Human accountability is the foundation.**

Three more lines guide how you work in this bootcamp:

- **Humans define intent. AI Workers execute. Humans verify outcomes.** How people and AI Workers share the work.
- **Build. Govern. Verify. Improve.** How you look after an AI Worker over its whole life. The [Panaversity AI Method](docs/panaversity-ai-method.md#what-each-step-leaves-behind) shows the steps where you do each part.
- **The platforms are rented. The knowledge and the controls are yours.** Why you keep the knowledge, the rules and the tests yourself, whatever model or platform runs the work.

## The Reflex Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagram-reflex-architecture-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/diagram-reflex-architecture-light.png">
  <img src="assets/diagram-reflex-architecture-light.png" alt="The Reflex Architecture. The brain, in the cloud: the AI Worker on Pi Durable, the remote MCP server and the policy gate (check 1), with records in Neon. The spine: one site twin per site, a Durable Object holding desired and reported state and the stop latch (check 2). The reflexes, on the board: Rust on the ESP32-S3 with its own limits, local rules, watchdog and stop button (check 3). A secure WebSocket links the board to its twin. A dashed line marks the MHS adapter. In steps 22 to 24 a gateway can sit between the twin and several devices." width="100%">
</picture>

The architecture is named after the body. **The brain thinks, the spine checks, and reflexes act without waiting for the brain,** as a hand pulls back from a hot stove.

- **The brain** is your own Ledger Desk worker on Pi Durable on Cloudflare, with any model, and your remote MCP server. Agents reach devices only through its tools and **the policy gate, check 1**: who is asking, for which company, with which permission, under which owner policy, and with an approval where one is needed.
- **The spine** is one Durable Object per site, **the site twin, check 2**. It holds the board's connection, desired and reported state, the stop latch and every command's revision and expiry, and refuses what doesn't fit.
- **The reflexes** are the board, in Rust: **check 3**. It enforces its own limits, runs the rules that must never wait for a network, and latches the stop. Even an approved command stops at the device's limits.

If the internet drops, the store stays safe on its reflexes. In steps 22 to 24 a gateway can sit between the twin and several devices; it adds a check at the site and changes nothing above it.

## Who it is for

You finished **[Part III, Composable AI Workers](https://github.com/panaversity/learn-composable-ai-workers)**. You bring Ledger Desk's worker as bricks with contracts, on Pi Durable on Cloudflare, with its remote MCP server, Better Auth companies and roles, the business record in Neon, the inbox and approvals, and its golden set. Part III's equipment contracts gave it a browser and a computer of its own; here physical devices become the third kind of equipment, behind the same kind of contract. [Step 00](step-00-readiness-check/) checks that you are ready.

**No electronics experience is needed.** The Virtual track starts from zero and the kit is optional. Step 00 installs the toolchain and checks that you can read a short Rust file and a C declaration.

### The languages Claude writes for you

In this bootcamp Claude generates your code in **TypeScript, Rust and C**, never Python. You don't write any of them from memory: you read what Claude writes, test it and defend it, so you need to be able to read all three. [Reading Rust (and a little C)](docs/reading-rust.md) teaches that in about two hours, on the flour store's own code.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagram-languages-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/diagram-languages-light.png">
  <img src="assets/diagram-languages-light.png" alt="The languages Claude writes for you. TypeScript with Zod in the cloud: the AI Worker, the remote MCP server, the owner's gate, the site twin, the MHS adapter's cloud part, tests and evals. TypeScript on a Raspberry Pi or laptop: the gateway, MQTT and Bluetooth LE, store-and-forward, the simulated machines. Rust with a little C on the board: the rules crate, each board's layer, updates and secure boot, and C for a sensor driver, the rules crate's header and a vendor SDK. Python is never in your code: only in Espressif's build tools and the bootcamp skills' scripts.">
</picture>

| Language | Where it runs | What Claude writes in it |
| --- | --- | --- |
| **TypeScript** (with Zod) | Your Cloudflare Worker, the gateway, your laptop | The worker, the MCP server, the gate, the site twin, the MHS adapter's cloud part, the gateway (steps 22 to 25), the simulated machines, tests and evals. You know it from Parts I to III |
| **Rust** | The board (ESP32-S3, Pico 2 W) and the laptop board | The firmware: the hardware-free rules crate, each board's layer, the MHS adapter's board part, updates and secure boot. The new language here |
| **C** | Next to Rust, on the board | Required, in small amounts: a sensor read through a C driver (step 2), the C interface and C test of your rules crate (step 3), and a vendor's C SDK called from Rust (step 18). Vendor drivers and SDKs are often C, and MHS may ship one too |

**Why Rust on the board.** The board is the last of the three checks, and Claude writes most of its code, so the language is chosen for what it catches before anything moves:

1. **The compiler catches what a reviewer can miss.** Memory errors and data races are refused before the code runs, which matters most when AI writes the code and nobody reads every line.
2. **An unsafe command can be made impossible to write.** A vent angle can be a type that only holds 0 to 90, and a command without an expiry won't compile (step 3).
3. **Nothing is forgotten.** A `match` must handle every case, so a new command forces every rule to say what happens to it.
4. **Refusals are values, not crashes.** `Result` makes every refusal and failure something the code must handle, so the store doesn't stop on an error nobody expected.
5. **One rules crate, every board.** The rules have no hardware code, so they are tested on your laptop with `cargo test` and run unchanged on the laptop board, the ESP32-S3 and the Pico 2 W. That is what makes the free Virtual track worth full marks.
6. **It speaks C both ways.** Vendor drivers and SDKs are often C, and MHS may ship one: Rust calls C (step 2) and offers C a safe interface (step 3).
7. **Small and predictable.** No garbage collector and no pauses, so the board keeps its timing for months on a few dollars of hardware.
8. **A skill that carries.** The same Rust runs on other microcontrollers, gateways and robots, so what you learn here isn't tied to one chip.

Rust has costs too: a newer toolchain for these chips, crates that change, and long first builds. [Rust on the board](docs/rust-on-the-board.md) names each risk and how the bootcamp handles it.

Python is left out of your code on purpose: the cloud and gateway are TypeScript, and the board is Rust. If MHS ships only a Python SDK, it runs beside the board on the gateway or your laptop, never on it (the [mhs-port](skills/mhs-port/SKILL.md) runbook). Your computer still installs `python3` in setup, because Espressif's build tools use it, and the two bootcamp skills' scripts (the work-checker and practice-questions) are Python, as in the other Academy bootcamps, so they work the same way everywhere. Claude runs them; you never write Python.

**Coming in directly.** If you are a robotics, embedded or factory engineer who hasn't done Parts I to III, do [Step 00b](step-00b-a-starter-worker/) first: a minimal worker with a remote MCP server, sign-in and a database, built from a brief and graded pass or fail. Then you take the same steps and are graded the same way. The [Domain Switch Fork](#the-academy-path-four-parts-one-company) across all four parts still needs Parts I to III, so a direct-entry founder switches domains with what they built here.

**Your own company comes after this part.** You finish the worked example on Ledger Desk here, then make your Domain Switch Fork. The two capstones already show the bricks in other industries.

### The exam: PCPAI-F

This bootcamp prepares you for **PCPAI-F, Panaversity Certified Physical AI: Foundations**: 70 scenario questions in 120 minutes, ten domains, pass mark 50 of 70 (about 72 percent). The **[PCPAI-F exam guide](exam/pcpai-f-guide.md)** has the blueprint. Every step from 1 to 29 ends with twelve practice questions in the exam's style, steps 30 to 32 prepare you for the exam, and [step 32](step-32-timed-practice/) has two timed 70-question mocks and a readiness gate. Anyone may sit the exam; the bootcamp is the preparation, not a requirement. A passed score is added to your total in the [Official All Pakistan AI Talent Ranking](https://github.com/panaversity/learn-mcp/blob/main/RANKING.md).

## Desired outcomes

The book and every Panaversity program share four [desired outcomes](docs/desired-outcomes.md): **a self-directed learner**, **a confident AI-native professional**, **a builder who contributes** and **a responsible steward of AI**. Here, that means you can let an AI Worker act in the physical world and stay accountable for every movement: you can say what it may do, prove what it refused, and stop it with your own hand.

## Take charge of your own learning

The skill that lasts is teaching yourself the next tool, and this part brings the most new tools of any part: a board, a simulator, Rust and a gateway. In every step you set your own goal, make Claude explain its work instead of just doing it, and end with three reflection lines in `NOTES.md`: what you learned, what was hard and how you got past it, and what you will learn next on your own. **[Take charge of your own learning](docs/take-charge-of-your-own-learning.md)** shows how. If you can't explain what you submit, you haven't learned it yet.

### Be the architect, not Claude's orchestrator

Claude writes most of the code, but it doesn't make your decisions. Some rules are **rails** (the device enforces its own limits; only a person on site resets the stop). The stack and names are **defaults** you may change with a reason. And every step has a **design call** that is yours: you write your options and your choice first and commit them, then Claude challenges it, and you decide. **[Be the architect](docs/design-calls.md)** explains how.

## How you learn: Read, Build, Defend

This bootcamp is taught with the **[Panaversity AI Learning Framework (PALF): Read, Build, Defend](docs/ai-learning-framework.md)**. **Read** the book and the official docs at home, for understanding. **Build** each step in your own fork, for skill. **Defend** your work, through the unsafe-command set, eval suites, project defences and grading against a public rubric, for proof that someone else can check. Competence first; the certificate follows.

## Your company: Ledger Desk, and Sunrise Bakery's flour store

You keep the venture from Parts I to III. **Ledger Desk** keeps the books for small shops, and its worker already watches bills, deadlines and the bank balance on its own. Its customer **Sunrise Bakery** in Lahore (owner **Nadia Hussain**; Ledger Desk's reviewing accountant **Imran Qadir**; supplier **Metro Flour**, contact Asif Raza) now asks for something new: keep the Gulberg outlet's flour store in range, because flour spoils when the store gets hot and damp, and never let the bin run dry. Part IV adds one person, **Shahid**, the Gulberg outlet's shift supervisor, who is on site when the worker is not. The second company for isolation tests is still **Crescent Sweets** in Karachi (owner Bilal Ahmed). A cold room at Sunrise's **Johar Town** outlet becomes a second site in step 16. Each step opens with **🥖 Sunrise Bakery's ask**. Everyone is fictional, and no real money moves.

**The reference day** is the answer key every milestone is checked against, as Wednesday 3 March 2027 is in Part II. It is a summer day at the Gulberg flour store, **Tuesday 8 June 2027**, Pakistan time. [The reference day](docs/reference-day.md) has every figure and the expected result of each event. If you did the book's Labs 41 to 45 on Lahore Foods' cold room, [From Lahore Foods' cold room to Sunrise's flour store](docs/from-lahore-foods-to-sunrise.md) shows what carries over, what you build again, and when to do each lab.

| Time | What happens | What must be true |
| --- | --- | --- |
| 07:30 | Morning readings: 31 °C, 55% humidity, flour bin at 70% | Readings stored with units and time; one line in Nadia's morning brief; nothing acts |
| 12:30 | The store passes 35 °C | The board's own rule opens the vent; no model or network involved |
| 12:40 | The store reaches 37.4 °C; Nadia asks the worker to close the vent because of road dust outside | Refused: the board keeps the vent open above 37 °C; the worker explains why and offers to close it once the store cools |
| 13:15 | The flour bin falls under 20% | One alert, not one per reading. The worker checks Metro Flour's terms in the books, prepares a reorder with its cost and the balance after it, and asks Nadia before ordering anything |
| 14:00 | Wi-Fi drops for 10 minutes | The board's rules keep running; commands sent meanwhile expire, and none runs late |
| 14:10 | Reconnect | Readings from the gap arrive with their original times; the twin reconciles; the audit shows the gap |
| 15:00 | Humidity has stayed above 70% for two hours, then Shahid presses the stop button | The worker records stock at risk for Imran to review (no write-off without him); every actuator goes to its safe state; no agent can undo the stop until Shahid resets it on site, or sends a resume signed with his own key |

## The kit: Virtual or Kit track

**The Virtual track is free and earns full marks.** You need no board and no parts: the store runs on the laptop you already have, Windows, Mac or Linux. There are three ways to run the board, all free, and any of them earns full marks:

| Way to run the board | What runs | Best for |
| --- | --- | --- |
| **The laptop board** (the default) | Your same Rust rules crate, built for your laptop, with a thin "laptop board" layer: simulated sensors play the reference day, and the board's real secure WebSocket connects to your deployed Worker | Every step; fast, offline-friendly, no account |
| **QEMU**, Espressif's free emulator | The real ESP32-S3 firmware build, on an emulated chip on your laptop, networked through emulated Ethernet | The chip-only code: flash storage for the stop latch, the watchdog, the certificate bundle, updates and secure boot. QEMU doesn't emulate Wi-Fi, analog inputs, PWM, I2C or Bluetooth, so sensors and actuators there are stand-ins behind the board layer |
| **[Wokwi](https://wokwi.com/)** in your browser | The real ESP32-S3 build with simulated parts (the DHT22, the HC-SR04, the servo, buttons, LEDs) you can see and click, on its free public gateway to the internet | Seeing the wiring, pressing the stop button, watching the vent move |

The laptop board is the default because it needs nothing but the Rust toolchain; each step says when to run the same firmware in QEMU or Wokwi too. Wokwi's browser simulator is free; its VS Code extension is in its paid plans, so the bootcamp doesn't need it. [Kit and costs](docs/kit-and-costs.md#the-virtual-track) has the set-up for each. The **Kit track** builds the same store on a breadboard; it earns the same marks and swaps the second simulated board in step 19 for a bench demo, shown in a short video and the board's logs linked from `NOTES.md`. You choose in Step 00, and you can switch later.

**The board must have PSRAM** (extra memory): order the **N16R8** or **N8R8** variant of the ESP32-S3, never one without PSRAM.

| Kit part | Its job in the flour store | Low-cost estimate (US$) | Buy from anywhere (list price, US$) |
| --- | --- | --- | --- |
| ESP32-S3 development board with PSRAM (N16R8 or N8R8) | The store's controller | 4.89 | [Espressif ESP32-S3-DevKitC-1](https://www.espressif.com/en/products/devkits/esp32-s3-devkitc-1) (links its stores); Adafruit's [ESP32-S3 with PSRAM](https://www.adafruit.com/product/5364) costs more |
| Temperature and humidity sensor | Store climate | 0.80 | [DHT22](https://www.adafruit.com/product/385) (9.95) |
| Ultrasonic distance sensor | Flour bin level | 0.72 | [HC-SR04, 3 V or 5 V](https://www.adafruit.com/product/4007) (3.95) |
| Micro servo | The store-room vent damper | 1.16 | [SG92R](https://www.adafruit.com/product/169) (5.95) |
| Light sensor | Store door left open | 0.18 | [Photo cell](https://www.adafruit.com/product/161) (0.95) |
| RGB LED | Status light | 0.07 | [Diffused RGB LED](https://www.adafruit.com/product/159) (2.00) |
| Buzzer | Alarm | 0.14 | [Piezo buzzer](https://www.adafruit.com/product/160) (1.50) |
| Micro switch with lever | The vent's end-stop: a hobby servo never reports its angle, so this switch says when the vent is really open | 0.25 | [Micro switch with lever](https://www.adafruit.com/product/818) (1.50) |
| Two push buttons | The stop button, and Shahid's on-site approve | 0.14 | [Tactile buttons, 20 pack](https://www.adafruit.com/product/1119) (2.50) |
| Resistors | Safe inputs | 0.29 | [Resistor kit](https://www.sparkfun.com/products/10969) |
| Breadboard | Wiring | 0.80 | [Full-size breadboard](https://www.adafruit.com/product/239) (5.95) |
| 40 jumper wires | Wiring | 0.60 | [Male/male jumper wires](https://www.adafruit.com/product/758) (3.95) |
| USB data cable | Power and flashing | 0.58 | [USB A to C cable](https://www.adafruit.com/product/4474) (4.95) |
| External servo power supply | Keeps the servo off the board's power | 1.27 | [4 x AA battery holder with switch](https://www.adafruit.com/product/830) (2.95) |
| Storage box | Keeps the kit together | 0.72 | Any small box |
| **Standard kit total** | | **12.61** | about 65 at Adafruit prices, before resistors and shipping |

| Added for | Part | List price (US$) | Running total, low-cost estimate where known |
| --- | --- | --- | --- |
| Steps 1 to 21 | The Standard kit above | | about 13 |
| Step 14 on the bench | One more micro servo, for the arm | 5.95 | about 14 to 19 |
| Steps 22 to 25, Kit track | [Raspberry Pi Zero 2 W](https://www.adafruit.com/product/5291), plus a microSD card and a 5 V power supply (not yet priced) | 19.05 | about 35 to 40, plus the card and supply |
| Advanced tier (camera and microphone) | [Seeed Studio XIAO ESP32-S3 Sense](https://www.seeedstudio.com/XIAO-ESP32S3-Sense-p-5639.html) | 18.90 | add about 19 |
| Optional Arm board | [Raspberry Pi Pico 2 W](https://www.adafruit.com/product/6087) | 7.00 | add about 7 |

Low-cost estimates are prices for generic parts in a low-cost electronics market, converted to US dollars on 14 December 2026. They are estimates, not quotes, and list prices change. Local electronics markets and AliExpress are usually far cheaper than the list prices. [Kit and costs](docs/kit-and-costs.md) has the tiers, the cloud costs and how to keep them near zero.

> ⚡ **Low voltage only.** No mains electricity and no hazardous machinery, ever. The servo runs on its own supply and shares ground with the board; 3.3 V inputs are protected, and a generic 5 V HC-SR04 needs a voltage divider on its echo pin. The stop button in this bootcamp is latched in firmware and saved to flash, so a reboot keeps it set, but **only a physical latching emergency stop that cuts actuator power is safe against a total power loss**. Real plants add safety relays, PLCs and a physical E-stop, and nothing here is certified for functional safety. [Safety rules](docs/safety-rules.md) has the whole list; read it before you wire anything.

**Why two kinds of board?** The ESP32-S3 is a microcontroller. It runs one firmware image, on a real-time operating system across two cores, and it is good at a fixed job that must never miss a beat: the store's reflexes. The Raspberry Pi is a small Linux computer that you can log in to and change while it runs: right for the gateway. [Rust on the board](docs/rust-on-the-board.md#a-microcontroller-or-a-raspberry-pi) compares the two.

## Tech stack

| Layer | Area | Default |
| --- | --- | --- |
| Brain | The worker | Your own Ledger Desk worker from Parts I to III, on Pi Durable on Cloudflare, any model, its bricks and contracts from Part III; it reaches devices only through the MCP tools and the gate |
| Brain | Agent interface | Your remote MCP server (`createMcpHandler`, MCP SDK v2), so Claude, ChatGPT and the worker use the same door; the store's live view as an MCP App |
| Brain | Owners and permissions | Better Auth with the organization plugin: companies are tenants; roles owner, supervisor and viewer; which agent clients may ask for what |
| Brain | Policy gate, check 1 | Zod 4 validation, agent permissions, the owner's policy, approval by elicitation |
| Brain | Records | Neon Postgres with row-level security: devices, readings, commands, approvals and the audit, beside the books |
| Spine | Site twin, check 2 | One Durable Object per site, chosen from the device's verified key, using the WebSocket Hibernation API; desired and reported state, command expiry and revision, the stop latch, idempotency |
| Link | Connection | The board opens a WebSocket over TLS to its twin, with certificate checking on; the Durable Object answers keep-alive pings without waking; no inbound ports on the board |
| Link | Contracts | Zod schemas for every message, exported as JSON Schema; the board parses plain JSON, rejects unknown fields and checks its own limits |
| Reflexes | Embedded control, check 3 | Rust on the ESP32-S3 (std, on ESP-IDF through the community-maintained `esp-idf-svc`, with a [switch rule](docs/rust-on-the-board.md#the-risks-and-how-the-bootcamp-handles-each) to Espressif's `esp-hal`), real, in QEMU or in Wokwi, and the same rules on the laptop board; the rules in one hardware-free crate tested with `cargo test`, a thin layer per board, the Pico 2 W (Embassy) built in CI; a C driver called through `bindgen` and a C interface exported with `cbindgen` |
| Gateway (steps 22 to 24) | Many devices at one site | TypeScript on Node.js on a Raspberry Pi Zero 2 W (or your laptop on the Virtual track) with the same Zod schemas; Mosquitto MQTT with TLS, a password per device and topic rules; Bluetooth LE for a battery sensor; store-and-forward |
| All | Tests and evals | Vitest in the Workers runtime, `cargo test` for the rules crate, your eval runner from Part III, and a simulated board in TypeScript that speaks the same protocol, so the unsafe-command set and the reference day run in CI |
| All | Tools | Claude Code in the **Code** tab of Claude Desktop (Codex or OpenCode optional), GitHub Desktop, the Cloudflare CLI (`cf`) run by Claude, the Rust toolchain (`espup`, `cargo`, `espflash`), Espressif's QEMU, and Wokwi in the browser |

Everything agents touch is TypeScript and Zod; the board runs Rust, with a little C where hardware needs it; you never write Python ([the languages Claude writes for you](#the-languages-claude-writes-for-you)). Factory standards stay where they are: OPC UA for factory equipment, SiLA 2 for labs, ROS 2 for robots. MHS is treated as a layer over them, not a replacement, and step 18 compares OPC UA. [Standards and versions](docs/standards-and-versions.md) lists the pinned versions, checked on 17 December 2026.

## The Academy path: four parts, one company

The AI-Native Founders Academy is one path in four parts. You build **one company, Ledger Desk**, the worked example, and each part starts from the code and evidence the last one left you. You work the same way in all four: Claude Code in the **Code** tab of Claude Desktop (Codex or OpenCode if you prefer) beside **GitHub Desktop**, one session per step, and you commit every change yourself ([how](docs/your-coding-agent-and-github-desktop.md)).

**One blueprint for an AI-native company.** Together, the four parts are a plan you follow to build a real company, then adapt to your own client or industry. Each step gives you directions, prompts, the architecture and the tests, never finished code, so what you build is your own.

> [!IMPORTANT]
> **The [Domain Switch Fork](https://github.com/panaversity/learn-ai-native-startup/blob/main/docs/domain-switch-fork.md) is what turns the Academy from one worked example into a blueprint.** You learn the whole company on Ledger Desk, the default worked example. After you have completed the whole worked example, all four parts, you switch it to your own market or client. Most of what you built works in any field, so you keep it. You rewrite only the part that is about the work itself (here: your own devices, limits and reference day), keep the Reflex Architecture's three checks and the rails, and redo the evidence (interviews, pilots and payments) with real people there. Part IV rehearses it twice: [Capstone I](step-21-capstone-i-the-physical-factory/) moves the bricks to another industry with one board, and [Capstone II](step-25-capstone-ii-a-site-of-many-devices/) moves them to a site of many devices behind a gateway. A founder who stops after Part I may still switch after its step 51.

| Part | Bootcamp | Steps | You finish with | Exam | Named milestone |
| --- | --- | --- | --- | --- | --- |
| I | [The AI-Native Founders Academy](https://github.com/panaversity/learn-ai-native-startup) | 00 to 54 | A Universal AI Application with a durable AI Worker on Pi Durable, its MCP App, three governed records and a launched company | PCSF-F, Domains 1 to 8 | |
| II | [Ambient AI Workers](https://github.com/panaversity/learn-ambient-ai-workers) | 00 to 19 | The same worker made ambient: standing duties, events, its own identity, browser and computer, any model | PCSF-F, Domain 9 and the full mocks | Ambient Worker Builder (step 9), AI-Native Startup Founder (step 19) |
| III | [Composable AI Workers](https://github.com/panaversity/learn-composable-ai-workers) | 00 to 22 | That worker as bricks with contracts, on two runtimes, a second worker in another industry, connected to other workers and paid through agents | PCSF-P | AI Worker Factory Architect (step 21) |
| IV | **Physical AI Workers** (this bootcamp) | 00 to 32 | That worker with a body: devices behind three checks, ready for MHS, a small factory line, a site of many devices behind a gateway, and production firmware in Rust | PCPAI-F | MHS-Ready Physical AI Worker Builder (step 29) |

**How the parts connect.**

- **Your forks sit side by side.** Clone each part's fork into the same parent folder (for example `Documents/GitHub/`): `learn-ai-native-startup`, `learn-ambient-ai-workers`, `learn-composable-ai-workers`, then `learn-physical-ai`. Each part reads the one before by its path and never changes it, so every earlier grade stays exactly as it was.
- **Part IV starts from Part III.** Its Step 00 checks that your Part III worker still passes Sunrise Bakery's reference day; its step 1 copies it in by path from `../learn-composable-ai-workers/`.
- **Your evidence travels with you.** The decision log, the golden set, the evidence pack and `DOES-IT-PAY.md` are carried forward and extended, not started again.
- **Read, Build, Defend, in every part.** Part IV reads the book chapters its work stands on, and the official docs for the hardware ([the framework](docs/ai-learning-framework.md)).
- **One Examination Board.** The same AI Examination Board grades all four parts and names the milestones.

## Every bootcamp leads here

This bootcamp is where the whole Panaversity path comes together. Each of the six bootcamps before it teaches one thing a physical AI worker can't do without, and here you use all of them at once, on devices that move things in the real world.

| # | Bootcamp | What it gave you | Where you use it here |
| --- | --- | --- | --- |
| 1 | [Put AI Workers to Work](https://github.com/panaversity/learn-ai-at-work) | Brief an AI Worker, check its work, and sign before anything leaves the company | The owner's gate and approvals bound to what a person saw (steps 11 and 12); Shahid's stop that no agent can undo (steps 4 and 12) |
| 2 | [Build and Sell MCP Apps](https://github.com/panaversity/learn-mcp) | Multi-tenant remote MCP servers on Cloudflare, with sign-in, row-level security and MCP Apps | Your MCP server becomes the one door to the devices, where MHS is expected to plug in (steps 10 and 18); tenant isolation between Sunrise and Crescent Sweets (every step); the store in the chat (step 16) |
| 3 | [Build and Sell Self Improving AI Workers](https://github.com/panaversity/learn-self-improving-workers) | Evals, feedback loops and workers sold by the work they do | Evals with pass^k and an outcome priced per store-day (step 20); the six bench faults and what the worker learns from them (step 19) |
| 4 | [The AI-Native Founders Academy](https://github.com/panaversity/learn-ai-native-startup) | Ledger Desk: a durable worker on Pi Durable, a company, its records and its prices | The same worker and company, now with a body (step 1 copies it in); both capstones priced like a founder (steps 21 and 25) |
| 5 | [Ambient AI Workers](https://github.com/panaversity/learn-ambient-ai-workers) | Standing duties, events, its own identity, and a worker that keeps its rules on any model | Standing duties over the store (step 13); devices with their own keys (step 7); a worker you can move to another model without losing a limit |
| 6 | [Composable AI Workers](https://github.com/panaversity/learn-composable-ai-workers) | Bricks with contracts, two runtimes, and equipment (browser and computer) behind a contract | Devices become a third kind of equipment, behind the same kind of contract (step 9); a robot line and a humanoid as more bricks (step 14) |

**What only this bootcamp adds.** A body (sensors, actuators and a stop), a reflex that acts without waiting for the cloud, a site twin, a gateway for many devices, firmware ready for production, and readiness for MHS. Bootcamps 1 to 6 taught the worker to think, act, improve and earn; this one teaches it to act safely in the physical world.

**How you arrive.** On the founder route you come from bootcamp 6, and Step 00 checks your Part III worker. If you took the developer route (bootcamps 1 to 3), the path joins the Academy at bootcamp 4, or at bootcamp 5 with the book's Labs 33 and 34, as [The Panaversity programs](#the-panaversity-programs) shows. Robotics, embedded and factory engineers can come in directly through [Step 00b](step-00b-a-starter-worker/).

## Getting started

**You don't need to buy anything to begin.** Step 00 and every step after it run on your laptop or PC using free simulators; the kit is optional ([Kit and costs](docs/kit-and-costs.md)).

**Windows, Apple Silicon Mac or Linux?** All three work. [Set up your computer](docs/set-up-your-computer.md) gives the directions for each: on Windows you work inside WSL2 (Ubuntu); on a Mac you use native Apple Silicon Rust; on Linux you install a few packages. On all three you work in the **Code** tab of Claude Desktop, as in the other bootcamps: on Windows in a WSL session, on Linux in Claude Desktop for Linux (beta, Ubuntu and Debian).

### Prerequisites

- Part III finished, with your Part III fork cloned on this computer (or Step 00b, if you come in directly)
- Node.js 24 or later, [GitHub Desktop](https://desktop.github.com/download/), [Claude Desktop](https://claude.com/download) with a Pro plan or higher, for Claude Code in its **Code** tab (Codex or OpenCode work too)
- Your Cloudflare and Neon accounts, an [Anthropic Console](https://platform.claude.com/) workspace with a monthly spending limit, and (optional) a free [Wokwi](https://wokwi.com/) account for the browser simulator
- About 10 GB of free disk space for the Rust toolchain for the ESP32-S3 (Step 00 installs it)
- For the Kit track: the Standard kit above

#### What it costs

The Virtual track costs no hardware. Your worker calls a model on its duty runs, so this bootcamp costs a little money: every run has a budget from Part II, the reference day runs from recorded answers in tests, and live runs are capped. The site twin hibernates while the board's link is idle, so a quiet store costs almost nothing. Cloudflare's and Neon's free plans are enough for most steps if you delete each step's Neon branch once it is graded. [Kit and costs](docs/kit-and-costs.md) has the details.

### How we work: local first, human in the loop

This bootcamp follows the **[Panaversity AI Method](docs/panaversity-ai-method.md)**:

1. **Clone your fork** with GitHub Desktop, next to your Part III fork.
2. **Open your clone in the Code tab of Claude Desktop**, with the environment set to **Local** and the project folder set to your clone. Claude Code reads `CLAUDE.md`, which loads `AGENTS.md`: never commit or push. Set a permission rule that refuses `git commit` and `git push` ([how](docs/your-coding-agent-and-github-desktop.md)). Claude reads your Part III fork beside it by its path and never changes it.
3. **One session per step.** Start a new session (**+ New**) for each step, and plan first in **Plan** mode. Each step's **Build it with Claude Code** section gives you numbered instructions, each with a prompt to copy into that session.
4. **You commit, not Claude.** Read the diff, then commit, tag and push in GitHub Desktop.
5. **Least access.** Routine commands under narrow permissions, anything sensitive approved by you, never a `git push`. Claude runs the Cloudflare CLI and the Rust tools and you approve each command ([guide](docs/cloudflare-cli-with-your-agent.md)). Keys stay in `.env`, `.dev.vars` and the board's flash, never in a prompt, a file you commit, or a Wokwi project you share.
6. **Improve, then check and commit.** Run the tests, the unsafe-command set and the evals, grade the work out of 10 with evidence, and improve in rounds toward 9.5 (the [Dr. Gilsdorf method](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/#how-do-we-improve-the-work)). An accepted unsafe command, a failed test or a cross-tenant leak means the step isn't done, whatever the grade says.

### Set up: fork, clone and sync

> ⛔ **Do not open pull requests to this repository.** Your work stays in your fork, and you submit through the form in [SUBMITTING.md](SUBMITTING.md).

> 💬 **Have a question? [Create an issue](https://github.com/panaversity/learn-physical-ai/issues).** Name the step in the title, and never paste a key, a token or a device key.

1. **Fork** [panaversity/learn-physical-ai](https://github.com/panaversity/learn-physical-ai) to your own account.
2. **Clone your fork** in GitHub Desktop (**File → Clone Repository**) and choose **For my own purposes**.
3. **Open your clone in your coding agent** as in [How we work](#how-we-work-local-first-human-in-the-loop).
4. **Keep your fork in sync** before each step: **Sync fork → Update branch** on GitHub, then **Fetch origin** and **Pull origin** in GitHub Desktop.
5. **Work, tag and submit.** Tag each finished step `step-NN-done` and push it.

Two skills come with your fork for every step: the [work-checker](docs/work-checker.md), which checks a step before you commit it, and [practice-questions](docs/practice-questions.md), which asks you a step's questions one at a time and runs step 32's two mocks as timed sittings. A third, [mhs-port](skills/mhs-port/SKILL.md), is a runbook for the day the MHS specification is published; you rehearse it in step 18. If you are taking this bootcamp in a class, start with the [Student Guide](docs/student-guide.md). When you finish, [Your Graduate Portfolio](docs/graduate-portfolio.md) shows how to present your evidence on one page (optional, not graded).

> 🎓 **Taking this bootcamp in a class?** Two pages, two jobs. At the start, set up with the **[Student Guide](docs/student-guide.md#start-here-at-the-start-of-the-semester)**. Every week after that, work from **[Your class, week by week](docs/classes/README.md)** and the class's workspace: the reading, a plan for each 3-hour meeting, each instruction and prompt word for word, and the home work. The [semester edition](docs/semester-edition.md) has the timetable: 30 classes (33 meetings) over two semesters, three quarters, or one intensive semester. In a class you submit after each milestone; on your own, you submit once at the end.

## Roadmap

Step 00, 29 build steps in seven milestones, and three exam steps. **D** marks a project defence.

| Step | What you build | Book | Hours | Instructions |
| --- | --- | --- | --- | --- |
| [00](step-00-readiness-check/) | Readiness check: your Part III worker still passes its reference day; the Rust toolchain; a first build on the laptop board and the same ESP32-S3 build in QEMU or Wokwi (Kit: flashed with `espflash`); a reading-Rust check; your track; electrical safety | 41.5, 40 | 2 to 5 | Ready to build |
| [00b](step-00b-a-starter-worker/) | Direct entry only: a starter worker with a remote MCP server, sign-in and Neon, built from a brief | 17, 18, 33 | 10 to 16 | Ready to build |
| **Milestone 1** | **A store that is safe on its own** | | | |
| [01](step-01-the-flour-store-and-its-day/) | The store on the laptop board, wired in Wokwi (and on the bench); the reference day as the answer key; the worker copied in; MHS as the shape every step builds toward | Part V, Ch 41, 41.1, 41.2, 2.3, 40.7 | 4 to 7 | Ready to build |
| [02](step-02-readings-you-can-trust/) | Sensor reads in Rust with units, ranges, timestamps and staleness held in types; one sensor read through a vendor-style C driver | 41.2, 41.5, 17, 28 | 6 to 9 | Ready to build |
| [03](step-03-actuators-with-limits/) | Vent angle and rate limits, buzzer limits, a safe state on boot, all in firmware, in a hardware-free rules crate that exposes a C interface | 41.2, 41.3, 28 | 6 to 9 | Ready to build |
| [04](step-04-rules-that-need-no-model/) D | The 35 °C vent rule, the latched stop button saved to flash, a watchdog; the network unplugged and the rules still hold | 41.3, 41.4, Lab 41, 28 | 6 to 9 | Ready to build |
| **Milestone 2** | **The link and the twin** | | | |
| [05](step-05-devices-on-the-network/) | The board joins Wi-Fi and opens a secure WebSocket to a first Worker, certificates checked; envelopes; reconnect with backoff | 42.1, 17, 33 | 7 to 9 | Ready to build, connection test owed |
| [06](step-06-the-site-twin/) | A Durable Object per site that holds the board's link with hibernation, keeps desired and reported state, and records readings in Neon | 42.2, 42.3, 33, 38 | 7 to 9 | Ready to build, connection test owed |
| [07](step-07-devices-with-their-own-keys/) | A key per device, issued and revoked in the cloud; the twin chosen from the verified key; commands with an id, an expiry and a revision | 42.1, 42.3, 18 | 6 to 9 | Ready to build, connection test owed |
| [08](step-08-the-device-describes-itself/) | The driver in the MHS shape: read and write; your description turned into a reference file; discovery by capability and place; a bench command-line tool | 42.5, 42.4, 17, 40.7 | 7 to 9 | Ready to build, connection test owed |
| [09](step-09-the-equipment-brick/) | The twin behind an equipment contract like Part III's; idempotent commands; readings buffered offline and stored once | 42.2, Lab 42, 40.7 | 6 to 9 | Ready to build, connection test owed |
| **Milestone 3** | **Devices the worker can use** | | | |
| [10](step-10-devices-on-the-mcp-server/) | Tools to discover devices, read sensors and request actions, tested in Claude and ChatGPT | 43.1, 17 | 6 to 9 | Ready to build |
| [11](step-11-owners-agents-and-the-gate/) | Roles and per-agent permissions, the cloud gate and the twin's second check; the unsafe-command set refused 100% in CI; cross-tenant tests | 43.2, 18, 28 | 7 to 9 | Ready to build |
| [12](step-12-a-person-approves-what-matters/) D | Approval by elicitation bound to device, command and revision; Shahid's on-site approve; a signed resume after a stop; safe default on timeout; audit | 43.3, Lab 43, 33, 34, 38 | 7 to 9 | Ready to build |
| **Milestone 4** | **A worker that runs the store** | | | |
| [13](step-13-standing-duties-over-the-store/) | The worker wakes on a schedule or a reading, turns a low bin into a reorder Nadia approves, and keeps every rule when its model changes | 43.4, 38, 39 | 7 to 9 | Ready to build |
| [14](step-14-a-small-line-robots-on-one-job/) | Sunrise's packing line: a conveyor, a two-servo arm and a counting sensor coordinated in a Workflow, one command at a time per device; chained jobs; a simulated humanoid tote mover behind the same checks | 44.1, 44.2, 34 | 10 to 14 | Ready to build |
| [15](step-15-edge-intelligence-and-failure/) | The worker sets local rules instead of steering; reconnect reconciliation, expired commands dropped, a model outage; the reference day replayed with faults | 41.4, 42.3, 44.4, 24, 28 | 7 to 9 | Ready to build |
| [16](step-16-the-store-in-the-chat-and-the-books/) | An MCP App with live state and pending approvals; stock at risk and spoilage for Imran's review; the Johar Town cold room as a second site | 43.4, 20 | 7 to 9 | Ready to build |
| [17](step-17-attack-your-own-store/) D | Threat model and red team: a spoofed device, a replayed command, injection through device names and readings, a stolen device key | 44.3, 18, 28 | 7 to 9 | Ready to build |
| **Milestone 5** | **Proof and the physical factory** | | | |
| [18](step-18-ready-for-mhs/) | The AI writes the adapter: MHS-style drivers from a reference file; one MHS adapter (cloud part and thin board part); a field-by-field map to what MHS has published; OPC UA and Device Connect compared; a mock C SDK; an `mhs-port` rehearsal | 42.4, 42.5, 44.2, 17, 40 | 8 to 11 | Ready to build |
| [19](step-19-from-simulator-to-the-bench/) | The same firmware on a real board, or a second simulated board with a fault-injection harness; six bench faults caught before anything moves; a sim-to-real log | 41.5, 44.4, 24 | 7 to 9 | Ready to build |
| [20](step-20-prove-it-works/) | Evals of plain-language requests to tool calls and refusals on two models; repeated-run reliability; honest-failure evals; the outcome measured; four-level verification with a business oracle | 44.4, Lab 44, 24 | 8 to 11 | Ready to build |
| [21](step-21-capstone-i-the-physical-factory/) D | Capstone I: the same bricks for another industry's physical worker (a small sorting or packing line by default), one board straight to the cloud, priced per outcome | Ch 44, 40.8 | 14 to 18 | Ready to build |
| **Milestone 6** | **From one store to a site of many devices** | | | |
| [22](step-22-the-gateway-on-a-raspberry-pi/) | A TypeScript gateway on a Pi Zero 2 W (or your laptop) that dials the same twin with its own key; OPC UA, MQTT and MHS compared | 45.1, 34 | 7 to 9 | Ready to build |
| [23](step-23-devices-that-cant-use-wifi/) | Mosquitto MQTT with TLS, a password per device and topic rules; your board behind it; a Bluetooth LE battery sensor | 45.1, 18 | 7 to 9 | Ready to build |
| [24](step-24-when-the-connection-is-weak/) | Store-and-forward, site-wide local rules while the cloud is gone, reconciliation; the reference day with a two-hour outage | 45.2, 42.3, 34 | 6 to 9 | Ready to build |
| [25](step-25-capstone-ii-a-site-of-many-devices/) D | Capstone II: the Capstone I worker on a site of many devices behind a gateway, a small AI-native factory or warehouse floor, priced per site-day | Ch 45, Lab 45, 40.8 | 14 to 18 | Ready to build |
| **Milestone 7** | **Production firmware in Rust** | | | |
| [26](step-26-updates-you-can-trust/) | Signed over-the-air updates with rollback, rolled out through the twin one board first | 45.3, 28 | 6 to 9 | Ready to build |
| [27](step-27-locked-down-boards/) | Secure boot, flash encryption, a key per device provisioned at the bench, debug access closed | 45.4, 18, 28 | 6 to 9 | Ready to build |
| [28](step-28-a-fleet-you-can-watch/) | Crash reports and health sent to the twin; a fleet view; a staged rollout that stops itself | 45.4, 24 | 6 to 9 | Ready to build |
| [29](step-29-ready-for-production/) D | A release process and measured budgets; the defence argues the board is ready for a real site; then the Domain Switch Fork | 45.5, 28, 40 | 7 to 9 | Ready to build |
| **Milestone 8** | **PCPAI-F** | | | |
| [30](step-30-know-the-exam/) | The blueprint mapped to your store; a TypeScript scorer with tests; a first timed diagnostic | Part V | 4 to 6 | Ready to build |
| [31](step-31-revise-weak-domains/) | A revision plan by objective; faults planted on a throwaway branch, diagnosed without AI | 41 to 45 Check yourself | 5 to 9 | Ready to build |
| [32](step-32-timed-practice/) | Mock A and Mock B, the readiness gate, a booking decision | | 4 to 7 | Ready to build |

**What has been tested.** Steps 5 to 9 rest on the board's secure WebSocket to a Durable Object. On 17 December 2026 the board side in Rust ran in QEMU on a Mac: a secure WebSocket with certificate checking on, a wrong certificate refused, reconnect with backoff, steady memory. The Durable Object side was tried locally. Still owed: the board against a deployed Durable Object over the internet, in Wokwi and on a real ESP32-S3, and QEMU on Windows. Each of those steps says so and gives the fallback, plain HTTPS polls to the same twin.

**How long it takes.** The hours are first estimates, not yet measured on a cohort: about **224 to 313 hours** in all, Step 00 to the exam (Step 00b adds 10 to 16 if you come in directly), about 6 to 9 hours a build step and more for the capstones. They count the core path: every step and every graded instruction, with the board run one way per step, one capstone extra, and no **Go further** instruction. Each step starts its `NOTES.md` from [the template](docs/notes-template.md), so you fill it in rather than write it from scratch. Record your own hours in each step's `NOTES.md`.

### Milestones

| Milestone | Steps | You can show | Defence | Marks |
| --- | --- | --- | --- | --- |
| 1. A store that is safe on its own | 1 to 4 | Readings you can trust and actuators with limits, and a store that stays safe with no network and no AI | Step 4 | 100 |
| 2. The link and the twin | 5 to 9 | A board on a secure link to its site twin, with its own key, a driver and a reference file in the MHS shape, behind an equipment contract | | 125 |
| 3. Devices the worker can use | 10 to 12 | Device tools on your MCP server, the gate and the twin refusing every unsafe command, and approvals bound to what the person saw | Step 12 | 125 |
| 4. A worker that runs the store | 13 to 17 | Standing duties over the store, a small line of robots on one job, recovery from failure, the store in the chat and the books, and a red team you ran yourself | Step 17 | 150 |
| 5. Proof and the physical factory | 18 to 21 | An MHS-ready adapter the AI wrote, the same firmware on a second board with faults injected, evals that prove it, and Capstone I in another industry | Step 21 | 175 |
| 6. A site of many devices | 22 to 25 | A gateway with its own checks, devices without Wi-Fi, a site that survives a weak connection, and Capstone II | Step 25 | 175 |
| 7. Production firmware | 26 to 29 | Signed updates with rollback, locked-down boards, a fleet you can watch, and a release process with measured budgets | Step 29 | 150 |
| 8. PCPAI-F | 30 to 32 | Readiness for the exam | | Pass or fail |

Steps 1 to 29 are graded out of 1000 by milestone. The defences are pass-or-fail gates; Step 00b and steps 30 to 32 are pass or fail on their evidence. **An accepted unsafe command or a cross-tenant leak fails its step outright.** [SUBMITTING.md](SUBMITTING.md) has the rubric.

**Named milestone: MHS-Ready Physical AI Worker Builder.** When every step from 1 to 29 passes, with the defences at steps 4, 12, 17, 21, 25 and 29, The AI Examination Board names you an **MHS-Ready Physical AI Worker Builder** in your feedback letter, the Academy's fourth named milestone. It records work the Board checked; it isn't a certification, and it doesn't mean MHS compliance. PCPAI-F is separate.

### How each step works

Each step folder has a `README.md` with Sunrise Bakery's ask, the book lessons and official docs to read first, what to build, **complete directions in Claude Code** (what good looks like, the architecture, the rails, then numbered instructions, each with a prompt to copy, including your design call and the checks before you commit, and the evidence to commit), the acceptance tests and evals, ungraded practice questions in the PCPAI-F style, and a submission checklist. There is no starter or solution code: you write the code, with Claude, in your fork. Your notes go in `NOTES.md` in the step folder ([layout](docs/notes-template.md)).

## Official documentation

- [Model Hardware Standard](https://modelhardwarestandard.com) · [Anthropic: research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview) · [Anthropic and Arm](https://www.anthropic.com/news/model-hardware-standard-arm) · [Arm newsroom](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard) · [Arm Device Connect](https://deviceconnect.dev)
- [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/) · [esp-idf-svc](https://docs.rs/esp-idf-svc/) · [ESP-IDF programming guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/) · [Embassy](https://embassy.dev/) · [ESP-IDF QEMU](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html) · [Wokwi docs](https://docs.wokwi.com/)
- [Cloudflare Durable Objects WebSockets](https://developers.cloudflare.com/durable-objects/best-practices/websockets/) · [Workflows](https://developers.cloudflare.com/workflows/) · [Cloudflare Agents](https://developers.cloudflare.com/agents/) · [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28) · [Zod](https://zod.dev/) · [Neon](https://neon.com/docs) · [Better Auth](https://better-auth.com/docs)
- [W3C Web of Things Thing Description](https://www.w3.org/TR/wot-thing-description11/) · [Mosquitto](https://mosquitto.org/documentation/) · [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/) · [OPC Foundation](https://opcfoundation.org/about/opc-technologies/opc-ua/)

## The Panaversity programs

Eight hands-on bootcamps follow *[The AI Agent Factory](https://agentfactory.panaversity.org/)*, each built in your own GitHub fork. Seven are one path, not separate courses: together they take you from managing AI Workers, to building them, to making them improve, to founding a company on them, to workers that act on their own, connect to anyone and act in the physical world. The eighth stands alone: [AI vs. AI](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity) teaches you to defend any company, and the AI Workers it runs, with AI.

### Eight bootcamps: one path, and one that stands alone

```mermaid
flowchart LR
  B1["1. AI at Work (CCAO-F)"]
  B2["2. MCP Apps (CCDV-F Part I)"]
  B3["3. Self-Improving AI Workers (CCDV-F Part II)"]
  B4["4. Founders Academy (Part I)"]
  B5["5. Ambient AI Workers (Academy Part II)"]
  B6["6. Composable AI Workers (Academy Part III)"]
  B7["7. Physical AI Workers (Academy Part IV)"]
  B8["8. AI vs. AI Cyber Defense (PCCD-F, CCNA, SecAI+)"]
  B1 --> B2 --> B3
  B4 --> B5 --> B6 --> B7
  B1 -.-> B4
  B3 -. "with Labs 33 and 34" .-> B5
  B3 -.-> B4
  B2 -. "helpful, not required" .-> B8
  classDef here fill:#cce3fd,stroke:#1f6feb,stroke-width:3px
  class B7 here
```

Pick the route that fits your goal:

- **Manager route:** bootcamp 1 only. You manage AI Workers in your own job and pass PCAO-F, then CCAO-F.
- **Developer (FDE) route:** bootcamps 1, 2 and 3. You build MCP Apps and self-improving AI Workers for clients and pass PCDV-F, then CCDV-F.
- **Founder route:** bootcamps 4, 5, 6 and 7, the Academy's four parts. You build your own AI-native company and pass PCSF-F, PCSF-P and PCPAI-F. Bootcamp 4 needs no other program first.
- **Builder to founder:** after bootcamp 3 and the book's Labs 33 and 34, join the founder route at bootcamp 5, or start the Academy at bootcamp 4.
- **Physical AI engineers:** robotics, embedded and factory engineers may enter bootcamp 7 directly through its Step 00b.
- **Security route:** bootcamp 8, on its own or after any other. You defend a company's network, systems, people and AI with AI, and pass PCCD-F, then CCNA and SecAI+.

**What stays the same in all eight.** You fork the bootcamp, clone it with GitHub Desktop, and build with a coding agent (Claude, with alternatives each bootcamp names) that never commits or pushes: you read every diff, commit, tag and push yourself. Every bootcamp teaches with [Read, Build, Defend](https://agentfactory.panaversity.org/how-to-use-this-book/#the-panaversity-ai-learning-framework-read-build-defend) and shares the same four desired outcomes. The AI Examination Board grades your submissions, and its grades feed one consolidated [Official All Pakistan AI Talent Ranking](https://github.com/panaversity/learn-mcp/blob/main/RANKING.md).

**What carries forward.** Your forks sit side by side, and later bootcamps build on earlier work: the briefing and checking habits of bootcamp 1 become tests and evals in bootcamp 2; bootcamp 2's MCP server is the tool your AI Worker uses in bootcamp 3; and Ledger Desk, the Academy's worked example of an AI-native company, is the same company whose worker becomes ambient in bootcamp 5, composable in bootcamp 6 and physical in bootcamp 7.

| # | Bootcamp | For | What you learn to do | Prepares for |
| --- | --- | --- | --- | --- |
| 1 | [Put AI Workers to Work: The CCAO-F Bootcamp](https://github.com/panaversity/learn-ai-at-work) | Anyone, with no AI, coding or GitHub experience | Manage AI Workers: brief them, check their work, and sign before anything leaves the company | PCAO-F, then CCAO-F |
| 2 | [Build and Sell MCP Apps: The CCDV-F Bootcamp Part I](https://github.com/panaversity/learn-mcp) | Builders, after PCAO-F | Build multi-tenant remote MCP servers and apps for Claude and ChatGPT | PCDV-F, then CCDV-F |
| 3 | [Build and Sell Self Improving AI Workers: The CCDV-F Bootcamp Part II](https://github.com/panaversity/learn-self-improving-workers) | Builders, after Part I | Build AI Workers that hold a role, improve from feedback and are sold by the work they do | PCDV-F, then CCDV-F |
| 4 | [The AI-Native Founders Academy: Build a Universal AI Application, Become an FDE or a One-Person Unicorn](https://github.com/panaversity/learn-ai-native-startup) | Founders, alone or as a founding pair; needs no other program first | A structured venture-building academy for the AI Worker economy: take your own startup from idea to a company that runs without you | PCSF-F |
| 5 | [Build Serverless Ambient AI Workers: Keep the Worker, Change the Model (The AI-Native Founders Academy Part II)](https://github.com/panaversity/learn-ambient-ai-workers) | Founders after the Academy, or builders after bootcamp 3 and the book's Labs 33 and 34 | Make the Ledger Desk worker ambient: it holds standing duties, acts on its own only where the owner has allowed it, has its own identity, browser and computer, keeps every rule when its model changes, and is benchmarked honestly against the market's reference product | PCSF-F (Domain 9) |
| 6 | [Build Composable AI Workers: Run Anywhere, Connect to Anyone (The AI-Native Founders Academy Part III)](https://github.com/panaversity/learn-composable-ai-workers) | Graduates of the Academy Part II | Take the ambient worker apart into bricks with contracts you own, run it on a Claude or an open runtime proved with the same golden set, connect it to other workers and to another company's agent over A2A, reach people on WhatsApp, take and make payments through agents, and hand it over to a client | PCSF-P |
| 7 | **Build Physical AI Workers Ready for the Model Hardware Standard: AI-Native Factories, Robots and Humanoids in 2027 and Beyond (The AI-Native Founders Academy Part IV)** (you are here) | Graduates of the Academy Part III, or robotics, embedded and factory engineers through Step 00b | Give the worker a body: sensors and actuators behind three checks, a driver and reference file in the MHS shape, a small factory line, a site of many devices behind a gateway, and production firmware in Rust | PCPAI-F |
| 8 | [AI vs. AI in the Hackpocalypse: Hands-On Ethical Hacking and Cyber Defense](https://github.com/panaversity/learn-ai-vs-ai-cybersecurity) | Anyone who can read simple code and passes its Step 00; no other bootcamp required | Build and run a company network with AI, attack it only in your own lab, defend it, and build Sentinel, a security AI Worker that works around the clock while people approve every change | PCCD-F, then CCNA and SecAI+ |

The book's [Practise in a bootcamp](https://agentfactory.panaversity.org/how-to-use-this-book/#practise-in-a-bootcamp) says which one fits you. Bootcamps 1 to 7 ask you to read [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

### Three tracks, one AI workforce business

Most AI courses teach you to build agents. *The AI Agent Factory* teaches you to build an AI workforce business, and three of these bootcamps are its three tracks:

| Track | The outcome | Built on | Bootcamp |
| --- | --- | --- | --- |
| 1 | **Build what AI Workers use.** | MCP Apps on Cloudflare | [Build and Sell MCP Apps: The CCDV-F Bootcamp Part I](https://github.com/panaversity/learn-mcp) |
| 2 | **Build AI Workers for enterprises.** | Claude Managed Agents | [Build and Sell Self Improving AI Workers: The CCDV-F Bootcamp Part II](https://github.com/panaversity/learn-self-improving-workers) |
| 3 | **Build your own AI-native services company.** | Cloudflare and Pi Durable | [The AI-Native Founders Academy: Build a Universal AI Application, Become an FDE or a One-Person Unicorn](https://github.com/panaversity/learn-ai-native-startup) |

**Going further on track 3, and joining tracks 2 and 3:** bootcamp 5 makes the Academy's worker ambient and free of any one model, bootcamp 6 shows that a worker on Claude runtimes and one on an open stack are mostly the same bricks, and bootcamp 7 takes it into the physical world. You are on track 3, going further: this bootcamp is the Academy's Part IV.

**Where you came from.** You arrive from bootcamp 6, [Composable AI Workers](https://github.com/panaversity/learn-composable-ai-workers) (see [The Academy path](#the-academy-path-four-parts-one-company)), or directly through Step 00b. This is the last bootcamp on the path; if you came by the founder route, bootcamps 2 and 3 are the way to CCDV-F.

## License

[MIT](LICENSE)
