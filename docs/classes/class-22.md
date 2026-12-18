# Class 22: The gateway on a Raspberry Pi

**Steps:** [Step 22](../../step-22-the-gateway-on-a-raspberry-pi/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** A site of many devices gets one gateway: a small TypeScript program on Node.js that runs on a Raspberry Pi Zero 2 W, or on your laptop on the Virtual track. It dials the same site twin with its own key, speaks for the devices behind it, and adds a check at the site, while nothing above it changes: the gate and the twin still decide.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 22:** [45.1 Why a gateway: many devices, and devices without Wi-Fi](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/why-a-gateway/); [34.3 How work arrives](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/); [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/); [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/); [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

**New words:** **gateway**, a small computer at the site that speaks for several devices to the cloud, and adds its own check; **speaks for**, the twin accepts a device's readings through the gateway only if the gateway's key is allowed to carry that device; **check at the site**, the gateway refuses a command that breaks a device's limits before it reaches the device, as well as the gate and twin above it; **OPC UA**, a published industrial standard in which machines describe their data and services in a model clients can browse.

**What you will learn:**

- When a site needs a gateway and when a board should dial the cloud itself
- How a gateway connects to the twin with its own key and speaks for devices
- How to keep the twin's check above the gateway and add a check at the site
- How OPC UA, MQTT and MHS differ, and which job each fits

**Your design call:** step 22, which devices go behind the gateway, and which keep dialling the cloud? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md), your own terminal for keys and long-running jobs (QEMU, the serial monitor) and the Raspberry Pi Zero 2 W, or your laptop on the Virtual track.

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 22, instruction 1 |
| 0:30 | Make your design call and commit it | Step 22, instruction 2 |
| 0:55 | Set up the gateway machine | Step 22, instruction 3 |
| 1:20 | Give the twin a gateway role | Step 22, instruction 4 |
| 1:45 | Write the gateway | Step 22, instruction 5 |
| 2:10 | Issue the gateway's key in your own terminal | Step 22, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 22: The Gateway on a Raspberry Pi

Today: instructions 1 to 6; instructions 7 to 11 at home. The [step itself](../../step-22-the-gateway-on-a-raspberry-pi/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

A gateway with its own revocable key that speaks only for the devices the twin allows, refuses any command outside a device's limits, takes no commands from the local network, and leaves the flour store's reference day and unsafe set holding with the board behind it.

#### The architecture

- `gateway/src/`: TypeScript on Node.js 24, Zod 4 for every message; one secure WebSocket to the twin (certificate checking on, backoff on reconnect), a device registry loaded from the twin, the reference files it checks against, and a local link to its devices.
- The twin: a new `gateway` role in its device registry; each device marked direct or behind a gateway; a gateway's key may carry only its own devices' readings and commands.
- The board: takes commands only from its gateway's local link when behind one, still checks its own limits and keeps its stop latch.
- Kit track: `gateway/deploy/` with a systemd unit for the Pi, a dedicated user with no sudo, and the key in a file only that user can read. Virtual track: the same program on your laptop.
- `GATEWAY.md`: why this site needs one, what it checks, what it can never do, and the OPC UA, MQTT and MHS comparison.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- The gateway adds a check; it never replaces the gate or the twin, and never approves anything.
- The gateway takes commands only from the twin, never from the local network or a local web page.
- The gateway's key can carry only its own devices; a device moved behind it is moved in the twin first.
- No Wi-Fi password, gateway key or device key in a file you commit, a chat or a photo of the Pi.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 22. Copy step 20 into `step-22-the-gateway-on-a-raspberry-pi/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-22`. Capstone I stays where it is.

```text
This is step 22 of the Physical AI Workers bootcamp. Read AGENTS.md and step-22-the-gateway-on-a-raspberry-pi/README.md first. Then copy step-20-prove-it-works/ into step-22-the-gateway-on-a-raspberry-pi/ following "Copying a step" in AGENTS.md (step 21 is a capstone in its own folder, so the chain continues from step 20): skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-20 to pai-step-22; set compatibilityDate to today's date in UTC. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which devices go behind the gateway, and which keep dialling the cloud?** For the Gulberg site (the flour store's board, the proofing room's board, the cold-room door and the two crate tags), decide which devices go behind the gateway and which stay direct, and what happens to each if the gateway itself dies. The sharp question for Claude: which device, behind the gateway, becomes less safe than it was when it dialled the cloud alone? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: connect to their broker without a password, publish on another device's topic, or replay an old message after their link comes back, and see whether the gateway refuses it. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 22: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 22 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 22 before I commit.
```

## Home work after class 22

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 22: instructions 7 to 11, word for word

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

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 22.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 23](class-23.md)'s page.

---

← [Class 21](class-21.md) · [All classes](README.md) · [Class 23](class-23.md) →
