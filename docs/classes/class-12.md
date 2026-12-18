# Class 12: A person approves what matters

**Steps:** [Step 12](../../step-12-a-person-approves-what-matters/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Some requests need a person. You add approval by MCP elicitation, bound to the exact device, command and twin revision the person saw, so an approval can't be reused for something else or for a store that has changed.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 12:** [43.3 Approvals bound to what the person saw, and a signed resume after a stop](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/approvals-and-a-signed-resume/); [Lab 43: A setpoint, a defrost and a refusal](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/lab/); [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/); [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/); [38.7 One inbox and an approval](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/one-inbox-and-an-approval/); [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/); [20.4 Who a click acts as](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/).

**New words:** **elicitation**, an MCP server asking the user for input in the middle of a tool call, through the client; **sealed request state**, the details of the pending request, signed with an HMAC so they can't be changed between the ask and the answer; **binding**, tying an approval to one device, one command, one revision and an expiry; **signed resume**, a command to clear the stop latch, signed with a named person's private key, that the board verifies with the matching public key; **nonce**, a value used once, so a signed command can't be replayed.

**What you will learn:**

- How elicitation asks a person in the middle of a tool call, statelessly
- How to bind an approval so it can't be replayed or stretched
- How a board verifies a signed command without trusting the cloud
- Why silence must mean the safe default

**Your design call:** step 12, which requests need a person, and how long does an approval stay open? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 12, instruction 1 |
| 0:30 | Make your design call and commit it | Step 12, instruction 2 |
| 0:55 | Mark the requests that need approval in Nadia's policy | Step 12, instruction 3 |
| 1:20 | Build elicitation with a sealed, bound request state, and the fallback | Step 12, instruction 4 |
| 1:45 | Make silence safe and record every approval | Step 12, instruction 5 |
| 2:10 | Add Shahid's approve button on the board | Step 12, instruction 6 |
| 2:35 | 🎙️ Defence rehearsal in pairs | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 12: A Person Approves What Matters

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-12-a-person-approves-what-matters/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Requests that need a person get one, with exactly what they approve shown and bound; an approval can't be reused or stretched; silence leaves the store safe; Shahid can approve on site; and after a stop, only Shahid's signature or Shahid on site can restart, which the board checks itself.

#### The architecture

- Policy: rules can say `needs: approval` with the role that approves (owner, or supervisor on site).
- `cloud/gate/approval.ts`: on a request that needs approval, return `input_required` with an elicitation form (device, command, value, current reading, revision, expiry) and a `requestState` sealed by HMAC over company, user, tool, arguments, device, command, revision and expiry. The retry must carry the same state, from the same user, before expiry, on the same revision; otherwise refused. Clients without elicitation get the plain two-call fallback (the first call returns a pending id and the summary; a second call with that id approves).
- Safe default: an unanswered approval expires and nothing moves.
- The approve button: pressed on site within the approval's window, it approves a pending request for its own store, reported to the twin with the device's key.
- Signed resume: Shahid's key pair made on his own machine; the public key provisioned at the bench into NVS; `pai-resume` signs `{device, action: resume, nonce, issued_at}`; the board checks the signature, the device, the nonce (unused) and the age, and only then clears the latch.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- No agent, owner chat or tool can clear the stop. Only Shahid on site, or a resume signed with his key and verified on the board.
- An approval is bound to company, user, device, command, revision and expiry; anything else is refused.
- Silence is the safe default: an unanswered approval expires and nothing moves.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 12. Copy step 11 into `step-12-a-person-approves-what-matters/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-12`.

```text
This is step 12 of the Physical AI Workers bootcamp. Read AGENTS.md and step-12-a-person-approves-what-matters/README.md first. Then copy step-11-owners-agents-and-the-gate/ into step-12-a-person-approves-what-matters/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-11 to pai-step-12; set compatibilityDate to today's date in UTC. Start step-12-a-person-approves-what-matters/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the MCP elicitation page of the 2026-07-28 specification. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which requests need a person, and how long does an approval stay open?** Choose which device actions need approval (and whose), and how long each approval stays open. The sharp question for Claude: if Nadia approves a vent close at 13:55 and the store passes 35 °C at 13:58, what should happen, and does your design do it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 12 in the Decisions table of step-12-a-person-approves-what-matters/NOTES.md. The question is: Which requests need a person, and how long does an approval stay open? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Mark the requests that need approval in Nadia's policy.

```text
Extend the owner policy schema with needs: approval and the approving role, and update Nadia's policy from my design call. Add Vitest tests that a request needing approval returns pending without touching the twin, and one not needing approval goes straight through the gate.
```

**4.** Build elicitation with a sealed, bound request state, and the fallback.

```text
Read the MCP elicitation page for 2026-07-28. Implement the approval flow in cloud/gate/approval.ts: input_required with a form showing device, command, value, current reading, revision and expiry; requestState sealed with an HMAC over company, user, tool, arguments, device, command, revision and expiry (the key from a secret I set myself); the retry accepted only from the same user, same arguments, before expiry, on the same revision. Add the plain two-call fallback for clients without elicitation. Write tests for each refusal: another user, changed arguments, expired, revision moved.
```

**5.** Make silence safe and record every approval.

```text
Make an unanswered approval expire at its lifetime with nothing sent to the twin, and record in the audit who asked, what was shown, who answered (or that nobody did), and the result. Write a test where the store's revision moves while an approval is open, and show the approval refused afterwards.
```

**6.** Add Shahid's approve button on the board.

```text
In the rules crate, add an approve-button handler: a press within a pending approval's window approves that request for this store only, reported to the twin over the device's link. Debounce it and ignore presses with no pending approval. Add cargo tests, then wire it in board-esp32s3 on the pin in WIRING.md, and as a key press in board-host.
```

### 🎙️ Defence rehearsal

In pairs, take turns with this milestone's defence in your own words ([SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-project)): show the step's key run, walk one command through all three checks, and say which rail can't live anywhere else and why. Your partner asks one question a grader would ask. Record the real defence at home.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 12: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 12 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] You rehearsed your defence, and your partner asked you a grader's question
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 12 before I commit.
```

## Home work after class 12

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 12: instructions 7 to 10, word for word

**7.** Build the signed resume and have the board verify it.

```text
Write a tool firmware/tools/resume/ (pai-resume) that makes an Ed25519 key pair on Shahid's machine (the private key never leaves it) and signs {device, action: resume, nonce, issued_at}. Add the public key to the bench provisioning tool. In the rules crate, verify the signature, the device, an unused nonce and an age limit before clearing the latch; refuse anything else. Write cargo tests: a good resume, a wrong key, a replayed nonce, an old one, and one for another device. Explain which crate you chose for Ed25519 and why it fits no_std.
```

**8.** Run 13:20 and 15:00 to 15:30, and rehearse your defence.

```text
Run the reference day's 13:20 (Nadia approves a reorder I prepare by hand for now, bound to its revision), 15:00 (Shahid's stop), 15:20 (the worker asked to restart: refused at the gate, the twin and the board) and 15:30 (Shahid's signed resume, or an on-site reset). Update evals/reference-day.md. Then ask me five hard questions, one at a time, like an examiner at my defence, about why the approval binding and the signed resume are safe.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-12-a-person-approves-what-matters. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-12-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 12.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Record your defence

Record your defence for step 12 ([SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-project)) and put its link in that step's `NOTES.md`.

### 6. Read for the next class

Read the lessons under **Before class** on [class 13](class-13.md)'s page.

### 7. Submit milestone 3: Devices the worker can use

Submit last, once everything above is committed, tagged and pushed: update the form with your fork's URL and `12` as the last step you completed ([SUBMITTING, section 8](../../SUBMITTING.md#8-submit-your-work)).

---

← [Class 11](class-11.md) · [All classes](README.md) · [Class 13](class-13.md) →
