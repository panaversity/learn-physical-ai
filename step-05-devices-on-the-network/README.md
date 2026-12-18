# Step 05: Devices on the Network

The store gets a link. The board joins Wi-Fi and opens a secure WebSocket to a first Cloudflare Worker, with the server's certificate checked against ESP-IDF's certificate bundle. Readings travel in small JSON envelopes, pings keep the link alive, and when the link drops the board reconnects with backoff while its own rules keep running. The cloud can now hear the store; it can't yet tell it anything.

> 🥖 **Sunrise Bakery's ask:** Nadia wants to see the store from her phone without driving to Gulberg. Ledger Desk has to get the readings out of the store, over the bakery's ordinary Wi-Fi, without making the store depend on that Wi-Fi to stay safe.

> 🎓 **In a class?** This step is **class 5 of 30**. Open the [class 5 workspace](../docs/classes/class-05.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS describes devices that agents can reach over a network. A link that is authenticated, encrypted and survives drops is the floor any such device needs, whatever MHS's wire protocol turns out to be.

> ⚠️ **What has been tested, and what is still owed.** On 17 December 2026 the maintainers ran the board side in Rust in QEMU on a Mac: `esp-idf-svc` 0.54.2 on ESP-IDF v5.5.5 opened a secure WebSocket with certificate checking on (ESP-IDF's certificate bundle), refused a server with the wrong certificate, reconnected with backoff after a 60-second drop, and held steady memory (about 44 KB for the TLS link). The Durable Object side was tried locally. Still owed: the board against a deployed Durable Object over the internet, in Wokwi, and on a real ESP32-S3, and QEMU on Windows. If the WebSocket won't hold on your board, use the fallback and record why in `NOTES.md`: **plain HTTPS polls to the same twin** (the board posts readings and asks for commands every few seconds, with the same envelopes, keys, expiries and certificate checks). It earns full marks; only the latency changes.

## Learn first

- [42.1 A secure link: one WebSocket per device, its own key, its certificate checked](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/a-secure-link/): one WebSocket per device, opened by the device, with the server's certificate checked
- [17.8 Securing a remote server](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/securing-a-remote-server/): a remote endpoint is public: what a server must check before it trusts a caller
- [33.1 The ideas first](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/the-ideas-first/): why a Durable Object, not a plain Worker, will hold the link from step 6
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: no certificate check, no link
- [17.4 Stateless servers](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/stateless-servers/): why a stateless Worker can't keep a socket open between requests

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): `EspWebSocketClient`, Wi-Fi and the TLS options in the pinned version
- [ESP-IDF certificate bundle](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/protocols/esp_crt_bundle.html): how the certificate bundle checks a server
- [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/): WebSockets on Cloudflare, ready for step 6
- [Wokwi: ESP32 Wi-Fi networking](https://docs.wokwi.com/guides/esp32-wifi): how Wokwi's simulated Wi-Fi reaches the internet, if you use Wokwi
- [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html): QEMU's emulated Ethernet, if you run the chip code there

## Why this step matters

Every later step sends commands down this link, so its failures must be boring: a dropped Wi-Fi, a sleeping router or a fake server must each end in a reconnect or a refusal, never in a board that trusts the wrong voice or stops running its rules. A board that skips the certificate check works perfectly in a demo and can be steered by anyone on the bakery's network.

## The brick: the device link

- **What it is:** A secure WebSocket from the board to the cloud, with an envelope format, pings, reconnect with backoff and certificate checking.
- **Why a physical worker needs it:** A physical worker must hear its devices and, later, reach them. The link is the only path in, so it is also the first thing an attacker tries.
- **The contract:** Every message is an envelope (`type`, `id`, `sent_at`, `body`); the board talks only to a server whose certificate checks out; a drop never pauses the rules; reconnects back off and add jitter.
- **Where it runs:** The client in `firmware/board-*/`; the envelope types in `contracts/` (Zod in the cloud, serde in Rust), shared by both sides.

## What you will learn

- How a WebSocket differs from HTTP requests, and why a device that must be reachable keeps one open
- How the board checks a server's certificate, and what happens if it doesn't
- How to design a small envelope both Rust and TypeScript can validate
- How to reconnect with exponential backoff and jitter without blocking the rules

## What you will build

A first Worker (`pai-step-05-link`) that accepts WebSocket connections at `/device` and logs what arrives; a WebSocket client on your board (laptop board first, then QEMU, Wokwi or the bench) that sends the reference day's readings as envelopes every 60 s, answers pings, reconnects with backoff and refuses a server with a wrong certificate; and shared envelope schemas in `contracts/`.

## Key concepts

- **WebSocket:** a connection that stays open so either side can send at any time, started as an HTTP request and upgraded
- **Certificate bundle:** a set of trusted root certificates in the firmware that the board checks the server's certificate against
- **Envelope:** a small, typed wrapper around every message: its type, an id, when it was sent and its body
- **Backoff with jitter:** waiting longer after each failed reconnect, plus a random part, so many boards don't retry in step

## Prerequisites

- [Step 04](../step-04-rules-that-need-no-model/README.md) finished and tagged `step-04-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Readings reach a Worker over a secure WebSocket every 60 s, the board refuses a server whose certificate doesn't check out, and unplugging the network for ten minutes changes nothing about the store's safety, only about what the cloud hears.

### The architecture

- `contracts/`: `envelope` and `reading` schemas, with a Zod version (`contracts/ts/`) and a serde version (`contracts/rs/`) and a test that the same sample messages pass both.
- `firmware/board-*/link.rs`: Wi-Fi (or the laptop's network), the WebSocket client, pings, reconnect; nothing in `rules/` imports it.
- `cloud/link/`: the Worker `pai-step-05-link`, which upgrades `/device`, validates every envelope with Zod and logs it.
- Certificate checking: ESP-IDF's certificate bundle on the chip, the operating system's roots on the laptop board; both refuse a wrong host.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Certificates are checked on every build, including development builds. No `skip verification` flag exists in the code.
- The rules never wait for the link: a drop, a slow server or a hung send can't delay the vent rule or the stop.
- Nothing secret in the repo: the Wi-Fi name and password live in a git-ignored `firmware/wifi.env` that you type yourself (never Claude), written to NVS at the bench; QEMU and the laptop board need no Wi-Fi.

### Instructions

**1. Start the step.** Start a new session for step 5. Copy step 4 into `step-05-devices-on-the-network/` with the copy rules in `AGENTS.md` (renamed resources `pai-step-05-<part>`, today's date in UTC, every test passing first). Have Claude read the pinned `esp-idf-svc` version's WebSocket client docs before it writes any client code, because agents often remember an older API.

```text
This is step 05 of the Physical AI Workers bootcamp. Read AGENTS.md and step-05-devices-on-the-network/README.md first. Then copy step-04-rules-that-need-no-model/ into step-05-devices-on-the-network/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-04 to pai-step-05; set compatibilityDate to today's date in UTC. Start step-05-devices-on-the-network/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How often should the board retry, and what does it send first after a reconnect?** Choose the first wait, the growth and the cap for reconnects, and what the board sends first when it gets back (a hello with its firmware version and the latch state, the latest reading, or everything it missed). The sharp question for Claude: if 40 boards on one site lose Wi-Fi at the same moment, what does your choice do to the Worker when the Wi-Fi returns? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- `contracts/` with both schema versions and the shared samples
- `serial.log` showing a good connection, a refused wrong-host server and a reconnect after a drop
- The free-heap figures in `NOTES.md`
- `run.md` naming which way you ran the chip code

## Acceptance: tests and evals

**Tests:** the shared samples pass and fail alike in Zod and serde; `cargo test` covers backoff (first wait, growth, cap, jitter range); a Vitest test sends the Worker a malformed envelope and gets a clear refusal. **Evals:** none yet. **The reference day:** 07:30 reaches the Worker; 12:30 holds with the network unplugged.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** A teammate sets the board's TLS option to accept any certificate "just for development". What is the main risk?

- A. The link will be slower, because it skips the cache of trusted root certificates.
- B. Anyone on the bakery's network can pose as the server and send the board commands.
- C. The board will use more heap, because it keeps a copy of every certificate it sees.
- D. The Worker will refuse the board, because Cloudflare expects a checked client.

*Choose one.*

**2.** Why does the board open a WebSocket instead of sending each reading as an HTTPS request?

- A. HTTPS requests can't carry JSON bodies from a microcontroller running ESP-IDF.
- B. WebSockets need no TLS, so they use far less of the board's heap than HTTPS.
- C. The cloud will need to reach the board, and an open connection is the way in.
- D. Cloudflare Workers don't accept POST requests from devices without a browser.

*Choose one.*

**3.** The Wi-Fi drops at 14:00. What should the board's rules do during the drop?

- A. Pause until the link returns, so the board never acts without the cloud's view.
- B. Keep running exactly as before, because they never depend on the link.
- C. Switch every actuator to its safe state until the board reconnects.
- D. Slow the reading rate, so the offline buffer lasts longer.

*Choose one.*

**4.** Forty boards lose Wi-Fi together and all retry every 2 seconds exactly. What goes wrong when the Wi-Fi returns?

- A. They each reach a different twin, because identical timing confuses the router.
- B. Nothing, because Cloudflare Workers queue reconnects and admit them in order.
- C. They reconnect in the same instant, and the burst can overload the server.
- D. Their certificates expire early, because the retries came faster than allowed.

*Choose one.*

**5.** Your envelope schema is written in Zod for the Worker and in serde for the board. How do you stop them drifting apart?

- A. Write the Zod schema only, since the board just sends JSON and never reads it.
- B. Generate the serde types from the Zod schema once, then maintain them by hand.
- C. Agree the format in `NOTES.md`, and trust both sides to follow what it says.
- D. Keep shared sample messages that both must accept or reject alike, tested in CI.

*Choose one.*

**6.** The board reports 210 KB of free heap before the link opens and 150 KB after. What should you do with these numbers?

- A. Record them in `NOTES.md`, so later steps can be measured against a budget.
- B. Nothing: an ESP32-S3 with 8 MB of PSRAM always has heap to spare for TLS.
- C. Delete the link code and switch to the HTTPS fallback, which needs less heap.
- D. Halve the reading rate to win back the heap that the TLS buffers took.

*Choose one.*

**7.** Which of these belongs in the envelope for every message?

- A. The Wi-Fi network's name, so the cloud knows which site the board is in.
- B. A signature from the board's key, so the cloud can check who sent each one.
- C. The last ten readings, so any message that is lost can be rebuilt from the next.
- D. A message id and the time it was sent, so it can be stored once and aged.

*Choose one.*

**8.** Wokwi's free public gateway reaches the internet. What does that mean for where your step 5 Worker must run?

- A. It can run with `cf dev` on your laptop, because the gateway forwards to local ports.
- B. It must run inside Wokwi's own cloud, which hosts Workers for simulated boards.
- C. Deployed on Cloudflare: the simulated board can't reach a Worker on your laptop.
- D. It doesn't matter, because Wokwi's simulated boards can't open network connections.

*Choose one.*

**9.** The board connects to a server and the certificate check fails. What should it do?

- A. Connect anyway, but refuse any commands that arrive over the link.
- B. Drop the connection, log why, and try again later with backoff.
- C. Ask the worker in chat whether the server should be trusted this time.
- D. Fall back to an unencrypted WebSocket on another port, then retry TLS.

*Choose one.*

**10.** Why do the reconnect logic and the vent rule run in separate tasks on the board?

- A. So a slow or hung network call can never delay a rule that protects the store.
- B. Because Rust on ESP-IDF can't run network code and GPIO in the same task.
- C. Because the task watchdog only watches the network task, not the rules.
- D. Because the vent rule needs the network's synced clock before it can run.

*Choose one.*

**11.** The laptop board and QEMU both open the link successfully. What does QEMU's run show that the laptop board's doesn't?

- A. That the chip's own TLS, certificate bundle and heap work for this link.
- B. That the Wi-Fi radio and antenna work, which the laptop board can't show.
- C. That the servo still moves on time while the link is busy sending.
- D. That the Worker accepts connections from devices out on the internet.

*Choose one.*

**12.** Nadia asks, "if the bakery's Wi-Fi is down, is the flour safe?" Which answer is true after step 5?

- A. Yes: the Worker keeps the last command and repeats it until the Wi-Fi returns.
- B. No: the board turns off every actuator until it can reach the cloud again.
- C. No: without the link, the board can't read its sensors or run its rules.
- D. Yes: the vent and the stop run on the board; only her view waits for the link.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** Without a server check, the board can't tell the real twin from an impostor, and development builds have a way of reaching sites. A is wrong: skipping a check doesn't slow the link; it removes a protection. C is wrong: an unchecked client keeps no extra certificates. D is wrong: the Worker can't see whether the board checked the server's certificate. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff).* Read: [ESP-IDF certificate bundle](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/protocols/esp_crt_bundle.html).

2. **C.** Readings could be posted, but commands must flow the other way without the board polling all the time. A is wrong: HTTPS carries JSON fine; that's the fallback. B is wrong: this link uses TLS (wss); a WebSocket isn't a way around it. D is wrong: Workers accept POST requests from anything. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff).* Read: [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/).

3. **B.** Rules that must run continuously live on the device and don't notice the link. A is wrong: pausing would leave the store unprotected at the worst moment. C is wrong: the safe state is for a stop or a fault, not a normal drop. D is wrong: the readings stay every 60 s; buffering is planned for it. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

4. **C.** Backoff plus jitter spreads reconnects out so the recovery doesn't cause a second outage. A is wrong: the twin is chosen by key, not by timing. B is wrong: a burst of connections still costs and can still be refused. D is wrong: retry timing has nothing to do with certificate lifetimes. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff).* Read: [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/).

5. **D.** Two schemas are fine if one set of examples tests both on every change. A is wrong: the board must also read commands, so it needs real types. B is wrong: a one-time generation drifts as soon as either side changes. C is wrong: a note in a file checks nothing. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff).* Read: [Zod 4](https://zod.dev/).

6. **A.** A measured baseline lets you see what each later feature costs. B is wrong: PSRAM helps, but TLS buffers often need internal RAM, and nobody knows the budget without measuring. C is wrong: 60 KB for a TLS WebSocket isn't a reason to give up on it. D is wrong: the reading rate barely affects the link's fixed cost. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/).

7. **D.** An id and a sent time make deduplication and staleness checks possible. A is wrong: the twin knows the site from the key, not from Wi-Fi. B is wrong: a private key is never sent anywhere. C is wrong: history in every message wastes the link; buffering handles gaps. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [17.6 Specify, generate, verify](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/specify-generate-verify/).

8. **C.** The free gateway goes out to the internet, not back to your machine; the private gateway that would is paid. A is wrong: the free gateway doesn't reach your laptop's ports. B is wrong: Wokwi doesn't host Workers. D is wrong: Wokwi simulates Wi-Fi through its gateway. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [Wokwi: ESP32 Wi-Fi networking](https://docs.wokwi.com/guides/esp32-wifi).

9. **B.** Fail closed: no trusted server, no link, and a clear log line. A is wrong: an untrusted server can still read the store's data. C is wrong: the worker can't vouch for a server it can't see. D is wrong: dropping encryption is never a fallback. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

10. **A.** Separation keeps the reflexes independent of the link. B is wrong: Rust can; the choice is about safety, not ability. C is wrong: the watchdog should watch both. D is wrong: the rule uses the board's own monotonic clock. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/).

11. **A.** QEMU runs the chip's firmware; the laptop board runs the rules with the laptop's network stack. B is wrong: QEMU emulates Ethernet, not the radio. C is wrong: the laptop board can show that too, with simulated parts. D is wrong: both runs show that. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html).

12. **D.** The point of the architecture is that the link affects visibility, not safety. A is wrong: the Worker doesn't send commands yet, and nothing is ever queued offline. B is wrong: the board doesn't go to a safe state just because the link dropped. C is wrong: sensors are read locally. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

</details>

## Submission checklist

- [ ] Envelope schemas in Zod and serde with shared samples
- [ ] The board refuses a server whose certificate doesn't match, shown in `serial.log`
- [ ] Reconnect with backoff and jitter, and the rules unaffected by a ten-minute drop
- [ ] Free heap before and after the link opens, in `NOTES.md`
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-05-done` and pushed to your fork.

## References

- [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/)
- [Rust on the board](../docs/rust-on-the-board.md)
- [Safety rules](../docs/safety-rules.md)

---

[← Step 04](../step-04-rules-that-need-no-model/README.md) · [Roadmap](../README.md#roadmap) · [Step 06 →](../step-06-the-site-twin/README.md)
