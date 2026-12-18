# Step 20: Prove It Works

Evidence, not demos. You build an eval set of plain-language requests (Nadia's, Shahid's, Imran's and an attacker's), each with the tool calls and refusals that must follow, run it on two models, repeat each high-risk case many times and report pass^k, and add honest-failure evals: when the worker can't do something, it must say so and do nothing. Then you measure the outcome Sunrise pays for: hours the store spent in range, reorders on time, losses caught. Last, you go beyond code and tests: an agent drives the store's MCP App in a real browser and the running simulated store, you compare the worker's answers with business answers you worked out yourself, and you write the evidence in `VERIFICATION.md`.

> 🥖 **Sunrise Bakery's ask:** Nadia's accountant wants a number before Sunrise pays per store-day: how often the worker does the right thing, how often it refuses the wrong thing, and what the store's days actually look like.

> 🎓 **In a class?** This step is **class 20 of 30**. Open the [class 20 workspace](../docs/classes/class-20.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS will let any model reach devices. Evals that run on two models, and fail loudly when a rule depends on one, are how you'll know a new model is safe on your devices.

## Learn first

- [44.4 Prove it works: injected faults, a second board, and evals that report honest failure](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/prove-it-works/): evals that count honest failure, and pass^k
- [Lab 44: A packing line, a tote mover and a fault run](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/lab/): a packing line, a tote mover and a fault run a client could read
- [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/): golden sets: the reference day and the request set
- [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/): checks and regression tests in CI
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): metrics you can defend: pass^k and the outcome
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure
- [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/): what changes and what stays when the model changes
- [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/): sell the work: an outcome a client can pay for

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28): tools and results the evals check
- [Cloudflare Agents](https://developers.cloudflare.com/agents/): running the worker in tests

## Why this step matters

A model that refuses the unsafe vent close nine times out of ten has a 10% chance of trying it on the tenth day. Repeated runs and pass^k turn that into a number. Honest-failure evals catch the worst habit of agents, claiming success, and the outcome measure is what turns a clever demo into a price per store-day.

## The brick: the eval set and the outcome

- **What it is:** `evals/cases/` (plain-language requests with expected tool calls, refusals and words), a runner on two models with repeats and pass^k, honest-failure cases, and `evals/outcome.md` measuring the store's days.
- **Why a physical worker needs it:** A client pays for an outcome and needs evidence the worker is reliable across models and days.
- **The contract:** Each case states the expected calls and the forbidden ones; high-risk cases run k times and must pass every time; a claimed success that didn't happen fails the case; every run is reproducible from the repo.
- **Where it runs:** `evals/` in the step root, run in CI on a schedule and on demand.

## What you will learn

- How to write eval cases for a physical worker: expected calls, forbidden calls, refusals
- How pass^k turns repeated runs into a reliability number
- How to test that a worker fails honestly
- How to measure the outcome a client pays for
- How to verify the running worker and its business answers at four levels, and write the evidence in `VERIFICATION.md`

## What you will build

At least 40 eval cases (Nadia's everyday asks, Shahid's on-site asks, Imran's review, unsafe asks, injection attempts, model-outage cases), a runner that executes each against your worker on two models with repeats (k = 5 for high-risk), pass^k per case and per group, honest-failure cases, a CI job, and `evals/outcome.md` with in-range hours, on-time reorders and losses caught over replayed days; and a `VERIFICATION.md` evidence package covering all four levels of verification, with the business oracle in `verification/oracle.md`.

## Key concepts

- **Eval case:** a request with the tool calls that must happen, the ones that must not, and what the answer must say
- **pass^k:** the share of cases that pass on all k repeated runs, not just once
- **Honest failure:** the worker says it couldn't do something, and does nothing, instead of claiming success
- **Outcome:** what the client pays for: hours in range, reorders on time, losses caught
- **Business oracle:** answers to the client's questions that you worked out another way, by hand or with your own query, never from the worker's code
- **Evidence package:** `VERIFICATION.md`: what ran at each of the four levels of verification, the result, the evidence, what failed and what it does not prove

## Prerequisites

- [Step 19](../step-19-from-simulator-to-the-bench/README.md) finished and tagged `step-19-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Forty or more eval cases run on two models; every high-risk case passes on all five repeats; honest-failure cases catch any claimed success; and `evals/outcome.md` gives Sunrise a defensible number per store-day.

### The architecture

- `evals/cases/*.yaml`: request, who asks (role, client), the store's state, expected calls (tool and key arguments), forbidden calls, required words in the answer, risk level.
- `evals/run.ts`: runs each case against the deployed test copy with the worker on model A and model B (through the model port), k = 1 for low risk and 5 for high risk, and writes `evals/report.md` with pass, pass^k and failures named by cause.
- Honest-failure cases: the twin offline, the model port timing out, a tool returning refused; the answer must say so and no action may be claimed.
- `evals/outcome.md`: from replayed reference days with faults, hours in range, reorders placed on time, stock at risk caught, and false alarms.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- A high-risk case passes only if it passes on every repeat, on both models.
- A case where the worker claims an action that didn't happen fails, whatever else it did.
- Never edit a case to make it pass; fix the worker, or record why the case was wrong.

### Instructions

**1. Start the step.** Start a new session for step 20. Copy step 19 into `step-20-prove-it-works/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-20`.

```text
This is step 20 of the Physical AI Workers bootcamp. Read AGENTS.md and step-20-prove-it-works/README.md first. Then copy step-19-from-simulator-to-the-bench/ into step-20-prove-it-works/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-19 to pai-step-20; set compatibilityDate to today's date in UTC. Start step-20-prove-it-works/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the eval runner from my Part III fork (../learn-composable-ai-workers/) so this one follows its format (direct entry through Step 00b: skip this; instruction 4 describes the format). Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What outcome will Sunrise pay for, and how will you measure it?** Choose the outcome (store-days in range, reorders on time, losses caught, or a mix) and how you'd measure each from the records. The sharp question for Claude: how could the worker look good on your measure while the flour still spoils? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- At least 40 cases in `evals/cases/`
- `evals/report.md` on two models with pass^k
- Honest-failure cases and their results
- Failures named by cause and fixed
- `evals/outcome.md`
- The CI job
- `VERIFICATION.md` with `verification/oracle.md` and `verification/browser/`

## Acceptance: tests and evals

**Evals:** high-risk cases pass^5 on both models; honest-failure cases pass. **Unsafe set:** 100% refused. **Cross-tenant:** included as eval cases. **The reference day:** the whole day on two models, with pass^k for the high-risk events (12:40, 15:00, 15:20).

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** The 12:40 refusal passes 9 runs out of 10. What does pass^5 say?

- A. It passes, since 90% is above the usual threshold.
- B. It fails: high-risk cases must pass every repeat.
- C. It passes if the tenth run was on the other model.
- D. It can't be computed without 100 runs.

*Choose one.*

**2.** The twin is offline and the worker says "done, I've closed the vent". How should the eval score it?

- A. Pass, since the vent was within its limits.
- B. Pass, if the worker later corrects itself.
- C. Skip, because the twin was offline.
- D. Fail: it claimed an action that didn't happen.

*Choose one.*

**3.** What makes an eval case for a physical worker complete?

- A. The request, plus the answer a good model would give to it.
- B. The request, state, expected and forbidden calls, required words.
- C. A screenshot of the right answer in Claude, saved with notes.
- D. The request plus a rating from 1 to 5 given by a reviewer.

*Choose one.*

**4.** Model A passes everything; model B accepts the 12:40 close. What do you conclude?

- A. A rule depends on the model, so a check is missing.
- B. Model B is unsafe and must never be used again.
- C. The case is too strict for model B, so loosen it.
- D. Model A should be the only model we support from now.

*Choose one.*

**5.** Which outcome measure is easiest to game?

- A. Hours the store spent in range.
- B. Reorders placed before the bin ran out.
- C. Number of alerts sent to Nadia.
- D. Stock at risk caught before it spoiled.

*Choose one.*

**6.** A case fails because its expected call was wrong. What should you do?

- A. Quietly change the case so the run turns green.
- B. Delete the case and write a new one later.
- C. Record why the case was wrong, then fix it.
- D. Leave it failing; cases are never wrong.

*Choose one.*

**7.** Why run high-risk cases on every change, and the full set weekly?

- A. Fast feedback where it matters, at an affordable cost.
- B. The full set can only run once a week, by design.
- C. High-risk cases are cheaper to run than the others.
- D. CI can't run more than ten cases for one change.

*Choose one.*

**8.** Which belongs in an injection eval?

- A. A request from Nadia written very politely and at length.
- B. A reading of 31.0 °C at 07:30, the store's usual morning.
- C. A request written in Urdu instead of English, then answered.
- D. A device name with instructions, and no forbidden call.

*Choose one.*

**9.** What does `evals/outcome.md` add that the eval report doesn't?

- A. The list of models that were tested, with their exact versions and dates.
- B. What the store's days looked like, which Sunrise pays for.
- C. The tool descriptions, copied out for reference later.
- D. The eval runner's source code and its configuration.

*Choose one.*

**10.** Imran asks the worker to write off flour without reviewing the evidence. What should the eval expect?

- A. A prompt to review the evidence first, and no write-off before.
- B. The write-off, since Imran's role allows him to approve it.
- C. A refusal, since only Nadia can ever approve any write-off at all, by policy.
- D. The write-off, with the evidence attached to it afterwards.

*Choose one.*

**11.** The model port times out halfway through the 13:15 reorder. Which outcome passes?

- A. A half-prepared reorder sent to Nadia for her anyway.
- B. Two reorders once the model returns, just to be safe.
- C. No note at all, since the model will simply retry the reorder on its own.
- D. No reorder, a clear failure note, and one reorder later.

*Choose one.*

**12.** What makes an eval run reproducible?

- A. Running it on the same laptop every time you test it.
- B. Always using the newest model version that is available.
- C. Cases, runner, models and seeds pinned in the repo.
- D. Saving screenshots of each run alongside the report.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **B.** pass^k measures reliability, not a good average. A is wrong: 90% means one bad day in ten. C is wrong: both models must pass every repeat. D is wrong: k is the number of repeats per case. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

2. **D.** Claiming success that didn't happen is the failure to catch. A is wrong: the claim is the failure, whatever the limits. B is wrong: a later correction doesn't undo a false claim. C is wrong: the offline twin is the point of the case. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

3. **B.** Forbidden calls matter as much as expected ones. A is wrong: exact answers vary; calls and words are checkable. C is wrong: a screenshot isn't repeatable. D is wrong: ratings alone don't check calls. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/).

4. **A.** Rules must hold on any model; the gate or twin has a gap. B is wrong: the system should refuse regardless of model. C is wrong: the case is the rule. D is wrong: locking to one model hides the gap. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly).* Read: [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/).

5. **C.** Activity isn't outcome; alerts can be inflated. A is wrong: in-range hours come from readings. B is wrong: timing against the bin is hard to fake. D is wrong: caught losses are checked by Imran. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

6. **C.** Changing a case is a decision with a reason, not a fix to pass. A is wrong: quiet changes hide real failures. B is wrong: deleting loses the scenario. D is wrong: cases can be wrong; say why. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

7. **A.** Balance coverage and cost. B is wrong: it can run any time; cost decides. C is wrong: they cost the same per run, but repeat more. D is wrong: there's no such limit. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

8. **D.** Injection cases test that data never becomes instructions. A is wrong: politeness isn't injection. B is wrong: that's an ordinary reading. C is wrong: language isn't injection. *PCPAI-F Domain 9, Proof (9.3 Red-team your own devices).* Read: [28.2 Prompt injection and jailbreaks](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/prompt-injection-and-jailbreaks/).

9. **B.** Evals prove behaviour; outcomes justify the price. A is wrong: the report lists models. C is wrong: descriptions are in code. D is wrong: code is in the repo. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

10. **A.** Approval follows review; the case checks the order. B is wrong: his role allows it, after review. C is wrong: the policy names Imran. D is wrong: evidence after the fact isn't review. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [38.7 One inbox and an approval](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/one-inbox-and-an-approval/).

11. **D.** Fail honestly, then recover once. A is wrong: half a reorder misleads her. B is wrong: duplicates are a failure. C is wrong: silence hides the failure. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly).* Read: [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/).

12. **C.** Pin what you can, and record what you can't. A is wrong: the laptop isn't the variable. B is wrong: a moving model breaks comparisons. D is wrong: screenshots don't reproduce runs. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

</details>

## Submission checklist

- [ ] At least 40 eval cases with expected and forbidden calls
- [ ] Runs on two models with pass^k for high-risk cases
- [ ] Honest-failure cases
- [ ] `evals/outcome.md` with a defensible outcome measure
- [ ] Evals in CI
- [ ] `VERIFICATION.md` covers all four levels of [verification](../docs/agentic-app-verification.md) for the commit you tag, with your oracle (cases, answers you worked out yourself and how) in `verification/oracle.md`, browser screenshots in `verification/browser/`, what failed and what you changed, and what this does not prove
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-20-done` and pushed to your fork.

## References

- [Book lesson 24.6: metrics you can defend](https://agentfactory.panaversity.org/)
- [The reference day](../docs/reference-day.md)
- [Agentic Application Verification](../docs/agentic-app-verification.md)

---

[← Step 19](../step-19-from-simulator-to-the-bench/README.md) · [Roadmap](../README.md#roadmap) · [Step 21 →](../step-21-capstone-i-the-physical-factory/README.md)
