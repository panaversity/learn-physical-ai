# Step 22: The Gateway on a Raspberry Pi

A site of many devices gets one gateway: a small TypeScript program on Node.js that runs on a Raspberry Pi Zero 2 W, or on your laptop on the Virtual track. It dials the same site twin with its own key, speaks for the devices behind it, and adds a check at the site, while nothing above it changes: the gate and the twin still decide. You also compare the three ways a site's machines are usually reached (OPC UA, MQTT and what MHS describes) and decide which belongs where.

> 🥖 **Sunrise Bakery's ask:** Sunrise's back kitchen adds a proofing room, a cold-room door and two crate tags. Nadia wants all of it watched like the flour store, on the same bakery internet, without paying for a connection per device.

> 🎓 **In a class?** This step is **class 22 of 30**. Open the [class 22 workspace](../docs/classes/class-22.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS drivers usually run on a computer beside the machine. A gateway is that computer: it is where an MHS driver for an older machine would live, and the main route to MHS for boards that never run it on the chip.

> 🍞 **The site from here on.** Sunrise's Gulberg outlet now has a back kitchen beside the flour store: a proofing room with its own board, a cold-room door switch, and two battery temperature tags that ride in the delivery crates. That is too many devices, on too weak a link, for every one to dial the cloud alone. Steps 22 to 24 put a gateway at the site; the flour store's board moves behind it.

## Learn first

- [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/): when a site needs a gateway, and what a gateway may never do
- [34.3 How work arrives](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/): how work arrives: many sources, one door
- [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/): choosing the right mechanism for each job
- [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/): who is calling: the gateway has its own identity
- [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/): least privilege for the gateway's key

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/): setting up the Pi Zero 2 W
- [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/): the twin's WebSocket, now with a gateway on the other end
- [OPC UA (OPC Foundation)](https://opcfoundation.org/about/opc-technologies/opc-ua/): OPC UA, for comparison
- [MQTT 5 (OASIS)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html): MQTT 5, for comparison

## Why this step matters

A board per device, each with a cloud connection, is fine for one store. A site with ten or a hundred devices, some on batteries and some with no Wi-Fi, needs one place on site that speaks for them. The risk is that the gateway becomes a back door that skips the checks. This step builds it so it can't: it has its own key, it can only forward what the twin allows, and it adds a check rather than replacing one.

## The brick: the site gateway

- **What it is:** `gateway/`: a TypeScript program on Node.js 24 that holds one secure WebSocket to the site twin with its own revocable key, keeps a list of the devices it speaks for, and checks every command against each device's reference file before passing it on.
- **Why a physical worker needs it:** Many devices, one weak link and devices that can't hold a cloud connection need one place at the site that speaks for them without becoming a way round the checks.
- **The contract:** The gateway is one more check, never a replacement: the gate and the twin still decide; the gateway refuses anything outside a device's limits and anything for a device it doesn't hold; it can't take commands from the local network.
- **Where it runs:** On a Raspberry Pi Zero 2 W at the bakery (Kit track) or on your laptop (Virtual track); `gateway/` in the step root.

## What you will learn

- When a site needs a gateway and when a board should dial the cloud itself
- How a gateway connects to the twin with its own key and speaks for devices
- How to keep the twin's check above the gateway and add a check at the site
- How OPC UA, MQTT and MHS differ, and which job each fits

## What you will build

A TypeScript gateway in `gateway/` that runs on a Pi Zero 2 W or your laptop, dials the site twin with its own key, registers the devices it speaks for, checks commands against their reference files and passes readings up; the twin learns which devices are behind a gateway; the flour store's board moves behind it on the Virtual track over a local link (MQTT comes in step 23, so this step uses a simple local WebSocket); and `GATEWAY.md` with a comparison of OPC UA, MQTT and MHS for this site.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-gateway-site-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-gateway-site-light.png">
  <img src="../assets/diagram-gateway-site-light.png" alt="One gateway for a site of many devices. The worker, MCP server and gate (check 1) and the site twin (check 2) are unchanged. The gateway, on a Pi Zero 2 W or your laptop, holds one secure WebSocket to the twin with its own revocable key, checks every command against each device's reference file, runs a Mosquitto MQTT broker with TLS, a password per device and topic rules, a Bluetooth LE scanner, and store-and-forward. Boards talk MQTT over TLS; battery crate tags talk BLE. When the link drops, the gateway keeps every reading, runs only rules the twin gave it in advance, and reconciles when the link returns. Which devices go behind it is your design call." width="100%">
</picture>


## Key concepts

- **Gateway:** a small computer at the site that speaks for several devices to the cloud, and adds its own check
- **Speaks for:** the twin accepts a device's readings through the gateway only if the gateway's key is allowed to carry that device
- **Check at the site:** the gateway refuses a command that breaks a device's limits before it reaches the device, as well as the gate and twin above it
- **OPC UA:** a published industrial standard in which machines describe their data and services in a model clients can browse

## Prerequisites

- [Step 21](../step-21-capstone-i-the-physical-factory/README.md) finished and tagged `step-21-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A gateway with its own revocable key that speaks only for the devices the twin allows, refuses any command outside a device's limits, takes no commands from the local network, and leaves the flour store's reference day and unsafe set holding with the board behind it.

### The architecture

- `gateway/src/`: TypeScript on Node.js 24, Zod 4 for every message; one secure WebSocket to the twin (certificate checking on, backoff on reconnect), a device registry loaded from the twin, the reference files it checks against, and a local link to its devices.
- The twin: a new `gateway` role in its device registry; each device marked direct or behind a gateway; a gateway's key may carry only its own devices' readings and commands.
- The board: takes commands only from its gateway's local link when behind one, still checks its own limits and keeps its stop latch.
- Kit track: `gateway/deploy/` with a systemd unit for the Pi, a dedicated user with no sudo, and the key in a file only that user can read. Virtual track: the same program on your laptop.
- `GATEWAY.md`: why this site needs one, what it checks, what it can never do, and the OPC UA, MQTT and MHS comparison.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- The gateway adds a check; it never replaces the gate or the twin, and never approves anything.
- The gateway takes commands only from the twin, never from the local network or a local web page.
- The gateway's key can carry only its own devices; a device moved behind it is moved in the twin first.
- No Wi-Fi password, gateway key or device key in a file you commit, a chat or a photo of the Pi.

### Instructions

**1. Start the step.** Start a new session for step 22. Copy step 20 into `step-22-the-gateway-on-a-raspberry-pi/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-22`. Capstone I stays where it is.

```text
This is step 22 of the Physical AI Workers bootcamp. Read AGENTS.md and step-22-the-gateway-on-a-raspberry-pi/README.md first. Then copy step-20-prove-it-works/ into step-22-the-gateway-on-a-raspberry-pi/ following "Copying a step" in AGENTS.md (step 21 is a capstone in its own folder, so the chain continues from step 20): skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-20 to pai-step-22; set compatibilityDate to today's date in UTC. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which devices go behind the gateway, and which keep dialling the cloud?** For the Gulberg site (the flour store's board, the proofing room's board, the cold-room door and the two crate tags), decide which devices go behind the gateway and which stay direct, and what happens to each if the gateway itself dies. The sharp question for Claude: which device, behind the gateway, becomes less safe than it was when it dialled the cloud alone? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 22 in the Decisions table of step-22-the-gateway-on-a-raspberry-pi/NOTES.md. The question is: Which devices go behind the gateway, and which keep dialling the cloud? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Set up the gateway machine.

```text
I'm on the <Kit track with a Raspberry Pi Zero 2 W | Virtual track on my laptop>. Give me the steps to prepare it: for the Pi, Raspberry Pi OS Lite flashed with Raspberry Pi Imager, SSH with a key and no password login, Node.js 24, a dedicated user pai-gateway with no sudo, and a systemd unit that restarts the gateway; for the laptop, Node.js 24 and a folder for the gateway's key. Tell me which steps I must do by hand and never ask me to paste a password or key into this chat.
```

**4.** Give the twin a gateway role.

```text
In cloud/, add a gateway role to the twin's device registry: each device is direct or behind one named gateway; a gateway's key may carry readings and commands only for its own devices; and moving a device behind a gateway is a command through the gate, recorded in the audit. Write tests: a gateway sending a reading for a device it doesn't hold is refused, and a revoked gateway key is refused at once. Run them.
```

**5.** Write the gateway.

```text
Write gateway/ in TypeScript with Zod 4: it opens one secure WebSocket to the twin with certificate checking on and backoff on reconnect, loads its devices and their reference files from the twin, passes readings up with their ids, and checks every command against the device's limits before passing it down, refusing and reporting anything outside them. It must not listen for commands on the local network. Write tests for each of those behaviours, and run them.
```

**6.** Issue the gateway's key in your own terminal.

```text
Write a script that issues a key for the gateway with the same process as the device keys in step 07, and tell me how to run it in my own terminal so the key goes straight to the gateway's key file and never into this chat or the repo. Then show me how to check that the twin accepts the gateway and that revoking its key cuts it off.
```

**7.** Move the flour store's board behind the gateway.

```text
Move the flour store's board behind the gateway on a local WebSocket (MQTT replaces it in step 23): the board takes commands only from the gateway, still checks its own limits and keeps its stop latch in flash. Then run the whole reference day with the board behind the gateway, and the unsafe set, and show me every row and every case with which check refused it: the gate, the twin, the gateway or the board.
```

**8.** Kill the gateway in the middle of the day.

```text
Stop the gateway at 12:35, five minutes before the 37.4 °C reading, and start it again at 12:50. Show me what the board did on its own, what the twin showed as each device's state, that the 12:40 close was still refused, and that no command was run late when the gateway came back.
```

**9. Go further (optional, not graded).** Compare OPC UA, MQTT and MHS for this site.

```text
I've written a first comparison in GATEWAY.md of OPC UA, MQTT and what MHS describes, for the Gulberg site. Check each claim against the official pages (the OPC Foundation, the MQTT 5 standard, and Anthropic's and Arm's MHS pages) and mark any claim I can't support. For MHS, mark what is published, described or guessed. Don't rewrite my table.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-22-the-gateway-on-a-raspberry-pi. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-22-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `gateway/` with its tests
- The twin's gateway role and its tests
- `GATEWAY.md`: devices behind it and why, what it checks, what it can never do, the comparison
- The reference day and the unsafe set run with the board behind the gateway
- The gateway kill test at 12:35 to 12:50
- On the Kit track, the systemd unit and a photo of the Pi running (no keys in view)

## Acceptance: tests and evals

**Gateway:** carries only its own devices; refuses commands outside limits; takes nothing from the local network; a revoked key is cut off at once. **Unsafe set:** 100% refused, now with which of the four checks refused it. **The reference day:** holds with the board behind the gateway, including the gateway kill. **Tenant isolation:** a gateway can't carry Crescent's devices.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** When does a site need a gateway rather than a board per device dialling the cloud?

- A. Whenever a site has more than one device on it.
- B. Whenever the model needs faster answers from devices.
- C. Only when the client asks for a local dashboard.
- D. Many devices, some with no Wi-Fi, on one weak link.

*Choose one.*

**2.** The gateway receives a command to set the vent to 120 %. What should it do?

- A. Clamp it to 100 % and pass it on to the board.
- B. Refuse it and report the refusal to the twin.
- C. Pass it on; the board will refuse it anyway.
- D. Ask the owner to approve it before passing it.

*Choose one.*

**3.** Why does the gateway get its own key rather than using the board's?

- A. So it's revoked alone and carries only its devices.
- B. So it can sign commands on the owner's behalf.
- C. Because the board's key is too short for TLS.
- D. So it can reach Crescent's twin when needed.

*Choose one.*

**4.** A local web page on the bakery's Wi-Fi sends a command to the gateway. What should happen?

- A. Accept it if it comes from inside the bakery.
- B. Accept it if it carries the gateway's key.
- C. Nothing: it takes commands only from the twin.
- D. Forward it up to the twin, so that the gate can decide on it.

*Choose one.*

**5.** With a gateway in place, where does check 2 live?

- A. In the gateway, which replaces the twin's check.
- B. In the board, since it's closest to the device.
- C. In the model, which now sees every device.
- D. Still in the twin, above the gateway.

*Choose one.*

**6.** The gateway dies at 12:35. What protects the flour store at 12:40?

- A. The twin, which closes the vent remotely.
- B. The model, which notices the gateway is gone.
- C. The board's own rules and limits.
- D. Nothing until the gateway restarts.

*Choose one.*

**7.** The gateway comes back at 12:50 with a vent command from 12:30. What should happen?

- A. It's run, since it was approved before the drop.
- B. It's run if the vent is still in the same state.
- C. It's sent to Nadia to confirm before running.
- D. It has expired, so the gateway doesn't run it.

*Choose one.*

**8.** Which is OPC UA's main strength for a factory?

- A. It needs no security set-up on any network.
- B. It's the transport MHS has confirmed it uses.
- C. Machines describe their data in a model you browse.
- D. It runs only on boards with no operating system.

*Choose one.*

**9.** On the Pi, why run the gateway as a user with no sudo?

- A. A hacked gateway then can't take over the Pi.
- B. Node.js refuses to run as root on a Pi Zero 2 W at all.
- C. systemd can't restart a program run as root.
- D. It makes the gateway start a little faster.

*Choose one.*

**10.** Moving a device behind a gateway should go through which path?

- A. A setting changed by hand on the gateway itself, then restarted.
- B. A command through the gate, recorded in the audit.
- C. A message from the board asking to be moved.
- D. A change to the board's firmware and a reflash.

*Choose one.*

**11.** A gateway sends a reading for a device it doesn't hold. What should the twin do?

- A. Store it, since the gateway's key is valid.
- B. Refuse it and record the attempt in the audit.
- C. Store it under the device the gateway holds.
- D. Forward it to the device's real gateway.

*Choose one.*

**12.** Where would an MHS driver for an older machine most likely run at this site?

- A. On the gateway beside the machine.
- B. On the ESP32-S3 inside the flour store.
- C. In the model, which reads the machine's screen.
- D. In the twin, which talks to the machine directly.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** A gateway earns its place with many devices and weak links. A is wrong: two boards can dial the cloud fine. B is wrong: the model isn't in the device loop. C is wrong: a dashboard doesn't need a gateway. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [34.3 How work arrives](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/).

2. **B.** The gateway is a check at the site. A is wrong: clamping hides a wrong command. C is wrong: relying on one layer drops a check. D is wrong: approval can't lift a limit. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

3. **A.** Separate identities limit the blast radius. B is wrong: the gateway never signs for a person. C is wrong: key length isn't the reason. D is wrong: it must never reach another tenant. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/).

4. **C.** One door: the gateway listens to the twin only. A is wrong: the bakery's network isn't trusted. B is wrong: a key on a page is a stolen key. D is wrong: it shouldn't listen locally at all. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

5. **D.** The gateway adds a check; it moves none. A is wrong: the twin's check isn't replaced. B is wrong: the board is check 3. C is wrong: the model is never a check. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

6. **C.** Reflexes work with no link above them. A is wrong: the twin can't reach the board now. B is wrong: the model isn't in the reflex loop. D is wrong: the board is still safe alone. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

7. **D.** Commands carry a lifetime; nothing stale runs. A is wrong: approval doesn't make it fresh. B is wrong: state alone doesn't revive it. C is wrong: an expired command is gone, not pending. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

8. **C.** OPC UA is a browsable information model. A is wrong: it has security, which must be set up. B is wrong: MHS hasn't published a transport. D is wrong: it runs on PCs and PLCs too. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

9. **A.** Least privilege on the machine too. B is wrong: Node runs as root if you let it. C is wrong: systemd can restart root programs. D is wrong: speed isn't the reason. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

10. **B.** Who carries a device is a governed decision. A is wrong: a local change bypasses the gate. C is wrong: a board can't move itself. D is wrong: reflashing isn't how routing changes. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/).

11. **B.** A key carries only its own devices. A is wrong: a valid key isn't permission for every device. C is wrong: relabelling corrupts the record. D is wrong: forwarding trusts an unproven claim. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [18.10 Where the tenant comes from](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/where-the-tenant-comes-from/).

12. **A.** MHS drivers usually sit on a computer beside the device. B is wrong: the board doesn't hold the machine. C is wrong: the model isn't a driver. D is wrong: the twin can't reach a local machine. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

</details>

## Submission checklist

- [ ] `gateway/` with its own key, tests passing
- [ ] The twin's gateway role, with tests
- [ ] `GATEWAY.md` with the comparison
- [ ] The gateway kill test logged
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-22-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [Kit and costs](../docs/kit-and-costs.md)
- [What MHS is today](../docs/what-mhs-is-today.md)

---

[← Step 21](../step-21-capstone-i-the-physical-factory/README.md) · [Roadmap](../README.md#roadmap) · [Step 23 →](../step-23-devices-that-cant-use-wifi/README.md)
