# Step 06: The Site Twin

The link gets a home. One Durable Object per site, the **site twin**, holds the board's WebSocket with the Hibernation API, so it costs nothing while the store is quiet, and answers pings without waking. It keeps two states, what the cloud wants (desired) and what the board says (reported), stores readings in Neon under row-level security, and becomes check 2 of the three.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk will run Sunrise's Gulberg store today and the Johar Town cold room next month, and Crescent Sweets wants the same for its Karachi store. Each site needs one place in the cloud that knows its state, holds its link and never mixes it up with another site.

> 🎓 **In a class?** This step is **class 6 of 30**. Open the [class 6 workspace](../docs/classes/class-06.md) for the day's plan and the prompts. In class: instructions 1 to 6. At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🛰️ **Ready for MHS:** MHS lets agents discover devices and request actions while the device keeps its own limits. The twin is the cloud side of that bargain: one place that knows a device's state and checks every request before the device sees it.

> ⚠️ **What has been tested, and what is still owed.** On 17 December 2026 the maintainers ran the board side in Rust in QEMU on a Mac: `esp-idf-svc` 0.54.2 on ESP-IDF v5.5.5 opened a secure WebSocket with certificate checking on (ESP-IDF's certificate bundle), refused a server with the wrong certificate, reconnected with backoff after a 60-second drop, and held steady memory (about 44 KB for the TLS link). The Durable Object side was tried locally. Still owed: the board against a deployed Durable Object over the internet, in Wokwi, and on a real ESP32-S3, and QEMU on Windows. If the WebSocket won't hold on your board, use the fallback and record why in `NOTES.md`: **plain HTTPS polls to the same twin** (the board posts readings and asks for commands every few seconds, with the same envelopes, keys, expiries and certificate checks). It earns full marks; only the latency changes.

## Learn first

- [42.2 The site twin: one Durable Object per site](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-site-twin/): one Durable Object per site, holding what was reported and what was asked
- [42.3 Time on a weak link](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/time-on-a-weak-link/): whose clock a reading uses, and what happens when the link comes back
- [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/): one Durable Object per conversation; here, one per site
- [33.6 Test it the hard way](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/test-it-the-hard-way/): test it the hard way: hibernation, eviction and reconnect
- [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/): the business record lives in Neon, not in the object
- [18.9 What a tenant is](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/what-a-tenant-is/): what a tenant is, and why each site belongs to exactly one

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/): the Hibernation API, `acceptWebSocket` and `setWebSocketAutoResponse`
- [Durable Objects](https://developers.cloudflare.com/durable-objects/): Durable Objects: storage, alarms and limits
- [Neon docs](https://neon.com/docs): Neon and row-level security

## Why this step matters

A Worker forgets everything between requests, so it can't hold a board's link or remember what the vent was last told. A Durable Object can, and the Hibernation API lets it sleep between readings while the socket stays open. Splitting desired from reported state is what lets the twin answer "what is the vent doing?" truthfully when the board has been offline, and lets step 9 reconcile after a drop.

## The brick: the site twin

- **What it is:** A Durable Object per site (`site:<orgId>:<siteId>`) that holds the board's WebSocket, keeps desired and reported state with a revision number, and writes readings to Neon.
- **Why a physical worker needs it:** Agents must never talk to a board directly. The twin is where the cloud's view of a site lives, and where every command is checked against the site's real state.
- **The contract:** One twin per site, named only from verified IDs; desired and reported state with a revision that rises on every change; readings stored once in Neon with the company on every row; hibernates when quiet.
- **Where it runs:** `cloud/twin/`, bound in the same Worker as your MCP server.

## What you will learn

- How the Hibernation API keeps a WebSocket open while the Durable Object sleeps
- Why `setWebSocketAutoResponse` answers pings without waking the object, and what it saves
- How desired state, reported state and a revision make a twin honest
- How readings reach Neon under the same row-level security as the books

## What you will build

The `SiteTwin` Durable Object in your worker's Worker, reached at `/device`; desired and reported state with a revision in its storage; a `readings` table in Neon with `org_id`, `site_id` and the reading's own id, under forced row-level security; and a cross-tenant test with Crescent Sweets' look-alike store.

## Key concepts

- **Site twin:** the per-site Durable Object that holds the board's link and the cloud's view of the site's state
- **Desired state:** what the cloud wants a device to do (vent at 90°)
- **Reported state:** what the device last said it is doing, with when it said it
- **Revision:** a number that rises on every change of desired state, so a command decided on an old view can be spotted
- **Hibernation:** the Durable Object leaves memory while its WebSockets stay open, and wakes when a message arrives

## Prerequisites

- [Step 05](../step-05-devices-on-the-network/README.md) finished and tagged `step-05-done`.
- The [README](../README.md), [Safety rules](../docs/safety-rules.md) and [the reference day](../docs/reference-day.md).

## Build it with Claude Code

> 🧭 Work in the **Code** tab of Claude Desktop on your fork's local folder ([set up once](../docs/your-coding-agent-and-github-desktop.md)); on Windows, start it as a WSL session ([your system](../docs/set-up-your-computer.md)). Start each step in a **new session in Plan mode**, read Claude's plan before you accept edits, and approve each command it runs. Every instruction below has a prompt to copy: paste it as written, then question the answer. Claude never commits or pushes; you review the diff and commit in GitHub Desktop. This is a hard bootcamp: when a prompt's result fails a test, don't move on; ask Claude why, read the code it names, and fix it before the next instruction ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). To stretch yourself, write your own prompt first and compare ([how](../docs/writing-your-own-brief.md)). **Save time:** one way of running the board is enough in each step (the laptop board, unless an instruction needs the chip, then QEMU, Wokwi or the bench), and an instruction marked **Go further** is optional and not graded.

### What good looks like

Each site has one twin that holds its board's link while sleeping between readings, knows desired and reported state with a revision, stores every reading once in Neon under row-level security, and never lets one company's board reach another's twin.

### The architecture

- `cloud/twin/site-twin.ts`: the Durable Object; `acceptWebSocket` with tags, `setWebSocketAutoResponse` for ping and pong, `webSocketMessage` validating every envelope with Zod.
- State in Durable Object storage: `desired`, `reported` (each with `at`), `revision`.
- `cloud/db/`: a migration for `readings` (`org_id`, `site_id`, `reading_id`, `measure`, `value`, `unit`, `taken_at`), unique on `(org_id, reading_id)`, row-level security forced.
- Naming: the twin's name comes from the tenant helper (`site:<orgId>:<siteId>`). For now the board's company and site come from a bench-provisioned test token; step 7 replaces it with a per-device key.
- Nothing in the twin calls a model.

### The rails

These are fixed. If a prompt's result breaks one, reject it.

- The twin's name is built from verified IDs, never from anything the board or a tool sends.
- No business data kept only in the twin: readings go to Neon, which is the source of truth.
- The twin calls no model; it checks and records.

### Instructions

**1. Start the step.** Start a new session for step 6. Copy step 5 into `step-06-the-site-twin/` with the copy rules in `AGENTS.md`, including a Neon branch `pai-step-06` from step 5's branch. Have Claude read the Durable Objects WebSocket Hibernation page before it writes the twin.

```text
This is step 06 of the Physical AI Workers bootcamp. Read AGENTS.md and step-06-the-site-twin/README.md first. Then copy step-05-devices-on-the-network/ into step-06-the-site-twin/ following "Copying a step" in AGENTS.md: skip README.md, NOTES.md, target/, node_modules/, .cloudflare/, .wrangler/ and .dev.vars; rename every resource from pai-step-05 to pai-step-06; set compatibilityDate to today's date in UTC. Start step-06-the-site-twin/NOTES.md from docs/notes-template.md, with this step's number, design-call question and checklist already filled in. Show me the plan and wait for my approval before you create anything. After the copy, run cargo test and npm test and show me the results. Don't commit or push.
```

**2. Make your design call: Which state does the twin keep, and which goes to Neon?** List everything the twin knows (the link, desired and reported state, the revision, the latest reading, the stop latch as reported, recent command ids) and say for each whether it lives in the Durable Object's storage, in Neon or in both, and why. The sharp question for Claude: if the Durable Object's storage were wiped tonight, what would Nadia lose? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask Claude, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Claude challenges your call; it never makes it.

```text
I've written my design call for step 06 in the Decisions table of step-06-the-site-twin/NOTES.md. The question is: Which state does the twin keep, and which goes to Neon? Read my choice and my reason. Give me the strongest case against it, one event of the reference day where it could go wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the `readings` migration with forced row-level security and apply it to the `pai-step-06` branch.

```text
In cloud/db/, write a migration for a readings table: org_id, site_id, reading_id, measure, value, unit, taken_at, received_at; unique on (org_id, reading_id); row-level security enabled and forced, with USING and WITH CHECK on current_setting('app.tenant_id', true), the same pattern as my books tables. Show me the SQL, then apply it to the Neon branch pai-step-06 and show the result. Don't touch any other branch.
```

**4.** Build the twin: accept the board's WebSocket with hibernation, auto-respond to pings, validate envelopes, update reported state, store readings in Neon once each.

```text
Read the Cloudflare Durable Objects WebSocket Hibernation page. In cloud/twin/site-twin.ts, write a SiteTwin Durable Object: accept the board's WebSocket with ctx.acceptWebSocket, set setWebSocketAutoResponse for my ping and pong messages, validate each message with the Zod envelope in webSocketMessage, update reported state with its time, and store each reading in Neon once through my tenant helper. Bind it in the same Worker as my MCP server. Show me the plan first.
```

**5.** Add desired state and the revision, with a test that each change raises the revision by exactly one.

```text
Add desired state and a revision to the twin's storage, and a setDesired method that raises the revision by exactly one per change. Write Vitest tests in the Workers runtime: the revision rises by one, a duplicate reading is stored once, and the twin's name can't be built from anything the board sends. Run them.
```

**6.** Point the board at `/device` and play the reference day from 07:30 to 12:40; check Neon has one row per reading.

```text
Point board-host at /device on my step 6 Worker (deploy with cf after showing me the command) and play the reference day from 07:30 to 12:40 at 60x speed. Then query Neon on pai-step-06 and show me one row per reading, with units and times, and no duplicates.
```

**7. Go further (optional, not graded).** Prove hibernation: leave the store quiet and show in the logs that pings were answered without the object waking.

```text
Show me that hibernation works: leave the twin quiet for five minutes with the board connected and pinging. Tell me which log or metric shows the pings were answered without the object waking, and show it to me.
```

**8.** Write the cross-tenant test: Crescent Sweets' look-alike board and twin, and no reading crosses either way.

```text
Write the cross-tenant suite in cloud/tests/cross-tenant/: a Crescent Sweets look-alike site with its own board and twin, both boards sending readings at once, and assertions that no reading, state or revision crosses either way, in Neon or in either twin. Run it and show me the result.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-06-the-site-twin. Then run cargo test in firmware/ and npm test in cloud/, and every suite this step's Acceptance section names. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself (no AI). In GitHub Desktop, review every changed file, make sure no key, password or `.dev.vars` is staged, commit, then tag the commit `step-06-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The twin and the migration
- Neon rows for the 07:30 to 12:40 readings, one per reading
- The cross-tenant suite passing

## Acceptance: tests and evals

**Tests:** Vitest in the Workers runtime covers envelope validation, revision rises, a duplicate reading stored once, and the twin's name refusing input from the board. **Cross-tenant:** passes. **The reference day:** 07:30 stored with units and time; 12:30 reported by the board and recorded by the twin.

## Practice questions

> 📝 These questions are in the PCPAI-F style. They aren't graded and add nothing to the submission checklist. Answer each on your own first, then check the answers at the end, or ask the [practice-questions skill](../docs/practice-questions.md) to ask them one at a time.

**1.** Why is the site twin a Durable Object rather than a plain Worker?

- A. It must hold the board's open link and keep state between messages.
- B. Durable Objects run on the board itself, closer to the sensors they read.
- C. A plain Worker can't validate the board's JSON envelopes with Zod 4.
- D. Durable Objects are free, while plain Workers are billed per request.

*Choose one.*

**2.** What does `setWebSocketAutoResponse` save?

- A. Storing readings in Neon one by one, because the runtime batches them.
- B. Checking the board's certificate, because the runtime already trusts every known board.
- C. Reconnecting the board, because the runtime holds every socket forever.
- D. Waking the Durable Object for every ping, since the runtime answers itself.

*Choose one.*

**3.** The board has been offline since 14:00. At 14:05 Nadia asks the worker what the vent is doing. What should the twin's answer rest on?

- A. Reported state with its time: the vent was at 90° at 13:59, last heard then.
- B. Desired state: the cloud asked for 90°, so the vent must be at 90° now.
- C. The latest command the twin sent, because the board always obeys it.
- D. Nothing: the twin should refuse to answer while the board is offline.

*Choose one.*

**4.** Nadia's change of the vent's opening angle is decided on revision 41. The twin is now at revision 43. What does the revision let the twin do?

- A. Run both changes in revision order, so the history stays complete.
- B. Tell the board to roll back to revision 41 first, and then run the change on top of it.
- C. Spot that the decision was made on an old view and refuse or recheck it.
- D. Nothing: revisions only matter for readings, not for commands.

*Choose one.*

**5.** Where should the twin's name come from?

- A. From the `site` field the board puts in its first envelope.
- B. From the tenant helper, built from the verified company and site IDs.
- C. From the name of the Wi-Fi network the board has joined.
- D. From a site argument the worker sends with each request.

*Choose one.*

**6.** Why do readings go to Neon instead of staying in the Durable Object's storage?

- A. Durable Object storage holds only strings, so numbers lose their precision.
- B. Neon is the business record under row-level security, read by the books.
- C. Neon is faster than Durable Object storage for every write the twin makes.
- D. Durable Objects clear their storage each night when they're evicted.

*Choose one.*

**7.** The same reading arrives twice after a reconnect. What stops it being stored twice?

- A. The twin hibernates between the two copies, so it never even sees the second one arrive.
- B. Neon's autovacuum removes duplicate rows from the table every hour.
- C. A unique key on the company and the reading's own id; the repeat is ignored.
- D. Row-level security refuses a second insert of the same reading.

*Choose one.*

**8.** Which is the right test that Crescent Sweets' store stays apart?

- A. Check that the two companies have different names in the database.
- B. Run both companies' boards together and assert nothing crosses either way.
- C. Ask the worker whether it can see Crescent Sweets' store, and record the reply.
- D. Confirm that Crescent Sweets' board uses a different Wi-Fi network.

*Choose one.*

**9.** A twin hibernates with the board's socket open. A reading arrives. What happens?

- A. The reading is dropped, because a sleeping object has no open socket.
- B. The board must reconnect first, then resend the reading it was sending.
- C. The runtime holds the reading for it and passes it on at the object's next scheduled alarm.
- D. The object wakes, handles the reading in `webSocketMessage`, then can sleep.

*Choose one.*

**10.** Should the twin call a model to decide whether a reading looks wrong?

- A. Yes: every reading should be reviewed by a model before it is stored.
- B. Yes, but only for readings above 35 °C, where a mistake by the twin would matter the most.
- C. No: the twin checks and records with plain code; the worker reasons later.
- D. No, because models can't read numbers reliably from JSON envelopes.

*Choose one.*

**11.** If the twin's Durable Object storage were wiped, what should be safe because of your design?

- A. Nothing: the twin is the only copy of the store's state and history.
- B. Only the revision number, which Neon also keeps as a backup.
- C. The board's stop latch, which the twin holds for the board.
- D. Stored readings and the books, which live in Neon; the twin rebuilds the rest.

*Choose one.*

**12.** Why does each site get its own twin rather than one twin for all of Sunrise's sites?

- A. One per site keeps each site's link, state and commands apart.
- B. A Durable Object can hold only one WebSocket at a time.
- C. Sunrise's two sites run different firmware versions on their boards, so they can't share.
- D. Neon needs a separate connection pool for every site.

*Choose one.*

### Answers

<details>
<summary>Show the answers</summary>

1. **A.** A Worker forgets everything after each request; a Durable Object keeps state and sockets. B is wrong: Durable Objects run in Cloudflare's network, not on the board. C is wrong: Workers validate JSON fine. D is wrong: both are billed; hibernation is what keeps the twin cheap. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/).

2. **D.** A board pinging every 20 s would otherwise wake the object thousands of times a day for nothing. A is wrong: the auto-response only answers a fixed request with a fixed reply. B is wrong: TLS is handled by Cloudflare's edge regardless. C is wrong: sockets still drop and boards still reconnect. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/).

3. **A.** Honesty comes from saying what was last reported and when. B is wrong: desired is a wish, not a fact about the device. C is wrong: a command isn't proof it ran. D is wrong: the last known state with its age is useful and honest. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

4. **C.** A revision catches commands based on a state that has since changed. A is wrong: running a stale command is exactly the risk. B is wrong: the board doesn't roll back state on request. D is wrong: revisions are about desired state and commands. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

5. **B.** A name from input would let a board or a model reach another company's twin. A is wrong: a board can claim any site it likes. C is wrong: network names are neither unique nor verified. D is wrong: a tool argument comes from the model, which can be steered. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.10 Where the tenant comes from](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/where-the-tenant-comes-from/).

6. **B.** The twin holds the live view; the record of the store lives with the books. A is wrong: Durable Object storage holds any value. C is wrong: DO storage is often faster for one object; that isn't the reason. D is wrong: storage persists; it isn't cleared nightly. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

7. **C.** Idempotence comes from the reading's id and a unique constraint. A is wrong: hibernation doesn't drop messages. B is wrong: Neon doesn't dedupe on its own. D is wrong: RLS separates companies; it doesn't dedupe. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [Neon docs](https://neon.com/docs).

8. **B.** Isolation is proven by trying to cross and failing, under load from both sides. A is wrong: different names say nothing about access. C is wrong: a model's answer isn't proof. D is wrong: Wi-Fi networks don't decide which twin a board reaches. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.13 Proving the sign-in keeps companies apart](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/proving-the-sign-in-keeps-companies-apart/).

9. **D.** Hibernation keeps the socket; a message wakes the object to handle it. A is wrong: the socket survives hibernation. B is wrong: no reconnect is needed. C is wrong: messages are handled as they arrive, not at alarms. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/).

10. **C.** The spine is deterministic; judgement belongs to the brain, outside the path every reading takes. A is wrong: a model on every reading adds cost and a way in for bad data. B is wrong: hot readings matter, but the board's rules already act on them. D is wrong: models read numbers; the point is where judgement belongs. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [28.5 Hooks as deterministic enforcement](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/hooks-as-deterministic-enforcement/).

11. **D.** Keeping the record in Neon makes the twin's storage a cache of the live view. A is wrong: that would make the twin a business database. B is wrong: readings and the record matter more than the revision. C is wrong: the latch lives on the board, in its own flash. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

12. **A.** A Durable Object per thing that must be consistent is the pattern; the site is that thing. B is wrong: a Durable Object can hold many sockets. C is wrong: firmware isn't the reason. D is wrong: connections come through Hyperdrive or the pool, not one per site. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/).

</details>

## Submission checklist

- [ ] The `SiteTwin` Durable Object with hibernation and auto-response
- [ ] Desired and reported state with a revision, and tests
- [ ] The `readings` table with forced row-level security, unique on the reading id
- [ ] **Run evidence:** `run.md` and `serial.log` for one real run (laptop board, QEMU, Wokwi or the bench), keys removed.
- [ ] **The reference day:** `evals/reference-day.md` updated; every event this step touches holds.
- [ ] **Tenant isolation:** the cross-tenant suite passes; Crescent Sweets' look-alike store is never reached.
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the code that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-06-done` and pushed to your fork.

## References

- [Durable Objects: WebSockets](https://developers.cloudflare.com/durable-objects/best-practices/websockets/)
- [The reference day](../docs/reference-day.md)

---

[← Step 05](../step-05-devices-on-the-network/README.md) · [Roadmap](../README.md#roadmap) · [Step 07 →](../step-07-devices-with-their-own-keys/README.md)
