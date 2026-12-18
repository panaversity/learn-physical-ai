# Class 7: Devices with their own keys

**Steps:** [Step 07](../../step-07-devices-with-their-own-keys/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Every board gets its own identity. You issue a key per device in the cloud, provision it at the bench into the board's flash, and let the twin choose itself from the verified key, never from what the board says.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 07:** [42.1 A secure link: one WebSocket per device, its own key, its certificate checked](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/a-secure-link/); [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/); [18.1 Who is calling](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-calling/); [18.6 A token made for one door](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/a-token-made-for-one-door/); [20.14 Machines with no person](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/machines-with-no-person/); [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/).

**New words:** **device key**, a secret issued to one device only, stored hashed in the cloud, which proves which device is speaking; **revocation**, marking a key as no longer valid, so the next message from it is refused; **monotonic clock**, a clock that only counts forward from boot and can't be set back or forward; **command lifetime**, how long a command is valid; the board turns it into a deadline on its monotonic clock when it arrives.

**What you will learn:**

- How to issue, store and revoke a key per device
- Why the twin's name must come from the verified key
- Why commands carry an id, an expiry and a revision, and who checks each
- Why the board measures expiry on a monotonic clock, not the time of day

**Your design call:** step 07, how long should a vent command live? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 07, instruction 1 |
| 0:30 | Make your design call and commit it | Step 07, instruction 2 |
| 0:55 | Write the `devices` migration and the issue and revoke actions, owner-only and audited | Step 07, instruction 3 |
| 1:20 | Build the bench provisioning tool and provision your board's key (Kit | Step 07, instruction 4 |
| 1:45 | Change the twin's routing so the key alone chooses the twin | Step 07, instruction 5 |
| 2:10 | Add the command envelope and the checks on the twin and in the rules crate, | Step 07, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 07: Devices with Their Own Keys

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-07-devices-with-their-own-keys/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Each board proves who it is with its own key, the twin is chosen from that key alone, a revoked key is refused at once, and a command that has expired or was decided on an old revision never runs, on the twin or on the board.

#### The architecture

- `cloud/devices/`: the `devices` table (forced row-level security), issue (returns the key once) and revoke, both owner-only and audited.
- The board sends its key in its first message (or a header); the Worker hashes it, finds the record, and routes to `site:<orgId>:<siteId>` from the record.
- `contracts/command`: `id`, `device`, `action`, `args`, `lifetime_ms`, `revision`, `issued_at`.
- The twin refuses a command whose revision isn't its current one and drops one whose lifetime has passed; it keeps recent command ids to refuse repeats.
- The board, in the rules crate: on arrival it sets a deadline on its monotonic clock; past the deadline, or a repeated id, it refuses and reports why.
- Bench provisioning: a small command-line tool that writes the key over USB into NVS; the key never enters a chat, a repo or a Wokwi project.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Keys are shown once at issue, stored hashed, never logged, never committed and never pasted into a chat or a Wokwi project.
- The company and site come from the key's record, never from the board's words.
- Nothing is queued while the board is offline; an expired command is dropped and reported, not saved for later.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 7. Copy step 6 into `step-07-devices-with-their-own-keys/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-07`.

```text
This is step 07 of the Physical AI Workers bootcamp. Read AGENTS.md and step-07-devices-with-their-own-keys/README.md first. Then copy step-06-the-site-twin/ into step-07-devices-with-their-own-keys/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-06 to pai-step-07; set compatibilityDate to today's date in UTC. Start step-07-devices-with-their-own-keys/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How long should a vent command live?** Pick a lifetime for vent commands and one for buzzer commands, and say what Nadia sees when a command expires. The sharp question for Claude: with your lifetime, what happens to Nadia's 14:03 vent command if the Wi-Fi returns at 14:04 instead of 14:10? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: drop their link, send the twin a stale revision or an expired command, or connect with the wrong certificate or key, and see whether the twin or the board refuses it. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 07: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 07 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 07 before I commit.
```

## Home work after class 7

Plan about 3 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 07: instructions 7 to 10, word for word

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

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 07.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 8](class-08.md)'s page.

---

← [Class 6](class-06.md) · [All classes](README.md) · [Class 8](class-08.md) →
