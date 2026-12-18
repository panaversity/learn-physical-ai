# Step 07: Devices with Their Own Keys

Every board gets its own identity. You issue a key per device in the cloud, provision it at the bench into the board's flash, and let the twin choose itself from the verified key, never from what the board says. Commands start to flow down the link, each with an id, an expiry and the revision it was decided on, and both the twin and the board drop any that are expired or stale, by a monotonic clock. Revoking a key ends a device's access on its next message.

> 🥖 **Sunrise Bakery's ask:** Shahid's old board was lost when the Gulberg outlet's shelf was moved. Nadia wants to be sure that whoever finds it can't send readings into her store, and that a vent command sent during a Wi-Fi drop doesn't run an hour later when nobody expects it.

> 🎓 **In a class?** This step is **class 7 of 30**. Open the [class 7 workspace](../docs/classes/class-07.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS says owners decide which agents connect and what they may ask. That starts with knowing exactly which device is which, and with commands that can't outlive the moment they were meant for.

> ⚠️ **What has been tested, and what is still owed.** On 17 December 2026 the maintainers ran the board side in Rust in QEMU on a Mac: `esp-idf-svc` 0.54.2 on ESP-IDF v5.5.5 opened a secure WebSocket with certificate checking on (ESP-IDF's certificate bundle), refused a server with the wrong certificate, reconnected with backoff after a 60-second drop, and held steady memory (about 44 KB for the TLS link). The Durable Object side was tried locally. Still owed: the board against a deployed Durable Object over the internet, in Wokwi, and on a real ESP32-S3, and QEMU on Windows. If the WebSocket won't hold on your board, use the fallback and record why in `NOTES.md`: **plain HTTPS polls to the same twin** (the board posts readings and asks for commands every few seconds, with the same envelopes, keys, expiries and certificate checks). It earns full marks; only the latency changes.

## Learn first

- [42.1 A secure link: one WebSocket per device, its own key, its certificate checked](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/a-secure-link/): a key per device, and why the twin is chosen from the verified key
- [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/): why every command carries an expiry
- [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/): who is calling: identity before authority
- [18.6 A token made for one door](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/a-token-made-for-one-door/): a credential made for one door, and only that door
- [20.14 Machines with no person](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/machines-with-no-person/): machines with no person behind them need their own identity and the least scope
- [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/): watching who did what: every key issued, used and revoked is audited

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html): storing the device key in flash at the bench
- [Durable Objects](https://developers.cloudflare.com/durable-objects/): the twin's storage for issued and revoked keys
- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): sending a header or a first message with the key over the link

## Why this step matters

A shared key means one lost board compromises every board, and a board that names its own site can name anyone's. Commands without an expiry are worse: a vent command sent at 14:03, during the drop, that runs at 14:10 acts on a store that has changed. Expiry by the board's monotonic clock, not its wall clock, keeps a wrong clock from reviving a dead command.

## The brick: device identity and command envelopes

- **What it is:** A key per device, issued, stored hashed and revocable in the cloud; the twin chosen from the verified key; commands carrying `id`, `expires_at` (as a lifetime the board turns into a monotonic deadline) and `revision`.
- **Why a physical worker needs it:** Each device is a separate door. If one is stolen, you close that door only. And a command must die when its moment passes.
- **The contract:** No key, no link; a revoked key is refused on its next message; the company and site come only from the key's record; every command has an id, a lifetime and a revision, and both the twin and the board drop expired or stale ones; nothing is queued while the board is offline.
- **Where it runs:** Issuing and revoking in `cloud/devices/`; checking in the twin; the key in the board's NVS; the command checks in the rules crate.

## What you will learn

- How to issue, store and revoke a key per device
- Why the twin's name must come from the verified key
- Why commands carry an id, an expiry and a revision, and who checks each
- Why the board measures expiry on a monotonic clock, not the time of day

## What you will build

A device registry in Neon (device id, company, site, key hash, status) with issue and revoke actions for the owner; a bench provisioning tool that writes a key into the board's NVS (or the laptop board's file); the twin chosen from the key on connect; a command path from the twin to the board with id, lifetime and revision, checked on both sides; and the 14:03 command expiring during the drop.

## Key concepts

- **Device key:** a secret issued to one device only, stored hashed in the cloud, which proves which device is speaking
- **Revocation:** marking a key as no longer valid, so the next message from it is refused
- **Monotonic clock:** a clock that only counts forward from boot and can't be set back or forward
- **Command lifetime:** how long a command is valid; the board turns it into a deadline on its monotonic clock when it arrives

## Prerequisites

- [Step 06](../step-06-the-site-twin/README.md) finished and tagged `step-06-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Each board proves who it is with its own key, the twin is chosen from that key alone, a revoked key is refused at once, and a command that has expired or was decided on an old revision never runs, on the twin or on the board.

### The architecture

- `cloud/devices/`: the `devices` table (forced row-level security), issue (returns the key once) and revoke, both owner-only and audited.
- The board sends its key in its first message (or a header); the Worker hashes it, finds the record, and routes to `site:<orgId>:<siteId>` from the record.
- `contracts/command`: `id`, `device`, `action`, `args`, `lifetime_ms`, `revision`, `issued_at`.
- The twin refuses a command whose revision isn't its current one and drops one whose lifetime has passed; it keeps recent command ids to refuse repeats.
- The board, in the rules crate: on arrival it sets a deadline on its monotonic clock; past the deadline, or a repeated id, it refuses and reports why.
- Bench provisioning: a small command-line tool that writes the key over USB into NVS; the key never enters a chat, a repo or a Wokwi project.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Keys are shown once at issue, stored hashed, never logged, never committed and never pasted into a chat or a Wokwi project.
- The company and site come from the key's record, never from the board's words.
- Nothing is queued while the board is offline; an expired command is dropped and reported, not saved for later.

### Instructions

**1. Start the step.** Start a new session for step 7. Copy step 6 into `step-07-devices-with-their-own-keys/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-07`.

```text
This is step 07 of the Physical AI Workers bootcamp. Read AGENTS.md and step-07-devices-with-their-own-keys/README.md first. Then copy step-06-the-site-twin/ into step-07-devices-with-their-own-keys/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-06 to pai-step-07; set compatibilityDate to today's date in UTC. Start step-07-devices-with-their-own-keys/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How long should a vent command live?** Pick a lifetime for vent commands and one for buzzer commands, and say what Nadia sees when a command expires. The sharp question for Claude: with your lifetime, what happens to Nadia's 14:03 vent command if the Wi-Fi returns at 14:04 instead of 14:10? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 07 in the Decisions table of step-07-devices-with-their-own-keys/NOTES.md. The question is: How long should a vent command live? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the `devices` migration and the issue and revoke actions, owner-only and audited.

```text
Write a migration for a devices table: device_id, org_id, site_id, key_hash, status (active or revoked), issued_at, revoked_at, with forced row-level security. Add issue and revoke actions in cloud/devices/, callable only by an owner, both written to the audit log; issue returns the key once and stores only its hash. Make issue a script I run in my own terminal, so the key is printed there and never appears in this session. Show me the plan, then apply the migration to pai-step-07.
```

**4.** Build the bench provisioning tool and provision your board's key (Kit: over USB into NVS; laptop board: a git-ignored file; QEMU: into the emulated flash image; Wokwi: a key used only for the simulator, never a real one).

```text
Write a bench provisioning tool in firmware/tools/provision/ that takes a key from my terminal's standard input (never a command-line argument or a file in the repo) and writes it into NVS over USB for the Kit, into a git-ignored file for board-host, or into the QEMU flash image. Tell me how I paste the key in my own terminal so it never enters this chat. For Wokwi, issue a separate simulator-only key.
```

**5.** Change the twin's routing so the key alone chooses the twin; test that a board claiming another site in its envelope still reaches only its own.

```text
Change the Worker so the board sends its key in its first message, the Worker hashes it, looks up the device record, and routes to the twin named from the record's org and site only. Add a Vitest test where a board's envelope claims another site, and one with a revoked key. Run them.
```

**6.** Add the command envelope and the checks on the twin and in the rules crate, with `cargo test` cases for expiry, a repeated id and an old revision.

```text
Add a command envelope in contracts/ (id, device, action, args, lifetime_ms, revision, issued_at) in Zod and serde. In the twin, refuse a command whose revision isn't current and drop one past its lifetime, keeping recent ids to refuse repeats. In the rules crate, on arrival set a deadline on the monotonic clock and refuse expired, repeated or stale commands with a reason. Write cargo tests including a wall clock that jumps an hour. Use the lifetimes from my design call.
```

**7.** Play 14:00 to 14:10 with Nadia's 14:03 command: it expires, never runs, and the twin records why.

```text
Play 14:00 to 14:10 on board-host: cut the network at 14:00, have the twin receive Nadia's vent command at 14:03, restore the network at 14:10. Show me in the twin's log and serial.log that the command expired, never reached the board, and that nothing was queued.
```

**8.** Revoke the key and show the next message refused; issue a new one and reconnect.

```text
Revoke my board's key with the owner action and show the next message refused and the link closed. Then issue a new key, provision it, and show the board reconnecting. Check the audit log shows both.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-07-devices-with-their-own-keys. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-07-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The device registry and the provisioning tool
- `serial.log` with the 14:03 command expiring and a revoked key refused
- Tests for expiry, repeats and stale revisions on both sides

## Acceptance: tests and evals

**Tests:** Vitest for routing by key, revocation and the twin's command checks; `cargo test` for the board's monotonic deadline, repeats and revisions, including a board clock that jumps an hour. **Cross-tenant:** a Crescent Sweets key can't reach a Sunrise twin, even when its envelope names Sunrise's site. **The reference day:** 14:00 to 14:10 holds.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Sunrise's boards all share one key. A board is stolen from the Gulberg store. What is the problem?

- A. The thief can read the key from flash only while the board is powered on.
- B. The stolen board will keep reporting from the store's site until someone finds it again.
- C. Revoking its key cuts off every board, so the thief keeps access or all lose it.
- D. Nothing, as long as the key is stored only as a hash in the cloud.

*Choose one.*

**2.** A board's first envelope says `site: crescent-karachi`. Its key belongs to Sunrise's Gulberg store. Which twin does it reach?

- A. Crescent's, because the board knows where it has been installed.
- B. Neither, until a person approves the new site in the chat.
- C. Both, so each company can see the reading and decide.
- D. Gulberg's: the key's record chooses the twin, and the claim is ignored.

*Choose one.*

**3.** Why does the board check a command's expiry on its monotonic clock instead of the time of day?

- A. The monotonic clock is more accurate to the millisecond than the time of day.
- B. Reading the time of day wakes the radio and uses more of the battery.
- C. The cloud sends every time as a monotonic count, not as a time of day.
- D. The time of day can jump after a reboot or sync, and could revive a dead command.

*Choose one.*

**4.** Nadia sends a vent command at 14:03, during the Wi-Fi drop. What should happen at 14:10 when the board reconnects?

- A. Nothing runs: the command expired, and the twin reports it never reached the board.
- B. The twin sends it then, because it was approved by the owner, who presumably still wants it.
- C. The board receives it and asks Nadia to confirm it again before it runs.
- D. The twin sends it with a fresh expiry, so it can still run if it is safe.

*Choose one.*

**5.** What should the cloud store for each device key?

- A. The key itself, encrypted, so it can be shown to the owner again.
- B. Only the key's first four characters, to save space.
- C. A hash of the key, with the device's company, site and status.
- D. Nothing; the board's key is checked by the board alone.

*Choose one.*

**6.** You revoke the stolen board's key. When should its access end?

- A. At midnight, when the twin reloads its list of devices from Neon.
- B. When the board's certificate bundle is next updated over the air.
- C. On its next message, because the twin checks the key each time.
- D. When the board next reboots and tries to open a new connection.

*Choose one.*

**7.** Where does the Wokwi project get a device key?

- A. The real board's key, so the simulator behaves exactly like production.
- B. A key issued only for the simulator, never a real board's.
- C. A key typed into the diagram file, since Wokwi projects are private.
- D. None: simulated boards are trusted, so the twin doesn't check them.

*Choose one.*

**8.** A command arrives at the board with an id the board ran a minute ago. What should the board do?

- A. Refuse it as a repeat, report it, and leave the vent as it is.
- B. Run it again, since the twin must have had a reason to resend it.
- C. Run it only if the store's temperature has changed since the first run.
- D. Restart the board, since a repeated id means its memory is corrupt.

*Choose one.*

**9.** Who should be able to issue and revoke device keys at Sunrise?

- A. Any agent the worker uses, so it can replace lost keys automatically.
- B. Anyone on the bakery's Wi-Fi, through the bench tool, since they're on site.
- C. The board itself, when it detects that it has been moved to a new site.
- D. The owner, through an audited action, with the new key shown once.

*Choose one.*

**10.** A command reaches the board but carries revision 12 while the twin had moved to revision 13 before sending it. Who should have caught it first?

- A. The twin, which refuses commands decided on an old revision.
- B. The board, which keeps every revision number it has ever seen saved in its flash.
- C. The worker's model, which watches revisions as it plans.
- D. Neon, whose row-level security policies check revisions.

*Choose one.*

**11.** Why is the key provisioned at the bench over USB rather than sent to the board over the network on first boot?

- A. USB is faster than Wi-Fi for writing small values into the board's flash.
- B. A board with no key can't prove it should get one, so the first is placed by hand.
- C. The board's Wi-Fi only starts once a device key is stored in its flash.
- D. The bench tool also flashes the firmware, so it's one trip to the bench.

*Choose one.*

**12.** A test makes the board's time of day jump forward an hour while a command with a 30 s lifetime is in flight. What should the test show?

- A. The command expires at once, because the board now sees that an hour has passed.
- B. The command lives or dies by its 30 s on the monotonic clock, as before.
- C. The command never expires, because the board now treats its clock as unreliable.
- D. The board reboots, because an inconsistent clock is treated as a fault.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** A key per device lets you close one door. A is wrong: power doesn't protect the key; it's a shared secret either way. B is wrong: the issue is access, not location. D is wrong: hashing in the cloud doesn't help when the key itself is shared. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [18.6 A token made for one door](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/a-token-made-for-one-door/).

2. **D.** Identity from credentials, never from the device's words. A is wrong: a claim in a message is just data. B is wrong: approval isn't needed; the key already decides. C is wrong: sending one board's data to two companies is a leak. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [18.10 Where the tenant comes from](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/where-the-tenant-comes-from/).

3. **D.** A deadline on a clock that only moves forward can't be fooled by a bad sync. A is wrong: accuracy isn't the issue; trust in its direction is. B is wrong: power isn't the reason. C is wrong: the cloud sends a lifetime; the board turns it into its own deadline. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

4. **A.** Nothing is queued offline; a command dies when its moment passes. B is wrong: approval doesn't make a command immortal. C is wrong: the board doesn't hold commands it never received. D is wrong: renewing an expired command is queuing by another name. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

5. **C.** Like a password, a key is checked against its hash, so a database leak doesn't hand out keys. A is wrong: a key is shown once and never again; storing it adds risk. B is wrong: a prefix can't verify anything. D is wrong: the cloud must check who is speaking. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/).

6. **C.** Revocation is only useful if it takes effect at once. A is wrong: a nightly reload leaves hours of access. B is wrong: the server's certificate has nothing to do with the device's key. D is wrong: an open link must be checked too, not only new ones. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/).

7. **B.** Simulator keys are separate and expendable; real keys never leave the bench. A is wrong: copying a real key into a simulator spreads it. C is wrong: Wokwi projects can be shared or public; keys don't belong in them. D is wrong: the twin checks every device, simulated or not. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [Wokwi docs](https://docs.wokwi.com/).

8. **A.** A repeated id is a retry or a replay; either way it must not run twice. B is wrong: the twin's reason doesn't change the fact it already ran. C is wrong: the temperature doesn't make a repeat safe. D is wrong: a repeat isn't a memory fault. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [17.6 Specify, generate, verify](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/specify-generate-verify/).

9. **D.** Keys are a security decision for a person with the right role. A is wrong: an agent minting keys can mint one for an attacker. B is wrong: network presence isn't a role. C is wrong: a device can't grant itself access. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need).* Read: [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/).

10. **A.** The twin holds the revision; the board's checks are a second line. B is wrong: the board checks too, but the twin is first. C is wrong: a model isn't a check on state. D is wrong: RLS checks companies, not revisions. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

11. **B.** The first secret needs a trusted path; the bench is it. A is wrong: speed isn't the reason. C is wrong: Wi-Fi works without a device key. D is wrong: that may be so, but it isn't why. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html).

12. **B.** The test proves expiry ignores the wall clock. A is wrong: the wall clock is exactly what the board ignores. C is wrong: the monotonic deadline still expires. D is wrong: a clock jump isn't a fault that needs a reboot. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html).

</details>

## Submission checklist

- [ ] A key per device, issued, stored hashed and revocable, with audit
- [ ] The twin chosen from the verified key only, with a test
- [ ] Commands with id, lifetime and revision, checked on the twin and the board, with tests
- [ ] The 14:03 command expiring in `serial.log`
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-07-done` and pushed to your fork.

## References

- [Safety rules](../docs/safety-rules.md)
- [ESP-IDF NVS](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html)

---

[← Step 06](../step-06-the-site-twin/README.md) · [Roadmap](../README.md#roadmap) · [Step 08 →](../step-08-the-device-describes-itself/README.md)
