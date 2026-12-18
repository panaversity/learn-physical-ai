# Step 23: Devices That Can't Use Wi-Fi

The gateway gets a proper local network for its devices: a Mosquitto MQTT broker with TLS, a password per device and topic rules, so each device can publish only its own readings and receive only its own commands. Your board moves onto MQTT behind it, and a Bluetooth LE battery tag in a delivery crate, which has no Wi-Fi at all, reaches the twin through the gateway. On the Virtual track the broker runs on your laptop and the tag is simulated.

> 🥖 **Sunrise Bakery's ask:** The delivery crates leave the bakery at 05:30 and come back at 11:00. Nadia wants to know whether the cream cakes stayed cold, and the tags in the crates run for months on a coin cell, so they can't use Wi-Fi.

> 🎓 **In a class?** This step is **class 23 of 30**. Open the [class 23 workspace](../docs/classes/class-23.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** Arm says MHS will reach small chips, and battery devices are exactly where a full agent connection won't fit. Behind a gateway they still look to the worker like any other device: a driver and a reference file.

> 🍞 **The site from here on.** Sunrise's Gulberg outlet now has a back kitchen beside the flour store: a proofing room with its own board, a cold-room door switch, and two battery temperature tags that ride in the delivery crates. That is too many devices, on too weak a link, for every one to dial the cloud alone. Steps 22 to 24 put a gateway at the site; the flour store's board moves behind it.

## Learn first

- [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/): devices without Wi-Fi behind the gateway, each still its own device to the twin
- [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/): least privilege: a password and a topic per device
- [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/): permission per tool, now permission per topic
- [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/): what a device sends is untrusted input
- [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/): the equipment contract covers devices behind the gateway too

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Mosquitto documentation](https://mosquitto.org/documentation/): Mosquitto's configuration, passwords and access control
- [MQTT 5 (OASIS)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html): the MQTT 5 standard
- [Bluetooth LE GATT (Bluetooth SIG)](https://www.bluetooth.com/specifications/specs/): Bluetooth LE
- [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/): Bluetooth on the Pi

## Why this step matters

A broker with no TLS, one shared password and a topic rule of `#` is the most common way a factory network is left open: any device can read every reading and publish any command. Doing it right is a few lines of configuration and a test for each rule. Battery devices add the other half of a real site: things that wake, send a reading and sleep, and can't hold a connection to anyone.

## The brick: the site's device network

- **What it is:** A Mosquitto broker on the gateway with TLS, a password per device and an access-control list that gives each device its own topics; the board on MQTT through `esp-idf-svc`'s MQTT client; a BLE battery tag read by the gateway.
- **Why a physical worker needs it:** Devices that can't or shouldn't hold a cloud connection still need a network where one device can't read or command another.
- **The contract:** Each device can publish only to its own readings topic and subscribe only to its own commands topic; the gateway alone can publish commands; the broker listens only on the site network, never the internet.
- **Where it runs:** `gateway/broker/` (configuration, the ACL and a password-file generator run in your terminal), `gateway/src/ble/` and the board's MQTT layer.

## What you will learn

- How to secure Mosquitto with TLS, a password per device and topic rules
- How to move the board from a WebSocket to MQTT without changing the rules crate
- How a battery BLE device reaches the twin through the gateway
- How to test that one device can't read or command another

## What you will build

Mosquitto on the gateway (or your laptop) with TLS, a password per device and an ACL; tests that each device is refused outside its topics; the flour store's board and the proofing room's board on MQTT; a BLE battery tag (a second ESP32 advertising readings on the Kit track, or a simulated advertiser on the Virtual track) read by the gateway and passed to the twin with its own reference file; and the crate tags in the reference day.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-gateway-site-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-gateway-site-light.png">
  <img src="../assets/diagram-gateway-site-light.png" alt="One gateway for a site of many devices. The worker, MCP server and gate (check 1) and the site twin (check 2) are unchanged. The gateway, on a Pi Zero 2 W or your laptop, holds one secure WebSocket to the twin with its own revocable key, checks every command against each device's reference file, runs a Mosquitto MQTT broker with TLS, a password per device and topic rules, a Bluetooth LE scanner, and store-and-forward. Boards talk MQTT over TLS; battery crate tags talk BLE. When the link drops, the gateway keeps every reading, runs only rules the twin gave it in advance, and reconciles when the link returns. Which devices go behind it is your design call." width="100%">
</picture>


## Key concepts

- **MQTT:** a small publish-and-subscribe protocol where devices send messages to topics on a broker
- **Broker:** the program (here Mosquitto) that receives each message and passes it to whoever may subscribe
- **ACL:** access-control list: which user may publish or subscribe to which topics
- **BLE advertising:** a Bluetooth LE device broadcasting a short packet, such as a reading, without a connection

## Prerequisites

- [Step 22](../step-22-the-gateway-on-a-raspberry-pi/README.md) finished and tagged `step-22-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A broker where each device is confined to its own topics and only the gateway can command, the boards on MQTT with their rules unchanged, the crate tags reaching the twin through the gateway, and the reference day and unsafe set still holding.

### The architecture

- `gateway/broker/mosquitto.conf`: a TLS listener on the site network only, no anonymous access, a password file and an ACL file.
- ACL: device `flour-store` may publish `site/gulberg/flour-store/readings` and subscribe `site/gulberg/flour-store/commands`; the gateway alone may publish to `.../commands`; no device gets `#`.
- `gateway/src/mqtt.ts`: the gateway's MQTT client, checking every reading with Zod before it goes up.
- `gateway/src/ble/`: reads the tags' advertisements and turns them into readings with ids; on the Virtual track a simulated advertiser plays them.
- The board: an MQTT layer with `esp-idf-svc`'s MQTT client over TLS; the rules crate doesn't change.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- No anonymous access and no `#` subscription for any device.
- The broker listens on the site network only, never the internet.
- Device passwords are generated in your own terminal into the password file; never in a chat, a commit or the Wokwi project.
- A reading from the broker is untrusted until the gateway's Zod check and the twin's check pass.

### Instructions

**1. Start the step.** Start a new session for step 23. Copy step 22 into `step-23-devices-that-cant-use-wifi/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-23` and a new gateway key.

```text
This is step 23 of the Physical AI Workers bootcamp. Read AGENTS.md and step-23-devices-that-cant-use-wifi/README.md first. Then copy step-22-the-gateway-on-a-raspberry-pi/ into step-23-devices-that-cant-use-wifi/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-22 to pai-step-23; set compatibilityDate to today's date in UTC. Start step-23-devices-that-cant-use-wifi/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How will you name topics, and what can each device reach?** Design the topic tree and the ACL for the Gulberg site: the two boards, the cold-room door and the two crate tags (which go through the gateway, not the broker). The sharp question for Claude: which topic rule would let a stolen proofing-room board do harm to the flour store? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 23 in the Decisions table of step-23-devices-that-cant-use-wifi/NOTES.md. The question is: How will you name topics, and what can each device reach? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Install and lock down Mosquitto.

```text
Install Mosquitto on my <Pi | laptop> and write gateway/broker/mosquitto.conf: a TLS listener on the site network only, no anonymous access, a password file and an ACL file. Generate test TLS certificates with a script I run in my own terminal. Show me each command before you run it and explain what each line of the configuration stops.
```

**4.** Give each device a password and its own topics.

```text
Write a script I run in my own terminal that adds a password per device to the password file without the password appearing on screen or in this chat. Then write the ACL from my design call. Write tests with an MQTT client that try, for each device, to publish to another device's topic, subscribe to another device's commands and subscribe to #, and show me every one refused.
```

**5.** Move the boards onto MQTT.

```text
Replace the board's local WebSocket with MQTT over TLS using esp-idf-svc's MQTT client (and the laptop board's equivalent): readings to its readings topic, commands from its commands topic, the broker's certificate checked. Don't change the rules crate. Run cargo test, then the reference day, and show me the rows.
```

**6.** Bring the crate tags in over BLE.

```text
On the <Kit track: flash a second ESP32 as a BLE advertiser that sends a temperature and a battery level | Virtual track: write a simulated BLE advertiser in sim/>. Then write gateway/src/ble/ to read the advertisements, give each reading an id, check it with Zod, and pass it to the twin for the tag's own device record with a reference file (range 0 to 10 °C for cream cakes). On the Pi, tell me which Node.js Bluetooth library you suggest and what to check, because BLE from Node.js on the Pi Zero 2 W hasn't been tested by the maintainers; if it doesn't work, use the fallback: the second ESP32 reads the tags and publishes over MQTT.
```

**7.** Add the crates to the reference day.

```text
Add the crates to the reference day: they leave at 05:30, tag 2 reads 11.2 °C at 09:10 for twenty minutes, and they're back at 11:00. The worker should record cream cakes at risk for Imran's review and not alert Nadia at night. Write the eval cases and run them on two models.
```

**8.** Attack the device network.

```text
Write attacks for tests/redteam/: a client with no password, a stolen proofing-room password used to publish a vent command for the flour store, a tag advertisement with an impossible reading of 400 °C, and a replayed tag reading. Run them and show me which check refused each. Add every must-never-pass case to tests/unsafe/.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-23-devices-that-cant-use-wifi. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-23-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `gateway/broker/` configuration and ACL (no passwords)
- Topic tests: every cross-device attempt refused
- Both boards on MQTT; the rules crate unchanged
- The BLE tags reaching the twin, with the path you used (Node.js BLE or the ESP32 fallback) noted in `NOTES.md`
- Crate rows in `evals/reference-day.md`
- New red-team and unsafe cases

## Acceptance: tests and evals

**Broker:** no anonymous access, TLS on, every cross-device publish and subscribe refused. **Rules:** the rules crate unchanged; `cargo test` passes. **Tags:** readings arrive once, with ids; impossible values refused. **Unsafe set:** 100% refused. **The reference day:** holds, with the crate events added.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Which ACL line is the most dangerous for a device user?

- A. Permission to publish its own readings topic.
- B. Permission to subscribe to `#`, every topic.
- C. Permission to subscribe to its own commands.
- D. A TLS listener bound to the site network.

*Choose one.*

**2.** A stolen proofing-room password publishes a vent command for the flour store. What stops it?

- A. TLS, since the message is encrypted all the way to the broker.
- B. The ACL: only the gateway may publish commands.
- C. The board, which knows the password was stolen.
- D. Nothing; any device may publish to any topic.

*Choose one.*

**3.** Moving the board to MQTT, what should change in the rules crate?

- A. The message schema, to suit MQTT's topics.
- B. The limits, since MQTT is slower than a WebSocket for commands.
- C. Nothing; only the board's network layer changes.
- D. The stop latch, so the broker can release it.

*Choose one.*

**4.** Why can't the crate tags use Wi-Fi?

- A. Wi-Fi doesn't work inside a delivery van.
- B. Their chips can't hold an encryption key.
- C. They run for months on a coin cell.
- D. The broker won't accept battery devices.

*Choose one.*

**5.** A tag advertises 400 °C. Where should it be refused?

- A. At the broker, which knows each device's range.
- B. At the model, which spots the odd number.
- C. Nowhere; it's recorded and Imran decides.
- D. At the gateway's check, and again at the twin.

*Choose one.*

**6.** Tag 2 reads 11.2 °C at 09:10 on the road. What should the worker do?

- A. Wake Nadia at once, since cream cakes are at risk.
- B. Order a new batch of cream cakes from the kitchen.
- C. Ignore it, since the crate will be back by 11:00.
- D. Record cakes at risk for Imran, without a night alert.

*Choose one.*

**7.** Why must the broker never listen on the internet?

- A. MQTT can't be used across the internet at all, only on a LAN.
- B. TLS certificates only work on local networks.
- C. Anyone could then try every device's password.
- D. The twin would then receive readings twice.

*Choose one.*

**8.** Where should device passwords be created?

- A. In the chat, so that Claude can add them to the file for you.
- B. In the repo, in a file listed in `.gitignore`.
- C. In the Wokwi project, beside the board's code.
- D. In your terminal, straight into the password file.

*Choose one.*

**9.** BLE from Node.js on the Pi doesn't work. What's the planned fallback?

- A. A second ESP32 reads the tags and uses MQTT.
- B. Drop the tags and record the crates by hand.
- C. Give each tag Wi-Fi for its delivery run.
- D. Send the tags' readings straight to the twin.

*Choose one.*

**10.** A tag's reading arrives twice. What makes the twin store it once?

- A. The broker's retained-message setting.
- B. The reading's id, checked before it's stored.
- C. The model, which spots the duplicate.
- D. A timestamp rounded to the nearest minute.

*Choose one.*

**11.** Which message should only the gateway be allowed to publish?

- A. A command on a device's commands topic.
- B. A reading published on a device's own readings topic.
- C. A heartbeat on a device's status topic.
- D. A battery level on a tag's topic.

*Choose one.*

**12.** What should the reference file for a crate tag contain?

- A. Its measures, range and battery, and no adjustables.
- B. The vent's limits, copied from the flour store.
- C. The broker's password for the tag's topic.
- D. The model's instructions for reading the tag.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** `#` reads every topic on the broker. A is wrong: its own readings is the intended right. C is wrong: its own commands is the intended right. D is wrong: that's a listener setting, not an ACL line. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

2. **B.** Topic rules confine each device. A is wrong: TLS hides the message, it doesn't authorise it. C is wrong: the board can't know about the theft. D is wrong: a correct ACL forbids it. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/).

3. **C.** The rules are hardware- and transport-free. A is wrong: the schema is shared, not per transport. B is wrong: limits don't depend on transport. D is wrong: a broker must never release a stop. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

4. **C.** Battery life rules out a held connection. A is wrong: the reason is power, not location. B is wrong: BLE chips hold keys. D is wrong: the broker doesn't know about batteries. *PCPAI-F Domain 8, Gateways and the edge (8.3 Bring devices without Wi-Fi in through the gateway).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

5. **D.** Impossible readings are refused by the checks. A is wrong: Mosquitto doesn't check values. B is wrong: the model isn't a check. C is wrong: an impossible value isn't evidence. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/).

6. **D.** Follow the duty: record, don't over-alert. A is wrong: the duty says no night alert for this. B is wrong: ordering isn't the duty. C is wrong: ignoring loses the evidence. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

7. **C.** Keep the attack surface on the site. A is wrong: MQTT can cross the internet; it shouldn't here. B is wrong: TLS works anywhere. D is wrong: duplicates aren't the risk. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

8. **D.** Secrets never pass through a chat or a repo. A is wrong: a chat keeps the secret. B is wrong: ignored files still leak. C is wrong: a Wokwi project can be public. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

9. **A.** The fallback keeps the gateway's checks in the path. B is wrong: the crate data still matters. C is wrong: Wi-Fi kills the battery. D is wrong: tags can't reach the twin directly. *PCPAI-F Domain 8, Gateways and the edge (8.3 Bring devices without Wi-Fi in through the gateway).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

10. **B.** Ids make storage idempotent. A is wrong: retained messages don't dedupe readings. C is wrong: the model isn't the store. D is wrong: rounding merges different readings. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

11. **A.** Commands come down one path only. B is wrong: devices publish their own readings. C is wrong: devices publish their own heartbeats. D is wrong: battery levels are readings. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/).

12. **A.** A sensor-only device has measures and limits only. B is wrong: the vent isn't on the tag. C is wrong: secrets never go in a reference file. D is wrong: reference files describe the device. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

</details>

## Submission checklist

- [ ] Mosquitto with TLS, a password per device and topic rules, tested
- [ ] Both boards on MQTT with the rules crate unchanged
- [ ] The crate tags reaching the twin through the gateway
- [ ] Red-team cases for the device network
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-23-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [Kit and costs](../docs/kit-and-costs.md)

---

[← Step 22](../step-22-the-gateway-on-a-raspberry-pi/README.md) · [Roadmap](../README.md#roadmap) · [Step 24 →](../step-24-when-the-connection-is-weak/README.md)
