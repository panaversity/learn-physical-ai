# Step 27: Locked-Down Boards

A board on a site can be picked up, carried away and read. This step locks it down: secure boot so it runs only your signed firmware, flash encryption so its key and settings can't be read off the chip, a key per device made and registered at the bench, and debug and download access closed. Several of these settings are burned into eFuses and can never be undone, so you rehearse every one in QEMU and with ESP-IDF's virtual eFuses first, and lock a real board only if you choose to.

> 🥖 **Sunrise Bakery's ask:** Nadia's insurer asked what happens if someone walks out of the store with the board. She wants to know that it can't be used to reach the twin, can't be reflashed with someone else's firmware, and gives away nothing about the bakery's network.

> 🎓 **In a class?** This step is **class 27 of 30**. Open the [class 27 workspace](../docs/classes/class-27.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** Arm says devices enforce their own limits. That only holds if nobody can replace the firmware that enforces them, which is what secure boot is for.

> 🔒 **Production firmware.** Milestone 7 makes the board fit for a real site. On the Virtual track the update, rollback and lock-down logic is a state machine in the `rules` crate (tested with `cargo test`) and runs for real in Espressif's QEMU, which emulates the flash and, with ESP-IDF's virtual eFuses, the security settings. On the Kit track you may also run it on a board you are willing to lock.

> ⚠️ **eFuses can't be undone.** Burning an eFuse (enabling secure boot or flash encryption in release mode, or closing JTAG) is permanent. A mistake can leave a real board unable to boot or update forever. Every instruction in this step runs in QEMU or with virtual eFuses unless you choose, in writing in `NOTES.md`, to lock a spare board.

## Learn first

- [45.4 Locked-down boards and a fleet you can watch](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/locked-down-boards-and-a-fleet/): secure boot, flash encryption and a key per device
- [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/): least privilege: a key per device
- [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/): layers of defence on the board itself
- [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/): blast radius of a stolen board
- [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/): who is calling: the device's identity

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF Secure Boot v2](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/secure-boot-v2.html): Secure Boot v2 on the ESP32-S3
- [ESP-IDF flash encryption](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/flash-encryption.html): flash encryption, development and release modes
- [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html): NVS and its encryption
- [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html): QEMU's emulated eFuses

## Why this step matters

Every check you built assumes the board runs your firmware with your key. A stolen board with readable flash gives away the Wi-Fi password and the device key; a board that boots anything can be made to ignore its own limits. Locking it down is what makes the board's check, check 3, trustworthy.

## The brick: the locked-down board

- **What it is:** Secure boot (only your signed bootloader and app run), flash encryption (the device key, Wi-Fi settings and NVS can't be read off the chip), a key per device made at provisioning and registered with the twin, and JTAG and ROM download access closed, with a provisioning runbook.
- **Why a physical worker needs it:** A board anyone can read or reflash can't be trusted to keep its limits or its key.
- **The contract:** The board runs only images signed by your release key; its secrets are stored encrypted; each board's key is unique and revocable; a stolen board is revoked in the twin and gives away nothing usable; no step burns a real eFuse without a written decision.
- **Where it runs:** `sdkconfig.defaults` security settings, `firmware/provision/` (a bench runbook and script), the twin's device registry and `SECURITY.md`.

## What you will learn

- How secure boot and flash encryption protect a board, and what they don't
- How to provision a key per device at the bench and register it
- How to close debug and download access, and what that costs you
- How to rehearse irreversible settings safely

## What you will build

Secure boot and flash encryption configured and rehearsed in QEMU with emulated eFuses and with ESP-IDF's virtual eFuses; NVS encryption for the device key and Wi-Fi settings; a provisioning script that makes a key on each board, registers its public part with the twin and never exports the private part; JTAG and ROM download closed in the rehearsal; a stolen-board drill; and `SECURITY.md` describing what each setting stops and what is irreversible.

## Key concepts

- **Secure boot:** the chip checks the bootloader's and app's signatures and refuses to run anything you didn't sign
- **Flash encryption:** the chip encrypts what is stored in flash, so reading the chip gives nothing useful
- **eFuse:** a one-time bit in the chip; once burned, it can't be changed back
- **Provisioning:** giving a new board its identity at the bench: its key, its registration and its locked settings
- **Virtual eFuses:** an ESP-IDF setting that keeps eFuse values in flash for testing, so nothing real is burned

## Prerequisites

- [Step 26](../step-26-updates-you-can-trust/README.md) finished and tagged `step-26-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

A board that runs only your signed firmware, keeps its secrets encrypted, has its own key made on the board, has debug and download access closed, and that is useless to whoever steals it, all rehearsed without burning a real eFuse unless you chose to.

### The architecture

- `sdkconfig.defaults` (rehearsal): secure boot and flash encryption in development mode with virtual eFuses; `sdkconfig.release` (documented, not used on a real board by default): release mode, JTAG off, ROM download secure.
- `firmware/provision/`: a runbook and a script that, on a new board, makes its key on the board, stores it in encrypted NVS, sends the public key to the twin to register, and prints the device id.
- The twin: registered public keys; a revoke that cuts a board off at once; a board's key can't be re-registered under another device.
- `SECURITY.md`: each setting, what it stops, what it doesn't, and whether it can be undone.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- No real eFuse is burned unless you wrote that decision in `NOTES.md` and it's a spare board, never the flour store's.
- A device's private key is made on the board and never leaves it.
- The release key and any secure-boot key stay outside the repo, chats and CI logs.
- A stolen board is revoked in the twin before anything else is done.

### Instructions

**1. Start the step.** Start a new session for step 27. Copy step 26 into `step-27-locked-down-boards/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-27`.

```text
This is step 27 of the Physical AI Workers bootcamp. Read AGENTS.md and step-27-locked-down-boards/README.md first. Then copy step-26-updates-you-can-trust/ into step-27-locked-down-boards/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-26 to pai-step-27; set compatibilityDate to today's date in UTC. Start step-27-locked-down-boards/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What will you lock on a real board, and what will you leave open?** For the boards you'd ship to Sunrise, decide which settings go to release mode (secure boot, flash encryption, JTAG, ROM download) and which stay in development mode, and what you'd do if a board then needs repair. The sharp question for Claude: what can you no longer do to a locked board, and how will you support Sunrise without it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- The rehearsal configuration and QEMU logs: signed boots, unsigned refused, flash unreadable
- Encrypted NVS with its test
- `firmware/provision/` and two boards' different keys
- `sdkconfig.release`, explained, not flashed (unless you chose to lock a spare)
- The stolen-board drill and revocation
- `SECURITY.md`

## Acceptance: tests and evals

**Secure boot:** unsigned images refused in the rehearsal. **Secrets:** no key or password readable from the flash image. **Keys:** one per board, made on the board, revocable at once. **Unsafe set:** 100% refused, with the stolen-board attempts. **The reference day:** holds on the locked-down rehearsal board.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** What does secure boot stop?

- A. Someone reading the Wi-Fi password from flash.
- B. A stolen board's key reaching the twin.
- C. The board running firmware you didn't sign.
- D. A bad but signed image being installed.

*Choose one.*

**2.** What does flash encryption stop?

- A. Someone reading the board's secrets off the chip.
- B. The board booting firmware you didn't sign.
- C. A replayed command from the twin to the board.
- D. The board's limits being changed by the model.

*Choose one.*

**3.** Why rehearse with virtual eFuses first?

- A. QEMU can't run code that uses real eFuses.
- B. Burning a real eFuse can't be undone.
- C. Virtual eFuses are stronger than real ones.
- D. Real eFuses need a paid ESP-IDF licence.

*Choose one.*

**4.** Where should a device's private key be made?

- A. On your laptop, then copied to the board.
- B. In the twin, then sent down to the board.
- C. On the board itself, where it then stays for good.
- D. In the repo, in a file listed in `.gitignore`.

*Choose one.*

**5.** A board is stolen. What do you do first?

- A. Flash it remotely with a blank image.
- B. Change the bakery's Wi-Fi password.
- C. Revoke its key in the twin, at once.
- D. Ask the model to watch for odd readings.

*Choose one.*

**6.** What do you give up by closing JTAG on a real board?

- A. Signed updates over the air.
- B. Reading its sensors on the bench while testing.
- C. Its stop latch in flash.
- D. Debugging it with a probe for good.

*Choose one.*

**7.** Two boards report the same public key. What should the twin do?

- A. Accept both, since the key is valid.
- B. Merge them into a single device record.
- C. Ask the board which of them is real.
- D. Refuse the second registration.

*Choose one.*

**8.** Which setting should never be flashed to the flour store's board in this step?

- A. Encrypted NVS in the rehearsal build.
- B. Development-mode secure boot with virtual eFuses.
- C. The signed OTA update from step 26.
- D. Release-mode flash encryption.

*Choose one.*

**9.** A thief dumps the locked board's flash. What do they get?

- A. Encrypted data with no usable key or password.
- B. The Wi-Fi password, but not the device key.
- C. The device key, but not the Wi-Fi password.
- D. The firmware's source code in plain text.

*Choose one.*

**10.** Why does `SECURITY.md` say what each setting doesn't stop?

- A. Because the insurer requires a written list of every weakness.
- B. So nobody trusts it for more than it does.
- C. ESP-IDF won't build without the file.
- D. So the model knows which attacks to try.

*Choose one.*

**11.** Which secret must stay out of the repo, chats and CI logs?

- A. The device's public key.
- B. The secure-boot signing key.
- C. The board's device id.
- D. The firmware version number of the release.

*Choose one.*

**12.** After provisioning, what does the twin hold for each board?

- A. Its public key and device id.
- B. Its private key, for backup.
- C. Its Wi-Fi password, for support.
- D. Its secure-boot signing key.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** Secure boot checks signatures at boot. A is wrong: that's flash encryption. B is wrong: that's revocation in the twin. D is wrong: a signed bad image is caught by the self-test. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

2. **A.** Encryption protects what's stored. B is wrong: that's secure boot. C is wrong: that's ids and expiry. D is wrong: that's the gate and the board's checks. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

3. **B.** Rehearse irreversible steps. A is wrong: QEMU emulates eFuses too. C is wrong: they're for testing, not strength. D is wrong: there's no licence. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

4. **C.** A key that never leaves the board can't leak in transit. A is wrong: copies leak. B is wrong: the twin should never hold it. D is wrong: repos leak. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

5. **C.** Cut it off at the check you control. A is wrong: you can't reach a stolen board. B is wrong: useful, but second. D is wrong: watching isn't cutting off. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/).

6. **D.** Lock-down costs some repair options. A is wrong: OTA still works. B is wrong: sensors still work. C is wrong: the latch still works. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

7. **D.** Keys are unique per device. A is wrong: a valid key in two places is a clone. B is wrong: merging hides a clone. C is wrong: a clone can't be asked. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/).

8. **D.** Irreversible settings go to spares, by decision. A is wrong: that's the rehearsal. B is wrong: that's the rehearsal. C is wrong: OTA isn't a lock-down setting. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

9. **A.** Flash encryption covers everything stored. B is wrong: Wi-Fi settings are encrypted too. C is wrong: the key is encrypted too. D is wrong: source isn't on the board. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/).

10. **B.** Honest limits prevent false confidence. A is wrong: it's good practice, not a rule. C is wrong: ESP-IDF doesn't read it. D is wrong: it's for people. *PCPAI-F Domain 9, Proof (9.3 Red-team your own devices).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

11. **B.** Signing keys are the crown jewels. A is wrong: public keys are public. C is wrong: ids aren't secret. D is wrong: versions aren't secret. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

12. **A.** The twin needs only what verifies the board. B is wrong: private keys stay on the board. C is wrong: Wi-Fi passwords stay on site. D is wrong: signing keys stay offline. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/).

</details>

## Submission checklist

- [ ] Secure boot and flash encryption rehearsed in QEMU with virtual eFuses
- [ ] Encrypted NVS for the device key and Wi-Fi settings
- [ ] Provisioning with a key per device made on the board
- [ ] The stolen-board drill in `SECURITY.md`
- [ ] A written decision in `NOTES.md` before any real eFuse is burned (or a note that none was)
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-27-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [Rust on the board](../docs/rust-on-the-board.md)

---

[← Step 26](../step-26-updates-you-can-trust/README.md) · [Roadmap](../README.md#roadmap) · [Step 28 →](../step-28-a-fleet-you-can-watch/README.md)
