# Class 16: The store in the chat and the books

**Steps:** [Step 16](../../step-16-the-store-in-the-chat-and-the-books/README.md) · **3 hours** · [week by week](README.md) · [the semester timetable](../semester-edition.md)

**The job.** The store gets a face and a ledger. An MCP App shows the store live in the chat (readings, the vent, the latch, pending approvals) with a text answer behind every screen.

> This page is your workspace for the class: start here, work down it, and tick the boxes at the end. Each instruction and its prompt is copied below word for word from the step. The step README stays the reference for the reading, the acceptance tests, the practice questions and the full checklist.

**Before class: read in the book** (at home, so class time goes on building). These are each step's *Learn first* lessons; the step's README also lists the official docs.

- **Step 16:** [43.4 Standing duties over a physical site](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/standing-duties-over-a-site/); [20.2 When a screen beats text](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/when-a-screen-beats-text/); [20.3 How an MCP App works](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/how-an-mcp-app-works/); [20.9 A text answer behind every screen](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/a-text-answer-behind-every-screen/); [20.4 Who a click acts as](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/); [20.5 Hidden is not protected](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/hidden-is-not-protected/).

**New words:** **MCP App**, an interactive view a tool returns, shown inside the chat by clients that support it; **text answer behind a screen**, the same facts as plain text, for clients without Apps and for the model; **spoilage**, stock lost to conditions, recorded with its evidence and written off only after review; **second site**, another place with its own board, twin and reference file, in the same company.

**What you will learn:**

- When a screen beats text, and how to keep a text answer behind it
- How an App's button acts as the person who clicked, through the gate
- How physical losses reach the books with a person's review
- How a self-describing device joins a second site without new code

**Your design call:** step 16, what does the store view show at a glance, and what needs a click? It is yours: with every AI app closed, write at least two options and your choice in the Decisions table of the step's `NOTES.md`, mark the row **Me**, and commit it in GitHub Desktop before you ask Claude anything about it. Claude challenges your call; it never makes it ([design calls](../design-calls.md)).

**Have open:** Claude Desktop's **Code** tab on your fork (on Windows, a WSL session), a new session for each step, GitHub Desktop, the step's `NOTES.md` (its Decisions table first), [the reference day](../reference-day.md), [the safety rules](../safety-rules.md) and your own terminal for keys and long-running jobs (QEMU, the serial monitor).

## The plan for the 3 hours

| Start | Do | Where |
| --- | --- | --- |
| 0:00 | Recall of the reading, then a 10-minute concept talk | — |
| 0:15 | Start the step | Step 16, instruction 1 |
| 0:30 | Make your design call and commit it | Step 16, instruction 2 |
| 0:55 | Build the text answer first | Step 16, instruction 3 |
| 1:20 | Build the store view App on the same facts | Step 16, instruction 4 |
| 1:45 | Make approvals from the App act as the person who clicked | Step 16, instruction 5 |
| 2:10 | Put physical losses in the books with Imran's review | Step 16, instruction 6 |
| 2:40 | 🔍 Peer check: try to break a classmate's store | Below |
| 2:50 | Check each step with the work-checker skill, then commit and push | Done today when |

The times are a plan, not a rule: if a block runs over, finish its checks and move the next block home. A design call is never moved after Claude: if it runs late, write and commit it at home before you ask Claude anything about it.

## Today, step by step

### Step 16: The Store in the Chat and the Books

Today: instructions 1 to 6; instructions 7 to 10 at home. The [step itself](../../step-16-the-store-in-the-chat-and-the-books/README.md) has the reading, the acceptance tests and evals, the practice questions and the full submission checklist.

#### What good looks like

Nadia sees both sites and approves from the chat, in Claude with the App and in ChatGPT with text; every button acts as her through the gate; Imran reviews stock at risk before any write-off; and Johar Town joined with an approved reference file and no new tool code.

#### The architecture

- `cloud/apps/store-view/`: a React widget bundled into one `ui://store-view` resource; data from the device tools; small payloads.
- `store_summary`: a read-only tool returning the same facts as text and structured content.
- Buttons call `approve_request` or `decline_request` through the host, acting as the signed-in user; the server checks role, binding and revision as in step 12.
- The view shows only what the caller's role may see; a viewer sees no approve button, and the server refuses it anyway.
- Books: `stock_at_risk` and `spoilage` records with evidence (readings), status, and Imran's review; a write-off is an approval for Imran.
- Johar Town: a second laptop board profile (cold room: 2 to 8 °C, door, fan), its own key, twin (`site:<orgId>:johar-town`) and reference file, approved by Nadia.

#### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Every button goes through the gate as the person who clicked; a hidden control is never the protection.
- Every screen has a text answer behind it with the same facts.
- No write-off without Imran's approval.

#### The instructions for today, word for word

**1. Start the step.** Start a new session for step 16. Copy step 15 into `step-16-the-store-in-the-chat-and-the-books/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-16`.

```text
This is step 16 of the Physical AI Workers bootcamp. Read AGENTS.md and step-16-the-store-in-the-chat-and-the-books/README.md first. Then copy step-15-edge-intelligence-and-failure/ into step-16-the-store-in-the-chat-and-the-books/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-15 to pai-step-16; set compatibilityDate to today's date in UTC. Start step-16-the-store-in-the-chat-and-the-books/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the build-mcp-app skill in .claude/skills/ and the MCP Apps overview. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What does the store view show at a glance, and what needs a click?** Decide what is on the first screen (both sites' temperature, the latch, pending approvals?) and what is one click away (history, readings, the cold room's door). The sharp question for Claude: what does a viewer like Imran see, and could anything on screen tempt someone to approve without reading? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 16 in the Decisions table of step-16-the-store-in-the-chat-and-the-books/NOTES.md. The question is: What does the store view show at a glance, and what needs a click? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Build the text answer first.

```text
Write a read-only store_summary tool that returns, for every site in the caller's company: the latest readings with times, actuator states, the latch, and pending approvals with what each binds to, as structured content and a short text. Write Vitest tests, including a viewer's summary and a Crescent user seeing nothing of Sunrise.
```

**4.** Build the store view App on the same facts.

```text
Read the build-mcp-app skill and the MCP Apps overview. Build cloud/apps/store-view/ as a React widget bundled into a self-contained ui://store-view resource, fed by store_summary, following my design call for what's on the first screen. Respect host theming and keep the payload small. Show me the plan, then the bundle size.
```

**5.** Make approvals from the App act as the person who clicked.

```text
Add approve and decline buttons for pending approvals that call approve_request and decline_request through the host as the signed-in user. The server re-checks role, binding, revision and expiry as in step 12. Write tests: Nadia approves from the App; Imran's viewer account gets no button and the server refuses a crafted call anyway; an approval for a moved revision is refused.
```

**6.** Put physical losses in the books with Imran's review.

```text
Add stock_at_risk and spoilage records in the books with their evidence (the readings that triggered them) and a status. A write-off is an approval for Imran's role only. Write tests that Nadia can't write off, Imran can after review, and each write-off posts once in the books.
```

### 🔍 Peer check (10 minutes)

Swap seats with a classmate and try to break their store: as another company or an agent the owner didn't allow, ask their MCP server for their store's readings or to move their vent, and see whether the gate refuses. Tell each other what you found before you commit; it isn't graded.

## Done today when

Tick each box before you leave. A box you can't tick is the first thing you do at home.

- [ ] Step 16: today's instructions 1 to 6 done, or you know exactly what is left
- [ ] Your design call for step 16 is in the Decisions table marked **Me**, written with every AI app closed and committed before Claude challenged it
- [ ] No key, Wi-Fi password or device key in any file you changed, chat or simulator project
- [ ] Nothing left running: QEMU, the serial monitor and any local twin stopped
- [ ] The work-checker skill has checked each step you worked on
- [ ] Today's work committed and pushed in GitHub Desktop

**Commit before you leave.** Ask the work-checker skill, in your step's session, to check each step you worked on; anything it lists that you finish at home is fine. Then read the whole diff in GitHub Desktop, make one commit for today's work, and push. Claude never commits for you.

```text
Use the work-checker skill to check my step 16 before I commit.
```

## Home work after class 16

Plan about 4 to 6 hours. Short of time? See [what to cut first](../semester-edition.md#your-home-work-budget).

### 1. Step 16: instructions 7 to 10, word for word

**7.** Add the Johar Town cold room without new tool code.

```text
Add a second laptop board profile for the Johar Town cold room (temperature 2 to 8 °C, a door sensor, a fan with limits), with its own device key, twin site:<orgId>:johar-town and reference file. Nadia approves the reference file. Show me that discover, read, request and the App work for it with no change to the tool code, and list any change you did have to make.
```

**8.** Test in Claude and ChatGPT.

```text
Give me the steps to see the store view in Claude, and what ChatGPT shows instead. Give me three things Nadia would ask at 13:16 with the reorder pending, and what a good answer looks like in each client. I'll run them and save claude.png and chatgpt.png.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-16-the-store-in-the-chat-and-the-books. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-16-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### 2. Finish the evidence

Go through each step's **Evidence to commit**, **Acceptance: tests and evals** and **Submission checklist** in its README. Do the practice questions and `NOTES.md` below before the step's last instruction, so the commit and the tag `step-NN-done` come last.

### 3. Practice questions

Answer each on your own first, in about two minutes, then check it, from the end of the step's README or with the practice-questions skill, which shows one question at a time and marks it from the key. Put its `Practice:` and `Missed:` lines in `NOTES.md`, and read the lesson each miss names.

```text
Use the practice-questions skill for step 16.
```

### 4. Your notes and reflection

Fill in each step's `NOTES.md` ([the layout](../notes-template.md)): your track and your hours in class and at home, the Decisions table, what the step asks for, the practice lines, and your three Reflection lines last, written yourself.

### 5. Read for the next class

Read the lessons under **Before class** on [class 17](class-17.md)'s page.

---

← [Class 15](class-15.md) · [All classes](README.md) · [Class 17](class-17.md) →
