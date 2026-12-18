# Class 30: Know the exam, then revise

**Steps:** [Step 30](../../step-30-know-the-exam/README.md), [Step 31](../../step-31-revise-weak-domains/README.md), [Step 32](../../step-32-timed-practice/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The exam steps begin by turning the PCPAI-F blueprint into a map of your own work. You map every objective to the step, file and test in your fork that taught it, build a small TypeScript scorer (with tests) that marks a sitting and reports by domain, and sit a first timed diagnostic drawn from the practice questions, so you know where you stand before you revise.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 30:** [Part V. Physical AI Workers](https://agentfactory.panaversity.org/physical-ai-workers/overview/); [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/); [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/); [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).
- **Step 31:** [Chapter 41: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/check-yourself/); [Chapter 42: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/check-yourself/); [Chapter 43: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/check-yourself/); [Chapter 44: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/check-yourself/); [Chapter 45: Check yourself](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/check-yourself/); [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/); [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/); [33.8 When Claude Code gets it wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/when-claude-code-gets-it-wrong/).
- **Step 32:** the same lessons as above.

**New words:** **blueprint**, the exam's list of domains, objectives and question counts; **diagnostic**, a first timed sitting to find weak domains, not to pass; **readiness gate**, the scores you need on both mocks before you book: 56 of 70 and no domain below 65 percent.

**What you will learn:**

- What PCPAI-F tests, domain by domain and objective by objective
- Where in your own fork each objective was built
- How to score a sitting by domain with a tool you wrote and tested
- Where you are weakest before you revise

**Have open:** Claude Desktop's **Code** tab on your fork, GitHub Desktop, [the PCPAI-F exam guide](../../exam/pcpai-f-guide.md) and your `Practice:` and `Missed:` lines from steps 1 to 29.

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 30, instruction 1 |
| 0:40 | Map the objectives to your fork yourself first | Step 30, instruction 2 |
| 1:20 | Build the scorer | Step 30, instruction 3 |
| 2:00 | Sit the diagnostic | Step 30, instruction 4 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 30: Know the Exam

Today: instructions 1 to 4; instructions 5 and 6 at home. The [step itself](../../step-30-know-the-exam/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### The instructions for today, word for word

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

### 🔍 Peer check (10 minutes)

With every AI app closed, swap one diagnostic question you missed with a classmate, and explain the right answer and why each wrong option is wrong to each other. It isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 30: today's instructions 1 to 4 done, or you know exactly what is left
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 30 before I commit.
```

## Home work after class 30

Plan about 10 to 19 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 30: instructions 5 and 6, word for word

**5. Read the report and plan.** Write which three objectives you'll revise first in step 31, and why, in `NOTES.md`.

```text
Read my diagnostic report and my objective map. For each question I got wrong, tell me the objective it tests and whether my map rated that objective high. List objectives where I was confident and wrong; those come first. Don't give me any new questions.
```

**6. Reflect, commit and tag.** Write your three Reflection lines yourself, review the diff, commit, tag `step-30-done` and **Push origin** in GitHub Desktop.

### 2. Step 31: instructions 1 to 8, word for word

This whole step is home work.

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

### 3. Step 32: instructions 1 to 7, word for word

This whole step is home work.

**1. Start the step.**

```text
This is step 32 of the Physical AI Workers bootcamp. Read AGENTS.md and step-32-timed-practice/README.md, but don't open mock-a/ or mock-b/. Create step-32-timed-practice/work/ and NOTES.md. Don't commit or push.
```

**2. Sit Mock A under exam conditions.** Either on paper (print `mock-a/questions.md`, set a 120-minute timer, write your letters, then type them into `work/mock-a/my-answers.md`, one line per question like `12. B`), or as a timed sitting with the practice-questions skill. Close every other window and every AI chat.

```text
Use the practice-questions skill to run Mock A as a timed sitting: mock-begin for mock-a, 120 minutes, one question at a time, no feedback and no help until mock-finish. It writes my answers to step-32-timed-practice/work/mock-a/my-answers.md.
```

**3. Score it with your own scorer.**

```text
Run my scorer from step-30-know-the-exam/work/scorer/ on step-32-timed-practice/work/mock-a/my-answers.md and mock-a/answers.md. Save the report to work/mock-a-report.md with the total, every domain and whether the readiness gate is met.
```

**4. Review every miss by objective and cause.** Write the review yourself in `work/mock-a-review.md`: for each miss, the objective, the cause (didn't know, misread, ran out of time, second-guessed) and the fix. Then ask Claude to challenge it.

```text
Read my review in step-32-timed-practice/work/mock-a-review.md, the report and mock-a/answers.md. Tell me where I named the wrong cause, any pattern across my misses (a domain, a kind of exhibit, the last twenty minutes), and which two objectives to revise before Mock B. Don't show me any Mock B question.
```

**5. Revise, then sit Mock B the same way.** Revise the objectives from your review (a drill from step 31 is a good way), then repeat steps 2 to 4 for Mock B.

**6. Decide whether to book.** Write `work/booking-decision.md` yourself: both reports, the gate (met or not, on each mock), and your decision. If you're not ready, write what you'll revise and when you'll sit a Claude-written third mock from the practice-questions skill.

```text
Read my booking decision and both mock reports. Check my gate arithmetic against exam/pcpai-f-guide.md section 9, and tell me if my decision follows the evidence. Don't decide for me.
```

**7. Reflect, commit and tag.** Write your Reflection lines yourself, review the diff, commit, tag `step-32-done` and **Push origin**.

### 4. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 5. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 6. Submit milestone 8: The PCPAI-F exam

Submit last, once everything above is committed, tagged and pushed: update the form with your fork's URL and `32` as the last step you completed ([SUBMITTING, section 8](../../SUBMITTING.md#8-submit-your-work)).

---

← [Class 29](class-29.md) · [All classes](README.md)
