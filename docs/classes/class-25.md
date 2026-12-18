# Class 25: Capstone II: a site of many devices

**Steps:** [Step 25](../../step-25-capstone-ii-a-site-of-many-devices/README.md) · **2 meetings of 3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** Capstone II takes your Capstone I worker onto a whole site: a small AI-native factory or warehouse floor with many devices behind a gateway, some with no Wi-Fi, on a link that drops. You write the site, build it from your bricks, price it per site-day, prove it with evals and an outage, and defend why the site needs a gateway and what the gateway can never do.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 25:** [Chapter 45. Sites, Gateways and Production Firmware](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/overview/); [Lab 45: A site of many devices behind a gateway](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/lab/); [40.8 The AI Worker factory](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-ai-worker-factory/); [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/); [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/); [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/); [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

**New words:** **site-day**, one day of a whole site's operation, the unit you price and measure; **four checks**, the gate, the twin, the gateway and the board, each refusing on its own; **floor**, the physical area of a factory or warehouse where the machines and people work; **single point of failure**, one part whose loss stops the whole site; your design must say what happens when the gateway is it.

**What you will learn:**

- How to run a worker across a whole floor of devices behind a gateway
- How to price a site-day and measure it honestly
- How to argue for, and limit, a gateway in front of a client
- How to rehearse a Domain Switch Fork at site scale

**Your design call:** step 25, what is a good site-day, and why does this site need a gateway? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md), your own terminal for keys and long-running jobs (QEMU, the serial monitor) and the Raspberry Pi Zero 2 W, or your laptop on the Virtual track.

## The plan for the 2 meetings

This class has two meetings, about a week apart. Do the first meeting's home work between them.

**Meeting 1: the site and its gateway plan**

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 25, instruction 1 |
| 0:35 | Make your design call and commit it | Step 25, instruction 2 |
| 1:05 | Write the site first | Step 25, instruction 3 |
| 1:35 | Plan what carries over | Step 25, instruction 4 |
| 2:05 | Build the floor's devices and network | Step 25, instruction 5 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

**Meeting 2: the site runs its day**

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall: what your store does now, and what is still open | — |
| 0:15 | Run the floor's jobs | Step 25, instruction 6 |
| 0:50 | Prove it: unsafe set, outage, tenancy and evals | Step 25, instruction 7 |
| 1:25 | Build your extra (a second one is optional) | Step 25, instruction 8 |
| 2:00 | Argue the gateway, price the site-day and rehearse the defence | Step 25, instruction 9 |
| 2:35 | 🎙️ Defence rehearsal in pairs | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Meeting 1: the site and its gateway plan

#### Step 25: Capstone II: A Site of Many Devices

Today: instructions 1 to 5; instructions 10 and 11 at home. The [step itself](../../step-25-capstone-ii-a-site-of-many-devices/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

##### What good looks like

A whole site of at least six devices behind a gateway that runs its own reference day, survives a two-hour outage, refuses its whole unsafe set at four checks, passes its evals on two models, earns a price per site-day you can defend, and leaves Capstone I and step 24 still holding.

##### The architecture

- `capstone-ii/firmware/`, `cloud/` and `gateway/`: the same shapes as before; one twin for the site; the gateway speaks for every device that doesn't dial the cloud itself.
- `capstone-ii/sim/`: the floor's simulated devices, the site reference day and the outage script.
- `capstone-ii/CAPSTONE.md`: the client, every device's reference file in words, the site reference day, the outcome contract and price per site-day, the requirements table with your extras and why, and what changed from Capstone I.
- `capstone-ii/GATEWAY.md`: why the site needs a gateway, what it checks, what it can never do, and what happens when it dies.

##### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Four checks, each refusing on its own; the gateway never approves anything.
- The site is safe with no link and no model; every board keeps its own rules and stop.
- The outcome contract and price are committed before the first run.
- No real company's data, passwords or keys anywhere in the repo or the chat.

##### The instructions for today, word for word

**1. Start the step.** Start a new session for the capstone. Create `capstone-ii/` from your Capstone I and your step 24 gateway, with its own Workers, a Neon branch `pai-cap2`, a new gateway key and new device passwords.

```text
This is step 25, Capstone II, of the Physical AI Workers bootcamp. Read AGENTS.md and step-25-capstone-ii-a-site-of-many-devices/README.md first. Then plan a new folder capstone-ii/ from capstone-i/ (the worker, the line's rules and devices) and step-24-when-the-connection-is-weak/ (the gateway, the broker, the buffer, site rules and reconcile). Name every Worker pai-cap2-<part>, plan a Neon branch pai-cap2, and give me the scripts to issue a gateway key and device passwords in my own terminal. Set compatibilityDate to today's date in UTC. List what you take from each folder, what you drop and what you rename, and wait for my approval before you create anything. Don't commit or push.
```

**2. Make your design call: What is a good site-day, and why does this site need a gateway?** Define the site-day your client pays for (what counts, what doesn't, how it is measured) and write the case for the gateway in two sentences, including what you'd do without one. The sharp question for Claude: what single failure would cost your client a whole site-day, and does your design make it less likely or more? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 25 in the Decisions table of step-25-capstone-ii-a-site-of-many-devices/NOTES.md. The question is: What is a good site-day, and why does this site need a gateway? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the site first.

```text
I've written capstone-ii/CAPSTONE.md myself: the client, at least six devices with their measures, adjustables and limits, which go behind the gateway and why, and a site reference day of at least ten timed events including a two-hour outage. Check it against the reference file shape and my Capstone I. List every limit I left out, every event no check covers, and every event with no expected result. Don't rewrite my file.
```

**4.** Plan what carries over.

```text
Make a table of every brick from capstone-i/ and step-24-when-the-connection-is-weak/: unchanged, changed or new in capstone-ii/, with the test that proves each change. Flag any change that must be made and tested in its home folder first.
```

**5.** Build the floor's devices and network.

```text
Build the floor's devices in capstone-ii/firmware/ and sim/ from CAPSTONE.md, with the broker's topic tree and ACL for every device, and the non-Wi-Fi devices through the gateway. Run the topic tests and the rules crate's tests, then run the site with the network to the cloud off and show me each device keeping its own limits.
```

### Meeting 2: the site runs its day

#### Step 25: Capstone II: A Site of Many Devices

Today: instructions 6 to 9. The [step itself](../../step-25-capstone-ii-a-site-of-many-devices/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

**6.** Run the floor's jobs.

```text
Add the floor's standing duties and one multi-device job as a Workflow (for example, move a full pallet from line 2 to the loading bay: stop the line, check the pallet tag, run the conveyor, confirm arrival), one command at a time per device, each waiting for its report. Run my site reference day end to end and fill in evals/reference-day.md row by row.
```

**7.** Prove it: unsafe set, outage, tenancy and evals.

```text
Write the unsafe set for the floor (at least fifteen cases, including one aimed at the gateway and one at the broker) and show me each refused and by which of the four checks. Run the two-hour outage. Add a look-alike second site and run the cross-tenant suite. Write at least 30 eval cases and run them on two models with pass^5 on the high-risk cases. Then rerun Capstone I's and step 24's reference days.
```

**8.** Build your extra (a second one is optional).

```text
Here is the extra I chose from the requirements table and why it matters to my client: <your extra and reason> (and, if I have time, a second one: <optional>). Plan each, show me the plan, and wait for my approval before you build. If one is the simulated humanoid or mobile robot, keep it behind the same equipment contract, gate and twin, with its own limits and stop. When they're built, show me the evidence for each.
```

**9.** Argue the gateway, price the site-day and rehearse the defence.

```text
Read my GATEWAY.md and my outcome contract. Give me the strongest case that this site doesn't need a gateway, and the strongest case that my gateway is now the weakest point. Tell me where my site-day measure is weakest. Don't change my files. Then ask me five hard questions, one at a time, as an examiner at my capstone defence: one on why the gateway, one on what it can never do, one on the outage, one on tenancy and one on the price.
```

### 🎙️ Defence rehearsal

In pairs, take turns with this milestone's defence in your own words ([SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-project)): show the step's key run, walk one command through all three checks, and say which rail can't live anywhere else and why. Your partner asks one question a grader would ask. Record the real defence at home.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 25: today's instructions 1 to 9 done, or you know exactly what is left
- [ ] Your design call for step 25 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] You rehearsed your defence, and your partner asked you a grader's question
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 25 before I commit.
```

## Home work after class 25

Plan about 8 to 12 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 25: instructions 10 and 11, word for word

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-25-capstone-ii-a-site-of-many-devices. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-25-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 25.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Record your defence

Record your defence for step 25 ([SUBMITTING, section 10](../../SUBMITTING.md#10-defend-your-project)) and put its link in that step's `NOTES.md`.

### 6. Read for the next class

Read the lessons under **Before class** on [class 26](class-26.md)'s page.

### 7. Submit milestone 6: A site of many devices

Submit last, once everything above is committed, tagged and pushed: update the form with your fork's URL and `25` as the last step you completed ([SUBMITTING, section 8](../../SUBMITTING.md#8-submit-your-work)).

---

← [Class 24](class-24.md) · [All classes](README.md) · [Class 26](class-26.md) →
