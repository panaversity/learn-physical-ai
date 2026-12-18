# Step 32: Timed Practice and Booking

Two fixed mocks, each 70 questions in the exam's domain counts, sat under exam conditions: 120 minutes, no AI, no notes. You score each with your own scorer, review every miss by objective, and book PCPAI-F only when both mocks pass the readiness gate: 56 of 70 or better, with no domain below its minimum.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk books the exam for builders who are ready, not for those who hope. Show the evidence: two timed sittings that pass the gate.

> 🎓 **In a class?** This step is home work after **class 30 of 30**: do all of it at home, following the [class 30 workspace](../docs/classes/class-30.md). After it, submit milestone 8. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🧭 This step deploys nothing and adds no code to your store. It is graded pass or fail on the evidence in its `work/` folder, and it still keeps you building: a scorer, fault drills on your own store, and timed sittings.

> ⏱️ About 4 to 7 hours: two sittings of 2 hours, up to 1½ hours of review for each, and the booking decision.

## Learn first

- [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/): metrics you can defend: the gate is one
- [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/): naming the failure: review every miss by cause
- [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/): the method, applied to a decision

## Why this step matters

A mock you can repeat until you remember it measures memory. Two fixed mocks, each sat once under exam conditions and scored by domain, measure readiness, and the gate stops you booking on a lucky total with a weak domain behind it.

## What you will learn

- How to sit a 70-question paper in 120 minutes at a steady pace
- How to review misses by objective and cause, not by question
- How to decide, from evidence, whether to book

## What you will build

Two timed sittings (Mock A in `mock-a/`, Mock B in `mock-b/`), each scored with your step 30 scorer; a review of every miss by objective and cause; targeted revision between the mocks; and `work/booking-decision.md`: book now, or what you'll do first and when you'll sit again.

## Key concepts

- **Mock:** a full practice exam in the real exam's shape, sat once under its conditions
- **Readiness gate:** both mocks at 56 of 70 or better, with no domain below its minimum: 4 of 5, 6 of 8, 7 of 10, 6 of 8, 4 of 6, 6 of 9, 5 of 7, 5 of 7, 4 of 5 and 4 of 5
- **Review by cause:** sorting misses into didn't know, misread, ran out of time or second-guessed, because each has a different fix

## Prerequisites

- [Step 31](../step-31-revise-weak-domains/README.md) finished and tagged `step-31-done`.
- Your scorer from step 30.

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder, in a **new session**, as in every step ([set up once](../docs/your-coding-agent-and-github-desktop.md)). Claude never commits or pushes; you review and commit in GitHub Desktop. In these steps Claude is a coach and a builder of tools, never the answer key: no prompt below lets it show you a mock question or an answer before you've sat it.

## The mocks

- [Mock A questions](mock-a/questions.md) · answers in `mock-a/answers.md`
- [Mock B questions](mock-b/questions.md) · answers in `mock-b/answers.md`

Each has 70 questions in the exam's domain counts (5, 8, 10, 8, 6, 9, 7, 7, 5 and 5 for Domains 1 to 10), and none is shared with the other mock or with any step's practice questions. Claude wrote them; an expert check of the keys is still owed. **Don't open a mock's questions or answers before you sit it.**

## Build it with Claude Code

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

### Evidence to commit

- Both sittings, scored, with reports
- Your review of each mock by objective and cause
- `work/booking-decision.md`


## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** You pass Mock A at 60 of 70 and Mock B at 54 of 70. Should you book?

- A. No: Mock B's 54 is below the gate of 56.
- B. Yes: the average of the two is 57.
- C. Yes: Mock A's 60 shows you can pass the exam comfortably.
- D. No: you need 60 or more on both mocks.

*Choose one.*

**2.** Which miss cause is fixed by pacing, not revision?

- A. Didn't know the objective.
- B. Misread a refused command as allowed.
- C. Second-guessed a right first answer.
- D. Ran out of time at the end.

*Choose one.*

**3.** Why sit each mock only once?

- A. The scorer can't read a second sitting.
- B. The mocks are deleted after one sitting.
- C. A resit measures memory, not readiness.
- D. The rubric gives no marks for a resit.

*Choose one.*

**4.** Your Mock A misses cluster in the last twenty minutes. What's the likely cause?

- A. The last questions are harder by design.
- B. Pace: too long on early questions.
- C. The mock's key is wrong for those questions.
- D. Domain 10 is always placed last.

*Choose one.*

**5.** What should you do between Mock A and Mock B?

- A. Read Mock B's questions to see what's coming.
- B. Revise the objectives your review named.
- C. Resit Mock A until you score 70.
- D. Nothing, so Mock B measures the same you.

*Choose one.*

**6.** You score 58 on both mocks but 5 of 10 in Domain 3 each time. What's your decision?

- A. Book: 58 is above the gate on both mocks.
- B. Not yet: Domain 3's minimum is 7 of 10.
- C. Book, and revise Domain 3 before the exam.
- D. Not yet: the total gate is 63 of 70.

*Choose one.*

**7.** Where should the mock answers be looked at first?

- A. After the sitting, by the scorer.
- B. Before the sitting, to learn the format.
- C. During the sitting, for hard questions.
- D. Never: only the total matters.

*Choose one.*

**8.** A third mock is needed. Where should it come from?

- A. Mock A again, since enough time has passed.
- B. The book's quizzes, timed at 120 minutes.
- C. A new mock from the practice-questions skill.
- D. The step practice questions you've seen.

*Choose one.*

**9.** Your review says "misread" for a question about an expired command. What's the fix?

- A. Read each scenario's times first.
- B. Revise Domain 4 from the start again.
- C. Answer faster to leave review time.
- D. Skip questions with times in them.

*Choose one.*

**10.** What does `work/booking-decision.md` need to be convincing?

- A. A screenshot of the exam's booking page.
- B. Claude's recommendation to book or wait.
- C. The number of hours you studied.
- D. Both reports, the gate checked, your reasons.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** Both mocks must pass the gate. B is wrong: the gate isn't an average. C is wrong: one mock isn't enough. D is wrong: the gate is 56. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

2. **D.** Each cause has its own fix. A is wrong: that needs revision. B is wrong: that needs careful reading. C is wrong: that needs trust in first answers. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

3. **C.** Fixed mocks are single-use measures. A is wrong: the scorer would work. B is wrong: they aren't deleted. D is wrong: it's about the measure, not marks. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/).

4. **B.** Clusters by time point to pacing. A is wrong: order is mixed, not by difficulty. C is wrong: a cluster by time isn't a key problem. D is wrong: domains are mixed through the mock. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

5. **B.** Revise from evidence, then measure again. A is wrong: that spoils Mock B. C is wrong: that measures memory. D is wrong: revising is the point of the gap. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/).

6. **B.** Domain minimums are part of the gate. A is wrong: the total isn't the whole gate. C is wrong: booking first ignores the gate. D is wrong: the total gate is 56. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

7. **A.** Answers after, never before. B is wrong: the guide shows the format. C is wrong: that's not a sitting. D is wrong: the review needs them. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

8. **C.** A new measure needs new questions. A is wrong: you've seen Mock A. B is wrong: they aren't in the exam's shape. D is wrong: you've seen them. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/).

9. **A.** Misreads are fixed by reading habits. B is wrong: you knew it; you misread. C is wrong: faster makes misreads worse. D is wrong: skipping loses marks. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

10. **D.** Decide from evidence and show it. A is wrong: booking isn't evidence. B is wrong: the decision is yours. C is wrong: hours aren't readiness. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [How the Panaversity team works](https://agentfactory.panaversity.org/claude-and-chatgpt-2/new-way-of-working/how-the-panaversity-team-works/).

</details>

## Submission checklist

- [ ] Mock A and Mock B each sat once in 120 minutes, with no AI and no notes
- [ ] Both scored with your own scorer, by domain
- [ ] A review of every miss by objective and cause
- [ ] A booking decision that follows the gate
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-32-done` and pushed to your fork.

## References

- [PCPAI-F exam guide](../exam/pcpai-f-guide.md)
- [The practice-questions skill](../docs/practice-questions.md)

---

[← Step 31](../step-31-revise-weak-domains/README.md) · [Roadmap](../README.md#roadmap)
