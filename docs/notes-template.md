# Your step notes: the layout

Every step's `NOTES.md` uses this layout, so a grader, a classmate or you, weeks later, can find things fast. You write it yourself, in your own words: Claude may help you set up the headings, and records your final design call in the Decisions table, but the answers are yours. Each step's submission checklist says what else its notes must hold; put each under its own heading.

```markdown
# Step NN notes: <the step's title>

Workers: https://pai-step-NN-cloud.<your-subdomain>.workers.dev, .../mcp   (every Worker this step deployed)
Resources: Neon branch pai-step-NN, Durable Objects, Workflows, device keys issued (ids only, never the keys)
Track: Virtual (laptop board + QEMU) / Kit   (keep one)   Board: laptop / QEMU esp32s3 / ESP32-S3 N16R8 / N8R8   Firmware: <git short hash>
Route: Semester edition / On my own   (keep one)
Hours: in class ___ · at home ___ · total ___
Defence video: <link>   (steps 4, 12, 17, 21, 25 and 29)
Bench video: <link>   (Kit track, from step 19)

## What I built and how to run it

<a short explanation, in your words: what the step added to the board, the twin or the worker, and the commands to build, run, emulate or flash and test it>

## Decisions

| Decision | Options I considered | Who decided | Why | What would change it |
| --- | --- | --- | --- | --- |
| <this step's design call> (design call) | <at least two> | Me | <why> | <what evidence would change it> |

## Evidence

<where the run evidence is: run.md, serial.log, the reference-day report, from step 11 the unsafe-command report, from step 20 the eval report>

## Sim-to-real

<from step 19: anything that behaved differently on the bench, in QEMU or in the fault harness than on the laptop board, and what you changed>

## <one heading for anything else the step's checklist asks for in NOTES.md>

## Practice

Practice: 9 of 12 (1 B, 2 D, 3 A, …)
Missed: 4 (3.2, re-read docs/safety-rules.md), 9 (4.4, re-read 28.6)

## Reflection

- What I learned:
- What was hard, and how I got past it:
- What I will learn next on my own:
```

Steps 30 to 32 keep a short `NOTES.md` (route, hours, your verdict and the reflection); their evidence is in `work/`.

**Why the Decisions table first?** Your design call is written and committed before you ask Claude about it. A change of mind is a new dated row, never a rewrite ([Design calls](design-calls.md)).

**Why the `Practice:` lines?** The practice questions aren't graded, but the record of what you missed shows you where to revise before the mocks in step 32: steps 30 and 31 group your practice results by PCPAI-F objective to build your revision plan. The [practice-questions skill](practice-questions.md) gives you both lines at the end of a step's questions.

The [work-checker skill](work-checker.md) checks that the URLs, the track, the route and the hours are filled in, that the Decisions table has this step's design call marked **Me** and that it was committed before the code, that the defence link is there where the step needs one, and that the three reflection lines are written.
