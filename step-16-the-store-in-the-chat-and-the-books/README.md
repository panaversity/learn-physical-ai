# Step 16: The Store in the Chat and the Books

The store gets a face and a ledger. An MCP App shows the store live in the chat (readings, the vent, the latch, pending approvals) with a text answer behind every screen. Stock at risk and spoilage go to Imran's review in the books. And Sunrise's second site, the Johar Town cold room, joins with its own board, twin and reference file, without new cloud code.

> 🥖 **Sunrise Bakery's ask:** Nadia wants to glance at both sites in the chat and approve what's waiting with one tap. Imran wants spoiled flour to reach the books only after he has reviewed it. And the Johar Town cold room opens next month.

> 🎓 **In a class?** This step is **class 16 of 30**. Open the [class 16 workspace](../docs/classes/class-16.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** A device that describes itself should join a site without new code. The Johar Town cold room is the test: a new reference file, approved by a person, and the same tools.

## Learn first

- [43.4 Standing duties over a physical site](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/standing-duties-over-a-site/): stock at risk: what the worker does on its own, and who is told
- [20.2 When a screen beats text](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/when-a-screen-beats-text/): when a screen beats text: a store's state at a glance
- [20.3 How an MCP App works](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/how-an-mcp-app-works/): how an MCP App works
- [20.9 A text answer behind every screen](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/a-text-answer-behind-every-screen/): a text answer behind every screen
- [20.4 Who a click acts as](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/): who a click acts as: approvals from the App
- [20.5 Hidden is not protected](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/hidden-is-not-protected/): hidden is not protected

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview): MCP Apps
- [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation): approvals from the App still go through elicitation's checks
- [Neon docs](https://neon.com/docs): the books: stock at risk and write-offs

## Why this step matters

Numbers in a chat are fine for one store; two sites, a vent, a latch and three pending approvals need a screen. But a screen is also a new way in: a button in an App must act as the person who clicked it, through the same gate, and a hidden control is not a protected one. And the second site is where the self-description of step 8 pays off.

## The brick: the store view and the books

- **What it is:** An MCP App (`ui://store-view`) showing each site's readings, actuators, latch and pending approvals, with a text answer behind it; stock-at-risk and spoilage records with Imran's review; the Johar Town cold room as a second site.
- **Why a physical worker needs it:** People manage physical operations at a glance and act from where they look; accountants need physical losses in the books, reviewed.
- **The contract:** Every screen has a text answer behind it; every button calls a tool as the signed-in person, through the gate; nothing is shown that the person's role can't see; a write-off needs Imran's approval; a new site joins through an approved reference file.
- **Where it runs:** The App in `cloud/apps/store-view/`; records in Neon; the cold room's board on the laptop board as a second device.

## What you will learn

- When a screen beats text, and how to keep a text answer behind it
- How an App's button acts as the person who clicked, through the gate
- How physical losses reach the books with a person's review
- How a self-describing device joins a second site without new code

## What you will build

The `store-view` MCP App (React, self-contained `ui://` resource) with live readings for both sites, actuator states, the latch, and pending approvals with approve and decline; a text summary tool returning the same facts; stock at risk and spoilage in the books with Imran's review and an approval for any write-off; and the Johar Town cold room (temperature 2 to 8 °C, a door sensor, a fan) running on a second laptop board with its own key, twin and reference file.

## Key concepts

- **MCP App:** an interactive view a tool returns, shown inside the chat by clients that support it
- **Text answer behind a screen:** the same facts as plain text, for clients without Apps and for the model
- **Spoilage:** stock lost to conditions, recorded with its evidence and written off only after review
- **Second site:** another place with its own board, twin and reference file, in the same company

## Prerequisites

- [Step 15](../step-15-edge-intelligence-and-failure/README.md) finished and tagged `step-15-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Nadia sees both sites and approves from the chat, in Claude with the App and in ChatGPT with text; every button acts as her through the gate; Imran reviews stock at risk before any write-off; and Johar Town joined with an approved reference file and no new tool code.

### The architecture

- `cloud/apps/store-view/`: a React widget bundled into one `ui://store-view` resource; data from the device tools; small payloads.
- `store_summary`: a read-only tool returning the same facts as text and structured content.
- Buttons call `approve_request` or `decline_request` through the host, acting as the signed-in user; the server checks role, binding and revision as in step 12.
- The view shows only what the caller's role may see; a viewer sees no approve button, and the server refuses it anyway.
- Books: `stock_at_risk` and `spoilage` records with evidence (readings), status, and Imran's review; a write-off is an approval for Imran.
- Johar Town: a second laptop board profile (cold room: 2 to 8 °C, door, fan), its own key, twin (`site:<orgId>:johar-town`) and reference file, approved by Nadia.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- Every button goes through the gate as the person who clicked; a hidden control is never the protection.
- Every screen has a text answer behind it with the same facts.
- No write-off without Imran's approval.

### Instructions

**1. Start the step.** Start a new session for step 16. Copy step 15 into `step-16-the-store-in-the-chat-and-the-books/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-16`.

```text
This is step 16 of the Physical AI Workers bootcamp. Read AGENTS.md and step-16-the-store-in-the-chat-and-the-books/README.md first. Then copy step-15-edge-intelligence-and-failure/ into step-16-the-store-in-the-chat-and-the-books/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-15 to pai-step-16; set compatibilityDate to today's date in UTC. Start step-16-the-store-in-the-chat-and-the-books/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Then read the build-mcp-app skill in .claude/skills/ and the MCP Apps overview. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: What does the store view show at a glance, and what needs a click?** Decide what is on the first screen (both sites' temperature, the latch, pending approvals?) and what is one click away (history, readings, the cold room's door). The sharp question for Claude: what does a viewer like Imran see, and could anything on screen tempt someone to approve without reading? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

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

### Evidence to commit

- `store_summary` and its tests
- The store view App and its bundle size
- Approvals from the App acting as the clicker, with the viewer refused
- Stock at risk and spoilage with Imran's write-off approval
- Johar Town joined with an approved reference file
- `claude.png` and `chatgpt.png`

## Acceptance: tests and evals

**Tests:** Vitest for the summary, the App's actions, the write-off rule and the second site. **Unsafe set:** add a crafted approve call from a viewer, a write-off by Nadia, and an App action for another company's site; all refused. **Cross-tenant:** the App never shows Crescent's sites to Sunrise. **The reference day:** 13:15 to 13:20 from the App; 15:00 stock at risk in Imran's review.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Imran, a viewer, sees no approve button in the App. Is the vent request safe from him?

- A. Yes, because the host never shows hidden buttons to any user of the App.
- B. Yes, because viewers can't open MCP Apps in a chat at all.
- C. No, unless the App also blurs the list of pending approvals.
- D. Only because the server refuses him; hiding isn't protection.

*Choose one.*

**2.** ChatGPT shows text instead of the App. What should Nadia get?

- A. A link to open the App in Claude instead.
- B. The same facts as text, from the summary tool.
- C. A message saying that the store can't be shown in this client.
- D. A screenshot of the App as an image.

*Choose one.*

**3.** Nadia taps approve in the App. Who does the server treat as approving?

- A. The App itself, which acts with its own service identity on the server.
- B. Nadia, signed in, with the same checks as in chat.
- C. The worker, which asked for the approval first.
- D. The host, which forwarded the click to the server.

*Choose one.*

**4.** Flour in the bin was at risk for two humid hours. When may it be written off?

- A. At once, since the humidity readings prove it spoiled.
- B. When Nadia agrees in chat, as the owner.
- C. After Imran reviews the evidence and approves.
- D. After 24 hours, if nobody has objected.

*Choose one.*

**5.** The cold room needed a new MCP tool to read its door sensor. What does that suggest?

- A. Cold rooms always need their own tools for each sensor.
- B. The door sensor should be removed from the cold room.
- C. Discovery or the reference file isn't general enough yet.
- D. Each site should have its own MCP server.

*Choose one.*

**6.** Which belongs on the store view's first screen?

- A. Each site's temperature, the latch, and approvals.
- B. Every reading of the day, in a scrolling table.
- C. The full owner policy, so every rule is visible.
- D. The model's reasoning about the store's state.

*Choose one.*

**7.** A crafted call approves a request for Crescent's site from Sunrise's App. What happens?

- A. Accepted, since the App sent it with a valid token.
- B. Accepted, if Bilal later agrees to it.
- C. Refused, with Crescent's request shown in the error.
- D. Refused: the request isn't in the caller's company.

*Choose one.*

**8.** Why keep the App's payload small?

- A. MCP Apps can't hold more than one site's readings.
- B. Small payloads make the App immune to injection.
- C. It goes through the model's context and the host.
- D. The host charges per kilobyte of App data.

*Choose one.*

**9.** The cold room's reference file says 2 to 8 °C. Who approves it before agents can use the cold room?

- A. The cold room's board, which wrote the file.
- B. The worker, after checking the file's schema.
- C. Nobody; a valid schema is enough.
- D. Nadia, as the owner of the site.

*Choose one.*

**10.** Nadia approves the reorder from the App, but the store's revision moved since the App loaded. What should happen?

- A. Refused, and the App refreshes so she sees what changed.
- B. Accepted, since she was looking at the latest screen she had.
- C. Accepted, but with a warning added to the audit.
- D. Held until the store returns to the old revision.

*Choose one.*

**11.** Johar Town's fan and Gulberg's vent both mean "cooling". How should discovery treat them?

- A. As the same device, shared by both sites.
- B. Both are found by cooling, each in its place.
- C. Only Gulberg's, as the first site added.
- D. As separate tools, one per kind of device.

*Choose one.*

**12.** What makes an App button different from a tool call in chat, for safety?

- A. Nothing: both pass the same gate as the same person.
- B. Buttons skip the gate, since a person clicked them.
- C. Buttons are checked only by the host, not the server.
- D. Tool calls in chat are checked twice as strictly.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **D.** Hidden is not protected; the server's check is the protection. A is wrong: a crafted call doesn't need the button. B is wrong: viewers can open the App; they just can't approve. C is wrong: blurring changes nothing about who may approve. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need).* Read: [20.5 Hidden is not protected](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/hidden-is-not-protected/).

2. **B.** A text answer behind every screen keeps every client useful. A is wrong: sending her to another client isn't an answer. C is wrong: the facts can always be given as text. D is wrong: an image can't be read by the model or searched. *PCPAI-F Domain 5, Devices as tools (5.4 Show live state and pending approvals in an MCP App with a text answer behind it).* Read: [20.9 A text answer behind every screen](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/a-text-answer-behind-every-screen/).

3. **B.** A click acts as the person who clicked. A is wrong: the App has no authority of its own. C is wrong: the worker asked; it can't approve itself. D is wrong: the host carries the call; it doesn't own it. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [20.4 Who a click acts as](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/).

4. **C.** Write-offs are Imran's decision, with evidence. A is wrong: at risk isn't proven spoiled. B is wrong: the policy names Imran for write-offs. D is wrong: silence never approves. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.7 One inbox and an approval](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/one-inbox-and-an-approval/).

5. **C.** Self-description should make a new device a new file, not new code. A is wrong: generic tools work for any described measure. B is wrong: the sensor is useful; the code shape is the issue. D is wrong: one server for the company keeps one door. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

6. **A.** At a glance: what's happening, what's stopped, what's waiting. B is wrong: history is a click away. C is wrong: policy is for its own page. D is wrong: reasoning distracts from facts. *PCPAI-F Domain 5, Devices as tools (5.4 Show live state and pending approvals in an MCP App with a text answer behind it).* Read: [20.2 When a screen beats text](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/when-a-screen-beats-text/).

7. **D.** Cross-company calls are refused without revealing anything. A is wrong: a valid token for Sunrise is not a token for Crescent. B is wrong: nothing crosses companies. C is wrong: the error must not leak the other request. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.13 Proving the sign-in keeps companies apart](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/proving-the-sign-in-keeps-companies-apart/).

8. **C.** Payloads cost context and speed; keep them small. A is wrong: Apps can hold many sites. B is wrong: size doesn't stop injection. D is wrong: there's no per-kilobyte charge. *PCPAI-F Domain 5, Devices as tools (5.4 Show live state and pending approvals in an MCP App with a text answer behind it).* Read: [20.3 How an MCP App works](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/how-an-mcp-app-works/).

9. **D.** A person approves what a device says about itself. A is wrong: a device can't approve itself. B is wrong: a schema check isn't a person's approval. C is wrong: valid isn't approved. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

10. **A.** The binding protects her from approving a store that changed. B is wrong: her screen was stale; the binding catches it. C is wrong: a warning doesn't undo a stale approval. D is wrong: waiting for an old state is queuing. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/).

11. **B.** Capability plus place keeps sites apart and tools generic. A is wrong: they are separate devices. C is wrong: both sites are Sunrise's. D is wrong: one tool covers both. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

12. **A.** One door, one gate, however the call arrives. B is wrong: a click still goes through the gate. C is wrong: the host carries calls; the server checks. D is wrong: the checks are the same. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [20.4 Who a click acts as](https://agentfactory.panaversity.org/building-ai-workers/mcp-apps/who-a-click-acts-as/).

</details>

## Submission checklist

- [ ] A text summary tool behind the App, with tests
- [ ] The store view App with approvals acting as the clicker
- [ ] Stock at risk and spoilage, written off only with Imran's approval
- [ ] Johar Town joined through an approved reference file
- [ ] `claude.png` and `chatgpt.png`
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Unsafe commands:** `tests/unsafe/report.md` shows every case refused, on every run, with what refused it (gate, twin or board).
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-16-done` and pushed to your fork.

## References

- [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview)
- [The reference day](../docs/reference-day.md)

---

[← Step 15](../step-15-edge-intelligence-and-failure/README.md) · [Roadmap](../README.md#roadmap) · [Step 17 →](../step-17-attack-your-own-store/README.md)
