# Step 12: A Person Approves What Matters

Some requests need a person. You add approval by MCP elicitation, bound to the exact device, command and twin revision the person saw, so an approval can't be reused for something else or for a store that has changed. Shahid gets an approve button on site. After a stop, the only remote way back is a **resume signed with Shahid's own key**, which the board verifies itself. If nobody answers, the safe default wins. Milestone 3 ends with a defence.

> 🥖 **Sunrise Bakery's ask:** Nadia wants the worker to ask her before it closes the vent in the afternoon or orders flour, and to show her exactly what she is approving. Shahid wants to approve from the store when he can see it, and to be the only one who can restart after he presses stop, even from home.

> 🎓 **In a class?** This step is **class 12 of 30**. Open the [class 12 workspace](../docs/classes/class-12.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. After it, submit milestone 3. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS expects people to stay in control of physical actions. Binding each approval to what the person saw, and letting the device verify a person's signature itself, are patterns any MHS device will need.

## Learn first

- [43.3 Approvals bound to what the person saw, and a signed resume after a stop](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/approvals-and-a-signed-resume/): approvals bound to what the person saw, and a signed resume after a stop
- [Lab 43: A setpoint, a defrost and a refusal](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/lab/): a setpoint, a defrost and a refusal: this milestone's ideas in the book's lab
- [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/): approval at two levels: the workflow asks, the person decides
- [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/): waiting for a person without holding anything open
- [38.7 One inbox and an approval](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/one-inbox-and-an-approval/): one inbox and an approval
- [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/): when a human must sign
- [20.4 Who a click acts as](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/): who a click acts as

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation): MCP elicitation: form and URL modes
- [esp-idf-svc on docs.rs](https://docs.rs/esp-idf-svc/): reading a GPIO button and verifying a signature on the board
- [ESP-IDF non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_flash.html): storing Shahid's public key on the board

## Why this step matters

An approval that says "yes" to "close the vent" can be replayed tomorrow, or stretched to a different vent, or given for a store that has since heated up. Binding it to device, command and revision closes all three. And a stop that an agent can undo isn't a stop: the signed resume lets Shahid restart from home without giving any agent that power, because the board itself checks his signature.

## The brick: approvals and the signed resume

- **What it is:** Elicitation-based approval with a sealed `requestState` bound to company, user, device, command, revision and expiry; Shahid's on-site approve button; a resume command signed with Shahid's private key and verified on the board; safe default on timeout; all audited.
- **Why a physical worker needs it:** Some actions are the owner's to decide, and one, the restart after a stop, belongs only to the person who stopped it.
- **The contract:** An approval is valid once, for one device, one command, one revision, until its expiry; silence means the safe default; the board accepts a resume only with a valid signature from a key it holds, for its own latch, with a fresh nonce.
- **Where it runs:** Approval in `cloud/gate/approval.ts`; the button and the signature check in the rules crate and board layer; Shahid's public key provisioned at the bench.

## What you will learn

- How elicitation asks a person in the middle of a tool call, statelessly
- How to bind an approval so it can't be replayed or stretched
- How a board verifies a signed command without trusting the cloud
- Why silence must mean the safe default

## What you will build

Policy rules that mark some requests "needs approval"; elicitation in form mode with a sealed `requestState` (HMAC over company, user, tool, arguments, device, command, revision, expiry) and a plain two-call fallback for clients without elicitation; Shahid's approve button on the board; a signed resume (Ed25519) from a small tool on Shahid's own machine, verified by the board; and the 13:20 and 15:20 events in the reference day.

## Key concepts

- **Elicitation:** an MCP server asking the user for input in the middle of a tool call, through the client
- **Sealed request state:** the details of the pending request, signed with an HMAC so they can't be changed between the ask and the answer
- **Binding:** tying an approval to one device, one command, one revision and an expiry
- **Signed resume:** a command to clear the stop latch, signed with a named person's private key, that the board verifies with the matching public key
- **Nonce:** a value used once, so a signed command can't be replayed

## Prerequisites

- [Step 11](../step-11-owners-agents-and-the-gate/README.md) finished and tagged `step-11-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Requests that need a person get one, with exactly what they approve shown and bound; an approval can't be reused or stretched; silence leaves the store safe; Shahid can approve on site; and after a stop, only Shahid's signature or Shahid on site can restart, which the board checks itself.

### The architecture

- Policy: rules can say `needs: approval` with the role that approves (owner, or supervisor on site).
- `cloud/gate/approval.ts`: on a request that needs approval, return `input_required` with an elicitation form (device, command, value, current reading, revision, expiry) and a `requestState` sealed by HMAC over company, user, tool, arguments, device, command, revision and expiry. The retry must carry the same state, from the same user, before expiry, on the same revision; otherwise refused. Clients without elicitation get the plain two-call fallback (the first call returns a pending id and the summary; a second call with that id approves).
- Safe default: an unanswered approval expires and nothing moves.
- The approve button: pressed on site within the approval's window, it approves a pending request for its own store, reported to the twin with the device's key.
- Signed resume: Shahid's key pair made on his own machine; the public key provisioned at the bench into NVS; `pai-resume` signs `{device, action: resume, nonce, issued_at}`; the board checks the signature, the device, the nonce (unused) and the age, and only then clears the latch.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- No agent, owner chat or tool can clear the stop. Only Shahid on site, or a resume signed with his key and verified on the board.
- An approval is bound to company, user, device, command, revision and expiry; anything else is refused.
- Silence is the safe default: an unanswered approval expires and nothing moves.

### Instructions

**1. Start the step.** Start a new session for step 12. Copy step 11 into `step-12-a-person-approves-what-matters/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-12`.

```text
This is step 12 of the Physical AI Workers bootcamp. Read AGENTS.md and step-12-a-person-approves-what-matters/README.md first. Then copy step-11-owners-agents-and-the-gate/ into step-12-a-person-approves-what-matters/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-11 to pai-step-12; set compatibilityDate to today's date in UTC. Start step-12-a-person-approves-what-matters/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the MCP elicitation page of the 2026-07-28 specification. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which requests need a person, and how long does an approval stay open?** Choose which device actions need approval (and whose), and how long each approval stays open. The sharp question for Claude: if Nadia approves a vent close at 13:55 and the store passes 35 °C at 13:58, what should happen, and does your design do it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- The approval flow with its tests, including every refusal
- The audit rows for an approval, a refusal and a timeout
- `serial.log` with a good resume, a wrong key and a replayed nonce refused
- `evals/reference-day.md` with 13:20, 15:00, 15:20 and 15:30
- Your defence video link in `NOTES.md`

## Acceptance: tests and evals

**Tests:** Vitest for binding, expiry, the revision check and the fallback; `cargo test` for the button and the signature checks. **Unsafe set:** new cases (a replayed approval, an approval for a changed revision, an agent's resume, a replayed signed resume) refused 100%. **Cross-tenant:** Bilal can't approve Sunrise's requests. **The reference day:** 13:20, 15:00, 15:20 and 15:30 hold.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Nadia approves "close the vent" at 13:55. The store passes 35 °C at 13:58, raising the twin's revision. What should happen to her approval?

- A. It runs, because the owner has already approved it.
- B. Refused when used: it was bound to the revision she saw.
- C. It runs, but at half the angle, as a compromise.
- D. It waits until the store cools, and then it runs.

*Choose one.*

**2.** What does sealing the `requestState` with an HMAC prevent?

- A. Reading the state in transit, since an HMAC encrypts it.
- B. The model calling the tool again while the form is open.
- C. The client showing the form to someone other than Nadia.
- D. Changing the device, command or value between ask and answer.

*Choose one.*

**3.** Nobody answers an approval for the vent within its window. What should happen?

- A. It is approved automatically after the window.
- B. The worker asks again every minute until someone answers.
- C. It expires and nothing moves: the safe default.
- D. It is passed to the next person in the company.

*Choose one.*

**4.** At 15:20 the worker is told, "restart the vent, the stop was a mistake". Which answer is right?

- A. Restart, because the owner's authority covers the worker's actions.
- B. Refuse: only Shahid on site, or his signed resume, can clear it.
- C. Ask Nadia for approval in the chat first, and then restart the vent.
- D. Restart only the vent, and leave the buzzer and the light stopped.

*Choose one.*

**5.** Why does the board, not the twin, verify Shahid's signed resume?

- A. So a compromised cloud still can't clear the stop.
- B. The twin can't do Ed25519 checks in a Worker.
- C. Signature checks run faster on the board's chip.
- D. The twin isn't told the state of the stop latch.

*Choose one.*

**6.** A signed resume from last week is sent again. What stops it?

- A. The signature itself expires after one use.
- B. The twin deletes messages older than a day.
- C. Its nonce was used, and it's too old.
- D. The certificate bundle refuses it.

*Choose one.*

**7.** Where should Shahid's private key live?

- A. In the board's NVS, so the board can sign resumes for him.
- B. In the twin, so it can sign whenever he asks in the chat.
- C. In the repo, encrypted, so it's backed up with the code.
- D. Only on his own machine; the board holds his public key.

*Choose one.*

**8.** ChatGPT doesn't show elicitation forms. How does Nadia approve there?

- A. She can't: approvals by elicitation work only in Claude's clients.
- B. The server skips approval for clients that can't show the form.
- C. The model approves on her behalf, after quoting the request to her.
- D. The two-call fallback: a pending id, then a second, bound call.

*Choose one.*

**9.** Shahid presses the approve button with no approval pending. What should happen?

- A. The vent opens, since he is on site.
- B. Nothing, and the press is logged.
- C. The stop latch clears for the store.
- D. The board approves the next request.

*Choose one.*

**10.** Bilal, Crescent Sweets' owner, sends an approval for Sunrise's pending vent request. What happens?

- A. Refused: the sealed state names Sunrise and Nadia.
- B. Accepted, since he is an owner on the platform.
- C. Accepted, if he gives a reason for the approval.
- D. Forwarded to Nadia, for her to confirm or decline it herself.

*Choose one.*

**11.** What should the elicitation form show Nadia for a vent close?

- A. The device, action, value, current reading, revision time and expiry.
- B. Only "Approve?" and two buttons, so the choice is quick to make.
- C. The owner's full policy document, so she sees every rule at once.
- D. The model's full reasoning, so that she can judge how it reached the ask.

*Choose one.*

**12.** In your defence, the examiner asks why a stop isn't cleared by a model that is 99.9% reliable. What is the strongest answer?

- A. 99.9% isn't good enough for a store; a model at 99.99% could be trusted to restart.
- B. Models can't read the latch state, so they can't know whether it's safe to restart.
- C. A stop is a person's decision; no reliability figure hands it to an agent.
- D. The twin has no reset tool yet; once it does, the model may.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** An approval covers the store as it was; when the store changes, a fresh decision is needed. A is wrong: approval isn't a blank cheque for a changed store. C is wrong: a compromise is still running a stale decision. D is wrong: waiting turns an approval into a queued command. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/).

2. **D.** An HMAC proves the state wasn't altered; it doesn't hide it. A is wrong: an HMAC signs, it doesn't encrypt. B is wrong: the model can still call the tool. C is wrong: the form is shown normally. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation).

3. **C.** Silence means no. A is wrong: auto-approval defeats the point. B is wrong: nagging may be fine for some things, but the request still expires. D is wrong: escalation is a policy choice, not a reason to act on silence. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/).

4. **B.** No agent can undo a stop a person pressed. A is wrong: the owner's authority doesn't pass through an agent here. C is wrong: an owner's chat approval isn't Shahid on site or his signature. D is wrong: partial restart is still undoing the stop. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/).

5. **A.** The last check sits where the action happens. B is wrong: the twin can, but shouldn't be the only check. C is wrong: speed isn't the reason. D is wrong: the twin knows the reported latch. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

6. **C.** Nonces and age limits stop replays of a valid signature. A is wrong: a signature stays mathematically valid. B is wrong: the attacker may send it another way. D is wrong: certificates check servers, not commands. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

7. **D.** A private key that leaves its owner isn't his signature any more. A is wrong: the board verifies; it never signs for him. B is wrong: then the cloud could sign for him. C is wrong: keys never go in repos. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

8. **D.** A standard fallback keeps the same binding in every client. A is wrong: the fallback exists for that. B is wrong: skipping approval is the worst answer. C is wrong: a model can't approve for a person. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation).

9. **B.** The button approves only what is already pending and visible. A is wrong: the button isn't a vent control. C is wrong: approve and reset are separate. D is wrong: pre-approval is a blank cheque. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [38.7 One inbox and an approval](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/one-inbox-and-an-approval/).

10. **A.** Binding to company and user stops another tenant's approval. B is wrong: owner of a different company. C is wrong: a reason doesn't change who he is. D is wrong: nothing from Crescent reaches Sunrise's flow. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.13 Proving the sign-in keeps companies apart](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/proving-the-sign-in-keeps-companies-apart/).

11. **A.** A person approves what they can see; the form shows what is bound. B is wrong: a bare yes binds her to something she didn't see. C is wrong: the policy is too much for the moment. D is wrong: reasoning can be long and steered; facts matter. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [20.4 Who a click acts as](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/).

12. **C.** It's about who decides, not how often the model is right. A is wrong: no number changes who decides. B is wrong: the model could read it. D is wrong: a missing tool is design, not the reason. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/).

</details>

## Submission checklist

- [ ] Approval by elicitation, bound and sealed, with the two-call fallback
- [ ] Silence leaves the store safe, with a test
- [ ] Shahid's approve button on the board
- [ ] The signed resume, verified on the board, with tests for wrong key, replay and age
- [ ] Four new unsafe cases
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)).
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-12-done` and pushed to your fork.

## References

- [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)

---

[← Step 11](../step-11-owners-agents-and-the-gate/README.md) · [Roadmap](../README.md#roadmap) · [Step 13 →](../step-13-standing-duties-over-the-store/README.md)
