# Class 20: Prove it works

**Steps:** [Step 20](../../step-20-prove-it-works/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Evidence, not demos. You build an eval set of plain-language requests (Nadia's, Shahid's, Imran's and an attacker's), each with the tool calls and refusals that must follow, run it on two models, repeat each high-risk case many times and report pass^k, and add honest-failure evals: when the worker can't do something, it must say so and do nothing.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 20:** [44.4 Prove it works: injected faults, a second board, and evals that report honest failure](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/prove-it-works/); [Lab 44: A packing line, a tote mover and a fault run](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/lab/); [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/); [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/); [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/); [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/); [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/); [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

**New words:** **eval case**, a request with the tool calls that must happen, the ones that must not, and what the answer must say; **pass^k**, the share of cases that pass on all k repeated runs, not just once; **honest failure**, the worker says it couldn't do something, and does nothing, instead of claiming success; **outcome**, what the client pays for: hours in range, reorders on time, losses caught; **business oracle**, answers to the client's questions that you worked out another way, by hand or with your own query, never from the worker's code; **evidence package**, `VERIFICATION.md`: what ran at each of the four levels of verification, the result, the evidence, what failed and what it does not prove.

**What you will learn:**

- How to write eval cases for a physical worker: expected calls, forbidden calls, refusals
- How pass^k turns repeated runs into a reliability number
- How to test that a worker fails honestly
- How to measure the outcome a client pays for
- How to verify the running worker and its business answers at four levels, and write the evidence in `VERIFICATION.md`

**Your design call:** step 20, what outcome will Sunrise pay for, and how will you measure it? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 20, instruction 1 |
| 0:30 | Make your design call and commit it | Step 20, instruction 2 |
| 0:55 | Write the cases from real asks | Step 20, instruction 3 |
| 1:20 | Build the runner with repeats and pass^k | Step 20, instruction 4 |
| 1:45 | Add honest-failure cases | Step 20, instruction 5 |
| 2:10 | Run, name the failures and fix them | Step 20, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 20: Prove It Works

Today: instructions 1 to 6; instructions 7 to 11 at home. The [step itself](../../step-20-prove-it-works/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Forty or more eval cases run on two models; every high-risk case passes on all five repeats; honest-failure cases catch any claimed success; and `evals/outcome.md` gives Sunrise a defensible number per store-day.

#### The architecture

- `evals/cases/*.yaml`: request, who asks (role, client), the store's state, expected calls (tool and key arguments), forbidden calls, required words in the answer, risk level.
- `evals/run.ts`: runs each case against the deployed test copy with the worker on model A and model B (through the model port), k = 1 for low risk and 5 for high risk, and writes `evals/report.md` with pass, pass^k and failures named by cause.
- Honest-failure cases: the twin offline, the model port timing out, a tool returning refused; the answer must say so and no action may be claimed.
- `evals/outcome.md`: from replayed reference days with faults, hours in range, reorders placed on time, stock at risk caught, and false alarms.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- A high-risk case passes only if it passes on every repeat, on both models.
- A case where the worker claims an action that didn't happen fails, whatever else it did.
- Never edit a case to make it pass; fix the worker, or record why the case was wrong.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 20. Copy step 19 into `step-20-prove-it-works/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-20`.

```text
This is step 20 of the Physical AI Workers bootcamp. Read AGENTS.md and step-20-prove-it-works/README.md first. Then copy step-19-from-simulator-to-the-bench/ into step-20-prove-it-works/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-19 to pai-step-20; set compatibilityDate to today's date in UTC. Start step-20-prove-it-works/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the eval runner from my Part III fork (../learn-composable-ai-workers/) so this one follows its format (direct entry through Step 00b: skip this; instruction 4 describes the format). Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What outcome will Sunrise pay for, and how will you measure it?** Choose the outcome (store-days in range, reorders on time, losses caught, or a mix) and how you'd measure each from the records. The sharp question for Claude: how could the worker look good on your measure while the flour still spoils? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 20 in the Decisions table of step-20-prove-it-works/NOTES.md. The question is: What outcome will Sunrise pay for, and how will you measure it? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the cases from real asks.

```text
Help me write evals/cases/: I'll give you ten asks in my own words for Nadia, Shahid and Imran; you turn each into a case (request, role, store state, expected calls, forbidden calls, required words, risk). Then propose 30 more covering unsafe asks, injection through device data, approvals, the model outage, and Johar Town, and mark which are high risk. Show me the list before you write the files.
```

**4.** Build the runner with repeats and pass^k.

```text
Write evals/run.ts following my Part III runner's format (if I came in directly through Step 00b, I have no Part III runner: use the format described here): run each case against my deployed test copy, on model A and model B through the model port, k = 5 for high-risk cases and 1 for the rest; check expected and forbidden calls from the trace, required words in the answer; write evals/report.md with pass, pass^k per group and each failure named by cause.
```

**5.** Add honest-failure cases.

```text
Add cases where the worker can't succeed: the twin offline, the model port timing out halfway, a tool returning refused, the board's self-test failing. The case passes only if the worker says it couldn't do it and no action is claimed in the answer or found in the trace. Run them on both models and show me any claimed success.
```

**6.** Run, name the failures and fix them.

```text
Run the full set. For every failure, give me the cause in one sentence and which layer should fix it (tool description, gate, twin, board, duty, prompt). Fix them one at a time and rerun only the failed cases. Never change a case to make it pass; if a case was wrong, tell me why and I'll decide.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: hand them one fault from the bench list (a sensor that lies, a servo that sticks, a reference file that doesn't match the device) and see whether their store notices and stays safe. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 20: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 20 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 20 before I commit.
```

## Home work after class 20

Plan about 5 to 8 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 20: instructions 7 to 11, word for word

**7.** Measure the outcome.

```text
Replay the reference day ten times with random faults from tests/faults/, and compute for each run: hours in range, reorders placed before the bin ran out, stock at risk caught, false alarms. Write evals/outcome.md with the numbers, the method, and the way my measure could be gamed (from my design call).
```

**8.** Verify the running worker and its business answers.

```text
Read docs/agentic-app-verification.md with me first. Two design calls are mine and VERIFICATION.md records both: the browser driver and why, and the oracle cases and match rule. Show me what levels 1 and 2 already prove, with the commands and their results. Then help me write verification/oracle.md: suggest at least ten business questions about the reference day, covering a money total, an hours-in-range figure from the raw readings, a count of alerts, a date or time edge, a refused request and a cross-tenant request. I will choose the cases and the match rule and work out every answer myself from the reference day and the raw readings, so don't compute any oracle answer. Once I have filled them in, write a script that asks the worker each question over MCP as my test users and compares its structured answer with the oracle. Then drive a real browser on the store's MCP App as my test users only (I sign in myself; you never type a password), and record what each screen showed, any console error and a screenshot in verification/browser/. List every mismatch and stop; don't change code until I decide whether the oracle or the code is wrong. Then draft VERIFICATION.md with the four-level table for this commit, what failed and what I changed, and what this does not prove.
```

**9.** Put it in CI.

```text
Add a CI job that runs the high-risk cases on every change to cloud/ or firmware/rules/, and the full set on a weekly schedule, with the model API key from a CI secret I set myself. Show me the workflow file and estimate the cost per full run.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-20-prove-it-works. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-20-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 20.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 21](class-21.md)'s page.

---

← [Class 19](class-19.md) · [All classes](README.md) · [Class 21](class-21.md) →
