# Step 31: Revise Your Weak Domains

You revise by objective, not by chapter. A written plan ranks your weak objectives from step 30. For each, Claude plants a fault in your own store on a throwaway `drill/<objective>` branch (an expired command that still runs, a stop latch that resets on boot, a gateway that forwards anything), and you find and explain it with AI closed. Then you rebuild one weak objective from scratch, and finish with a pace drill.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk's builders will meet real faults on real sites with nobody to ask. Revise the way the work will test you: find the fault in your own system, explain it, and fix it yourself.

> 🎓 **In a class?** This step is home work after **class 30 of 30**: do all of it at home, following the [class 30 workspace](../docs/classes/class-30.md). Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🧭 This step deploys nothing and adds no code to your store. It is graded pass or fail on the evidence in its `work/` folder, and it still keeps you building: a scorer, fault drills on your own store, and timed sittings.

> ⏱️ About 5 to 9 hours: 1 for the plan, 3 to 6 for the drills, 1 for the rebuild, and up to 1 for the pace drill.

## Learn first

- [Chapter 41: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/check-yourself/): flashcards and questions for Chapter 41, to revise by objective
- [Chapter 42: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/check-yourself/): flashcards and questions for Chapter 42
- [Chapter 43: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/check-yourself/): flashcards and questions for Chapter 43
- [Chapter 44: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/check-yourself/): flashcards and questions for Chapter 44
- [Chapter 45: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/check-yourself/): flashcards and questions for Chapter 45
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure: diagnose by cause
- [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/): recovering by cause
- [33.8 When Claude Code gets it wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/when-claude-code-gets-it-wrong/): when Claude Code gets it wrong: find it yourself

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

## Why this step matters

Re-reading feels like revision but tests nothing. A fault in your own code, found without help, tests exactly what the exam and a client's site will: can you see where the check is missing and explain why it matters? Doing it on a throwaway branch keeps your real work safe.

## What you will learn

- How to revise by objective from evidence
- How to diagnose a planted fault in your own system without AI
- How to rebuild a weak part from your understanding, not from memory of the code
- How to keep pace: about a minute and three quarters a question

## What you will build

`work/revision-plan.md` ranked from your step 30 evidence; at least six fault drills on `drill/<objective>` branches, each planted by Claude and diagnosed by you with AI closed, with your diagnosis written before you look at the answer; one weak objective rebuilt in a scratch folder; and a 20-question pace drill.

## Key concepts

- **Fault drill:** a single fault planted in your own system for you to find and explain
- **Throwaway branch:** a Git branch you delete afterwards, so a planted fault never reaches your real work
- **Pace:** the time you can spend per question: 120 minutes for 70 questions is about 1 minute 43 seconds

## Prerequisites

- [Step 30](../step-30-know-the-exam/README.md) finished and tagged `step-30-done`.
- Your step 30 diagnostic report and objective map.

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder, in a **new session**, as in every step ([set up once](../docs/your-coding-agent-and-github-desktop.md)). Claude never commits or pushes; you review and commit in GitHub Desktop. In these steps Claude is a coach and a builder of tools, never the answer key: no prompt below lets it show you a mock question or an answer before you've sat it.

## Build it with Claude Code

**1. Start the step and write your plan.** In `work/revision-plan.md`, rank at least six objectives to revise, from your step 30 report (confident-and-wrong first), with what you'll do for each. Write it yourself and commit it before step 2.

```text
This is step 31 of the Physical AI Workers bootcamp. Read AGENTS.md and step-31-revise-weak-domains/README.md. Create step-31-revise-weak-domains/work/ and NOTES.md. Then read my revision plan in work/revision-plan.md and my step 30 report, and tell me if any ranking doesn't follow the evidence. Don't change my plan, don't open the mocks, and don't commit or push.
```

**2. Make a throwaway branch for each drill.** In GitHub Desktop, create a branch `drill/<objective>` (for example `drill/4.4`) from your latest step. Each drill uses its own branch, and you delete it at the end.

**3. Have Claude plant one fault, without telling you where.**

```text
I'm on the branch drill/<objective> in my fork. Plant exactly one realistic fault in my step 29 store that breaks objective <objective> from exam/pcpai-f-guide.md (for example, for 4.4, a command that still runs after it expires). Make it look like an honest mistake, keep every test file unchanged, and don't tell me which file or line you changed. Write the answer (file, line, what you changed and why it breaks the objective) to step-31-revise-weak-domains/work/drills/<objective>-answer.md and tell me only the file name of that answer, so I don't open it until I'm done.
```

**4. Find it with AI closed.** Close the session. Run the tests, read the logs and the code, and write in `work/drills/<objective>-diagnosis.md`: the symptom, where the fault is, why it breaks the objective, which check should have caught it, and your fix. Then open the answer and mark yourself right or wrong.

**5. Fix it, then delete the branch.** Fix it yourself, run the tests, record the result, then switch back and delete the `drill/` branch in GitHub Desktop. Repeat steps 2 to 5 for each objective in your plan (at least six).

**6. Rebuild one weak objective from scratch.** Pick the weakest objective after the drills and rebuild it in `work/rebuild/` without looking at your old code: for example, the twin's expiry and revision check, or the gateway's per-device rule. Then compare.

```text
I've rebuilt objective <objective> in step-31-revise-weak-domains/work/rebuild/ without looking at my old code. Compare it with my step 29 version: what does my rebuild miss, what does it do better, and which test would catch each difference? Don't fix my rebuild.
```

**7. Pace drill.** Twenty practice questions in 35 minutes, AI closed.

```text
Use the practice-questions skill to give me a 20-question pace drill from steps 1 to 29, weighted to the objectives in my revision plan, none I've seen in my step 30 diagnostic. Time me for 35 minutes with no feedback until the end, then score it with my scorer and save the report to step-31-revise-weak-domains/work/pace-report.md.
```

**8. Reflect, commit and tag.** Write your Reflection lines yourself, review the diff, commit, tag `step-31-done` and **Push origin**.

### Evidence to commit

- `work/revision-plan.md`
- At least six drills, each with your diagnosis written before the answer, the answer, and whether you were right
- `work/rebuild/` and the comparison
- The pace drill report


## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why plant faults on a `drill/` branch rather than in your step folder?

- A. Because Git refuses changes to a tagged step.
- B. So the work-checker skips the drill's tests.
- C. Because Claude can only write to new branches.
- D. So a planted fault can never reach your real work.

*Choose one.*

**2.** After a drill, what should your diagnosis name besides the fault?

- A. Which check should have caught it.
- B. The exact time Claude took to plant it.
- C. How many lines of code it changed.
- D. Which model you'd use to find it.

*Choose one.*

**3.** A planted fault makes the stop latch reset on reboot. Which objective does it break?

- A. 3.2, the stop latched in firmware and flash.
- B. 4.4, commands with an id, expiry and revision.
- C. 6.3, approvals bound to a revision.
- D. 10.1, signed updates with rollback.

*Choose one.*

**4.** A drill's tests all pass, yet a fault was planted. What does that tell you?

- A. The fault was planted in the wrong file.
- B. A test is missing for that objective.
- C. Claude forgot to plant the fault at all.
- D. The objective isn't tested on the exam.

*Choose one.*

**5.** What's the pace on PCPAI-F?

- A. About 1 minute a question, with time to review.
- B. About 2 minutes 30 seconds a question.
- C. About 3 minutes a question with exhibits.
- D. About 1 minute 43 seconds a question.

*Choose one.*

**6.** Why rebuild one objective without looking at your old code?

- A. Your old code was probably wrong anyway.
- B. Because the rubric requires all-new code for every part of step 31.
- C. It tests your understanding, not your memory.
- D. Claude can't read code from earlier steps.

*Choose one.*

**7.** Which drill best revises objective 8.2?

- A. A broker where any device may read `#`.
- B. A twin that forgets to raise the revision.
- C. A board whose watchdog never fires.
- D. An approval not bound to the device.

*Choose one.*

**8.** You diagnose a fault correctly but your fix breaks another test. What next?

- A. Delete the branch; the diagnosis was the point.
- B. Find why, then fix both before deleting the branch.
- C. Skip the other test for the drill only.
- D. Ask Claude to fix it and move on.

*Choose one.*

**9.** Which plan order is best after the diagnostic?

- A. Alphabetical by domain, to cover everything.
- B. Confident and wrong first, then weak and unsure.
- C. The largest domains first, whatever your diagnostic score was.
- D. The domains you enjoy, to keep motivated.

*Choose one.*

**10.** When may you open a drill's answer file?

- A. As soon as the tests start failing.
- B. When you've spent ten minutes looking.
- C. After your diagnosis is written.
- D. Before you start, to check the objective.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** Throwaway branches keep real work clean. A is wrong: Git allows changes after a tag. B is wrong: the checker should still run. C is wrong: Claude can write anywhere you allow. *PCPAI-F Domain 9, Proof (9.3 Red-team your own devices).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

2. **A.** Every fault is a missing or broken check. B is wrong: time isn't evidence. C is wrong: size doesn't explain the fault. D is wrong: the drill is done without AI. *PCPAI-F Domain 9, Proof (9.3 Red-team your own devices).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

3. **A.** Map faults to objectives precisely. B is wrong: expiry isn't the latch. C is wrong: approval isn't the latch. D is wrong: updates aren't the latch. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/).

4. **B.** Passing tests with a fault means a gap in the tests. A is wrong: the file may be right. C is wrong: check the answer file first. D is wrong: every objective is examinable. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

5. **D.** 120 minutes for 70 questions. A is wrong: that's too fast. B is wrong: that's too slow. C is wrong: that's far too slow. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

6. **C.** Rebuilding from understanding shows what you know. A is wrong: it may be fine; that's not why. B is wrong: there's no such rule. D is wrong: Claude can read it. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

7. **A.** 8.2 is MQTT topic rules. B is wrong: that's 4.4. C is wrong: that's 3.3. D is wrong: that's 6.3. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

8. **B.** Finish the fix properly; it's part of the skill. A is wrong: the fix is part of the drill. C is wrong: skipping hides a real problem. D is wrong: the drill is AI-closed. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands).* Read: [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/).

9. **B.** Revise where the risk is highest. A is wrong: alphabetical ignores evidence. C is wrong: weight matters, but evidence comes first. D is wrong: enjoyment isn't evidence. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

10. **C.** Write first; then check. A is wrong: failing tests are your clue, not the answer. B is wrong: a time limit isn't the rule. D is wrong: that spoils the drill. *PCPAI-F Domain 9, Proof (9.3 Red-team your own devices).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

</details>

## Submission checklist

- [ ] A revision plan ranked from your step 30 evidence
- [ ] At least six fault drills, each diagnosed with AI closed before the answer was opened
- [ ] One weak objective rebuilt and compared
- [ ] A 20-question pace drill in 35 minutes, scored
- [ ] Every `drill/` branch deleted; no planted fault in any step folder
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-31-done` and pushed to your fork.

## References

- [PCPAI-F exam guide](../exam/pcpai-f-guide.md)
- [The practice-questions skill](../docs/practice-questions.md)

---

[← Step 30](../step-30-know-the-exam/README.md) · [Roadmap](../README.md#roadmap) · [Step 32 →](../step-32-timed-practice/README.md)
