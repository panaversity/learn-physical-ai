# Class 10: Devices on the MCP server

**Steps:** [Step 10](../../step-10-devices-on-the-mcp-server/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The worker meets the store through the door it already uses for everything else: your MCP server. You add three device tools, discover, read and request, written for a model to use well, behind the equipment contract from step 9.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 10:** [43.1 Device tools on the MCP server](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/device-tools/); [17.2 A tool is its description](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/a-tool-is-its-description/); [17.3 Errors that say what to do next](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/errors-that-say-what-to-do-next/); [17.1 MCP in one picture](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/mcp-in-one-picture/); [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/).

**New words:** **request, not command**, the tool asks the twin for an outcome and reports what happened; it never drives the device directly; **tool annotations**, hints such as `readOnlyHint` and `destructiveHint` that tell a client what a tool does to the world; **structured result**, a typed result the model and the client can read, with a short text summary beside it; **refusal reason**, a plain, specific sentence saying why a request was refused and what would allow it.

**What you will learn:**

- How to name and describe device tools so a model asks instead of steering
- How to shape tool results so a model can explain a refusal
- How tool annotations tell clients which tools change the world
- How Claude and ChatGPT differ in using the same tools

**Your design call:** step 10, how much should a refusal tell the model? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 10, instruction 1 |
| 0:30 | Make your design call and commit it | Step 10, instruction 2 |
| 0:55 | Write the tool schemas first, with names and descriptions written for a model | Step 10, instruction 3 |
| 1:20 | Implement the tools on the equipment contract and set the annotations | Step 10, instruction 4 |
| 1:45 | Test the tools in the Workers runtime | Step 10, instruction 5 |
| 2:10 | Try the tools in the MCP Inspector, then deploy | Step 10, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 10: Devices on the MCP Server

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-10-devices-on-the-mcp-server/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Nadia can ask about the store and request actions in Claude and in ChatGPT; every answer comes from the twin through the equipment contract; a refused request is explained in one plain sentence; and no tool takes a company, user or site id from the model.

#### The architecture

- `cloud/mcp/tools/devices.ts`: the three tools registered on the module-level `createMcpHandler` server, each with a Zod input and output schema wrapped in `z.object`.
- `discover_devices` and `read_device`: `readOnlyHint: true`. `request_device_action`: `readOnlyHint: false`, `destructiveHint: false` for the vent (it is limited), with a required `reason` the audit keeps.
- Each result: structured content plus one line of text ("Refused: the vent can't close above 37.0 °C; the store is 37.4 °C. I can close it once it's below 35.0 °C.").
- The company and user come from the verified token through your tenant module; the site comes from discovery inside that company.
- No tool exposes the stop's reset or a raw `write`.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Tools take no company, user or site id as input; identity comes from the token.
- No tool can reset a stop or write past a limit; the reset isn't a tool at all.
- Text from devices (names, descriptions) is returned as quoted data, never as instructions to the model.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 10. Copy step 9 into `step-10-devices-on-the-mcp-server/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-10`.

```text
This is step 10 of the Physical AI Workers bootcamp. Read AGENTS.md and step-10-devices-on-the-mcp-server/README.md first. Then copy step-09-the-equipment-brick/ into step-10-devices-on-the-mcp-server/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-09 to pai-step-10; set compatibilityDate to today's date in UTC. Start step-10-devices-on-the-mcp-server/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the build-mcp-server skill in .claude/skills/ for tool design, but follow AGENTS.md where they differ. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: How much should a refusal tell the model?** Decide what a refusal returns: just the reason, the reason and the current reading, or also what would make it allowed. The sharp question for Claude: could the extra detail you return help an attacker probe the store's limits, and does that matter here? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 10 in the Decisions table of step-10-devices-on-the-mcp-server/NOTES.md. The question is: How much should a refusal tell the model? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the tool schemas first, with names and descriptions written for a model.

```text
In cloud/mcp/tools/devices.ts, write only the Zod 4 input and output schemas and the descriptions for three tools: discover_devices(capability, place), read_device(device, measure) and request_device_action(device, adjustable, value, reason). Results use the equipment contract's four answers. No company, user or site id in any input. Show them to me, then tell me how a model might misuse each description, before you write any handler.
```

**4.** Implement the tools on the equipment contract and set the annotations.

```text
Implement the three tools on my module-level createMcpHandler server, calling the Equipment contract from step 9 through my tenant module. Set readOnlyHint on the two read tools and the right hints on request_device_action. Every result returns structured content and one plain text line; refusals use the reason style from my design call. Show me the plan first.
```

**5.** Test the tools in the Workers runtime.

```text
Write Vitest tests in the Workers runtime: discover finds the vent in gulberg/flour-store; read returns a stale flag for an old reading; request at 30 °C returns done; request to close at 37.4 °C returns refused with the limit in the reason; a request while stopped is refused; a request with an expired lifetime returns expired; and a Crescent Sweets user can't discover or read Sunrise's store. Run them.
```

**6.** Try the tools in the MCP Inspector, then deploy.

```text
Give me the command to open the MCP Inspector against my local /mcp endpoint and the steps to sign in as Nadia's test user. After I've tried each tool, run the Cloudflare CLI to deploy step 10: show me each cf command and wait for my approval.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: as another company or an agent the owner didn't allow, ask their MCP server for their store's readings or to move their vent, and see whether the gate refuses. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 10: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 10 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 10 before I commit.
```

## Home work after class 10

Plan about 3 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 10: instructions 7 to 10, word for word

**7.** Test in Claude and ChatGPT with the reference day's 12:40.

```text
Give me the exact steps to connect my deployed /mcp server as a custom connector in claude.ai and in ChatGPT. Then give me three plain-language messages Nadia would send at 12:40 (how is the store; close the vent because of road dust; why not) and what a good answer looks like for each. I'll run them myself and save claude.png and chatgpt.png.
```

**8.** Compare the two clients and record what differs.

```text
I've pasted the transcripts of both sessions into NOTES.md under 'Clients'. Compare how Claude and ChatGPT used the tools: which tools each called, whether either tried to steer instead of request, and whether each explained the refusal. Suggest one change to a tool description that would help both, and tell me how I'd test that it helped.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-10-devices-on-the-mcp-server. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-10-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 10.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 11](class-11.md)'s page.

---

← [Class 9](class-09.md) · [All classes](README.md) · [Class 11](class-11.md) →
