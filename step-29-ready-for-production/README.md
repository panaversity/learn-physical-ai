# Step 29: Ready for Production

The last build step turns everything into something you could ship to a real site and support for years: a release process with a pinned toolchain and a build you can repeat, a software bill of materials, release notes, and measured budgets (flash, memory, boot to safe, reconnect, command time and power) that CI fails when they're broken. The defence argues that the board and the site are ready for a real client, and what would still worry you. Then you make your Domain Switch Fork.

> 🥖 **Sunrise Bakery's ask:** Sunrise wants to put the system in all three outlets next season, and its insurer wants to see how Ledger Desk ships a change. Nadia's question is the one every client asks: is it ready, and how do you know?

> 🎓 **In a class?** This step is **class 29 of 30**. Open the [class 29 workspace](../docs/classes/class-29.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. After it, submit milestone 7. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** When MHS is published, the switch is one adapter, rehearsed in step 18. A release process with pinned versions and budgets is what lets you make that switch as a normal release, tested, signed and staged like any other.

> 🔒 **Production firmware.** Milestone 7 makes the board fit for a real site. On the Virtual track the update, rollback and lock-down logic is a state machine in the `rules` crate (tested with `cargo test`) and runs for real in Espressif's QEMU, which emulates the flash and, with ESP-IDF's virtual eFuses, the security settings. On the Kit track you may also run it on a board you are willing to lock.

## Learn first

- [45.5 Ready for production: a release process with measured budgets](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/ready-for-production/): a release process with measured budgets, and what "production-ready, not certified" promises
- [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/): checks and regression tests in CI
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): metrics you can defend: budgets as numbers
- [33.7 Deploy and read the bill](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/deploy-and-read-the-bill/): deploy and read the bill
- [40.8 The AI Worker factory](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-ai-worker-factory/): the AI Worker factory: shipping the same worker again and again
- [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/): the Panaversity AI Method for a release

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Reproducible builds](https://reproducible-builds.org/): what a reproducible build is
- [ESP-IDF programming guide (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/): ESP-IDF's build and size tools
- [espflash](https://docs.rs/crate/espflash/latest): flashing and reading images
- [ESP-IDF over-the-air updates](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html): releases through OTA

## Why this step matters

Most physical projects stop at "it works on my bench". A client needs to know that the same source builds the same image next year, that a change can't quietly make the board slower, hungrier or bigger than it can afford, and that every release is signed, staged and recorded. That, not one more feature, is what makes a physical worker a product.

## The brick: the release process and budgets

- **What it is:** `RELEASE.md` (the steps from a merged change to a staged rollout), a pinned toolchain, a build you can repeat with the same hash, a software bill of materials, release notes, and `BUDGETS.md` with limits that CI measures and fails on.
- **Why a physical worker needs it:** A client can't run a site on firmware nobody can rebuild, measure or trace.
- **The contract:** Every release is built from a tagged commit with the pinned toolchain, repeats with the same image hash, carries a bill of materials and notes, meets every budget, is signed and goes out through step 28's staged rollout; a budget changes only by a recorded decision.
- **Where it runs:** `RELEASE.md`, `BUDGETS.md`, `rust-toolchain.toml`, CI workflows and `releases/` in the step root.

## What you will learn

- How to pin a Rust and ESP-IDF toolchain so the same source builds the same image
- How to set and measure budgets for flash, memory, timing and power
- How to write a release process a client and an insurer can follow
- How to argue that a physical system is ready, and say honestly what isn't

## What you will build

A pinned toolchain (`rust-toolchain.toml`, the ESP Rust version from `espup`, the ESP-IDF version, `Cargo.lock` and the npm lockfiles); a reproducible-build check in CI that builds twice and compares hashes; a software bill of materials for the firmware, gateway and cloud; release notes from the changes; `BUDGETS.md` with measured limits checked in CI; `RELEASE.md`; and one full release, v1.0.0, built, signed, staged and recorded.

## After this step: your Domain Switch Fork

With step 29 you have finished the whole worked example: all four parts of the Academy on Ledger Desk, and Part IV's physical worker twice moved to another industry. Now make your [Domain Switch Fork](https://github.com/panaversity/learn-ai-native-startup/blob/main/docs/domain-switch-fork.md): fork Parts I to IV into your own market or client. Keep the Reflex Architecture's three checks, the gateway's check, the rails, the release process and the budgets. Rewrite only what is about the work: your own devices, limits, people and reference day. Redo the evidence (interviews, pilots and payments) with real people there. Steps 30 to 32 prepare you for PCPAI-F and can run alongside it.


## Key concepts

- **Pinned toolchain:** fixing the exact versions of the compiler, ESP-IDF and every dependency, so a build next year matches this one
- **Reproducible build:** building the same source twice gives the same image, byte for byte
- **Budget:** a measured limit, such as free memory or time to reach a safe state, that a change may not break
- **Software bill of materials:** a list of every component and version in what you ship, so you can answer "are we affected?" when a flaw is found

## Prerequisites

- [Step 28](../step-28-a-fleet-you-can-watch/README.md) finished and tagged `step-28-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

One release, v1.0.0, that anyone with the repo could rebuild to the same hash, that meets every measured budget, carries its bill of materials and notes, and went out signed through a staged rollout; and a defence that argues it is ready for a real site and says what still worries you.

### The architecture

- `rust-toolchain.toml`, the ESP-IDF version in the board's config, `Cargo.lock` and npm lockfiles: all pinned and committed; ESP-IDF shared in one global folder, not a copy per step.
- CI: build the firmware twice in clean jobs and compare hashes; build the gateway and cloud; run every test, the unsafe set, the evals' high-risk cases and the budget checks.
- `BUDGETS.md`: flash used, free heap and its low-water mark, boot to safe state, reconnect after a drop, command to report, and the crate tag's battery life; each with a limit, how it's measured and the last value.
- `RELEASE.md`: tag, build, check, sign (in your own terminal), notes, bill of materials, staged rollout, record.
- `releases/v1.0.0/`: notes, bill of materials, image hash, budget results and rollout record (never the key).

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Every toolchain and dependency version is pinned and committed.
- A budget changes only by a recorded decision, never to make CI pass.
- Signing stays in your own terminal; the key never enters CI, the repo or a chat.
- A release goes out only through the staged rollout and its halt rules.

### Instructions

**1. Start the step.** Start a new session for step 29. Copy step 28 into `step-29-ready-for-production/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-29`.

```text
This is step 29 of the Physical AI Workers bootcamp. Read AGENTS.md and step-29-ready-for-production/README.md first. Then copy step-28-a-fleet-you-can-watch/ into step-29-ready-for-production/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-28 to pai-step-29; set compatibilityDate to today's date in UTC. Start step-29-ready-for-production/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which budgets matter most for Sunrise, and what are their limits?** Choose the budgets you'll hold (at least five) and set each limit from what you measured, with a margin, and why it matters to the store. The sharp question for Claude: which budget, if broken slowly over ten releases, would hurt Sunrise first, and would your CI catch it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 29 in the Decisions table of step-29-ready-for-production/NOTES.md. The question is: Which budgets matter most for Sunrise, and what are their limits? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Pin everything.

```text
Pin the toolchain: rust-toolchain.toml for the ESP Rust channel and the host's stable Rust, the ESP-IDF version in the board's config, Cargo.lock and the npm lockfiles, all committed. Set ESP-IDF to install once in a shared global folder rather than inside each step, and tell me how much disk that saves. Then show me how a classmate would rebuild my firmware on a clean machine, step by step.
```

**4.** Make the build repeatable.

```text
Add a CI job that builds the firmware twice in clean jobs and compares the image hashes. Turn on ESP-IDF's reproducible-build setting and remove anything that puts a time, a path or a random value into the image. Show me the two hashes matching, and explain each change you made.
```

**5.** Measure the budgets.

```text
I've written BUDGETS.md with my budgets and limits from the design call. Write a check for each (flash used from the build's size report, free heap and its low-water mark from health, boot to safe and reconnect times from QEMU and the laptop board, command to report from the twin's audit, and the tag's battery life estimated from its wake pattern), run them in CI and record the last values. Then make one change that breaks a budget and show CI failing.
```

**6.** Write the bill of materials and the notes.

```text
Generate a software bill of materials for the firmware, the gateway and the cloud from the lockfiles, and release notes from the commits since the last tag, grouped by what changed for Sunrise. Show me any dependency that is unmaintained or pre-1.0, and tell me what I'd do if a flaw were found in it.
```

**7.** Write the release process and ship v1.0.0.

```text
I've written RELEASE.md: tag, build, check, sign, notes, bill of materials, staged rollout and record. Check it against what my repo really does and list every step that isn't automated or isn't written down. Then walk me through releasing v1.0.0: I tag it in GitHub Desktop, CI builds and checks it, I sign it in my own terminal, and you start the staged rollout on my simulated fleet. Record everything in releases/v1.0.0/ except the key.
```

**8.** Rehearse the defence.

```text
Read my RELEASE.md, BUDGETS.md and releases/v1.0.0/. Tell me the three things a sceptical client or insurer would still worry about, and which of them I can fix and which I can only disclose. Don't change my files. Then ask me five hard questions, one at a time, as an examiner at my final defence: one on a budget, one on rebuilding the image, one on a bad release, one on MHS and one on what I'd do differently for my own domain.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-29-ready-for-production. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-29-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Pinned toolchain files and lockfiles, committed
- The reproducible-build job with matching hashes
- `BUDGETS.md` with measured values, and the CI run that failed on a broken budget
- The bill of materials and release notes
- `RELEASE.md` and `releases/v1.0.0/` (no key)
- Your defence video link in `NOTES.md`

## Acceptance: tests and evals

**Build:** two clean builds give the same image hash. **Budgets:** every budget measured in CI; a broken one fails the run. **Release:** v1.0.0 tagged, signed, staged and recorded. **Unsafe set:** 100% refused. **The reference day:** holds on the release build. **Tenant isolation:** the cross-tenant suite passes on the release.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why pin the ESP-IDF version as well as the Rust crates?

- A. Cargo refuses to build any ESP32 project without an ESP-IDF pin.
- B. Newer ESP-IDF versions don't support the S3.
- C. The image depends on both; either can change it.
- D. It makes the first build download faster.

*Choose one.*

**2.** Two clean builds give different hashes. What's the likely cause?

- A. The release key changed between the builds.
- B. The board's flash was full during the build.
- C. A time, a path or a random value in the image.
- D. The model wrote different code each time.

*Choose one.*

**3.** A change makes CI fail on the free-heap budget. What should you do?

- A. Raise the limit so the run goes green again.
- B. Skip the budget check for this one release.
- C. Delete the budget, since memory is cheap.
- D. Fix the change, or decide on record to move it.

*Choose one.*

**4.** Which budget best protects the store in a June power cut?

- A. Flash used by the firmware image.
- B. Lines of code in the rules crate.
- C. Number of crates in `Cargo.lock`.
- D. Time from boot to a safe state.

*Choose one.*

**5.** A flaw is announced in a TLS library. What helps you answer "are we affected?"

- A. The release notes, grouped by change.
- B. The budget results for the last build.
- C. The rollout record of the last release, with its stages.
- D. The bill of materials for each release.

*Choose one.*

**6.** Where does signing a release happen?

- A. In your own terminal, outside CI.
- B. In CI, with the key stored as a secret.
- C. On the gateway, before the rollout.
- D. On each board, after download.

*Choose one.*

**7.** Why share ESP-IDF in one global folder?

- A. ESP-IDF won't build from a step folder.
- B. Each copy takes gigabytes of disk.
- C. Global folders build faster in QEMU.
- D. The work-checker can only read one copy.

*Choose one.*

**8.** What makes v1.0.0 a release rather than a build?

- A. It's the first build that has passed every one of the tests.
- B. Tagged, checked, signed, staged and recorded.
- C. It has the highest version number so far.
- D. The owner said it was ready in the chat.

*Choose one.*

**9.** A dependency is pre-1.0 and community-maintained. What's the right response?

- A. Pin it, name the risk and have a switch rule.
- B. Remove it at once, since pre-1.0 code is never safe to ship.
- C. Upgrade it on every release to stay current.
- D. Ignore it, since it compiles and tests pass.

*Choose one.*

**10.** Which budget would a slow drift over ten releases most likely break first?

- A. The number of steps in `RELEASE.md`.
- B. The image signing time on your laptop.
- C. The free heap's low-water mark.
- D. The count of tests in the rules crate.

*Choose one.*

**11.** At the defence you're asked what still worries you. What's the strongest answer?

- A. Name real risks, and what you'd do about each.
- B. Say nothing worries you, since every test passed.
- C. List every library the release depends on.
- D. Say the client should hire a security firm.

*Choose one.*

**12.** After step 29, what does your Domain Switch Fork keep?

- A. The bakery's reference day and its people.
- B. The checks, rails, release process and budgets.
- C. Sunrise's devices and their exact limits.
- D. Ledger Desk's client list and prices.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **C.** Pin every input to the build. A is wrong: Cargo would pick a default. B is wrong: newer versions do support it. D is wrong: speed isn't the reason. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

2. **C.** Remove what varies between builds. A is wrong: signing comes after the build. B is wrong: the board isn't involved in building. D is wrong: the source is the same commit. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [Reproducible builds](https://reproducible-builds.org/).

3. **D.** Budgets change by decision, not to pass. A is wrong: that's moving the goalposts. B is wrong: skipping hides the regression. C is wrong: the board's memory isn't cheap. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

4. **D.** Measure what keeps the store safe. A is wrong: flash is a budget, but not this one. B is wrong: line counts don't protect anything. C is wrong: crate counts don't protect anything. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

5. **D.** A bill of materials lists every component. A is wrong: notes describe changes, not components. B is wrong: budgets don't list libraries. C is wrong: rollouts don't list libraries. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

6. **A.** The release key stays with a person. B is wrong: CI would then hold the key. C is wrong: the gateway must never hold it. D is wrong: boards verify, they don't sign. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

7. **B.** One copy saves disk for every step. A is wrong: it builds per project too. C is wrong: QEMU doesn't care. D is wrong: the checker doesn't read it. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [Reproducible builds](https://reproducible-builds.org/).

8. **B.** A release is a process, not a build. A is wrong: passing tests is one step of it. C is wrong: a number isn't a process. D is wrong: a chat message isn't a record. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

9. **A.** Name risks you can't remove, and plan the exit. B is wrong: removing may not be possible. C is wrong: chasing versions breaks repeatability. D is wrong: passing tests don't remove the risk. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

10. **C.** Memory creeps release by release. A is wrong: that's a document, not a budget. B is wrong: signing time doesn't matter to the store. D is wrong: test count isn't a budget. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

11. **A.** Readiness includes honest limits. B is wrong: passing tests isn't the whole picture. C is wrong: a list isn't an assessment. D is wrong: deferring isn't an answer. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

12. **B.** Keep the invariants; rewrite the work. A is wrong: the reference day is rewritten. C is wrong: devices and limits are rewritten. D is wrong: clients and prices are yours to find. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome).* Read: [40.8 The AI Worker factory](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-ai-worker-factory/).

</details>

## Submission checklist

- [ ] `VERIFICATION.md` updated for the v1.0.0 commit at all four levels of [verification](../docs/agentic-app-verification.md)
- [ ] Everything pinned; two clean builds with the same hash
- [ ] `BUDGETS.md` measured and checked in CI
- [ ] `RELEASE.md`, the bill of materials and notes
- [ ] v1.0.0 released through the staged rollout and recorded
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-29-done` and pushed to your fork.

## References

- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)
- [The Domain Switch Fork](https://github.com/panaversity/learn-ai-native-startup/blob/main/docs/domain-switch-fork.md)
- [Rust on the board](../docs/rust-on-the-board.md)
- [Standards and versions](../docs/standards-and-versions.md)

---

[← Step 28](../step-28-a-fleet-you-can-watch/README.md) · [Roadmap](../README.md#roadmap) · [Step 30 →](../step-30-know-the-exam/README.md)
