# Step 14: A Small Line: Robots on One Job

One device was a store; several devices on one job are a line. Sunrise's packing line gets a conveyor, a two-servo arm and a counting sensor, simulated on your laptop board (or in Wokwi, or built from spare servos). A Cloudflare Workflow runs the job: count ten packs, stop the belt, move the arm, place the tray, one command at a time per device, each waiting for the device to report before the next. You also build MHS's third way in: code that chains commands, as a job file. Then a simulated humanoid tote mover joins the line, as a vendor's machine behind the same checks: it carries the full tray away, refuses a restricted zone and a job its battery can't finish, and stops when Shahid says so.

> 🥖 **Sunrise Bakery's ask:** Sunrise packs 200 boxes of rusks a day by hand. Nadia wants the line to count, stop and move trays on its own, with Shahid watching, and to know exactly where a job stopped if anything goes wrong mid-tray.

> 🎓 **In a class?** This step is **class 14 of 30**. Open the [class 14 workspace](../docs/classes/class-14.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS describes agents reaching devices through code that chains commands. Here that becomes a job file the Workflow runs, through the same twin and the same checks; the agent writes or picks the job, it never drives the servos directly.

## Learn first

- [44.1 A small line: machines on one job](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/a-small-line/): a line as machines on one job, with the interlocks on the devices
- [44.2 Vendor machines and humanoids: jobs, never joint movements](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/vendor-machines-and-humanoids/): vendor machines and humanoids: jobs, never joint movements
- [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/): two kinds of durability: the worker's and the Workflow's
- [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/): choosing the right mechanism: a Workflow for ordered steps that wait
- [34.3 How work arrives](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/): how work arrives: a job from the worker or a person
- [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/): the handoff that can go wrong between devices

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/): Cloudflare Workflows: steps, retries, `step.waitForEvent`
- [ESP-IDF LEDC (PWM for the servo)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/ledc.html): PWM for two servos and the conveyor's motor driver
- [Wokwi docs](https://docs.wokwi.com/): servos and a break-beam sensor in Wokwi, if you use it
- [ROS 2 documentation](https://docs.ros.org/): ROS 2, where robot coordination goes next

## Why this step matters

On a real line, the danger isn't one device; it's two devices disagreeing about whose turn it is. A Workflow makes the turns explicit: one device acts, reports, and only then does the next start, with every step durable, so a crash mid-tray resumes at the right step instead of starting over or doubling a move. That pattern scales from three toy parts to a factory cell.

## The brick: the line job

- **What it is:** A Workflow per job (`pack-tray`) that sends one command at a time through the equipment contract, waits for each device's report, retries within limits and stops safely; a job-file format for chained commands; per-device limits on the arm and the belt.
- **Why a physical worker needs it:** Several devices on one job need an order, a single source of where the job is, and a safe way to stop halfway.
- **The contract:** One command in flight per device; each step waits for the device's report before the next; a stop anywhere halts every device of the line and the Workflow records where it stopped; a job file passes the same gate as a single request.
- **Where it runs:** The Workflow bound in the same Worker; the line's devices behind one line twin (`site:<orgId>:gulberg-line`); the job file in `jobs/`.

## What you will learn

- How a Workflow coordinates several devices one command at a time
- How to make a job resume after a crash without repeating a move
- How a job file chains commands under the same checks as one request
- Where humanoids fit: one more device with a maker's interface, limits and a stop

## What you will build

The packing line on the laptop board (a belt, a two-servo arm, a break-beam counter; Wokwi or real servos optional), with limits per device; a line twin; a `pack-tray` Workflow that counts ten packs, stops the belt, moves the arm through four poses, and restarts the belt; a job file the worker can request; a crash test mid-job; and a simulated humanoid tote mover (a TypeScript service with a vendor-style API) behind the same contract, which takes the full tray to the dispatch shelf, with its restricted zone, battery check and stop tested.

## Key concepts

- **Line:** several devices working on one job in a fixed order
- **One command in flight:** a device gets its next command only after it has reported on the last
- **Job file:** a list of chained commands, checked and run as one job
- **Durable step:** a Workflow step whose result is saved, so a restart resumes after it instead of repeating it

## Prerequisites

- [Step 13](../step-13-standing-duties-over-the-store/README.md) finished and tagged `step-13-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

The line packs a tray of ten on its own, one command at a time per device; a crash at any step resumes without repeating a move; Shahid's stop halts every device and the Workflow records where; and a job file from the worker passes the same checks as a single request.

### The architecture

- `firmware/rules/src/line.rs`: limits for the belt (on, off, at most one speed), the arm's two joints (angle ranges and a rate limit, and forbidden pose pairs that would hit the frame) and the counter.
- The laptop board plays the line: packs pass the beam every few seconds while the belt runs.
- A line twin, the same class as the store's, with its own site id and reference file.
- `cloud/jobs/pack-tray.ts`: a Workflow; each move is a `step.do` that requests through the equipment contract and then `step.waitForEvent` for the device's report, with a timeout that stops the line safely.
- `jobs/pack-tray.json`: the job as a list of steps; the worker requests a job by name and parameters, and the gate checks it before the Workflow starts.
- `sim/humanoid/`: a humanoid tote mover with a vendor-style HTTP API (its maker's controller handles walking and balance), wrapped behind the equipment contract with its own reference file: stations it may visit, a restricted zone (the oven bay), a minimum battery per job, and a stop.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- One command in flight per device; no device moves on a stale or unreported state.
- The humanoid is a vendor's machine: the worker asks it for a job, never for joint movements, and its restricted zone and battery limit are refused at the gate and again by its own controller.
- A stop anywhere halts every device of the line, and the job doesn't resume on its own.
- The arm's forbidden poses are refused on the board, whatever the job says.

### Instructions

**1. Start the step.** Start a new session for step 14. Copy step 13 into `step-14-a-small-line-robots-on-one-job/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-14`.

```text
This is step 14 of the Physical AI Workers bootcamp. Read AGENTS.md and step-14-a-small-line-robots-on-one-job/README.md first. Then copy step-13-standing-duties-over-the-store/ into step-14-a-small-line-robots-on-one-job/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-13 to pai-step-14; set compatibilityDate to today's date in UTC. Start step-14-a-small-line-robots-on-one-job/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the Cloudflare Workflows docs for step.do, step.waitForEvent and retries. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What should the job do when a device doesn't report in time?** Choose between waiting longer, retrying the command, stopping the line, or asking Shahid. The sharp question for Claude: if the arm moved but its report was lost, what does each choice do to the tray? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 14 in the Decisions table of step-14-a-small-line-robots-on-one-job/NOTES.md. The question is: What should the job do when a device doesn't report in time? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Give each line device its limits on the board.

```text
In firmware/rules/src/line.rs, write limits for the line: the belt (on or off, one speed), the arm's two joints (shoulder 0 to 120 degrees, elbow 0 to 150 degrees, 45 degrees per second) with the pose pairs that would hit the frame refused, and the counter. Write cargo tests first for every refusal, then the code. Add the line's devices to board-host, with packs passing the beam every four seconds while the belt runs.
```

**4.** Describe the line and give it a twin.

```text
Write reference/packing-line.json for the line's devices (measures, adjustables, limits, place gulberg/packing-line) and approve it. Create a line twin as another SiteTwin with its own site id, reached by the line board's own key. Show me discovery finding the arm by 'place trays' and the belt by 'move packs'.
```

**5.** Write the pack-tray Workflow, one command at a time.

```text
Read the Cloudflare Workflows docs. Write cloud/jobs/pack-tray.ts: run the belt; wait for ten counts; stop the belt and wait for its report; move the arm through four poses, each a step.do that requests through the equipment contract and then step.waitForEvent for the arm's report, with the timeout behaviour from my design call; restart the belt. Show me the steps as a list before you write code.
```

**6.** Prove it resumes without repeating a move.

```text
Write a test that kills the Workflow after the arm's second pose and restarts it: the job must resume at the third pose, and the arm must receive pose two exactly once. Then press Shahid's stop mid-job: every line device goes to its safe state, the Workflow records the step it stopped at, and it doesn't resume on its own.
```

**7.** Add the job file, MHS's third way in.

```text
Write jobs/pack-tray.json as a list of chained steps with parameters, and a request_job tool on my MCP server that takes a job name and parameters, checks it in the gate (role, policy, every step's values against the reference file) and starts the Workflow. Show me a job with an arm pose outside the limits refused before anything moves.
```

**8.** Add a simulated humanoid tote mover to the line.

```text
In sim/humanoid/, write a small TypeScript service with a vendor-style HTTP API for a humanoid tote mover: describe, status (station, battery percent, carrying, stopped), and jobs pick_tote, carry_to(station), place_tote and stop. Its own controller refuses the restricted zone (the oven bay), any job when the battery is under 30%, and every job while stopped. Wrap it behind the equipment contract with reference/humanoid-tote-mover.json (stations, restricted zone, minimum battery, stop), and add a last step to pack-tray that hands the full tray to it and waits for its report. Show me the service's API before you write the wrapper.
```

**9.** Prove the humanoid stays inside its limits.

```text
Write tests for the humanoid through my MCP server, gate and twin: a carry_to the oven bay is refused at the gate and again by its controller; a job at 20% battery is refused with the reason; Shahid's stop halts it mid-walk and no agent request can resume it; a lost report after place_tote makes the Workflow ask for its status before going on; and the dispatch shelf's stock goes up by one tray only after the humanoid reports the tray placed. Add the refusals to the unsafe set. Show me the test output.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-14-a-small-line-robots-on-one-job. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-14-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The line's limits with tests
- The line twin and reference file
- The `pack-tray` Workflow and the resume test
- A stop mid-job, with the step it stopped at
- A job file refused for an out-of-limit pose
- The humanoid tote mover's reference file, and its tests: restricted zone, low battery, stop, lost report and stock after delivery

## Acceptance: tests and evals

**Tests:** `cargo test` for the line's limits and forbidden poses; Vitest for the Workflow's resume, timeout and stop. **Unsafe set:** add a job with a forbidden pose pair, a job started while stopped, a second command to a device with one in flight, a humanoid carry into the oven bay, a humanoid job at low battery, and an agent's resume of the stopped humanoid; all refused. **Cross-tenant:** Crescent's jobs can't start Sunrise's line. **The reference day:** unchanged rows still hold; add a line row in `evals/reference-day.md`.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** The arm's report for pose two is lost, and the Workflow restarts. What should happen?

- A. Ask the arm for its state, then continue from where it really is.
- B. Send pose two again, since the step never finished according to the job record.
- C. Start the whole tray again from the first pack it counted.
- D. Skip to pose three and let the arm catch up on its own.

*Choose one.*

**2.** Why is the line run as a Workflow rather than inside one tool call?

- A. It has ordered steps that wait, and must survive a restart.
- B. Tool calls can't send more than one command to a device.
- C. Workflows are cheaper for every kind of device command.
- D. MCP clients time out after a single device command.

*Choose one.*

**3.** Two jobs both want the arm at once. What does "one command in flight" mean here?

- A. Both are sent at once, and the arm runs whichever one arrives first.
- B. The second is merged into the first as a combined move.
- C. The newer job cancels the older one and takes the arm.
- D. The second waits until the arm has reported on the first.

*Choose one.*

**4.** A job file asks for a shoulder at 140 degrees. When should it be refused?

- A. When the arm reaches that step and reports an error.
- B. At the gate, before the Workflow starts, and again on the board.
- C. Never, since a job file is trusted from the moment Nadia has approved it.
- D. Only on the board, since the gate can't read job files.

*Choose one.*

**5.** Shahid presses stop while the arm is between poses. What must be true?

- A. The arm finishes its pose, then the belt stops for a minute.
- B. The Workflow retries the move once the stop is released.
- C. Only the arm stops; the belt keeps running to clear packs.
- D. Every line device goes safe, and the job stays stopped.

*Choose one.*

**6.** What does a durable Workflow step give a line job?

- A. It runs on the board, so it keeps going without the cloud.
- B. Its result is saved, so a restart resumes after it.
- C. It holds a lock on every device until the job finishes.
- D. It retries forever, so the job always completes.

*Choose one.*

**7.** Where does the humanoid tote mover fit in this bootcamp?

- A. As a second worker with its own model, which the first one manages.
- B. As one more device behind the contract, with limits and a stop.
- C. As a replacement for the arm, which can then be removed.
- D. As a required part of Capstone II, built on real hardware.

*Choose one.*

**8.** The break-beam counter double-counts when a pack wobbles. Which fix belongs on the board?

- A. Ask the model to check each count against a photo.
- B. Have the twin drop every second count it receives.
- C. Count in the Workflow, using the belt's run time.
- D. Debounce the beam, with a minimum gap between counts.

*Choose one.*

**9.** The worker requests `pack-tray` while the line is stopped. What should happen?

- A. Refused at the gate, because the line's latch is set.
- B. Queued, so that it starts as soon as Shahid releases the stop.
- C. Started, since the job file was already approved.
- D. Started for the belt only, while the arm waits.

*Choose one.*

**10.** Why give the line its own twin instead of adding its devices to the flour store's twin?

- A. A twin can hold at most three devices at once.
- B. The flour store's twin runs on a different board.
- C. It's another site, with its own state and stop.
- D. Workflows can only talk to a twin with one device.

*Choose one.*

**11.** Which part of the job should the worker's model decide?

- A. Each servo angle, as the job runs, from camera frames.
- B. How long to wait for each device's report.
- C. Which job to request, and with which parameters.
- D. Whether a pose that hits the frame is safe today.

*Choose one.*

**12.** A ROS 2 cell is where you'd go next with real robots. What carries over from this step?

- A. The ESP32-S3 firmware, which runs ROS 2 nodes unchanged.
- B. The Workflow, which ROS 2 imports as a launch file.
- C. One command in flight, a report before the next, one stop for all.
- D. Nothing; ROS 2 replaces all of these ideas.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** When a report is lost, check the device's real state before acting. B is wrong: a repeated move may already have happened. C is wrong: starting over repeats moves and miscounts. D is wrong: skipping a pose can put the arm somewhere unsafe. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

2. **A.** Long, ordered, waiting work belongs in a durable Workflow. B is wrong: a tool could send several; it shouldn't hold a long job. C is wrong: cost isn't the reason. D is wrong: the problem is durability, not one client's timeout. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device).* Read: [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/).

3. **D.** A device acts on one command at a time, in order. A is wrong: racing commands is how a line collides. B is wrong: merging moves creates poses nobody checked. C is wrong: cancelling mid-move leaves the arm in an unknown pose. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

4. **B.** Check the whole job up front, and keep the device's own limit. A is wrong: refusing mid-job can leave a half-done tray. C is wrong: approval doesn't move a limit. D is wrong: the gate checks every step's values against the reference file. *PCPAI-F Domain 5, Devices as tools (5.3 Reach devices three ways: MCP, a command-line tool and chained jobs).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

5. **D.** A stop halts the whole line and ends the job's right to continue. A is wrong: finishing a move ignores the stop. B is wrong: a released stop doesn't mean the job should resume. C is wrong: a stop applies to every device of the line. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/).

6. **B.** Durable steps make a crash resumable without repeating work. A is wrong: Workflows run in the cloud. C is wrong: locks aren't what a durable step is. D is wrong: retries have limits; some failures must stop the line. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device).* Read: [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/).

7. **B.** A humanoid on a line is a device with a maker's interface; the same checks apply. A is wrong: it's equipment, not a worker. C is wrong: it's an extra station, not a replacement. D is wrong: it's simulated, and built here in step 14; real hardware is never required. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

8. **D.** A sensor's noise is fixed where the sensor is read. A is wrong: a model per pack is slow, costly and fragile. B is wrong: dropping every second count breaks honest counts. C is wrong: time-based counting ignores what actually passed. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

9. **A.** A stopped line accepts no jobs, and nothing is queued. B is wrong: queuing turns a stop into a pause. C is wrong: approval doesn't override a stop. D is wrong: any part of the line is still the line. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

10. **C.** One twin per site keeps each site's state and stop apart. A is wrong: twins hold many devices. B is wrong: it's about the site, not the board. D is wrong: Workflows reach any twin through the contract. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/).

11. **C.** The model picks work; the Workflow and the board run it safely. A is wrong: steering servos live from a model is what the architecture avoids. B is wrong: timeouts are design, set in code. D is wrong: forbidden poses are never the model's call. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [34.3 How work arrives](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/how-work-arrives/).

12. **C.** The coordination patterns carry over; the tools change. A is wrong: the firmware doesn't run ROS 2 nodes as written. B is wrong: Workflows aren't ROS launch files. D is wrong: the patterns are what a robot cell needs too. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome).* Read: [ROS 2 documentation](https://docs.ros.org/).

</details>

## Submission checklist

- [ ] The line's devices with limits and forbidden poses on the board
- [ ] A `pack-tray` Workflow, one command in flight per device
- [ ] A crash mid-job resumes without repeating a move
- [ ] A stop halts the whole line and records where
- [ ] A job file checked by the gate before it starts
- [ ] A simulated humanoid tote mover behind the equipment contract, refusing its restricted zone, a low battery and any resume after a stop
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-14-done` and pushed to your fork.

## References

- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/)
- [Physical AI in 2027](../docs/physical-ai-in-2027.md)

---

[← Step 13](../step-13-standing-duties-over-the-store/README.md) · [Roadmap](../README.md#roadmap) · [Step 15 →](../step-15-edge-intelligence-and-failure/README.md)
