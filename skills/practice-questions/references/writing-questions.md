# Writing new questions

Use this when the learner asks for more practice questions or a new mock. You write the whole set and its key **before** the learner sees any of it, save both, and run `validate` until it passes. The verdicts then come from the saved key, never from a judgement made after the learner answers.

## Where to save

- **More questions for a step:** `step-NN-<name>/work/extra/set-N/questions.md` and `answers.md` (the next free N).
- **A new mock:** `step-32-timed-practice/work/mock-c/` (then `mock-d/`, and so on), with `questions.md` and `answers.md`. Its sitting answers go in the same folder.

## What to write about

**Never ask the learner what to cover.** The scope is already set:

- **For a step:** only that step's topics: its **What you will learn**, **Key concepts**, **The rails**, and the lessons and docs its README links. Test the ideas the existing questions cover least, and never copy or lightly reword an existing question.
- **For a mock:** 70 questions in PCPAI-F's domain counts (`exam/pcpai-f-guide.md`): Domain 1: 5, Domain 2: 8, Domain 3: 10, Domain 4: 8, Domain 5: 6, Domain 6: 9, Domain 7: 7, Domain 8: 7, Domain 9: 5, Domain 10: 5, in mixed order, each with one right answer, tagged with its objective.
- **How many:** 10 by default for a step, or what the learner asks for, up to 20 a set.

## The questions file

Open with these lines, then the questions:

```markdown
# Extra practice questions: step NN, set N        (or: # Generated Mock C)

> 🤖 Claude-written on <date> for extra practice. Its keys haven't been checked by an expert: if one looks wrong, check the lesson it names.
```

Each question:

```markdown
**N.** <a short scenario at a store, a line or a site, then the question>

- A. <option>
- B. <option>
- C. <option>
- D. <option>

*Choose one.*
```

## The answers file

```markdown
N. **B.** <why B is right, in one sentence>. A is wrong: <why>. C is wrong: <why>. D is wrong: <why>. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [<lesson or doc title>](<a URL copied from a step README>).
```

## The style rules (the same as the bootcamp's own questions)

- **Scenarios from many kinds of physical work** (a cold store, a packing line, a greenhouse, a warehouse floor), not only Sunrise Bakery, so the idea transfers.
- **Four options, one right**, and every wrong option a mistake a builder could really make: a limit in a prompt instead of on the board, a command queued while a device is offline, a tenant taken from tool input, certificate checks skipped "for testing", an approval not bound to the revision, a gateway that takes commands from the local network. No joke options, and none that argue against themselves.
- **No giveaways.** The right answer is the longest option in no more than about a quarter of the questions, and not the shortest much more often. "Always", "never" or a two-part "X, and Y" shape must not mark the right or wrong options. Spread the right letters across A to D.
- **Plain English,** short sentences, for learners who may read English as a second language.
- **MHS honestly.** Never write a question whose answer depends on an MHS specification: none is published. Ask what Anthropic and Arm have described, and how to build toward it behind one adapter.
- **Never invent a URL.** Every **Read:** link is copied from a step README.
- **Never copy** a question from the two mocks or the steps.

## Before the first question

Run `validate` on the folder (`--mock` for a mock). If it says NOT READY, fix every problem in the files and run it again. Then tell the learner: how many questions, that they are Claude-written with keys not checked by an expert, and that a key they doubt is worth checking against its lesson.
