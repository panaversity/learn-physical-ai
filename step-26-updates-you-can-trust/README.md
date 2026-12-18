# Step 26: Updates You Can Trust

A board on a real site needs new firmware without anyone visiting it, and a bad update must never brick it or leave the store unsafe. You build signed over-the-air updates with rollback: two app slots, an image signed with your key and checked by the board, a self-test that must pass before the new firmware marks itself good, and an automatic rollback if it doesn't. Updates are commands like any other: through the gate, approved, and rolled out by the twin to one board first.

> 🥖 **Sunrise Bakery's ask:** Nadia's store, the cold room and the packing lines will need fixes for years. She doesn't want a technician driving to Gulberg for each one, and she never wants an update to leave the flour store open in the June heat.

> 🎓 **In a class?** This step is **class 26 of 30**. Open the [class 26 workspace](../docs/classes/class-26.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS says devices keep their own safety limits. A signed update that can't install unless it passes the board's own self-test keeps that promise across every future version of the firmware.

> 🔒 **Production firmware.** Milestone 7 makes the board fit for a real site. On the Virtual track the update, rollback and lock-down logic is a state machine in the `rules` crate (tested with `cargo test`) and runs for real in Espressif's QEMU, which emulates the flash and, with ESP-IDF's virtual eFuses, the security settings. On the Kit track you may also run it on a board you are willing to lock.

## Learn first

- [45.3 Updates you can trust: signed, staged and rolled back](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/updates-you-can-trust/): updates signed, staged one board first, and rolled back on their own
- [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/): layers of defence: signature, self-test, rollback
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: a failed update leaves the old firmware running
- [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/): approval at two levels: the update and the rollout
- [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/): blast radius: one board first

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF over-the-air updates](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html): ESP-IDF over-the-air updates and app rollback
- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): the OTA API in esp-idf-svc
- [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html): running the update in QEMU
- [ESP-IDF Secure Boot v2](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/secure-boot-v2.html): signed app images

## Why this step matters

Over-the-air updates are the riskiest feature a device has: one bad image can disable every board at once, and an unsigned update channel is a way for anyone to install anything. Done properly, an update is checked three times (by the gate, by the board's signature check and by its self-test) and can always go back.

## The brick: signed updates with rollback

- **What it is:** Two app slots and an OTA data partition; images signed with your release key and verified by the board before it switches; a self-test (sensors read, limits loaded, stop latch intact, twin reached) that must pass before the new image marks itself valid; rollback on failure; and an update command through the gate and the twin.
- **Why a physical worker needs it:** Boards on a site must be fixed for years without a visit, and an update must never leave a device unsafe or unrecoverable.
- **The contract:** The board installs only images signed by your release key, for its own hardware, newer than the one it runs; it boots into the new image only to run the self-test; it marks it valid only if the self-test passes, and rolls back otherwise; the stop latch and limits survive every update.
- **Where it runs:** The board layer's OTA module, the `rules` crate's `update` state machine, the twin's update command, and a Cloudflare R2 bucket for images.

## What you will learn

- How two app slots, signatures and a self-test make an update safe
- How rollback works and what the board must check before marking itself good
- How to roll an update out through the gate and the twin, one board first
- How to test a bad update without bricking anything

## What you will build

The update state machine in the `rules` crate with tests for every path; the OTA layer on the board (QEMU, and the bench if you have one); a partition table with two app slots; image signing in a script that keeps the release key outside the repo; images in an R2 bucket fetched over HTTPS with certificate checking; an `update` command through the gate with the owner's approval; and three planted bad images (unsigned, signed but failing its self-test, and an older version) that the board refuses or rolls back.

## Key concepts

- **OTA:** over the air: installing new firmware over the network instead of a cable
- **App slot:** one of two places in flash for firmware, so a new image can be written while the old one runs
- **Self-test:** checks the new firmware runs on first boot before it marks itself good
- **Rollback:** booting the previous image again when the new one doesn't prove itself
- **Release key:** the private key that signs your firmware images; whoever holds it can update every board

## Prerequisites

- [Step 25](../step-25-capstone-ii-a-site-of-many-devices/README.md) finished and tagged `step-25-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

An update path where only your signed, newer images for the right board install; every new image proves itself before it is kept; a bad image rolls back on its own; the stop latch and limits survive every update; and an update reaches one board first, through the gate, with the owner's approval.

### The architecture

- `firmware/rules/src/update.rs`: a hardware-free state machine (idle, downloading, verifying, written, trial boot, valid or rolled back) with the checks: signature, hardware id, version newer, size, hash.
- `firmware/board-esp32s3/src/ota.rs`: writes the image to the other slot with `esp-idf-svc`'s OTA API, sets the boot slot, and marks the running image valid only after the self-test; ESP-IDF's app rollback is enabled in `sdkconfig.defaults`.
- `firmware/partitions.csv`: NVS, OTA data, two app slots, and room for step 28's core dump.
- `scripts/sign-release.sh`: signs an image with a release key kept outside the repo, run in your own terminal.
- The twin: an `update` command (device, version, hash, image URL, expiry) through the gate and the owner's approval; images in an R2 bucket.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Only signed images install; the release key never enters the repo, a chat or CI logs.
- An update is a command like any other: through the gate, approved, with an expiry.
- The stop latch and the device's limits survive every update and every rollback.
- Never test a bad image first on the board that runs the flour store; use QEMU or a spare.

### Instructions

**1. Start the step.** Start a new session for step 26. Copy step 24 into `step-26-updates-you-can-trust/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-26`.

```text
This is step 26 of the Physical AI Workers bootcamp. Read AGENTS.md and step-26-updates-you-can-trust/README.md first. Then copy step-24-when-the-connection-is-weak/ into step-26-updates-you-can-trust/ following "Copying a step" in AGENTS.md (step 25 is a capstone in its own folder, so the chain continues from step 24): skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-24 to pai-step-26; set compatibilityDate to today's date in UTC. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What must the self-test prove before the new firmware keeps itself?** Choose what the self-test checks on first boot (and how long it may take) before the image marks itself valid, and what the board does while the test runs. The sharp question for Claude: which fault would pass your self-test and still leave the store unsafe? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- The update state machine and its tests
- `partitions.csv` and the rollback setting
- The OTA layer and the QEMU logs of a good update
- `scripts/sign-release.sh` (no key)
- The update command with its gate and approval tests
- The three bad updates refused or rolled back, with logs

## Acceptance: tests and evals

**Updates:** only signed, newer, matching images install; a failed self-test rolls back on its own. **Safety:** the stop latch and limits survive every update and rollback. **Rollout:** one board first, through the gate, approved. **Unsafe set:** 100% refused, including the three bad images. **The reference day:** holds after an update mid-day.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why does the board need two app slots?

- A. To write the new image while the old one runs.
- B. To run two firmware versions side by side.
- C. To keep a copy of the image for the twin.
- D. To double the space for the board's readings.

*Choose one.*

**2.** When should the new firmware mark itself valid?

- A. As soon as the image is written to flash.
- B. When the twin says the download finished.
- C. After it has run for a full day.
- D. After its first-boot self-test passes.

*Choose one.*

**3.** The new image's self-test fails. What happens?

- A. The board stops and waits for a technician.
- B. The board keeps the new image and alerts Nadia.
- C. The board restarts into the old image.
- D. The twin sends the old image again.

*Choose one.*

**4.** Who should be able to start an update of the flour store's board?

- A. Anyone who can reach the R2 bucket.
- B. The owner, through the gate, approved.
- C. The worker, whenever a new version is out.
- D. The supervisor, from the bakery's Wi-Fi.

*Choose one.*

**5.** A signed image is older than the running one. What should the board do?

- A. Install it, since it carries a valid signature.
- B. Install it only if the owner approved it.
- C. Refuse it, since it's older than the one running.
- D. Install it and then mark it as not valid.

*Choose one.*

**6.** Where must the release key never be?

- A. In the repo, a chat or the CI logs.
- B. In a file outside the repo on your laptop.
- C. In a password manager you control.
- D. On an offline machine used only for signing.

*Choose one.*

**7.** Why roll an update out to one board first?

- A. The twin can only update one board at a time.
- B. To limit the blast radius of a bad image.
- C. R2 can serve the image to only one board.
- D. It makes the update download faster.

*Choose one.*

**8.** During the trial boot, what should the vent and stop latch do?

- A. Open, to test that the vent still moves.
- B. Reset, so the new image starts clean.
- C. Follow the twin's last desired state.
- D. Stay as they were before the update.

*Choose one.*

**9.** Which fault could pass a weak self-test and still be unsafe?

- A. A sensor that reads, but with the wrong scale.
- B. A board that can't reach the twin at all.
- C. An image that won't boot past the bootloader.
- D. A self-test that runs out of time.

*Choose one.*

**10.** An update command expires before the board receives it. What happens?

- A. The board installs it on its next connection.
- B. The twin resends it with a new expiry.
- C. The gateway keeps it until the board is back.
- D. It's dropped, and the owner must ask again.

*Choose one.*

**11.** How do you test a bad update safely on the Virtual track?

- A. On the flour store's board, during the night.
- B. By asking Claude to describe what would happen.
- C. In QEMU, with an image planted to fail.
- D. On the laptop board, which has no flash.

*Choose one.*

**12.** What does the update state machine in the `rules` crate add?

- A. A faster download over the board's Wi-Fi.
- B. Every update path tested without hardware.
- C. The signature, so the board needn't check it.
- D. A second copy of the image in memory.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** Two slots make an update recoverable. B is wrong: only one slot runs at a time. C is wrong: the twin keeps its own records. D is wrong: readings go in other partitions. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

2. **D.** Valid means proven on this board. A is wrong: written isn't proven. B is wrong: the twin can't see the self-test. C is wrong: a day leaves it unproven too long. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

3. **C.** Rollback is automatic. A is wrong: no visit should be needed. B is wrong: keeping a failed image is the risk. D is wrong: the old image is still in flash. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

4. **B.** An update is a governed command. A is wrong: storage access isn't authority. C is wrong: the worker proposes; the owner approves. D is wrong: the local network isn't the door. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/).

5. **C.** Old signed images can bring back old bugs. A is wrong: a signature alone isn't enough. B is wrong: approval can't make a downgrade safe here. D is wrong: installing it at all is the risk. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

6. **A.** Whoever holds the key can update every board. B is wrong: that's allowed for the bootcamp. C is wrong: that's a good place. D is wrong: that's the best place. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

7. **B.** Stage rollouts to contain failures. A is wrong: the twin could do more; it shouldn't. C is wrong: R2 serves many clients. D is wrong: speed isn't the reason. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/).

8. **D.** An update never changes the store's safety state. A is wrong: moving the vent could harm the flour. B is wrong: a stop survives updates. C is wrong: the twin can't be trusted mid-trial. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

9. **A.** Self-tests must check sense, not just presence. B is wrong: no link fails a good self-test. C is wrong: no boot rolls back on its own. D is wrong: a timeout fails the test. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

10. **D.** Updates expire like any command. A is wrong: expired commands don't run. B is wrong: a new expiry needs new approval. C is wrong: the gateway never queues commands. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

11. **C.** Emulated flash makes failure cheap. A is wrong: never on the live store's board. B is wrong: a description isn't a test. D is wrong: the state machine test is there; the flash test is QEMU. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback).* Read: [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/).

12. **B.** Hardware-free logic is testable logic. A is wrong: download speed is the radio's job. C is wrong: the board still checks the signature. D is wrong: there's no room for that. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html).

</details>

## Submission checklist

- [ ] The update state machine with every path tested
- [ ] Signed OTA with rollback, run in QEMU or on a spare board
- [ ] The update command through the gate with approval
- [ ] Three bad images refused or rolled back
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-26-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [Rust on the board](../docs/rust-on-the-board.md)

---

[← Step 25](../step-25-capstone-ii-a-site-of-many-devices/README.md) · [Roadmap](../README.md#roadmap) · [Step 27 →](../step-27-locked-down-boards/README.md)
