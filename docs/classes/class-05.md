# Class 5: Devices on the network

**Steps:** [Step 05](../../step-05-devices-on-the-network/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The store gets a link. The board joins Wi-Fi and opens a secure WebSocket to a first Cloudflare Worker, with the server's certificate checked against ESP-IDF's certificate bundle.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 05:** [42.1 A secure link: one WebSocket per device, its own key, its certificate checked](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/a-secure-link/); [17.8 Securing a remote server](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/securing-a-remote-server/); [33.1 The ideas first](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/the-ideas-first/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/); [17.4 Stateless servers](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/stateless-servers/).

**New words:** **WebSocket**, a connection that stays open so either side can send at any time, started as an HTTP request and upgraded; **certificate bundle**, a set of trusted root certificates in the firmware that the board checks the server's certificate against; **envelope**, a small, typed wrapper around every message: its type, an id, when it was sent and its body; **backoff with jitter**, waiting longer after each failed reconnect, plus a random part, so many boards don't retry in step.

**What you will learn:**

- How a WebSocket differs from HTTP requests, and why a device that must be reachable keeps one open
- How the board checks a server's certificate, and what happens if it doesn't
- How to design a small envelope both Rust and TypeScript can validate
- How to reconnect with exponential backoff and jitter without blocking the rules

**Your design call:** step 05, how often should the board retry, and what does it send first after a reconnect? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 05, instruction 1 |
| 0:30 | Make your design call and commit it | Step 05, instruction 2 |
| 0:55 | Write the envelope and reading schemas in `contracts/`, with sample messages | Step 05, instruction 3 |
| 1:20 | Deploy the `pai-step-05-link` Worker (Claude runs `cf` | Step 05, instruction 4 |
| 1:45 | Build the WebSocket client on the laptop board | Step 05, instruction 5 |
| 2:10 | Add certificate checking and prove it fails closed against a server with the wrong name | Step 05, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 05: Devices on the Network

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-05-devices-on-the-network/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Readings reach a Worker over a secure WebSocket every 60 s, the board refuses a server whose certificate doesn't check out, and unplugging the network for ten minutes changes nothing about the store's safety, only about what the cloud hears.

#### The architecture

- `contracts/`: `envelope` and `reading` schemas, with a Zod version (`contracts/ts/`) and a serde version (`contracts/rs/`) and a test that the same sample messages pass both.
- `firmware/board-*/link.rs`: Wi-Fi (or the laptop's network), the WebSocket client, pings, reconnect; nothing in `rules/` imports it.
- `cloud/link/`: the Worker `pai-step-05-link`, which upgrades `/device`, validates every envelope with Zod and logs it.
- Certificate checking: ESP-IDF's certificate bundle on the chip, the operating system's roots on the laptop board; both refuse a wrong host.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Certificates are checked on every build, including development builds. No `skip verification` flag exists in the code.
- The rules never wait for the link: a drop, a slow server or a hung send can't delay the vent rule or the stop.
- Nothing secret in the repo: the Wi-Fi name and password live in a git-ignored `firmware/wifi.env` that you type yourself (never Claude), written to NVS at the bench; QEMU and the laptop board need no Wi-Fi.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 5. Copy step 4 into `step-05-devices-on-the-network/` with the copy rules in `AGENTS.md` (renamed resources `pai-step-05-<part>`, today's date in UTC, every test passing first). Have Claude read the pinned `esp-idf-svc` version's WebSocket client docs before it writes any client code, because agents often remember an older API.

```text
This is step 05 of the Physical AI Workers bootcamp. Read AGENTS.md and step-05-devices-on-the-network/README.md first. Then copy step-04-rules-that-need-no-model/ into step-05-devices-on-the-network/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-04 to pai-step-05; set compatibilityDate to today's date in UTC. Start step-05-devices-on-the-network/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How often should the board retry, and what does it send first after a reconnect?** Choose the first wait, the growth and the cap for reconnects, and what the board sends first when it gets back (a hello with its firmware version and the latch state, the latest reading, or everything it missed). The sharp question for Claude: if 40 boards on one site lose Wi-Fi at the same moment, what does your choice do to the Worker when the Wi-Fi returns? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 05 in the Decisions table of step-05-devices-on-the-network/NOTES.md. The question is: How often should the board retry, and what does it send first after a reconnect? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the envelope and reading schemas in `contracts/`, with sample messages that both the Zod and the serde versions accept and reject alike.

```text
Read AGENTS.md's code layout. In contracts/, write an envelope schema (type, id, sent_at, body) and a reading body, twice: in Zod 4 in contracts/ts/ and with serde in contracts/rs/. Add contracts/samples/ with six JSON messages (three valid, three invalid: a missing id, a wrong unit, a value out of range) and a test on each side that accepts and rejects exactly the same ones. Run both tests and show me.
```

**4.** Deploy the `pai-step-05-link` Worker (Claude runs `cf`; you approve) and test it with a WebSocket client from your laptop.

```text
In cloud/link/, write a Worker pai-step-05-link that upgrades GET /device to a WebSocket, validates every message against the Zod envelope and logs it, and replies with a clear error envelope to a bad one. Add a Vitest test that sends a malformed envelope. Then run the Cloudflare CLI to deploy it: show me each cf command and what it does before you run it, and wait for my approval. If cf says the account has no workers.dev subdomain, stop and tell me: I choose one myself under Workers & Pages in the Cloudflare dashboard.
```

**5.** Build the WebSocket client on the laptop board: connect, send the 07:30 reading, answer pings, log each envelope.

```text
In firmware/board-host/, add a WebSocket client (tokio-tungstenite with rustls and the operating system's roots) in its own task, separate from the rules task. Connect to wss://<my Worker>/device, send the 07:30 reading as an envelope, answer pings, and log each envelope sent and received. Show me the task layout first, then run it against my deployed Worker and show the log.
```

**6.** Add certificate checking and prove it fails closed against a server with the wrong name (for example `wrong.host.badssl.com`). Record the refusal in `serial.log`.

```text
Prove certificate checking fails closed. Point board-host at wss://wrong.host.badssl.com/ and show the refusal in the log. Then read the pinned esp-idf-svc docs for EspWebSocketClient and write the same client in board-esp32s3 with the certificate bundle attached (crt_bundle_attach) and no option that skips verification. Create ONE client for the whole run and let it reconnect on its own (closing it and making a new one after a drop can hang the board), and treat the event type that the pinned esp-idf-svc doesn't recognise from the newer ESP-IDF WebSocket library as a log line, not a failure. If an import from esp_idf_svc::hal fails, check the pinned docs: Peripherals is under hal::peripherals, not hal::prelude. Search the code and show me that no skip-verification setting exists anywhere.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: drop their link, send the twin a stale revision or an expired command, or connect with the wrong certificate or key, and see whether the twin or the board refuses it. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 05: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 05 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 05 before I commit.
```

## Home work after class 5

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 05: instructions 7 to 10, word for word

**7.** Add reconnect with backoff and jitter, then unplug the network for ten minutes while the reference day plays 12:30: the vent still opens on the board's own rule.

```text
Add reconnect with exponential backoff and jitter, using the first wait, growth and cap from my design call in NOTES.md, with cargo tests for the wait sequence and the jitter range. On the ESP32-S3, apply each wait by setting the one client's reconnect delay, not by making a new client. Then run board-host playing the reference day from 12:20 to 12:40 and cut the network at 12:25 for ten minutes (tell me how to cut it on my machine). Show that the vent still opened at 12:30 and the link came back with backoff.
```

**8.** Run the same client on the chip in QEMU, Wokwi or on the bench, and record the free heap before and after the link opens.

```text
Build board-esp32s3 for <QEMU with emulated Ethernet | Wokwi | the bench>. For QEMU, write sim/qemu-run.sh so I never do the set-up by hand: build with a qemu feature that uses QEMU's emulated Ethernet (open_eth) instead of Wi-Fi, make the merged flash image with this project's own bootloader, apply the eFuse setting QEMU needs so start-up doesn't hang on analog calibration (QEMU has no analog inputs), and start qemu-system-xtensa -machine esp32s3. Explain each line. Log the free heap (internal and PSRAM) before the link opens and a minute after. Save serial.log without any secret and put the heap figures in a table I can paste into NOTES.md.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-05-devices-on-the-network. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-05-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 05.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 6](class-06.md)'s page.

---

← [Class 4](class-04.md) · [All classes](README.md) · [Class 6](class-06.md) →
