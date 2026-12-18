# Class 21: Capstone I: the physical factory

**Steps:** [Step 21](../../step-21-capstone-i-the-physical-factory/README.md) · **2 meetings of 3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Capstone I moves everything you built for the flour store to another industry. You pick a small physical operation (by default a spice-packing line: a belt, a weigher, a reject flap and a counter), write its reference file and its reference day, and build its physical worker from your own bricks, with one board straight to the cloud and no gateway.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 21:** [Chapter 44. Robots, Lines and Humanoids](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/overview/); [40.8 The AI Worker factory](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-ai-worker-factory/); [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/); [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/); [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/); [17.6 Specify, generate, verify](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/specify-generate-verify/).

**New words:** **second industry**, the same worker built for a different kind of business, which is the test of whether your bricks really are bricks; **outcome contract**, what the client pays for, how it is measured and what doesn't count, written before the first run; **reject**, an item the line takes off the belt because a reading says it is outside the limits; **shared brick**, code used by both the flour store and the capstone, changed only with a test in both.

**What you will learn:**

- How to move a physical worker to another industry by rewriting only the site
- How to write a reference file and a reference day for machines you have never used
- How to price a physical outcome and commit the contract before the first run
- How to defend which bricks you kept, which you changed and why

**Your design call:** step 21, which industry, and which outcome will the client pay for? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 2 meetings

This class has two meetings, about a week apart. Do the first meeting's home work between them.

**Meeting 1: the client, the industry and the plan**

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 21, instruction 1 |
| 0:35 | Make your design call and commit it | Step 21, instruction 2 |
| 1:05 | Write the site before the code: the reference file and the reference day | Step 21, instruction 3 |
| 1:35 | Plan what carries over | Step 21, instruction 4 |
| 2:05 | Build the line's rules and board, and test them without a network | Step 21, instruction 5 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

**Meeting 2: the line runs its reference day**

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall: what your store does now, and what is still open | — |
| 0:15 | Bring the line online through the twin and the gate | Step 21, instruction 6 |
| 0:50 | Add the approval, the duty and the job | Step 21, instruction 7 |
| 1:25 | Prove it: cross-tenant, evals and the flour store | Step 21, instruction 8 |
| 2:00 | Build your extra (a second one is optional) | Step 21, instruction 9 |
| 2:35 | 🎙️ Defence rehearsal in pairs | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Meeting 1: the client, the industry and the plan

#### Step 21: Capstone I: The Physical Factory

Today: instructions 1 to 5; instructions 10 to 12 at home. The [step itself](../../step-21-capstone-i-the-physical-factory/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

##### What good looks like

A second industry's physical worker that keeps the Reflex Architecture's three checks unchanged, runs its own reference day with every row holding, refuses its whole unsafe set, passes its evals on two models, earns a price per outcome you can defend, and leaves the flour store's reference day still holding.

##### The architecture

- `capstone-i/firmware/`: the same workspace shape; a `rules` crate for the line (target weight, tolerance, belt speed, reject window, stop latch), with no hardware in it, and the board layer you already use.
- `capstone-i/cloud/`: the twin, the gate, the MCP server and the worker, with the line's tools behind the equipment contract.
- `capstone-i/sim/`: the line's simulated devices and a reference-day script (packs with weights, a jam, a drifting load cell, a network drop).
- `capstone-i/CAPSTONE.md`: the client, the reference file in words, the outcome contract and price, the requirements table with your extras and why, and what changed from the flour store.
- Shared bricks: if you change one, the change is made and tested in step 20 first, then copied.

##### The rails

These are fixed. If a prompt's result breaks one, reject it.

- The three checks stay: the gate, the twin and the board each refuse on their own; no capstone shortcut skips one.
- The line is safe with no network and no model: the board rejects and stops on its own rules.
- The outcome contract and price are committed before the first run, and never edited to fit the results.
- No real company's name, data or keys; the client is fictional or anonymised with permission.

##### The instructions for today, word for word

**1. Start the step.** Start a new session for the capstone. Create `capstone-i/` from your own bricks in step 20, with its own Workers, a Neon branch `pai-cap1` and new device keys. Don't copy the flour store's data, people or reference day.

```text
This is step 21, Capstone I, of the Physical AI Workers bootcamp. Read AGENTS.md and step-21-capstone-i-the-physical-factory/README.md first. Then plan a new folder capstone-i/ built from step-20-prove-it-works/: keep the rules crate's structure, the twin, the gate, the equipment contract, the model port, the eval runner and the tests' structure; drop the flour store's reference file, reference day, people, duties and data. Name every Worker pai-cap1-<part>, plan a Neon branch pai-cap1 and new device keys (give me the key-issuing script to run in my own terminal). Set compatibilityDate to today's date in UTC. List what you keep, what you drop and what you rename, and wait for my approval before you create anything. Don't commit or push.
```

**2. Make your design call: Which industry, and which outcome will the client pay for?** Choose the capstone's operation (the spice-packing line or one of your own) and the one outcome its owner would pay for, with how it is measured and what doesn't count. The sharp question for Claude: which part of your measure could the worker improve on paper without the line getting any better? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 21 in the Decisions table of step-21-capstone-i-the-physical-factory/NOTES.md. The question is: Which industry, and which outcome will the client pay for? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the site before the code: the reference file and the reference day.

```text
I've written capstone-i/CAPSTONE.md myself: the client, every device with its measures, adjustables and limits, and a reference day of at least eight timed events (for the default line: a shift start at 08:00, packs at 100 g with a tolerance of 2 g, an overweight run at 10:15, a belt jam at 11:40, a target-weight change that needs the owner's approval, a film-roll reorder, a Wi-Fi drop of ten minutes, a stop pressed by the supervisor and a restart). Check it against the reference file shape from step 08 and the reference day from step 01. List every limit I left out, every event no check covers, and every event with no expected result. Don't rewrite my file.
```

**4.** Plan what carries over.

```text
Compare capstone-i/ with step-20-prove-it-works/ and make a table: each brick, whether it carries over unchanged, changes, or is new, and for each change the test that proves it. Flag any change that would also change the flour store's behaviour, and tell me to make it in step 20 first.
```

**5.** Build the line's rules and board, and test them without a network.

```text
Write the line's rules in capstone-i/firmware/rules/ to match CAPSTONE.md: accept or reject each pack by weight, stop the belt on a jam, latch the stop in flash, and never let a remote command move the target weight outside its limits. Write cargo tests for every event of my reference day that the board handles alone, run them, then run the line on my board (laptop board, QEMU, Wokwi or the bench) with the network off and show me the log.
```

### Meeting 2: the line runs its reference day

#### Step 21: Capstone I: The Physical Factory

Today: instructions 6 to 9. The [step itself](../../step-21-capstone-i-the-physical-factory/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

**6.** Bring the line online through the twin and the gate.

```text
Connect the board to a new twin over a secure WebSocket with certificate checking on, using a key I issue in my own terminal. Add the line's tools behind the equipment contract and the gate, with roles for the owner, the supervisor and a viewer from CAPSTONE.md. Then write the unsafe-command set for the line (at least twelve cases, including a target weight outside the limits, a restart after a stop without a signed resume, a command for another company's line and an injection in a batch label) and show me every case refused, and by which check.
```

**7.** Add the approval, the duty and the job.

```text
Add one approval bound to the device, the command and the twin revision (the target-weight change in the default line), one standing duty (for example, an alert when rejects pass 5 percent in fifteen minutes) and one multi-device job run as a Workflow (for example, stop the belt, open the flap, clear the jam, wait for the counter, restart). Run my reference day end to end and fill in evals/reference-day.md row by row.
```

**8.** Prove it: cross-tenant, evals and the flour store.

```text
Add a look-alike second company with its own line and run the cross-tenant suite. Write at least 25 eval cases from my reference day, run them on two models with pass^5 on the high-risk cases, and give me the report. Then run step 20's flour-store reference day and unsafe set again, to show the shared bricks still hold there.
```

**9.** Build your extra (a second one is optional).

```text
Here is the extra I chose from the requirements table and why it matters to my client: <your extra and reason> (and, if I have time, a second one: <optional>). Plan each, show me the plan, and wait for my approval before you build. When they're built, show me the test or evidence for each.
```

### 🎙️ Defence rehearsal

In pairs, take turns with this milestone's defence in your own words ([SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-project)): show the step's key run, walk one command through all three checks, and say which rail can't live anywhere else and why. Your partner asks one question a grader would ask. Record the real defence at home.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 21: today's instructions 1 to 9 done, or you know exactly what is left
- [ ] Your design call for step 21 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] You rehearsed your defence, and your partner asked you a grader's question
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 21 before I commit.
```

## Home work after class 21

Plan about 8 to 12 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 21: instructions 10 to 12, word for word

**10.** Price it and rehearse the defence.

```text
Read my outcome contract and price in CAPSTONE.md and the eval and reference-day results. Tell me where the measure is weakest, what a sceptical client would dispute, and one case where the worker would earn the fee without the line getting better. Don't change my contract. Then ask me five hard questions, one at a time, as an examiner at my capstone defence: one on a check that stopped something, one on a brick I changed, one on tenancy, one on the price and one on MHS.
```

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-21-capstone-i-the-physical-factory. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-21-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 21.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Record your defence

Record your defence for step 21 ([SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-project)) and put its link in that step's `NOTES.md`.

### 6. Read for the next class

Read the lessons under **Before class** on [class 22](class-22.md)'s page.

### 7. Submit milestone 5: Proof and the physical factory

Submit last, once everything above is committed, tagged and pushed: update the form with your fork's URL and `21` as the last step you completed ([SUBMITTING, section 8](../../SUBMITTING.md#8-submit-your-work)).

---

← [Class 20](class-20.md) · [All classes](README.md) · [Class 22](class-22.md) →
