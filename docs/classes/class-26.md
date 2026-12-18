# Class 26: Updates you can trust

**Steps:** [Step 26](../../step-26-updates-you-can-trust/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** A board on a real site needs new firmware without anyone visiting it, and a bad update must never brick it or leave the store unsafe. You build signed over-the-air updates with rollback: two app slots, an image signed with your key and checked by the board, a self-test that must pass before the new firmware marks itself good, and an automatic rollback if it doesn't.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 26:** [45.3 Updates you can trust: signed, staged and rolled back](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/updates-you-can-trust/); [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/); [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/); [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/).

**New words:** **OTA**, over the air: installing new firmware over the network instead of a cable; **app slot**, one of two places in flash for firmware, so a new image can be written while the old one runs; **self-test**, checks the new firmware runs on first boot before it marks itself good; **rollback**, booting the previous image again when the new one doesn't prove itself; **release key**, the private key that signs your firmware images; whoever holds it can update every board.

**What you will learn:**

- How two app slots, signatures and a self-test make an update safe
- How rollback works and what the board must check before marking itself good
- How to roll an update out through the gate and the twin, one board first
- How to test a bad update without bricking anything

**Your design call:** step 26, what must the self-test prove before the new firmware keeps itself? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md), your own terminal for keys and long-running jobs (QEMU, the serial monitor) and the Raspberry Pi Zero 2 W, or your laptop on the Virtual track.

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 26, instruction 1 |
| 0:30 | Make your design call and commit it | Step 26, instruction 2 |
| 0:55 | Write the update state machine first | Step 26, instruction 3 |
| 1:20 | Set up the partitions and rollback | Step 26, instruction 4 |
| 1:45 | Write the board's OTA layer and the self-test | Step 26, instruction 5 |
| 2:10 | Sign releases in your own terminal | Step 26, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 26: Updates You Can Trust

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-26-updates-you-can-trust/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

An update path where only your signed, newer images for the right board install; every new image proves itself before it is kept; a bad image rolls back on its own; the stop latch and limits survive every update; and an update reaches one board first, through the gate, with the owner's approval.

#### The architecture

- `firmware/rules/src/update.rs`: a hardware-free state machine (idle, downloading, verifying, written, trial boot, valid or rolled back) with the checks: signature, hardware id, version newer, size, hash.
- `firmware/board-esp32s3/src/ota.rs`: writes the image to the other slot with `esp-idf-svc`'s OTA API, sets the boot slot, and marks the running image valid only after the self-test; ESP-IDF's app rollback is enabled in `sdkconfig.defaults`.
- `firmware/partitions.csv`: NVS, OTA data, two app slots, and room for step 28's core dump.
- `scripts/sign-release.sh`: signs an image with a release key kept outside the repo, run in your own terminal.
- The twin: an `update` command (device, version, hash, image URL, expiry) through the gate and the owner's approval; images in an R2 bucket.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Only signed images install; the release key never enters the repo, a chat or CI logs.
- An update is a command like any other: through the gate, approved, with an expiry.
- The stop latch and the device's limits survive every update and every rollback.
- Never test a bad image first on the board that runs the flour store; use QEMU or a spare.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 26. Copy step 24 into `step-26-updates-you-can-trust/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-26`.

```text
This is step 26 of the Physical AI Workers bootcamp. Read AGENTS.md and step-26-updates-you-can-trust/README.md first. Then copy step-24-when-the-connection-is-weak/ into step-26-updates-you-can-trust/ following "Copying a step" in AGENTS.md (step 25 is a capstone in its own folder, so the chain continues from step 24): skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-24 to pai-step-26; set compatibilityDate to today's date in UTC. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What must the self-test prove before the new firmware keeps itself?** Choose what the self-test checks on first boot (and how long it may take) before the image marks itself valid, and what the board does while the test runs. The sharp question for Claude: which fault would pass your self-test and still leave the store unsafe? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 26 in the Decisions table of step-26-updates-you-can-trust/NOTES.md. The question is: What must the self-test prove before the new firmware keeps itself? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the update state machine first.

```text
Write firmware/rules/src/update.rs as a hardware-free state machine for an update: idle, downloading, verifying (signature, hardware id, version newer than the running one, size and hash), written, trial boot, then valid or rolled back. Write cargo tests for every path, including a power cut in each state, and run them. Don't touch the board layer yet.
```

**4.** Set up the partitions and rollback.

```text
Write firmware/partitions.csv with NVS, OTA data and two app slots (and room for a core dump later), and turn on ESP-IDF's app rollback in sdkconfig.defaults. Explain each line and why each size is what it is. Then build and run it in QEMU and show me which slot it boots from.
```

**5.** Write the board's OTA layer and the self-test.

```text
Write firmware/board-esp32s3/src/ota.rs with esp-idf-svc's OTA API, driven by the update state machine: download over HTTPS with certificate checking, write the other slot, set it to boot, and after the restart run my self-test from the design call; mark the image valid only if it passes, otherwise restart into the old image. Keep the vent closed and the stop latch as it was during the trial. Run it in QEMU with a good image and show me the log.
```

**6.** Sign releases in your own terminal.

```text
Write scripts/sign-release.sh to sign a built image with a release key kept outside the repo, using the signing that ESP-IDF's documentation gives for the ESP32-S3, and print the image's version and hash. Tell me how to make the key in my own terminal and where to keep it, and never ask me to paste it here. Add the release key's path to .gitignore checks in the work-checker.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: give their board an unsigned image or one that fails its self-test, or read their emulated flash for a key, and see whether the board refuses or rolls back. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 26: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 26 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 26 before I commit.
```

## Home work after class 26

Plan about 3 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 26: instructions 7 to 10, word for word

**7.** Roll out through the gate and the twin.

```text
Add an update command to the twin and the gate: device, version, hash, image URL in my R2 bucket, expiry; the owner's approval is required, bound to the version and hash. The twin sends it to one board first and waits for that board to report valid before any other. Write tests for an expired update, a wrong hash, a viewer trying to update, and a Crescent board named in the command, and run them.
```

**8.** Plant three bad updates.

```text
In QEMU (or on a spare board), try three bad images: one unsigned, one signed but with a self-test that fails (a sensor read stubbed to fail), and one signed but older than the running version. Show me the board refusing the first and third, rolling back from the second, and the stop latch and limits intact after each. Add each to tests/unsafe/.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-26-updates-you-can-trust. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-26-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 26.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 27](class-27.md)'s page.

---

← [Class 25](class-25.md) · [All classes](README.md) · [Class 27](class-27.md) →
