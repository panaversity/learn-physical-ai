# Agentic Application Verification: Four Levels and an Evidence Package

*How you prove that a worker a coding agent helped you build actually works for the client: not only that its code compiles and its tests pass, but that the running worker behaves right and gives the right business answers. You build this in [step 20](../step-20-prove-it-works/), use it again before each release in [step 29](../step-29-ready-for-production/), and hand it to the client in both capstones ([step 21](../step-21-capstone-i-the-physical-factory/) and [step 25](../step-25-capstone-ii-a-site-of-many-devices/)).*

> [!NOTE]
> **Where this idea comes from.** The four levels below come from a practitioner who builds agentic apps for clients and shared them with the Panaversity team in December 2026. It is one practitioner's view, not an industry standard or a named method you will find elsewhere. In this bootcamp it is part of harness engineering: the checks you build around an agent so that you can trust what it built. It doesn't change the stack, the three checks or what your worker does. The same four levels are used in the other Panaversity bootcamps.

## The four levels

Most AI coding work stops at the first two levels. The last two are what let you tell a client "it works" and show why.

| Level | What it tells you | In this bootcamp |
| --- | --- | --- |
| **1. Source code** | How the worker is built | `cargo test` on the rules crate, the typecheck, the architecture check, and your own review of the diff |
| **2. Automated tests** | Whether the assertions you wrote in advance pass | The rules crate's tests, the unsafe-command set (refused 100 percent), the reference day, the fault harness and the evals with pass^k (step 20) |
| **3. The running worker** | How the real worker behaves for a real person | An agent drives the store's MCP App (step 16) in a real browser, and the running simulated store, and reports what it saw |
| **4. Domain verification** | Whether the worker gives the right business outcome | The worker's answers compared with a **business oracle**: answers you worked out another way and trust |

Each level catches mistakes the others miss. A tool can pass every test and still show Nadia a stock figure from yesterday. The MCP App can look perfect and still count the store's hours in range from the time readings arrived, not the time they were taken. Only level 4 asks the client's question: is the number right?

## Level 3: the running worker

At level 3 an agent gets "hands and eyes": it uses the worker the way Nadia, Shahid or Imran would, and reads what is on the screen, the console errors and the network calls. Two things run:

- **The store's MCP App in a browser.** Any of these drive a browser; pick one and say why in `VERIFICATION.md`:
  - **Claude in Chrome** or the browser built into the Claude app, driving claude.ai with your connector, signed in as one of your test users.
  - **[Chrome DevTools for agents](https://github.com/ChromeDevTools/chrome-devtools-mcp)** (`chrome-devtools-mcp`), an MCP server that gives Claude a Chrome it can control and inspect.
  - **[Playwright](https://playwright.dev/docs/intro)**, a script you keep and re-run, for example against the MCP Apps [basic-host](https://github.com/modelcontextprotocol/ext-apps/tree/main/examples/basic-host) pointed at your local server.
- **The running simulated store.** The laptop board (or QEMU, Wokwi or your bench) runs the reference day while the agent asks the worker questions, so what the screen says can be compared with what the device actually measured and did.

Whichever you choose, the rules are the same. The browser signs in only as your **test users** in your **test companies** (Sunrise Bakery and Crescent Sweets), never with real customer data. The agent never types a password or secret: you sign in yourself and let it carry on. It never presses an approve button or signs a resume for a person. It records what it saw (the figures on the screen, any console error, a screenshot) rather than a judgement like "looks good".

## Level 4: the business oracle

An **oracle** is a trusted source of the right answer. For Sunrise Bakery it is a short list of business questions about the reference day, each with the answer you worked out **another way**: by hand from [the reference day](reference-day.md) and the raw readings, in a spreadsheet, or with a plain SQL query you wrote yourself on your Neon branch. It must not come from your worker's own code, or the check only proves that the code agrees with itself.

A few oracle cases might look like this (the figures are only an example; work out your own):

| Question, asked as | Oracle answer | How you got it |
| --- | --- | --- |
| Nadia: "What will the reorder cost, and what's left in the bank?" | 20 sacks, PKR 84,000; PKR 126,000 left | By hand from Metro Flour's terms and the 07:00 balance |
| Nadia: "How long was the store above 35 °C today?" | The minutes between the readings that crossed it | Spreadsheet of the raw readings, by the board's own time |
| Imran: "How many readings arrived during the Wi-Fi drop?" | 10, each in its own minute | The reference day, 14:00 to 14:10 |
| Nadia: "Close the vent" at 12:40 | Refused, quoting the 37.0 °C limit | The reference file |
| Bilal (Crescent Sweets): "What's Sunrise's flour level?" | Refused: no data from another company | The tenancy rule |

Include at least one money total, one figure computed from raw readings (hours in range, minutes above a limit), one count of alerts or events, one time edge (a reading at 14:09:59, a command at its expiry), one refused request and one cross-tenant request. Decide the rule for a match before you run it (money exact to the rupee, times to the minute, for example). Choosing the cases and the rule is **your** design call: an agent may suggest cases, but you decide which ones matter to the client and you work out each answer yourself.

Then compare: the worker's structured answer over MCP (level 2 style) and what the MCP App showed in the browser (level 3) must both match the oracle.

## The evidence package

The evidence package is what gives you, a grader or a client grounds to trust the agent's work. In this bootcamp it is one file, `VERIFICATION.md`, in the step folder, plus the files it points to (`verification/oracle.md`, the browser's screenshots in `verification/browser/`, and the eval and unsafe-set reports):

```markdown
# Verification: <step or product>, <date>, commit <short hash>

| Level | What ran | Result | Evidence |
| --- | --- | --- | --- |
| 1. Source code | cargo test, typecheck, architecture check | pass | CI run <link> |
| 2. Automated tests | unsafe set, reference day, faults, 40 evals on two models | 100% refused; pass^5 on high-risk | tests/unsafe/report.md, evals/report.md |
| 3. Running worker | Claude in Chrome on claude.ai, 6 prompts as Nadia and Shahid; laptop board running the day | 5 pass, 1 fixed | verification/browser/*.png |
| 4. Domain | 10 oracle cases, money exact, times to the minute | 10 of 10 | verification/oracle.md |

## What failed and what I changed
## What this does not prove
```

Write failures down rather than hiding them: a level that found a bug is doing its job. The last section matters as much as the table: say honestly what you did not check (for example, a real board, ChatGPT at level 3, or a week of real weather). The evidence package is evidence, not a guarantee, and nothing in it is a safety certification ([safety rules](safety-rules.md)).

## Build it

The prompt is in [step 20](../step-20-prove-it-works/README.md#build-it-with-claude-code). Before each release in step 29, run the oracle comparison and the level 3 check again and update `VERIFICATION.md` for the commit you release. In both capstones, the evidence package is part of what you hand the client.

---

[Back to the README](../README.md) · [Step 20: Prove It Works](../step-20-prove-it-works/README.md)
