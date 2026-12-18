---
name: mhs-port
description: Runbook for moving a Physical AI Workers fork from its own device contracts to a published Model Hardware Standard (MHS) specification - reads the specification, maps the reference file and driver to it field by field, rewrites only the adapter module, and reruns the contract tests, the unsafe-command set and the reference day to show nothing else changed. Use when the learner says MHS (or a new MHS version) is published, asks to port to MHS, or rehearses the port in step 18 against a made-up specification.
---

# MHS port

The Model Hardware Standard is, as this skill is written, a research preview with no published specification, driver format or SDK. The learner's fork is **ready for** MHS: everything MHS-shaped sits behind one adapter module (`cloud/adapter/mhs/` and `firmware/board-*/adapter/`), and `MHS-MAP.md` maps every field of the reference file to what has been published, marked *published*, *described* or *guessed*. This runbook is how the learner moves to a real specification, or rehearses it against a made-up one in step 18.

You do the reading and the mapping; the learner decides every change and commits it in GitHub Desktop. You never commit, push, deploy, flash a board or burn an eFuse.

## Rules you never break

- **Only the adapter changes.** The reference file, the driver's read and write, the three checks (the gate, the site twin, the board's rules crate), the stop latch and the tests are the learner's own contracts. If the specification seems to need a change outside the adapter, stop and write it up as a decision for the learner; don't make it.
- **Primary sources only.** Read the specification from its publisher (Anthropic, modelhardwarestandard.com, Arm, or the open-source repository they name). Quote it with its URL and version. Never use a video, blog or social post as a source, and never fill a gap from memory.
- **Say what is true.** After the port the fork "follows MHS version X as published on DATE" for the fields mapped. Never write "certified" or "compliant" unless the publisher runs a conformance test and the fork has passed it.
- **Safety limits stay on the device.** If the specification moves a limit or a stop somewhere else, the board's own check stays as well. A specification can add checks; this port never removes one.
- **In a rehearsal, say so.** A made-up specification is labelled as invented in every file it touches, and nothing from it reaches the README, `docs/what-mhs-is-today.md` or `MHS-MAP.md`'s published column.

## The runbook

### 1. Read and record the specification

- Ask the learner for the specification's URL or file. Note its title, version and date in `PORT.md` in the step folder.
- List what it defines: the driver interface (read and write primitives, discovery), the reference-file format (measures, adjustables, safety limits), how agents connect (MCP, CLI, code), how owners grant access, transport and security, and any conformance test.

### 2. Diff it against `MHS-MAP.md`

For every row of `MHS-MAP.md`, write in `PORT.md` one of:

| Result | Meaning |
| --- | --- |
| Matches | The fork's field maps to the specification as guessed |
| Renamed or reshaped | Same meaning, different name, unit or structure: an adapter change |
| New in the specification | The fork has nothing for it: a decision for the learner |
| Missing from the specification | The fork has it, MHS doesn't: keep it behind the adapter |
| Conflicts | The specification needs something the three checks or the latch forbid: stop, a decision for the learner |

### 3. Plan, then wait

Show the learner the plan: the adapter files to change, every *New* and *Conflicts* row as a question, and the tests that will prove nothing else moved. Make no change until the learner has answered each question and approved the plan.

### 4. Rewrite only the adapter

- Change `cloud/adapter/mhs/` and `firmware/board-*/adapter/` (and a reference-file converter inside the adapter if the format differs).
- Run the architecture check: nothing outside the adapter may import it, and no MHS name may appear outside it. Run the work-checker's `rules` command for the step.
- If the specification ships an SDK in C, call it from Rust through `bindgen` with `unsafe` kept in one module, as in step 2 and step 18. If it ships only Python, run it beside the board (on the laptop or the gateway), never on the board.

### 5. Prove nothing else changed

Run, and save the output in `PORT.md`:

1. `cargo test` in the rules crate and `npm test` in `cloud/` and `gateway/`;
2. the contract tests for every device;
3. the unsafe-command set: still refused 100%;
4. the reference day replayed: same decisions, same refusals;
5. the specification's own conformance test, if one exists.

### 6. Report

In `PORT.md`: the specification and version, the rows by result, the files changed (all inside the adapter, or the reason one wasn't), the test results, how long the port took, and the open decisions. Then update, with the learner's approval, `MHS-MAP.md` (move rows from *guessed* or *described* to *published*) and, only for a real specification, the README's MHS section and `docs/what-mhs-is-today.md` with a changelog line.

## After a rehearsal

Ask the learner what in this runbook slowed them down or was missing, and help them improve their own copy of it. That improved runbook is part of step 18's evidence.
