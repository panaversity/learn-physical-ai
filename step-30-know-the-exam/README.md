# Step 30: Know the Exam

The exam steps begin by turning the PCPAI-F blueprint into a map of your own work. You map every objective to the step, file and test in your fork that taught it, build a small TypeScript scorer (with tests) that marks a sitting and reports by domain, and sit a first timed diagnostic drawn from the practice questions, so you know where you stand before you revise.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk wants its builders certified before they go to a client's factory floor. Before you revise anything, find out what the exam asks and where you are weakest.

> 🎓 **In a class?** This step is **class 30 of 30**. Open the [class 30 workspace](../docs/classes/class-30.md) for the day's plan and the prompts. In class: instructions 1 to 4. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🧭 This step deploys nothing and adds no code to your store. It is graded pass or fail on the evidence in its `work/` folder, and it still keeps you building: a scorer, fault drills on your own store, and timed sittings.

> ⏱️ About 4 to 6 hours: 1 for the map, 2 to 3 for the scorer, 1 to 2 for the diagnostic and its review.

## Learn first

- [Part V. Physical AI Workers](https://agentfactory.panaversity.org/physical-ai-workers/overview/): the part of the book PCPAI-F draws on, chapter by chapter
- [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/): golden sets: a question bank is one
- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): metrics you can defend: a score by domain
- [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/): the method, applied to your own revision

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

## Why this step matters

Revising without a map is reading everything again. The blueprint says what is tested and how much; your fork says where you learned it; the diagnostic says what you've kept. Put together, they tell you exactly what to revise in step 31.

## What you will learn

- What PCPAI-F tests, domain by domain and objective by objective
- Where in your own fork each objective was built
- How to score a sitting by domain with a tool you wrote and tested
- Where you are weakest before you revise

## What you will build

`work/objective-map.md` (every objective mapped to a step, a file and a test in your fork, with a confidence from 1 to 5), a TypeScript scorer in `work/scorer/` with Vitest tests that reads a sitting's answers and the answer key and reports the total, each domain and the readiness gate, and a first timed diagnostic of 35 practice questions with its scored report.

## Key concepts

- **Blueprint:** the exam's list of domains, objectives and question counts
- **Diagnostic:** a first timed sitting to find weak domains, not to pass
- **Readiness gate:** the scores you need on both mocks before you book: 56 of 70 and no domain below 65 percent

## Prerequisites

- [Step 29](../step-29-ready-for-production/README.md) finished and tagged `step-29-done`.
- The [PCPAI-F exam guide](../exam/pcpai-f-guide.md).

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder, in a **new session**, as in every step ([set up once](../docs/your-coding-agent-and-github-desktop.md)). Claude never commits or pushes; you review and commit in GitHub Desktop. In these steps Claude is a coach and a builder of tools, never the answer key: no prompt below lets it show you a mock question or an answer before you've sat it.

## Build it with Claude Code

**1. Start the step.** Start a new session and make the step's work folder.

```text
This is step 30 of the Physical AI Workers bootcamp. Read AGENTS.md, exam/pcpai-f-guide.md and step-30-know-the-exam/README.md. Create step-30-know-the-exam/work/ and a NOTES.md from docs/notes-template.md. Don't copy any earlier step's code, don't open step-32-timed-practice/mock-a/ or mock-b/, and don't commit or push.
```

**2. Map the objectives to your fork yourself first.** In `work/objective-map.md`, write one row per objective (43 rows): the step that taught it, a file in your fork where you built it, a test that proves it, and your confidence from 1 to 5. Commit it in GitHub Desktop before you ask Claude.

```text
I've written step-30-know-the-exam/work/objective-map.md myself. Check each row against my fork: does the file exist, does it do what the objective says, and does the test I named really test it? List rows where my evidence is weak or wrong, and objectives where my confidence looks too high for the evidence. Don't change my file.
```

**3. Build the scorer.** A small TypeScript program with Zod 4 for the input files and Vitest tests.

```text
In step-30-know-the-exam/work/scorer/, write a TypeScript scorer (Node.js 24, Zod 4, Vitest). Input: a sitting file (one line per question, like `12. B`) and an answer key in the format the bootcamp's answers use, where each answer names its domain as "PCPAI-F Domain N". Output: the total out of the number of questions, the score and percentage for each domain, and whether the readiness gate in exam/pcpai-f-guide.md section 9 is met (56 of 70 and each domain's minimum, rounded up). Write tests first: a perfect sitting, an empty sitting, a sitting that passes the total but fails one domain, and a malformed key. Run them. Don't read any mock's answers to build it; make your own test keys.
```

**4. Sit the diagnostic.** Thirty-five practice questions, timed, from steps 1 to 29, chosen across all ten domains in the exam's proportions, with no AI and no notes.

```text
Use the practice-questions skill to build me a 35-question timed diagnostic from the practice questions of steps 1 to 29, in the exam's domain proportions, mixed order. Ask them one at a time with no feedback, and time me for 60 minutes. When I've finished, write my answers to step-30-know-the-exam/work/diagnostic-sitting.md and the key to work/diagnostic-key.md, then run my scorer on them and save the report to work/diagnostic-report.md.
```

**5. Read the report and plan.** Write which three objectives you'll revise first in step 31, and why, in `NOTES.md`.

```text
Read my diagnostic report and my objective map. For each question I got wrong, tell me the objective it tests and whether my map rated that objective high. List objectives where I was confident and wrong; those come first. Don't give me any new questions.
```

**6. Reflect, commit and tag.** Write your three Reflection lines yourself, review the diff, commit, tag `step-30-done` and **Push origin** in GitHub Desktop.

### Evidence to commit

- `work/objective-map.md`, written by you first
- `work/scorer/` with passing tests
- The diagnostic sitting, key and report
- Your first three objectives to revise, and why, in `NOTES.md`


## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Which domain has the most questions on PCPAI-F?

- A. Safety by design, with 10 of 70.
- B. Authority and approval, with 9 of 70.
- C. The device link and the twin, with 8 of 70.
- D. Gateways and the edge, with 7 of 70.

*Choose one.*

**2.** You score 58 of 70 on a mock but 3 of 7 in Domain 8. Are you ready to book?

- A. No: Domain 8 is below its minimum of 5 of 7.
- B. Yes: 58 is above the gate of 56.
- C. Yes, as long as the other mock scored even higher than 58.
- D. No: the gate needs at least 63 of 70.

*Choose one.*

**3.** Why write the objective map yourself before asking Claude?

- A. Claude can't read the files in your fork.
- B. The map is graded on its spelling and layout.
- C. It shows what you know, not what Claude can find.
- D. Claude would refuse to write a map for you.

*Choose one.*

**4.** What is the diagnostic for?

- A. Passing the exam's first attempt early.
- B. Replacing the two mocks in step 32.
- C. Grading the bootcamp's practice questions.
- D. Finding weak domains before you revise.

*Choose one.*

**5.** Your scorer gives 72% on a sitting where you answered 50 of 70 right. Is it correct?

- A. Yes, since the pass mark is about 72%.
- B. Yes, since scorers round up by design.
- C. No: it should report 50% for 50 right answers, not 72%.
- D. No: 50 of 70 is about 71%; check rounding.

*Choose one.*

**6.** Which question type is not on PCPAI-F?

- A. A scenario with a log as an exhibit.
- B. A reference file and a refused command.
- C. The exact API of a crate version.
- D. A table of twin states and revisions.

*Choose one.*

**7.** What's the best test for your scorer?

- A. A mock's real answer key, to be realistic.
- B. Your own key, with sittings worked by hand.
- C. The scorer's own output on a past sitting.
- D. Claude's opinion of whether the scorer's output looks right to it.

*Choose one.*

**8.** You were confident on objective 4.4 and got all its diagnostic questions wrong. What next?

- A. Revise it first; confident and wrong is riskiest.
- B. Skip it, since it was probably bad luck.
- C. Revise it last, after the objectives you rated low in confidence.
- D. Change your map's confidence and move on.

*Choose one.*

**9.** Which aid may you use during PCPAI-F?

- A. Your own notes, but not AI or the internet.
- B. None: no AI, no notes and no internet.
- C. The exam guide, but nothing else at all.
- D. AI for reading exhibits, but not for answers.

*Choose one.*

**10.** A practice question's answer names "Domain 6, 6.3". What does your map tell you?

- A. Which step's README the question came from.
- B. Where you built approvals bound to a revision.
- C. How many marks that question is worth.
- D. Which model the question was written for.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** Domain 3 carries the most weight. B is wrong: Domain 6 has 9. C is wrong: Domain 4 has 8. D is wrong: Domain 8 has 7. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

2. **A.** Both the total and each domain's minimum must be met. B is wrong: the total isn't enough alone. C is wrong: both mocks must pass every part. D is wrong: the total gate is 56. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

3. **C.** The map measures your own recall. A is wrong: Claude can read the fork. B is wrong: the map isn't graded on layout. D is wrong: Claude would write it, which is the problem. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

4. **D.** A diagnostic directs revision. A is wrong: it isn't the exam. B is wrong: the mocks are still needed. C is wrong: it grades you, not the questions. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/).

5. **D.** Test your tools against hand-worked cases. A is wrong: matching the pass mark isn't the test. B is wrong: rounding should be stated and tested. C is wrong: 50 of 70 isn't 50%. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

6. **C.** The exam tests judgement, not version trivia. A is wrong: logs are allowed exhibits. B is wrong: reference files are allowed exhibits. D is wrong: tables are allowed exhibits. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

7. **B.** Test against known results you made. A is wrong: opening a mock's key spoils it. C is wrong: testing output against itself proves nothing. D is wrong: an opinion isn't a test. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

8. **A.** Overconfidence hides gaps. B is wrong: several misses isn't luck. C is wrong: it's the riskiest, so first. D is wrong: relabelling doesn't fix the gap. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

9. **B.** The exam is closed. A is wrong: notes aren't allowed. C is wrong: the guide isn't allowed. D is wrong: no AI at all. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

10. **B.** Objectives link questions to your own work. A is wrong: the step is a hint, not the map. C is wrong: every question is one mark. D is wrong: questions aren't per model. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

</details>

## Submission checklist

- [ ] `work/objective-map.md` with all 43 objectives mapped to your fork
- [ ] The scorer with tests passing
- [ ] A timed diagnostic of 35 questions, scored by domain
- [ ] Your three first objectives to revise, with reasons
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-30-done` and pushed to your fork.

## References

- [PCPAI-F exam guide](../exam/pcpai-f-guide.md)
- [The practice-questions skill](../docs/practice-questions.md)

---

[← Step 29](../step-29-ready-for-production/README.md) · [Roadmap](../README.md#roadmap) · [Step 31 →](../step-31-revise-weak-domains/README.md)
