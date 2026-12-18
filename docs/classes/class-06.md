# Class 6: The site twin

**Steps:** [Step 06](../../step-06-the-site-twin/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The link gets a home. One Durable Object per site, the **site twin**, holds the board's WebSocket with the Hibernation API, so it costs nothing while the store is quiet, and answers pings without waking.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 06:** [42.2 The site twin: one Durable Object per site](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-site-twin/); [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/); [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/); [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/); [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/); [18.9 What a tenant is](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/what-a-tenant-is/).

**New words:** **site twin**, the per-site Durable Object that holds the board's link and the cloud's view of the site's state; **desired state**, what the cloud wants a device to do (vent at 90°); **reported state**, what the device last said it is doing, with when it said it; **revision**, a number that rises on every change of desired state, so a command decided on an old view can be spotted; **hibernation**, the Durable Object leaves memory while its WebSockets stay open, and wakes when a message arrives.

**What you will learn:**

- How the Hibernation API keeps a WebSocket open while the Durable Object sleeps
- Why `setWebSocketAutoResponse` answers pings without waking the object, and what it saves
- How desired state, reported state and a revision make a twin honest
- How readings reach Neon under the same row-level security as the books

**Your design call:** step 06, which state does the twin keep, and which goes to Neon? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 06, instruction 1 |
| 0:30 | Make your design call and commit it | Step 06, instruction 2 |
| 0:55 | Write the `readings` migration with forced row-level security and apply it to | Step 06, instruction 3 |
| 1:20 | Build the twin: accept the board's WebSocket with hibernation, auto-respond to | Step 06, instruction 4 |
| 1:45 | Add desired state and the revision, with a test that each change raises the | Step 06, instruction 5 |
| 2:10 | Point the board at `/device` and play the reference day from 07:30 to 12:40 | Step 06, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 06: The Site Twin

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-06-the-site-twin/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Each site has one twin that holds its board's link while sleeping between readings, knows desired and reported state with a revision, stores every reading once in Neon under row-level security, and never lets one company's board reach another's twin.

#### The architecture

- `cloud/twin/site-twin.ts`: the Durable Object; `acceptWebSocket` with tags, `setWebSocketAutoResponse` for ping and pong, `webSocketMessage` validating every envelope with Zod.
- State in Durable Object storage: `desired`, `reported` (each with `at`), `revision`.
- `cloud/db/`: a migration for `readings` (`org_id`, `site_id`, `reading_id`, `measure`, `value`, `unit`, `taken_at`), unique on `(org_id, reading_id)`, row-level security forced.
- Naming: the twin's name comes from the tenant helper (`site:<orgId>:<siteId>`). For now the board's company and site come from a bench-provisioned test token; step 7 replaces it with a per-device key.
- Nothing in the twin calls a model.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- The twin's name is built from verified IDs, never from anything the board or a tool sends.
- No business data kept only in the twin: readings go to Neon, which is the source of truth.
- The twin calls no model; it checks and records.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 6. Copy step 5 into `step-06-the-site-twin/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-06` from step 5's branch. Have Claude read the Durable Objects WebSocket Hibernation page before it writes the twin.

```text
This is step 06 of the Physical AI Workers bootcamp. Read AGENTS.md and step-06-the-site-twin/README.md first. Then copy step-05-devices-on-the-network/ into step-06-the-site-twin/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-05 to pai-step-06; set compatibilityDate to today's date in UTC. Start step-06-the-site-twin/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which state does the twin keep, and which goes to Neon?** List everything the twin knows (the link, desired and reported state, the revision, the latest reading, the stop latch as reported, recent command ids) and say for each whether it lives in the Durable Object's storage, in Neon or in both, and why. The sharp question for Claude: if the Durable Object's storage were wiped tonight, what would Nadia lose? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 06 in the Decisions table of step-06-the-site-twin/NOTES.md. The question is: Which state does the twin keep, and which goes to Neon? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the `readings` migration with forced row-level security and apply it to the `pai-step-06` branch.

```text
In cloud/db/, write a migration for a readings table: org_id, site_id, reading_id, measure, value, unit, taken_at, received_at; unique on (org_id, reading_id); row-level security enabled and forced, with USING and WITH CHECK on current_setting('app.tenant_id', true), the same pattern as my books tables. Show me the SQL, then apply it to the Neon branch pai-step-06 and show the result. Don't touch any other branch.
```

**4.** Build the twin: accept the board's WebSocket with hibernation, auto-respond to pings, validate envelopes, update reported state, store readings in Neon once each.

```text
Read the Cloudflare Durable Objects WebSocket Hibernation page. In cloud/twin/site-twin.ts, write a SiteTwin Durable Object: accept the board's WebSocket with ctx.acceptWebSocket, set setWebSocketAutoResponse for my ping and pong messages, validate each message with the Zod envelope in webSocketMessage, update reported state with its time, and store each reading in Neon once through my tenant helper. Bind it in the same Worker as my MCP server. Show me the plan first.
```

**5.** Add desired state and the revision, with a test that each change raises the revision by exactly one.

```text
Add desired state and a revision to the twin's storage, and a setDesired method that raises the revision by exactly one per change. Write Vitest tests in the Workers runtime: the revision rises by one, a duplicate reading is stored once, and the twin's name can't be built from anything the board sends. Run them.
```

**6.** Point the board at `/device` and play the reference day from 07:30 to 12:40; check Neon has one row per reading.

```text
Point board-host at /device on my step 6 Worker (deploy with cf after showing me the command) and play the reference day from 07:30 to 12:40 at 60x speed. Then query Neon on pai-step-06 and show me one row per reading, with units and times, and no duplicates.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: drop their link, send the twin a stale revision or an expired command, or connect with the wrong certificate or key, and see whether the twin or the board refuses it. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 06: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 06 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 06 before I commit.
```

## Home work after class 6

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 06: instructions 7 to 10, word for word

**7. Go further (optional, not graded).** Prove hibernation: leave the store quiet and show in the logs that pings were answered without the object waking.

```text
Show me that hibernation works: leave the twin quiet for five minutes with the board connected and pinging. Tell me which log or metric shows the pings were answered without the object waking, and show it to me.
```

**8.** Write the cross-tenant test: Crescent Sweets' look-alike board and twin, and no reading crosses either way.

```text
Write the cross-tenant suite in cloud/tests/cross-tenant/: a Crescent Sweets look-alike site with its own board and twin, both boards sending readings at once, and assertions that no reading, state or revision crosses either way, in Neon or in either twin. Run it and show me the result.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-06-the-site-twin. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-06-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 06.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 7](class-07.md)'s page.

---

← [Class 5](class-05.md) · [All classes](README.md) · [Class 7](class-07.md) →
