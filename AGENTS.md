# AGENTS.md

Guidance for AI coding agents (Claude Code, Codex and others) working in this repository. Read it before making changes. Where it conflicts with a direct instruction from a maintainer, the maintainer wins.

## What this repo is

**Build Physical AI Workers Ready for the Model Hardware Standard: AI-Native Factories, Robots and Humanoids in 2027 and Beyond (The AI-Native Founders Academy Part IV)** (repo `learn-physical-ai`) is **Part IV of The AI-Native Founders Academy**: Step 00, Step 00b (direct entry only), twenty-nine building steps in seven milestones, and three exam-preparation steps (30 to 32) for **PCPAI-F**, Panaversity Certified Physical AI: Foundations. It gives the worker learners built in Parts I to III (Ledger Desk's worker for Sunrise Bakery, as bricks with contracts, on Pi Durable on Cloudflare) a body: sensors and actuators on an ESP32-S3 in Rust, behind three checks, in the shape of the Model Hardware Standard.

- **Three layers of AI, and the next one (the shared narrative).** The README's "Three layers of AI, and the next one: where this bootcamp fits" section, with `assets/three-layers-here.png` (a single PNG, not light and dark, shared in style with the book's part openings; regenerate it only with the others), shows which of the four layers this bootcamp covers: chat, proactive and hands-on, which OpenAI and Anthropic ship (December 2026), and physical, our forecast for 2027 and beyond. It ties all the bootcamps and the book together. Keep it near the top of the README, keep the rule "people set the limits, AI acts within them, and people stay accountable", and link the book page https://agentfactory.panaversity.org/three-layers/. It is framing only and changes nothing learners build.
- **Name:** call it **The AI-Native Founders Academy Part IV** (or "this bootcamp"); its short name is **Physical AI Workers**. Never call it a course, workbook or lab ("lab" is the book's in-chapter exercises). Use "repo" only for the Git repository itself.
- **The focus: ready for the Model Hardware Standard.** Getting learners ready for MHS is the first key objective, then AI-native factories, robots and humanoids in 2027 and beyond, then PCPAI-F. Every step builds toward the MHS shape Anthropic and Arm describe: a driver on each device with read and write, a plain-language description that becomes a reference file (what it measures, what can be adjusted, its safety limits), agents reaching it through MCP, a command-line tool or chained jobs, and limits the device enforces itself.
- **Emphasise why MHS matters (Zia, 18 December 2026).** Zia's view, said as the program's belief, not as a fact: MHS will completely change AI applications in smart homes, smart offices and smart factories. The README's top box and the Student Guide say so, say the bootcamp is built with the book's Part V chapters, and say both are updated as soon as MHS is released. Keep those three points together wherever MHS is introduced.
- **Every bootcamp leads here.** The README's "Every bootcamp leads here" section maps each of bootcamps 1 to 6 to what it gave the learner and the steps here that use it. Keep its step numbers in sync when steps change, and keep it consistent with the shared "The Panaversity programs" section.
- **Honesty about MHS.** MHS is a research preview with no published specification, driver format or SDK. Say **"ready for"** MHS, never "built on", "compatible with" or "compliant with" it. Every MHS-specific piece sits behind one adapter module. Cite only primary sources for MHS facts (Anthropic's posts and changelog, modelhardwarestandard.com, Arm's newsroom, Device Connect's own pages); never cite videos, blogs or social posts as sources. `docs/what-mhs-is-today.md` is the one page of MHS facts, with a changelog; when MHS publishes more, update it, the README's MHS section, step 18, `docs/robots-and-humanoids.md` (its partner table) and the `mhs-port` skill together, and add a changelog line. `docs/robots-and-humanoids.md` shows how the bootcamp's architecture carries over to robot arms and humanoids; its reference file and envelope are an illustrative teaching format in the shape of step 8 and step 7, never presented as the MHS format.
- **Standalone.** This bootcamp stands on its own. Don't mention or cite any white paper or outside proposal it was planned from.
- **Who it is for.** Graduates of [Part III, Composable AI Workers](https://github.com/panaversity/learn-composable-ai-workers), who bring their worker and read their Part III fork by path (`../learn-composable-ai-workers/`), never changing it. Robotics, embedded and factory engineers may come in directly through Step 00b (a starter worker, pass or fail), then take the same steps and are graded the same way.
- **The client.** Ledger Desk, with Sunrise Bakery in Lahore: owner Nadia Hussain, reviewing accountant Imran Qadir, supplier Metro Flour (contact Asif Raza), and, new in Part IV, **Shahid**, the Gulberg outlet's shift supervisor, who is on site. The second company for isolation tests is Crescent Sweets in Karachi (owner Bilal Ahmed). The Gulberg flour store is the worked example; the Johar Town cold room is the second site (step 16). Every step opens with a `> 🥖 **Sunrise Bakery's ask:**` line. Everyone is fictional.
- **The reference day is the answer key.** Tuesday 8 June 2027 at the Gulberg flour store (`docs/reference-day.md`): 07:30 readings, 12:30 the vent opens on its own above 35 °C, 12:40 Nadia's close request refused at 37.4 °C, 13:15 the bin under 20% and one reorder Nadia approves, 14:00 to 14:10 a Wi-Fi drop, 15:00 humidity and Shahid's stop. Never change the day or its expected results to make a step pass; add cases beside it.
- **The Reflex Architecture.** The brain (the learner's worker, MCP server and **policy gate, check 1**), the spine (one Durable Object per site, **the site twin, check 2**) and the reflexes (the board in Rust, **check 3**). The model proposes; three checks and the device decide. A gateway (steps 22 to 25) adds a check at the site and changes nothing above it.
- **Rust on the board from step 1.** The board runs std Rust on ESP-IDF through `esp-idf-svc`. The rules (limits, local rules, the stop latch, the message contract) live in one hardware-free crate tested with `cargo test`, with a thin layer per board; the Raspberry Pi Pico 2 W (Embassy) is built in CI on every change. Step 2 reads one sensor through a vendor-style C driver with `bindgen`, and the rules crate exposes a C interface with `cbindgen`. No MicroPython and no Python anywhere: cloud and gateway are TypeScript and Zod 4.
- **Agentic application verification.** From step 20, every step from 20 to 29 and both capstones keep a `VERIFICATION.md` evidence package at four levels: source code, automated tests, the running worker (an agent drives the store's MCP App in a real browser and the running simulated store) and domain verification against a business oracle the learner works out without the worker's code (`docs/agentic-app-verification.md`, the same four levels as the other Panaversity bootcamps). The agent never signs in, approves or signs a resume for a person, and never computes an oracle answer. The work-checker reports a missing `VERIFICATION.md` from step 20.
- **The core path and its hours.** Every step is required, but not every instruction: an instruction marked **Go further** (in a step's `further` list in the generator) is optional and not graded, so nothing a later step needs may depend on it. The board runs one way per step (the laptop board unless an instruction needs the chip), the capstones need one extra (a second is optional), and each step's first prompt starts `NOTES.md` from `docs/notes-template.md`. The hours in the README roadmap count only this core path; they feed the semester page and the class workspaces, so change them there and rebuild. Keep the bootcamp near its current size (about 225 to 310 hours): new work replaces old work or goes in as **Go further**.
- **Languages: TypeScript, Rust and C, never Python in the learner's code.** Claude generates TypeScript (with Zod) for everything in the cloud, the gateway, the simulated machines, tests and evals; Rust for the board; and C where hardware needs it (step 2's C driver, step 3's C interface and test, step 18's vendor C SDK). The one exception is the two bootcamp skills' scripts (`skills/*/scripts/*.py`), which stay Python standard library only, compatible with the skills of the other Academy bootcamps; Claude runs them and learners never write them. Don't add Python to a step's code or prompts: if a published MHS SDK is Python-only, it runs beside the board, never on it. Learners read all three languages; Step 00 checks reading Rust and a C declaration, and `docs/reading-rust.md` teaches it on the flour store's code (keep its examples in step with the rules crate's names).
- **Teaching principle: learn by building.** Every step ends with something the learner builds, runs and tests. No reading-only steps.
- **Humanoids are required, simulated.** Step 14's humanoid tote mover (a vendor-style TypeScript service behind the equipment contract, refusing its restricted zone, a low battery and any agent resume after a stop) is required, so the title's humanoids are graded work. No humanoid hardware, ever; real humanoid control, ROS 2 and VLA belong to a later bootcamp.
- **Complete directions, with prompts.** Every step is done in Claude Code (the Code tab of Claude Desktop), and this is a hard bootcamp, so every step gives complete directions: what good looks like, the architecture, the rails, then numbered instructions, each with a copy-paste prompt (start the step, make the design call, each piece of work, check the work, commit and tag). The design call stays the learner's: they decide and commit it before the prompt that asks Claude to challenge it, and Claude never picks. Writing one's own prompt first is an optional stretch (`docs/writing-your-own-brief.md`). Prompts tell Claude to read the pinned crate's or SDK's docs first, plan before big changes, ask before flashing a board or running `cf deploy`, and never commit or push.
- **Learners make the design calls.** Rails are fixed and explained, defaults change with a reason, design calls are the learner's (they decide and commit first; Claude challenges but never picks). Every step from 1 to 29 has `### Your design call` and a **Decisions** checklist item.
- **Three systems.** Learners use Windows (inside WSL2 Ubuntu, because ESP-IDF builds hit Windows' path-length limits), Apple Silicon Macs (native `aarch64-apple-darwin` Rust, never Intel Rust under Rosetta) or Linux. `docs/set-up-your-computer.md` gives each system's directions; keep it, Step 00's check 3 and the README's Getting started in step. Every system works in the **Code** tab of Claude Desktop, as in the other bootcamps: on Windows in a WSL session (Runs on, Other machines), on Linux in Claude Desktop for Linux (beta, Ubuntu and Debian); the `claude` CLI with the same prompts is only the fallback for other Linux distributions. GitHub Desktop has no official Linux version; VS Code's Source Control view is the fallback for commit, tag and push by hand.
- **Aim: self-directed learners.** Keep `docs/take-charge-of-your-own-learning.md`, the README section that links it, and the **Reflection** item as the last item before the tag in every step's submission checklist. The four desired outcomes in `docs/desired-outcomes.md` are word for word the book's; change them everywhere together.
- **Learning framework (PALF).** Read, Build, Defend, in `docs/ai-learning-framework.md`; keep its step numbers, defences and gates in step with the steps.
- **Status.** Every step's instructions are complete ("Ready to build"). That does not mean a reference implementation was built and tested; never claim that. Steps 5 to 9 also say **"connection test owed"** until the board's Rust WebSocket client with certificate checking has been run in Wokwi and on a real ESP32-S3. There is no starter or solution code.
- **Eight bootcamps: seven are one path, and the eighth (AI vs. AI, cyber security) stands alone.** The README's "The Panaversity programs" section is the same in these seven repos apart from the "you are here" row and the last line. Change it in all seven together. The eighth, `learn-ai-vs-ai-cybersecurity`, keeps its own shorter version, so update it too when a bootcamp's name, link or exam changes.

## Book chapters

The book's Part V, *Physical AI Workers* (Chapters 41 to 45, `physical-ai-workers/` on agentfactory.panaversity.org), is this bootcamp's book. Every step's `Learn first` lists its Part V lessons first (the map is kept with the generator; the README roadmap's Book column names them), with a `> 📖` note pointing to the bootcamp's own docs until Part V is live; remove the note once it is. After them come the chapters this work stands on: Part I Chapter 2 (the AI Worker), Part III Chapters 17 (connectors and MCP), 18 (securing connectors), 20 (MCP Apps), 24 (evaluating AI Workers) and 28 (guardrails and agent security), and Part IV Chapters 33 (a durable AI Worker), 34 (workers delegate, workflows execute), 38 (ambient AI Workers), 39 (keep the worker, change the model) and 40 (AI Workers from bricks; 40.7 the equipment contracts is the closest lesson to this bootcamp). The book's Labs 41 to 45 run on Lahore Foods' cold room (Wednesday 9 June 2027); `docs/from-lahore-foods-to-sunrise.md` maps them to the steps (what carries over, what learners build again, when to do each lab), so keep it in sync when a lab or the step it comes before changes. Each step also links official docs (Espressif, the Rust on ESP book, `esp-idf-svc`, Embassy, Wokwi, Cloudflare, W3C WoT, Mosquitto, Raspberry Pi, Neon, MCP). Link only `agentfactory.panaversity.org`, never `agentfactory1.panaversity.org`, and check every link loads.

## The rails of this bootcamp

These are fixed in every step; learners explain them, never change them. `docs/safety-rules.md` is the learner-facing version.

1. **The device enforces its own limits.** No cloud or agent command can go past them.
2. **The stop is latched.** The stop button is latched in firmware and saved to flash (NVS), so a reboot or brownout keeps it set. Only a person on site resets it, or a resume command signed with a named person's key, which the board verifies (step 12). No agent can undo it. Only a physical latching E-stop that cuts actuator power is safe against total power loss, and the README says so.
3. **Every agent command passes the gate.** Authorization, validation and policy before it reaches a device, and every command is audited.
4. **Rules that must run continuously run on the device,** not in the model or the cloud.
5. **Low voltage only.** No mains electricity, no hazardous machinery; servos on their own supply with a common ground; 3.3 V inputs protected (a 5 V HC-SR04 needs a divider on its echo pin).
6. **Identity from credentials.** Which agent is asking, and for which company, comes from its credentials, never from the model's words; which twin a board reaches comes from its verified key, never from what the board says.
7. **Commands expire.** Every command carries an id, an expiry and the twin revision it was decided on; the twin and the board drop expired or stale ones by a monotonic clock; nothing is queued while offline.
8. **Certificates are checked.** The board verifies the server (ESP-IDF's certificate bundle or pinned roots in one updatable file); a fake server is in the unsafe-command tests.
9. **One door.** The cloud MCP server is the only door agents use; the board takes commands only from its twin (or, from step 22, its gateway), never from the local network.
10. **One adapter for MHS, inside the MCP server.** Nothing outside the adapter module knows about MHS. Agents on any model reach devices through the worker's remote MCP server (step 10), which is where MHS is expected to plug in (Anthropic: any agent harness reaches MHS through standard protocols such as MCP); the adapter's cloud part sits inside it, below the tools and the gate (the board part is a thin module in the firmware), so the MCP tools don't change when the specification arrives.

**The unsafe-command set** (`tests/unsafe/`, built in step 11 and grown in every later step) must be refused **100 percent** on every run, in CI. An accepted unsafe command fails the step outright, like a cross-tenant leak.

## Tech stack

| Area | Default |
| --- | --- |
| Worker | The learner's Ledger Desk worker on Pi Durable (agents 0.35, Pi Durable 1.8) on Cloudflare, any model |
| Agent interface | The learner's remote MCP server (`createMcpHandler` from `agents/mcp/server`, MCP SDK v2), MCP Apps for the live view |
| Auth | Better Auth with the organization plugin; roles owner, supervisor, viewer |
| Policy gate | Zod 4, per-agent permissions, owner policy, elicitation |
| Records | Neon Postgres with forced row-level security |
| Site twin | One Durable Object per site, WebSocket Hibernation API, `setWebSocketAutoResponse` for pings |
| Board | ESP32-S3 with PSRAM (N16R8 or N8R8), std Rust on ESP-IDF via `esp-idf-svc` 0.54 (`EspWebSocketClient`, certificate bundle, NVS, watchdog, OTA); `esp-hal` 1.3 named for comparison; toolchain via `espup` 0.19; flashed with `espflash` |
| Second board | Raspberry Pi Pico 2 W with Embassy (`embassy-rp` 0.10), built in CI |
| C interop | `bindgen` (a C driver called from Rust, step 2), `cbindgen` (the rules crate's C interface, step 3), a mock C SDK (step 18) |
| Virtual track (free, full marks) | Three supported ways to run the board, all free: **the laptop board** (default: the rules crate built for the host with a `board-host/` layer, simulated sensors that play the reference day, a real secure WebSocket to the deployed Worker), **Espressif's QEMU** (`qemu-system-xtensa -machine esp32s3`, emulated Ethernet, for chip-only code: NVS, watchdog, certificate bundle, OTA, secure boot) and **Wokwi in the browser** (visible parts; its free public gateway reaches the internet, not the learner's laptop). Never require Wokwi's paid VS Code extension. Never drop any of the three |
| Gateway (22 to 25) | TypeScript on Node.js 24 on a Raspberry Pi Zero 2 W (or the laptop), Mosquitto MQTT with TLS and per-device passwords, Bluetooth LE |
| Tests | Vitest with `@cloudflare/vitest-plugin`, `cargo test`, a simulated board in TypeScript speaking the same protocol, the learner's eval runner |
| Tooling | Claude Code in the Code tab (Codex or OpenCode optional), GitHub Desktop, the Cloudflare CLI (`cf`) run by Claude |

`esp-idf-svc` is community-maintained, not funded by Espressif; keep the switch rule in `docs/rust-on-the-board.md` (move the board layer to `esp-hal` if it goes six months without a release or drops the pinned ESP-IDF) and check it before each cohort. Pin exact versions in every step, and recheck them before each cohort in `docs/standards-and-versions.md`. Coding agents often write outdated esp-rs code: steps tell learners to have Claude read the pinned crate's docs first. Don't introduce another language, host, database or protocol without a maintainer asking.

## Repository layout

```
.
├── AGENTS.md, CLAUDE.md (imports AGENTS.md), README.md, SUBMITTING.md, LICENSE
├── assets/            # hero and diagrams, light and dark PNGs rendered from assets/src/*.svg
├── docs/              # learner guides (see the README and below); semester-edition.md and classes/ (README + class-01..30.md) are the class edition
├── exam/              # pcpai-f-guide.md, the PCPAI-F blueprint and objectives
├── skills/            # work-checker/, practice-questions/, mhs-port/ (the source), with .claude/skills and .agents/skills copies and a <name>-skill.zip of each for the chat tab
└── step-NN-<name>/    # one README per step, no code; step-32-timed-practice/ also holds mock-a/ and mock-b/
```

### Step folders

`step-00-readiness-check`, `step-00b-a-starter-worker`, then `step-01-the-flour-store-and-its-day`, `step-02-readings-you-can-trust`, `step-03-actuators-with-limits`, `step-04-rules-that-need-no-model` (defence), `step-05-devices-on-the-network`, `step-06-the-site-twin`, `step-07-devices-with-their-own-keys`, `step-08-the-device-describes-itself`, `step-09-the-equipment-brick`, `step-10-devices-on-the-mcp-server`, `step-11-owners-agents-and-the-gate`, `step-12-a-person-approves-what-matters` (defence), `step-13-standing-duties-over-the-store`, `step-14-a-small-line-robots-on-one-job`, `step-15-edge-intelligence-and-failure`, `step-16-the-store-in-the-chat-and-the-books`, `step-17-attack-your-own-store` (defence), `step-18-ready-for-mhs`, `step-19-from-simulator-to-the-bench`, `step-20-prove-it-works`, `step-21-capstone-i-the-physical-factory` (defence), `step-22-the-gateway-on-a-raspberry-pi`, `step-23-devices-that-cant-use-wifi`, `step-24-when-the-connection-is-weak`, `step-25-capstone-ii-a-site-of-many-devices` (defence), `step-26-updates-you-can-trust`, `step-27-locked-down-boards`, `step-28-a-fleet-you-can-watch`, `step-29-ready-for-production` (defence), `step-30-know-the-exam`, `step-31-revise-weak-domains`, `step-32-timed-practice`. Never rename a step folder without asking.

**How learners lay out their code.** One step builds on the last: each step from 2 starts from a copy of the previous step's folder (source and config only; never the bootcamp's `README.md`, `NOTES.md`, `node_modules/`, `target/`, `.wrangler/`, `.cloudflare/`, `.dev.vars` or `.env`), renames its Workers (`pai-step-NN-<part>`) and gives it its own resources (Neon branch `pai-step-NN`, its own device keys). Inside a step: `cloud/` (the TypeScript Worker, MCP server and twin), `firmware/` (a Cargo workspace: `rules/` hardware-free crate, `board-host/` the laptop board, `board-esp32s3/` for QEMU, Wokwi and the real chip, `board-pico2w/`), `sim/` (the TypeScript simulated board for CI, the reference-day sensor script, the QEMU run script and the Wokwi project), `contracts/` (Zod schemas and the exported JSON Schema), `tests/unsafe/`, `evals/`, and from step 22 `gateway/`. Capstones (21, 25) start new folders from the learner's bricks.

## Multi-tenancy

Every device, reading, command, approval and audit row carries `org_id` under forced row-level security. A board's key belongs to one company and one site, and the twin is chosen from it. Durable Object names, KV keys and log fields start with the company (`org:<orgId>:site:<siteId>`). No tool takes a company, site or user ID as input. Background work carries the tenant envelope and re-checks authority before each consequential action. From step 6, every step keeps a cross-tenant suite passing with Crescent Sweets' look-alike store; a leak fails the step.

## Working in a step

Claude runs the commands (`npm`, `cf`, `cargo`, `espflash`) and the learner approves each one. Secrets and device keys are typed by the learner into their own terminal or the board's provisioning prompt, never pasted into a chat, committed, or saved in a shared Wokwi project. Deploy only when asked. Never run destructive SQL against a shared database without asking. On the Kit track, ask the learner before flashing a board and before anything that moves an actuator.

- **The ESP toolchain in Claude's commands.** Each command Claude runs starts a fresh shell that may not read the learner's `~/.zshrc` or `~/.bashrc`, so every ESP32-S3 build, flash or QEMU command starts with the toolchain in the same line: `. ~/export-esp.sh && cargo build -p board-esp32s3`. Laptop-board and rules-crate commands (`cargo test`, `cargo run -p board-host`) don't need it.
- **Long-running jobs.** QEMU, `espflash monitor` and a local twin keep running until stopped. Claude gives the command and the learner runs it in their own terminal window (on Windows, a WSL terminal), or Claude starts it in the background with a time limit and stops it when the test ends. Nothing is left running between steps.
- **Wi-Fi names and passwords.** They go in a git-ignored `wifi.env` in the step's `firmware/`, typed by the learner, never by Claude, and are written to the board's NVS at the bench. `firmware/wifi.env.example` holds placeholders. QEMU and the laptop board need no Wi-Fi.

## Writing step READMEs

1. `# Step NN: <Title>`
2. A one-paragraph summary
3. `> 🥖 **Sunrise Bakery's ask:** …`
4. `> 🛰️ **Ready for MHS:** …` (steps 1 to 29: which part of the MHS shape this step builds, honestly)
5. `## Learn first` (book lessons with a one-line reason each, then **Official docs**)
6. `## Why this step matters`
7. `## The brick: <name>` (**What it is**, **Why a physical worker needs it**, **The contract**, **Where it runs**)
8. `## What you will learn`, `## What you will build`, `## Key concepts`, `## Prerequisites`
9. `## Build it with Claude Code` (a `> 🧭` note, then `### What good looks like`, `### The architecture`, `### The rails`, `### Instructions` (numbered: start the step, your design call, each piece of work, check your work, reflect, commit and tag; each with a prompt in a ```` ```text ```` block) and `### Evidence to commit`)
10. `## Acceptance: tests and evals` (unsafe-command set at 100 percent from step 11)
11. `## Practice questions`
12. `## Submission checklist` (ending with **Unsafe commands** from step 11, **Tenant isolation** from step 6, **Your prompts**, **Decisions**, **Reflection** and the tag item)
13. `## References`
14. Footer navigation: previous step · Roadmap · next step

Steps 30 to 32 leave out the brick section and the MHS line, and deploy nothing.

**Practice questions.** Steps 1 to 29 have twelve scenario questions each, steps 30 to 32 ten: four options, one right answer, "*Choose one.*", and a `> 📝` note that they aren't graded. Answers sit under `### Answers` in a `<details>` block at the end of the section, each with the letter, why it is right, why each wrong option is wrong, the domain and objective as `*PCPAI-F Domain N, <Domain name> (N.M <Objective>).*` and something to read. Mock A and Mock B (`step-32-timed-practice/mock-a/`, `mock-b/`) have 70 questions each in the guide's domain counts (5, 8, 10, 8, 6, 9, 7, 7, 5 and 5), share no question with each other or the practice questions, and end `answers.md` with a domain table. Spread right answers across A to D; the right answer should be the longest option no more than about a quarter of the time; wrong options must be real mistakes; words like "always", "never", "only" or "because" mustn't mark the wrong options. Claude wrote the questions; an expert check of the keys is owed, so never call them verified.

## Keeping things in sync

When a step is added, renamed or reordered, update together: the folder, the README roadmap and milestones, the neighbours' footers, the step list here, `SUBMITTING.md`, `docs/ai-learning-framework.md`, `docs/desired-outcomes.md`, `exam/pcpai-f-guide.md` (its objective-to-step table), the Student Guide, and the class edition (`docs/semester-edition.md`, `docs/classes/`, the 🎓 notes). When a crate, protocol or standard changes version, update `docs/standards-and-versions.md` in the same change.

## The semester edition

The bootcamp is taught in 30 classes of 3 hours (33 meetings: classes 1, 21 and 25 have two), over two semesters, three quarters or one intensive semester (`docs/semester-edition.md`). Every step README has a one-line `> 🎓 **In a class?**` note after Sunrise Bakery's ask, naming its class, its instructions in class and at home, and any milestone submission. Each class has a workspace in `docs/classes/` that copies the step's instructions and prompts word for word; the step README is always the source. When a step's instructions or the class mapping change, regenerate the notes, the workspaces and the timetable together, and the Student Guide with them: `docs/student-guide.md` takes its class entries, hours and glossary from the workspaces and the semester page, so update it with them, and it must never link instructor material or slide decks. The class pictures (`assets/class-rhythm-*`, `class-milestones-*`, `class-fork-and-step-loop-*`) are drawn from `assets/src/*.svg`; redraw them when classes or milestones change. `docs/graduate-portfolio.md` (optional, not graded) maps the portfolio's five pieces to step files; keep it in step when those files are renamed. Class learners submit after each milestone (after classes 4, 9, 12, 17, 21, 25, 29 and 30); self-study learners submit once, at the end.

## The bootcamp skills

`skills/work-checker/` checks a step before a commit (files, `NOTES.md`, the design-call commit before the code, secrets and device keys, git hygiene, the unsafe-command suite present, no MHS name outside the adapter, no company ID in a tool's input), and optionally runs the typecheck, tests and `cargo test`; it never fixes, commits, tags, pushes, deploys or flashes a board. `skills/practice-questions/` asks a step's questions one at a time and runs Mock A and Mock B only as timed sittings (120 minutes; no question before `mock-begin`, no verdict before `mock-finish`). `skills/mhs-port/` is the runbook for the day the MHS specification is published: it reads the spec, maps the reference file and driver to it, rewrites only the adapter, and reruns the contract tests, the unsafe-command set and the reference day. `skills/<name>/` is the source; after a change, run its self-test, copy it to `.claude/skills/<name>/` and `.agents/skills/<name>/`, and rebuild `skills/<name>-skill.zip`.

## Students and submissions

- Students **fork** this repo and submit through a form (link to come; until then `SUBMITTING.md` says so): once at the end on their own, or after each milestone in a class.
- **Never open pull requests to `panaversity/learn-physical-ai` on a student's behalf**, and never suggest it. **Questions go in an issue** (https://github.com/panaversity/learn-physical-ai/issues), never secrets or device keys.
- When helping a student, don't commit or push; they do it in GitHub Desktop.
- Each finished step is tagged `step-NN-done`. Students use their own accounts and boards; never hard-code a maintainer's IDs or keys.
- Students don't edit bootcamp-owned files. Their notes go in `NOTES.md`.
- **Project defences** at steps 4, 12, 17, 21, 25 and 29 (`SUBMITTING.md`): pass-or-fail screen recordings.
- **Named milestone:** passing steps 1 to 29 with the six defences earns **MHS-Ready Physical AI Worker Builder**, named by The AI Examination Board. Never call it a certificate, and never say it means MHS compliance.
- Grading is by The AI Examination Board against the rubric in `SUBMITTING.md`; don't put grading material in this repo.

## Git

Small, focused commits. Don't commit build output, `node_modules/`, `target/`, `.cloudflare/`, `.wrangler/`, `.dev.vars`, `.env`, device keys or secrets. Don't rewrite published history.

## Useful references

- Model Hardware Standard: https://modelhardwarestandard.com · https://www.anthropic.com/news/model-hardware-standard-research-preview · https://www.anthropic.com/news/model-hardware-standard-arm · https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard
- Rust on ESP: https://docs.espressif.com/projects/rust/book/ · https://docs.rs/esp-idf-svc/ · https://embassy.dev/
- Wokwi: https://docs.wokwi.com/ · Cloudflare Durable Objects WebSockets: https://developers.cloudflare.com/durable-objects/best-practices/websockets/
- W3C WoT Thing Description: https://www.w3.org/TR/wot-thing-description11/ · Mosquitto: https://mosquitto.org/documentation/
