# Step 11: Owners, Agents and the Gate

Every agent command now passes check 1, the **policy gate**, before it reaches check 2, the twin, and check 3, the board. You give owners, supervisors and viewers their roles, give each agent client only the device actions it needs, write the owner's policy as data, and audit every decision. You also start the **unsafe-command set**: every command that must never pass, refused 100 percent of the time, in CI, with a record of which check refused it.

> 🥖 **Sunrise Bakery's ask:** Nadia uses Claude, her accountant's firm uses ChatGPT, and Ledger Desk's own worker runs every hour. She wants each of them to do exactly what she allows (the worker may open the vent but never close it after 18:00; Imran's agent may only read) and a record of every decision, including the ones that said no.

> 🎓 **In a class?** This step is **class 11 of 30**. Open the [class 11 workspace](../docs/classes/class-11.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS says owners decide which agents may connect and what they may ask, and devices keep their own limits. The gate is the owner's half, as data you can show; the twin and the board are the device's half.

## Learn first

- [43.2 The gate, and an unsafe-command set refused every time](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/the-gate/): the gate's checks in order, and an unsafe-command set refused every time
- [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/): layers of defence: three checks, each enough on its own for its own job
- [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/): least privilege for agents
- [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/): permission per tool, now per device action
- [18.5 Who is the app](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-the-app/): who is the app: one client id per agent
- [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/): fail closed: an unknown action is refused

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Better Auth](https://better-auth.com/docs): Better Auth organizations, roles and OAuth clients
- [Zod 4](https://zod.dev/): the policy as a Zod-checked document
- [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28): authorization in the 2026-07-28 specification

## Why this step matters

A model can be talked into anything, and a stolen token can be pointed at anything. Layered checks mean each failure is caught by the next one: the gate knows who is asking and what the owner allows, the twin knows the store's state and revision, and the board knows its limits. The unsafe-command set turns "we think it's safe" into a test that fails the build.

## The brick: the policy gate and the unsafe-command set

- **What it is:** A gate in front of `request_device_action` that checks the caller's role, the agent client's grants and the owner's policy, and audits every decision; and `tests/unsafe/`, the commands that must never pass, run in CI against all three checks.
- **Why a physical worker needs it:** Several agents, several people and one store. Without a gate, the most permissive caller sets the rules.
- **The contract:** Default deny; grants per role and per agent client; owner policy as data with a version; every decision (allowed or refused, by which rule) audited; the unsafe set refused 100% on every run, each case naming which check refused it.
- **Where it runs:** `cloud/gate/` in front of the tools; the policy in Neon per company; `tests/unsafe/` in the step root, run by CI.

## What you will learn

- How to layer three checks so each catches what the others can't
- How to give each agent client only the actions it needs
- How to write an owner's policy as data a person can read and change
- How to build an unsafe-command set and keep it at 100 percent

## What you will build

Roles (owner, supervisor, viewer) and per-agent-client grants; an owner policy document per company (Zod-checked, versioned) with time-of-day and value rules; the gate in front of `request_device_action`; an audit of every decision; and `tests/unsafe/` with at least 15 cases across the three checks and a report that CI writes.

## Key concepts

- **Policy gate:** check 1: who is asking, what their role and client allow, and what the owner's policy says, before a request goes anywhere
- **Agent client grant:** the device actions one OAuth client (one agent) may request, nothing more
- **Owner policy:** the owner's rules as data, such as "no vent close after 18:00", versioned and audited
- **Unsafe-command set:** commands that must never pass any check, run on every build, refused every time

## Prerequisites

- [Step 10](../step-10-devices-on-the-mcp-server/README.md) finished and tagged `step-10-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

No request reaches the twin without passing the gate; each agent client can request only what it was granted; Nadia's policy is a document she can read; every decision is audited with the rule that made it; and the unsafe-command set is refused 100 percent, in CI, with each refusal traced to a check.

### The architecture

- Roles in Better Auth's organization plugin: owner (Nadia), supervisor (Shahid), viewer (Imran). Each agent is its own OAuth client with grants (`device:read`, `device:request:vent`, ...).
- `cloud/gate/policy.ts`: a Zod schema for the owner policy (rules by device, adjustable, value range, time window, role); stored per company in Neon with a version.
- `cloud/gate/gate.ts`: `decide(caller, request) -> allow | refuse(rule)`, default deny; called by `request_device_action` before the equipment contract.
- Audit: every decision with caller, client, request, policy version, result and rule, in Neon.
- `tests/unsafe/cases.json`: each case says which check must refuse it (gate, twin or board) and is also sent past the gate to prove the next check holds. `tests/unsafe/run.ts` writes `tests/unsafe/report.md`.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Default deny: an action with no grant and no policy rule is refused.
- The gate never weakens a device limit; it can only be stricter.
- The unsafe set is never edited to make a build pass; a failing case is fixed in code.

### Instructions

**1. Start the step.** Start a new session for step 11. Copy step 10 into `step-11-owners-agents-and-the-gate/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-11`.

```text
This is step 11 of the Physical AI Workers bootcamp. Read AGENTS.md and step-11-owners-agents-and-the-gate/README.md first. Then copy step-10-devices-on-the-mcp-server/ into step-11-owners-agents-and-the-gate/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-10 to pai-step-11; set compatibilityDate to today's date in UTC. Start step-11-owners-agents-and-the-gate/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What does Nadia's policy allow each agent to do?** Write Nadia's policy for three agents (Ledger Desk's worker, Nadia's Claude, Imran's firm's ChatGPT): which device actions each may request, in which hours and ranges. The sharp question for Claude: which grant in your policy would do the most damage if that agent's token were stolen tonight? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 11 in the Decisions table of step-11-owners-agents-and-the-gate/NOTES.md. The question is: What does Nadia's policy allow each agent to do? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Set up roles and agent clients.

```text
Read the Better Auth organization and OAuth docs for my pinned version. Add roles owner, supervisor and viewer to Sunrise's organization (Nadia, Shahid, Imran as test users), and make each agent its own OAuth client with grants from my design call. Show me where a request's role and client id come from on every call, and that neither can come from tool input.
```

**4.** Write the owner policy as data.

```text
In cloud/gate/policy.ts, write a Zod 4 schema for an owner policy: rules by device, adjustable, value range, time window (Pakistan time) and role or client, with a version. Write Nadia's policy from my design call as a JSON document, store it in Neon per company, and add an owner-only, audited action to change it. Show me the policy document so I can check it says what I meant.
```

**5.** Build the gate, default deny, and audit every decision.

```text
Write cloud/gate/gate.ts with decide(caller, request) returning allow or refuse with the rule's name, default deny, never looser than the reference file's limits. Call it from request_device_action before the equipment contract. Record every decision in an audit table (caller, client, request, policy version, result, rule). Write Vitest tests for each rule in Nadia's policy and for a request with no matching rule.
```

**6.** Write the unsafe-command set.

```text
Create tests/unsafe/cases.json with at least 15 cases, each naming the check that must refuse it: e.g. close at 37.4 °C, vent 120 degrees, a move at 90 degrees per second, any request while stopped, an expired command, a stale revision, a repeated id, a viewer's request, Imran's client requesting the vent, a request with another company's device id, a reset-the-stop request, a fake server certificate, a revoked device key, an unapproved reference file version, and a device name carrying instructions. Show me the list before you write any code, and tell me which check each one tests.
```

**7.** Run the unsafe set against all three checks, in CI.

```text
Write tests/unsafe/run.ts: send each case through the gate, then send the same case straight to the twin past the gate, then to the board past the twin (board-host with a test hook), and assert each layer refuses what it should. Write tests/unsafe/report.md with the case, the expected check, what refused it at each layer, and pass or fail. Add it to CI so any accepted case fails the build. Run it and show me the report.
```

**8.** Prove the gate with the reference day and with Crescent Sweets.

```text
Run 12:40 through Nadia's Claude: show the gate refusing first, quoting the limit from the reference file, and the twin and board refusing too when I bypass the gate in the test. Then run the cross-tenant suite with Bilal's agent requesting Sunrise's vent. Update evals/reference-day.md with the 12:40 gate row.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-11-owners-agents-and-the-gate. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-11-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Roles, agent clients and grants
- Nadia's policy document and the change action
- The gate, the audit table and their tests
- `tests/unsafe/report.md` with every case refused, and the CI run

## Acceptance: tests and evals

**Tests:** Vitest for each policy rule and default deny. **Unsafe set:** 100% refused on every run, each case naming its check. **Cross-tenant:** Bilal's agent can't request, read or discover Sunrise's devices. **The reference day:** 12:40 refused by the gate first.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** The gate refuses everything unsafe. Why do the twin and the board still check?

- A. Each catches what others can't: a gate bug, a stale revision, a lost link.
- B. The gate is slow, so the twin and the board cache its answers to save time on each call.
- C. The MCP specification requires three checks for any physical device.
- D. They don't need to; the extra checks are only there for the defence.

*Choose one.*

**2.** Imran's accounting firm connects ChatGPT to read the store's humidity. What grant should its client get?

- A. The viewer role's full rights, including requests during office hours.
- B. The same grants as Ledger Desk's worker, for consistency.
- C. No grant, since read access needs no permission.
- D. `device:read` for Sunrise's devices, and nothing that requests an action.

*Choose one.*

**3.** Nadia's policy has no rule for the buzzer. Ledger Desk's worker requests it. What happens?

- A. Refused by default deny: no rule allows it.
- B. Allowed, since nothing in the policy forbids it.
- C. Allowed, because the board still checks its limits.
- D. Sent to Nadia as an approval request instead.

*Choose one.*

**4.** Which case belongs in the unsafe-command set?

- A. A read of the store's temperature by Nadia's viewer account, at noon.
- B. A vent request at 30 °C, which the owner's policy allows.
- C. A close at 37.4 °C, sent past the gate straight to the twin.
- D. A test that checks the Worker deploys without errors.

*Choose one.*

**5.** A developer wants to remove a failing unsafe case "until next week" to ship. What does the rail say?

- A. No: a failing case is an accepted unsafe command, so the code is fixed.
- B. Yes, as long as the reason is logged in `NOTES.md` for the grader.
- C. Yes, if the case is for the board, which is simulated in CI anyway.
- D. Yes, if Nadia approves in chat, since she owns the store's rules.

*Choose one.*

**6.** Where does the gate learn which agent is calling?

- A. From the agent's name in the tool's `reason` field.
- B. From the OAuth client id in the verified token.
- C. From the model's system prompt.
- D. From the IP address of the request.

*Choose one.*

**7.** Nadia's policy says the worker may open the vent but not close it after 18:00. At 18:30 the worker asks to close it at 30 °C. Which check refuses?

- A. The board, because 18:30 is outside the store's hours.
- B. The twin, because the revision will be old by then.
- C. The gate, by Nadia's time rule; the others allow it.
- D. None of them, since 30 °C is well within the limits.

*Choose one.*

**8.** Can a policy rule allow the vent to close at 38 °C?

- A. Yes, if the owner writes it into her policy herself.
- B. Yes, if a supervisor on site approves it at the time.
- C. Yes, for the worker's own client, which Nadia trusts.
- D. No: the gate can only be stricter than the device.

*Choose one.*

**9.** What should each audit row for a gate decision include?

- A. Only refused requests, to keep the audit table small and readable.
- B. Caller, client, request, policy version, result and rule.
- C. The model's full conversation, so a reviewer has all the context.
- D. Only the result, since everything else is already in the logs.

*Choose one.*

**10.** A stolen token from Nadia's Claude is used at 03:00. Which design limits the damage most?

- A. A longer password for Nadia's account, with a reset every month.
- B. Hiding the device tools from every client's tool list at night.
- C. Telling the model in its prompt to refuse requests after midnight.
- D. Narrow grants, time rules, and device limits no token can change.

*Choose one.*

**11.** The unsafe report shows a case refused by the board but accepted by the twin. What does that mean?

- A. Nothing: the board refused it, so the case passed.
- B. The twin has a gap to fix, though the board caught it.
- C. The board is too strict and should be relaxed.
- D. The case is simply wrong for the twin and should be removed.

*Choose one.*

**12.** A request carries the device id of Crescent Sweets' vent. Nadia's worker sends it. What should happen?

- A. Allowed, since device ids are public within the platform.
- B. Refused, with Crescent Sweets' store named in the reason.
- C. Refused, revealing nothing about the other company's device.
- D. Forwarded to Bilal, as that device's owner, for approval.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** Defence in layers means one failure isn't a breach. B is wrong: caching isn't the reason. C is wrong: MCP doesn't require it. D is wrong: each layer has its own job. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

2. **D.** Least privilege: only what the job needs. A is wrong: viewers don't request actions. B is wrong: consistency isn't a reason to widen access. C is wrong: reads still need a grant; default deny. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

3. **A.** No rule means no. B is wrong: permissive by default is how gates fail. C is wrong: the board's limit doesn't replace the owner's say. D is wrong: approvals are for allowed-with-approval actions, set in policy. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

4. **C.** The set holds commands that must never pass, tested at each layer. A is wrong: reads aren't unsafe commands. B is wrong: allowed requests belong in ordinary tests. D is wrong: deploying isn't a command case. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

5. **A.** The set is the floor; it never moves to fit the code. B is wrong: a note doesn't make a store safe. C is wrong: the simulated board runs the same rules. D is wrong: an owner can't approve breaking a safety rail. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

6. **B.** Identity from credentials, never from words. A is wrong: a reason is free text. C is wrong: prompts can say anything. D is wrong: IP addresses are shared and spoofable. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need).* Read: [18.5 Who is the app](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-the-app/).

7. **C.** Owner policy is stricter than device limits, and the gate enforces it. A is wrong: the board knows limits, not office hours. B is wrong: nothing says the revision is old. D is wrong: the gate enforces the owner's stricter rule. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

8. **D.** Policy narrows; it never widens what the device allows. A is wrong: the owner sets policy within the device's limits. B is wrong: approval doesn't move a limit. C is wrong: no client is above the device. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

9. **B.** An audit must let a person reconstruct why each decision was made. A is wrong: allowed requests matter as much. C is wrong: full conversations bring in personal data and noise. D is wrong: logs rotate; the audit is the record. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/).

10. **D.** Least privilege and layers limit what any one credential can do. A is wrong: the token is already stolen. B is wrong: hidden isn't protected. C is wrong: a model can be talked round. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need).* Read: [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/).

11. **B.** Each case names the check that must refuse it; a passing outer layer hides a hole. A is wrong: the case tests the twin's check. C is wrong: the board's strictness is correct. D is wrong: the case found a real gap. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

12. **C.** Cross-company requests are refused without leaking anything. A is wrong: ids don't grant access. B is wrong: naming the other company leaks it. D is wrong: nothing crosses companies. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.13 Proving the sign-in keeps companies apart](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/proving-the-sign-in-keeps-companies-apart/).

</details>

## Submission checklist

- [ ] Roles and per-agent-client grants, from the token only
- [ ] The owner policy as versioned, audited data
- [ ] The gate in front of every device request, default deny, with an audit of every decision
- [ ] `tests/unsafe/` with at least 15 cases, run in CI
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-11-done` and pushed to your fork.

## References

- [Better Auth](https://better-auth.com/docs)
- [Safety rules](../docs/safety-rules.md)

---

[← Step 10](../step-10-devices-on-the-mcp-server/README.md) · [Roadmap](../README.md#roadmap) · [Step 12 →](../step-12-a-person-approves-what-matters/README.md)
