# Class 11: Owners, agents and the gate

**Steps:** [Step 11](../../step-11-owners-agents-and-the-gate/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Every agent command now passes check 1, the **policy gate**, before it reaches check 2, the twin, and check 3, the board. You give owners, supervisors and viewers their roles, give each agent client only the device actions it needs, write the owner's policy as data, and audit every decision.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 11:** [43.2 The gate, and an unsafe-command set refused every time](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/the-gate/); [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/); [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/); [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/); [18.5 Who is the app](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/who-is-the-app/); [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

**New words:** **policy gate**, check 1: who is asking, what their role and client allow, and what the owner's policy says, before a request goes anywhere; **agent client grant**, the device actions one OAuth client (one agent) may request, nothing more; **owner policy**, the owner's rules as data, such as "no vent close after 18:00", versioned and audited; **unsafe-command set**, commands that must never pass any check, run on every build, refused every time.

**What you will learn:**

- How to layer three checks so each catches what the others can't
- How to give each agent client only the actions it needs
- How to write an owner's policy as data a person can read and change
- How to build an unsafe-command set and keep it at 100 percent

**Your design call:** step 11, what does Nadia's policy allow each agent to do? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 11, instruction 1 |
| 0:30 | Make your design call and commit it | Step 11, instruction 2 |
| 0:55 | Set up roles and agent clients | Step 11, instruction 3 |
| 1:20 | Write the owner policy as data | Step 11, instruction 4 |
| 1:45 | Build the gate, default deny, and audit every decision | Step 11, instruction 5 |
| 2:10 | Write the unsafe-command set | Step 11, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 11: Owners, Agents and the Gate

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-11-owners-agents-and-the-gate/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

No request reaches the twin without passing the gate; each agent client can request only what it was granted; Nadia's policy is a document she can read; every decision is audited with the rule that made it; and the unsafe-command set is refused 100 percent, in CI, with each refusal traced to a check.

#### The architecture

- Roles in Better Auth's organization plugin: owner (Nadia), supervisor (Shahid), viewer (Imran). Each agent is its own OAuth client with grants (`device:read`, `device:request:vent`, ...).
- `cloud/gate/policy.ts`: a Zod schema for the owner policy (rules by device, adjustable, value range, time window, role); stored per company in Neon with a version.
- `cloud/gate/gate.ts`: `decide(caller, request) -> allow | refuse(rule)`, default deny; called by `request_device_action` before the equipment contract.
- Audit: every decision with caller, client, request, policy version, result and rule, in Neon.
- `tests/unsafe/cases.json`: each case says which check must refuse it (gate, twin or board) and is also sent past the gate to prove the next check holds. `tests/unsafe/run.ts` writes `tests/unsafe/report.md`.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Default deny: an action with no grant and no policy rule is refused.
- The gate never weakens a device limit; it can only be stricter.
- The unsafe set is never edited to make a build pass; a failing case is fixed in code.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 11. Copy step 10 into `step-11-owners-agents-and-the-gate/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-11`.

```text
This is step 11 of the Physical AI Workers bootcamp. Read AGENTS.md and step-11-owners-agents-and-the-gate/README.md first. Then copy step-10-devices-on-the-mcp-server/ into step-11-owners-agents-and-the-gate/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-10 to pai-step-11; set compatibilityDate to today's date in UTC. Start step-11-owners-agents-and-the-gate/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What does Nadia's policy allow each agent to do?** Write Nadia's policy for three agents (Ledger Desk's worker, Nadia's Claude, Imran's firm's ChatGPT): which device actions each may request, in which hours and ranges. The sharp question for Claude: which grant in your policy would do the most damage if that agent's token were stolen tonight? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: as another company or an agent the owner didn't allow, ask their MCP server for their store's readings or to move their vent, and see whether the gate refuses. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 11: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 11 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 11 before I commit.
```

## Home work after class 11

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 11: instructions 7 to 10, word for word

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

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 11.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 12](class-12.md)'s page.

---

← [Class 10](class-10.md) · [All classes](README.md) · [Class 12](class-12.md) →
