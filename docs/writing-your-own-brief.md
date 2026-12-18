# Write your own brief

**This page is an optional stretch.** Every step in this bootcamp gives you a prompt for each instruction. To build the skill a client pays for, try writing your own prompt first from the step's goal, architecture and rails, then compare it with the step's prompt and keep the better one. An FDE or a founder never gets a prompt from the customer, only a problem and some constraints.

This page shows how, with step 1 worked through once.

## What a step gives you to write from

| Part of the step | What it tells you | What you turn it into |
| --- | --- | --- |
| **What good looks like** | What must be true at the end, and why | The outcome and "Done when" of each prompt |
| **The architecture** | Files, contracts, folders, which part may call which | The format and the constraints |
| **The rails** | Rules you don't get to change | Constraints you state in every prompt they touch |
| **Instructions** (the sentence above each prompt) | One piece of work, without the prompt's wording | Your own prompt for that piece |
| **Your design call** (instruction 2) | The decision that is yours | Your Decisions row first, then a challenge prompt ([how](design-calls.md#let-claude-challenge-you)) |
| **Acceptance: tests and evals** | The checks that decide whether the step is done | The checks each prompt must end by running |

## From a piece of work to a prompt

For each instruction, before you read its prompt, write a [four-part brief](panaversity-ai-method.md#step-3-write-the-four-part-brief):

1. **Outcome, with a "Done when".** What should exist when Claude stops, and the test that shows it. Take it from the goal and the acceptance section, not from your memory of the step.
2. **Context.** The files and folders to work in, the book lessons or docs to read first, and your design call if this piece builds it. Name `AGENTS.md`: it holds the rails Claude must follow.
3. **Format.** Where the result goes (the file names the architecture gives), and what you want back: a plan first, a diff, a table, a size in lines.
4. **Constraints.** The rails this piece touches, plus your working rules: tests first where the step says so; no live model call without a command and budget you approve; nothing flashed to a board or moved on the bench without your approval; never commit or push; don't touch the step's `README.md`; stop and ask if a rail, the message contract or the twin's contract must change.

End every prompt with **"list anything you couldn't verify"**, so you know where to start your review.

## Habits that make it work

- **Ask for a plan before a big change.** "Plan it and wait for my approval" costs one message and saves a wrong afternoon.
- **One piece of work per prompt.** A prompt that asks for the contract, the tests and the refactor at once gets all three half done.
- **Tests and evals before code** where the step builds a contract or a safety check. A test written after the code tends to test what the code does, not what it should do.
- **Say what not to do.** "Don't change anything yet", "don't invent the expected outcome", "don't edit `ARCHITECTURE.md`; I will".
- **Name the source that wins.** The step's README and `AGENTS.md` beat a vendored skill, a blog post or Claude's habits.
- **Read what comes back,** then improve the prompt, not just the code. If you had to correct Claude twice for the same thing, the prompt was missing something.

## Keep the prompts you wrote

If you wrote your own prompt for an instruction, keep it in the step's `NOTES.md` beside the step's prompt, with a line on which worked better and why. It isn't required. Keep it short:

```markdown
# Prompts: step NN

## 1. Copy the previous step
<the prompt, as sent>

## 2. ...
<the prompt>
Rewrote once: the first version didn't say "tests first", and Claude wrote the code before the tests.
```

You don't need to paste the conversation, only your prompts, and a line under any prompt you had to rewrite saying why. Never paste a key, a token or client data.

## A worked example: step 1

Here are two of step 1's instructions, turned into prompts from the sentence above each one, before reading the step's own prompt. Use them as a model, then try it on any later instruction and compare.

**From instruction 1, start the step.** The sentence says: copy your worker and its MCP server from your last Part III step (or your Step 00b worker), with the copy rules in `AGENTS.md`, renamed resources (`pai-step-01-<part>`), a fresh `.dev.vars`, a Neon branch `pai-step-01`, today's date in UTC, and every test passing before you change anything.

```text
Read AGENTS.md, especially "Copying a step". Copy my worker and its MCP server from my last Part III step (../learn-composable-ai-workers/step-21-discovery-to-adopted-outcome, or step-20 if step 21 changed no code) into step-01-the-flour-store-and-its-day/cloud/. Follow the copy rules: skip what they list, rename every deployed resource to pai-step-01-<part>, make a fresh .dev.vars from the example, plan a Neon branch pai-step-01 from my last branch, and set compatibilityDate to today in UTC. List the plan first and wait for my approval. Done when the typecheck, the tests and Part III's reference day (from recorded answers) pass as they did before. Don't call a model live, and never commit or push. List anything you couldn't verify.
```

**From instruction 4, choose the pins.** The sentence says: choose a pin for every part from the ESP32-S3's documentation, avoiding strapping and USB pins, and write `WIRING.md`.

```text
Read docs/kit-and-costs.md, docs/safety-rules.md and Espressif's ESP32-S3 DevKitC-1 pin documentation (the link in step 1's Learn first). Propose a pin for the DHT22, the HC-SR04 trigger and echo, the vent servo, the stop and approve buttons, the status light and the buzzer. Avoid the strapping pins, the USB pins and the pins octal PSRAM uses on N16R8 and N8R8 modules, and name each one you avoided with its source line. Give one reason per pin. Show me the WIRING.md table (part, pin, power, job, why this pin) and wait: I choose the pins, then you write the file. Never commit or push. List any pin you couldn't confirm in the documentation.
```

Notice what your prompts carry over from the step (the file names, the copy rules, the pins to avoid) and what you added ("wait for my approval", "name each one you avoided with its source line", "list anything you couldn't verify"). Compare each with the step's own prompt and keep the better one. Instruction 3 of step 1, writing what must be true at each event of the reference day in your own words, has no prompt for Claude to do the work: some work in every step is yours alone.

---

[Back to the README](../README.md) · [The Panaversity AI Method](panaversity-ai-method.md) · [Be the architect](design-calls.md)
