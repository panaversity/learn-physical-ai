# Class 13: Standing duties over the store

**Steps:** [Step 13](../../step-13-standing-duties-over-the-store/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The worker starts running the store as a job. Readings become events that wake it once, not once per reading.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 13:** [43.4 Standing duties over a physical site](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/standing-duties-over-a-site/); [38.2 Standing duties as data](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/standing-duties-as-data/); [38.3 Triggers that fire once](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/triggers-that-fire-once/); [38.4 When to interrupt](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/when-to-interrupt/); [39.2 The model port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/the-model-port/); [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

**New words:** **crossing event**, an event raised once when a reading crosses a threshold, not on every reading beyond it; **standing duty**, a job the worker holds without being asked, written as data: trigger, action, approval; **interrupt or wait**, whether a duty messages a person now or adds a line to the next brief; **model port**, the one place the worker's model is plugged in, so it can be changed without touching rules.

**What you will learn:**

- How to turn readings into events that wake a worker once
- How to write standing duties over devices as data
- When a physical event should interrupt a person and when it waits for the brief
- How to prove the rules hold when the model changes

**Your design call:** step 13, which events interrupt Nadia, and which wait for the brief? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 13, instruction 1 |
| 0:30 | Make your design call and commit it | Step 13, instruction 2 |
| 0:55 | Make the twin emit crossing events once, with hysteresis | Step 13, instruction 3 |
| 1:20 | Write the duties as data | Step 13, instruction 4 |
| 1:45 | Handle each event once in the worker | Step 13, instruction 5 |
| 2:10 | Prepare the reorder from the books and ask Nadia | Step 13, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 13: Standing Duties over the Store

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-13-standing-duties-over-the-store/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

The worker runs the whole reference day on its own: a brief line at 07:30, one reorder ready for Nadia at 13:15 with the balance after it, her approval bound at 13:20, stock at risk for Imran at 15:00, and no event handled twice; and all of it holds on a second model.

#### The architecture

- The twin: crossing detection with hysteresis (bin under 20% clears above 25%; humidity above 70% for 120 minutes), emitting `{event_id, site, kind, at, readings}` to the worker once.
- `duties/flour-store.json`: each duty's trigger (schedule or event kind), action, what it may decide alone, what needs approval and whether to interrupt.
- The worker (Pi Durable): wakes on the schedule or an event, handles each `event_id` once, uses the device tools and the books tools through MCP.
- The reorder: Metro Flour's terms from the books (25 kg sacks, PKR 4,200, minimum 10), bin capacity 40 sacks, so 20 sacks for PKR 84,000 and a balance of PKR 126,000 after it; an approval in Nadia's inbox bound to the reorder's revision.
- Stock at risk: a record in the books for Imran to review; no write-off without him.
- The model port: the model named in one config; a test run on a second model.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- One event per crossing, handled once by its id.
- No order, payment or write-off without the approval the duty names.
- Every rule holds on two models; a rule that needs a particular model is in the wrong place.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 13. Copy step 12 into `step-13-standing-duties-over-the-store/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-13`.

```text
This is step 13 of the Physical AI Workers bootcamp. Read AGENTS.md and step-13-standing-duties-over-the-store/README.md first. Then copy step-12-a-person-approves-what-matters/ into step-13-standing-duties-over-the-store/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-12 to pai-step-13; set compatibilityDate to today's date in UTC. Start step-13-standing-duties-over-the-store/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the duties file and model port in my Part II fork (../learn-ambient-ai-workers/) so the device duties use the same shape. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which events interrupt Nadia, and which wait for the brief?** For each duty (low bin, stock at risk, store above 35 °C, a refused request, a device offline), decide whether it messages Nadia at once, adds a line to tomorrow's brief, or goes only to Imran. The sharp question for Claude: on a bad day with the Wi-Fi flapping, how many messages does your choice send Nadia? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 13 in the Decisions table of step-13-standing-duties-over-the-store/NOTES.md. The question is: Which events interrupt Nadia, and which wait for the brief? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Make the twin emit crossing events once, with hysteresis.

```text
In the SiteTwin, add crossing detection: bin under 20% (cleared above 25%), humidity above 70% for 120 minutes in a row, store above 35.0 °C (cleared below 34.0 °C). Emit each crossing once as {event_id, site, kind, at, readings} to my worker, using the same Durable Object call my Part II worker uses for events. Write Vitest tests: readings hovering at 19 to 21% raise one event, not ten; a humidity dip to 69% for one minute restarts the two hours.
```

**4.** Write the duties as data.

```text
Read the duties file format in ../learn-ambient-ai-workers/. Write duties/flour-store.json with three duties (the 07:30 brief line, the low-bin reorder, stock at risk) and the interrupt-or-wait choices from my design call, plus a Zod schema for it. Show me the file and tell me which duty you think is underspecified.
```

**5.** Handle each event once in the worker.

```text
In my Pi Durable worker, wake on the twin's events and the brief schedule, look up the duty for each, and record each event_id as handled before acting, so a repeat is ignored. Write a test that sends the same event three times and shows one action.
```

**6.** Prepare the reorder from the books and ask Nadia.

```text
For the low-bin duty: read Metro Flour's terms and the bank balance from the books tools, compute the reorder for a 40-sack bin at under 20% (20 sacks, PKR 84,000, balance PKR 126,000 after it), and put it in Nadia's approval inbox bound to the reorder's revision, with nothing sent to Metro Flour until she approves. Show me the numbers the worker used and where each came from.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: as another company or an agent the owner didn't allow, ask their MCP server for their store's readings or to move their vent, and see whether the gate refuses. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 13: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 13 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 13 before I commit.
```

## Home work after class 13

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 13: instructions 7 to 10, word for word

**7.** Record stock at risk for Imran.

```text
For the stock-at-risk duty: at the end of two humid hours, record the flour in the bin as stock at risk in the books for Imran's review, with the humidity readings that triggered it, and make sure no write-off is possible without his approval. Write a test that a write-off without Imran is refused.
```

**8.** Run the whole day, then swap the model and run it again.

```text
Run the reference day from 07:30 to 15:30 at 60x speed with the worker on its duties. Update evals/reference-day.md with every row. Then change the model in the model port to a second provider's model (tell me which config line), run the day again, and show me a side-by-side of both runs. Any row that differs between models is a bug: tell me which rule leaked into the model.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-13-standing-duties-over-the-store. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-13-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 13.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 14](class-14.md)'s page.

---

← [Class 12](class-12.md) · [All classes](README.md) · [Class 14](class-14.md) →
