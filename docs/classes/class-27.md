# Class 27: Locked-down boards

**Steps:** [Step 27](../../step-27-locked-down-boards/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** A board on a site can be picked up, carried away and read. This step locks it down: secure boot so it runs only your signed firmware, flash encryption so its key and settings can't be read off the chip, a key per device made and registered at the bench, and debug and download access closed.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 27:** [45.4 Locked-down boards and a fleet you can watch](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/locked-down-boards-and-a-fleet/); [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/); [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/); [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/); [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/).

**New words:** **secure boot**, the chip checks the bootloader's and app's signatures and refuses to run anything you didn't sign; **flash encryption**, the chip encrypts what is stored in flash, so reading the chip gives nothing useful; **eFuse**, a one-time bit in the chip; once burned, it can't be changed back; **provisioning**, giving a new board its identity at the bench: its key, its registration and its locked settings; **virtual eFuses**, an ESP-IDF setting that keeps eFuse values in flash for testing, so nothing real is burned.

**What you will learn:**

- How secure boot and flash encryption protect a board, and what they don't
- How to provision a key per device at the bench and register it
- How to close debug and download access, and what that costs you
- How to rehearse irreversible settings safely

**Your design call:** step 27, what will you lock on a real board, and what will you leave open? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md), your own terminal for keys and long-running jobs (QEMU, the serial monitor) and the Raspberry Pi Zero 2 W, or your laptop on the Virtual track.

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 27, instruction 1 |
| 0:30 | Make your design call and commit it | Step 27, instruction 2 |
| 0:55 | Read before you lock | Step 27, instruction 3 |
| 1:20 | Rehearse secure boot and flash encryption | Step 27, instruction 4 |
| 1:45 | Encrypt the board's secrets | Step 27, instruction 5 |
| 2:10 | Provision a key per device | Step 27, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 27: Locked-Down Boards

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-27-locked-down-boards/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

A board that runs only your signed firmware, keeps its secrets encrypted, has its own key made on the board, has debug and download access closed, and that is useless to whoever steals it, all rehearsed without burning a real eFuse unless you chose to.

#### The architecture

- `sdkconfig.defaults` (rehearsal): secure boot and flash encryption in development mode with virtual eFuses; `sdkconfig.release` (documented, not used on a real board by default): release mode, JTAG off, ROM download secure.
- `firmware/provision/`: a runbook and a script that, on a new board, makes its key on the board, stores it in encrypted NVS, sends the public key to the twin to register, and prints the device id.
- The twin: registered public keys; a revoke that cuts a board off at once; a board's key can't be re-registered under another device.
- `SECURITY.md`: each setting, what it stops, what it doesn't, and whether it can be undone.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- No real eFuse is burned unless you wrote that decision in `NOTES.md` and it's a spare board, never the flour store's.
- A device's private key is made on the board and never leaves it.
- The release key and any secure-boot key stay outside the repo, chats and CI logs.
- A stolen board is revoked in the twin before anything else is done.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 27. Copy step 26 into `step-27-locked-down-boards/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-27`.

```text
This is step 27 of the Physical AI Workers bootcamp. Read AGENTS.md and step-27-locked-down-boards/README.md first. Then copy step-26-updates-you-can-trust/ into step-27-locked-down-boards/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-26 to pai-step-27; set compatibilityDate to today's date in UTC. Start step-27-locked-down-boards/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What will you lock on a real board, and what will you leave open?** For the boards you'd ship to Sunrise, decide which settings go to release mode (secure boot, flash encryption, JTAG, ROM download) and which stay in development mode, and what you'd do if a board then needs repair. The sharp question for Claude: what can you no longer do to a locked board, and how will you support Sunrise without it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 27 in the Decisions table of step-27-locked-down-boards/NOTES.md. The question is: What will you lock on a real board, and what will you leave open? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Read before you lock.

```text
Read ESP-IDF's Secure Boot v2 and flash encryption pages for the ESP32-S3 as they are today. Explain to me, in plain words: what each one stops and doesn't, which eFuses each burns, what development and release mode mean, and which steps can never be undone. Then quiz me with five questions before we change anything.
```

**4.** Rehearse secure boot and flash encryption.

```text
Turn on secure boot and flash encryption in development mode with ESP-IDF's virtual eFuses in sdkconfig.defaults, sign the bootloader and app with keys kept outside the repo, and run it in QEMU. Show me: a signed image boots, an unsigned image is refused, and a dump of the emulated flash doesn't show the Wi-Fi password or the device key in plain text.
```

**5.** Encrypt the board's secrets.

```text
Move the device key and the Wi-Fi settings into encrypted NVS. Write a test in QEMU that reads the NVS partition from the flash image and shows nothing readable. Make sure the stop latch and limits still load after the change.
```

**6.** Provision a key per device.

```text
Write firmware/provision/ with a runbook and a script: on a new board, make its key pair on the board, store the private key in encrypted NVS, send only the public key to the twin to register, and print the device id. Add twin tests: the same public key can't be registered twice, and a revoked board is refused at once. Run the provisioning in QEMU twice and show two different keys.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: give their board an unsigned image or one that fails its self-test, or read their emulated flash for a key, and see whether the board refuses or rolls back. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 27: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 27 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 27 before I commit.
```

## Home work after class 27

Plan about 3 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 27: instructions 7 to 10, word for word

**7.** Close debug and download access in the rehearsal.

```text
In the rehearsal configuration, close JTAG and set ROM download mode to secure. Show me in QEMU what still works (a signed OTA update) and what no longer does (reading flash over the serial port, loading code over JTAG). Write sdkconfig.release for real boards and explain each line, but don't flash it anywhere.
```

**8.** Drill a stolen board.

```text
Simulate a stolen flour-store board: its key used from another network, its flash dumped, and an attempt to flash it with unsigned firmware. Show me what each attempt gets, revoke the board in the twin, show that it's cut off, and provision a replacement. Write the drill in SECURITY.md and add the attempts to tests/redteam/.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-27-locked-down-boards. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-27-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 27.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 28](class-28.md)'s page.

---

← [Class 26](class-26.md) · [All classes](README.md) · [Class 28](class-28.md) →
