# Class 23: Devices that can't use Wi-Fi

**Steps:** [Step 23](../../step-23-devices-that-cant-use-wifi/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The gateway gets a proper local network for its devices: a Mosquitto MQTT broker with TLS, a password per device and topic rules, so each device can publish only its own readings and receive only its own commands. Your board moves onto MQTT behind it, and a Bluetooth LE battery tag in a delivery crate, which has no Wi-Fi at all, reaches the twin through the gateway.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 23:** [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/); [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/); [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/); [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/); [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

**New words:** **MQTT**, a small publish-and-subscribe protocol where devices send messages to topics on a broker; **broker**, the program (here Mosquitto) that receives each message and passes it to whoever may subscribe; **ACL**, access-control list: which user may publish or subscribe to which topics; **BLE advertising**, a Bluetooth LE device broadcasting a short packet, such as a reading, without a connection.

**What you will learn:**

- How to secure Mosquitto with TLS, a password per device and topic rules
- How to move the board from a WebSocket to MQTT without changing the rules crate
- How a battery BLE device reaches the twin through the gateway
- How to test that one device can't read or command another

**Your design call:** step 23, how will you name topics, and what can each device reach? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md), your own terminal for keys and long-running jobs (QEMU, the serial monitor) and the Raspberry Pi Zero 2 W, or your laptop on the Virtual track.

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 23, instruction 1 |
| 0:30 | Make your design call and commit it | Step 23, instruction 2 |
| 0:55 | Install and lock down Mosquitto | Step 23, instruction 3 |
| 1:20 | Give each device a password and its own topics | Step 23, instruction 4 |
| 1:45 | Move the boards onto MQTT | Step 23, instruction 5 |
| 2:10 | Bring the crate tags in over BLE | Step 23, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 23: Devices That Can't Use Wi-Fi

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-23-devices-that-cant-use-wifi/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

A broker where each device is confined to its own topics and only the gateway can command, the boards on MQTT with their rules unchanged, the crate tags reaching the twin through the gateway, and the reference day and unsafe set still holding.

#### The architecture

- `gateway/broker/mosquitto.conf`: a TLS listener on the site network only, no anonymous access, a password file and an ACL file.
- ACL: device `flour-store` may publish `site/gulberg/flour-store/readings` and subscribe `site/gulberg/flour-store/commands`; the gateway alone may publish to `.../commands`; no device gets `#`.
- `gateway/src/mqtt.ts`: the gateway's MQTT client, checking every reading with Zod before it goes up.
- `gateway/src/ble/`: reads the tags' advertisements and turns them into readings with ids; on the Virtual track a simulated advertiser plays them.
- The board: an MQTT layer with `esp-idf-svc`'s MQTT client over TLS; the rules crate doesn't change.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- No anonymous access and no `#` subscription for any device.
- The broker listens on the site network only, never the internet.
- Device passwords are generated in your own terminal into the password file; never in a chat, a commit or the Wokwi project.
- A reading from the broker is untrusted until the gateway's Zod check and the twin's check pass.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 23. Copy step 22 into `step-23-devices-that-cant-use-wifi/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-23` and a new gateway key.

```text
This is step 23 of the Physical AI Workers bootcamp. Read AGENTS.md and step-23-devices-that-cant-use-wifi/README.md first. Then copy step-22-the-gateway-on-a-raspberry-pi/ into step-23-devices-that-cant-use-wifi/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-22 to pai-step-23; set compatibilityDate to today's date in UTC. Start step-23-devices-that-cant-use-wifi/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How will you name topics, and what can each device reach?** Design the topic tree and the ACL for the Gulberg site: the two boards, the cold-room door and the two crate tags (which go through the gateway, not the broker). The sharp question for Claude: which topic rule would let a stolen proofing-room board do harm to the flour store? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: connect to their broker without a password, publish on another device's topic, or replay an old message after their link comes back, and see whether the gateway refuses it. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 23: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 23 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 23 before I commit.
```

## Home work after class 23

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 23: instructions 7 to 10, word for word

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

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 23.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 24](class-24.md)'s page.

---

← [Class 22](class-22.md) · [All classes](README.md) · [Class 24](class-24.md) →
