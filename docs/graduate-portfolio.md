# Your Graduate Portfolio

When you finish step 29, your fork already holds the evidence an employer or a client wants to see. It is spread across twenty-nine folders, though, and nobody outside the bootcamp will dig through them. This page shows how to present five pieces of that evidence on one page, `PORTFOLIO.md` at the root of your fork.

The portfolio is optional and isn't graded. It adds no new work, only a summary of what you have built, and it takes two to four hours. Do it after step 29, before or alongside steps 30 to 32. You can start it after either capstone and finish it later.

## The five pieces

Each piece gets a short section in `PORTFOLIO.md`: a heading, three to five sentences in your own words, one picture or table, and links to the files that prove it.

| Piece | What it shows | Where it is in your fork |
| --- | --- | --- |
| **1. A device that keeps itself safe** | Readings you can trust, actuators with limits, rules that run with no network and a stop no agent can undo, in a hardware-free Rust crate tested with `cargo test` | The rules crate in `firmware/rules/`, `evals/reference-day.md` and `serial.log` with the network unplugged (steps 1 to 4) |
| **2. Three checks on every command** | The site twin, per-device keys, a reference file in the shape MHS describes, devices as MCP tools behind the owner's gate, and approvals bound to what a person saw, with every unsafe command refused | `reference/flour-store.json`, `tests/unsafe/report.md` (steps 5 to 12) and `THREAT-MODEL.md` (step 17) |
| **3. Ready for the Model Hardware Standard** | Everything MHS-specific in one adapter inside your MCP server, a driver Claude wrote from the reference file, and the port runbook rehearsed | `MHS-MAP.md` (step 18), with `SIM-TO-REAL.md` (step 19) |
| **4. Two capstones in other industries** | Your bricks reused for a small factory line, then for a site of many devices behind a gateway, each with an outcome contract and a price | `capstone-i/` and `CAPSTONE.md` (step 21), `capstone-ii/` and `GATEWAY.md` (step 25), `evals/outcome.md` (step 20) |
| **5. Firmware ready for production** | Signed updates with rollback, locked-down boards, a fleet you can watch, and a release process with budgets | `SECURITY.md` (step 27), `RELEASE.md` and `BUDGETS.md` (step 29) |

Open the page with two lines: who you are, and the one sentence a reader should remember about your work (for example, "I build AI Workers that act in the physical world, where the model proposes and three checks and the device decide").

## Rules for what you show

- **Numbers come with their runs.** Write "refused every case in the unsafe-command set, on each of 10 runs", not "100 percent safe". Three clean runs don't prove a rate.
- **Simulations are labelled.** Say which board ran each result: the laptop board, QEMU, Wokwi or a real ESP32-S3. The Virtual track earns full marks, and saying so plainly is stronger than leaving it vague.
- **MHS as it is.** Write "ready for MHS", never "MHS-compliant" or "built on MHS": the specification isn't published yet ([what MHS is today](what-mhs-is-today.md)).
- **Gaps are stated.** A short "What I haven't proved yet" list makes a reader trust the rest: for example, no real board, no long soak test, or a capstone extra you didn't build.
- **Nothing private.** No secrets, Wi-Fi passwords, device keys or real client data, and no screenshot or log line that shows one.
- **Your own words.** You'll be asked about anything on this page in an interview or a sales call. Write it without AI, then use Claude only to check it, the same way you defended your milestones.
- **Credentials as they are.** Name PCPAI-F only once you hold it, and never claim a certification, safety approval or compliance report that you or your client don't have.

## Using it

- **FDE roles.** Lead with piece 2 and then piece 4. Employers hiring forward deployed engineers for physical AI look first for someone who can connect an agent to real equipment without giving it the last word.
- **Founders.** Lead with piece 4, with the outcome and its price, then piece 3. Design partners want evidence that you can sell an outcome, then evidence that you won't need a rebuild when MHS ships.
- **Embedded and factory engineers.** Lead with piece 1 and then piece 5: a rules crate that is tested without hardware, and firmware you can update and lock down.

---

[Back to the Student Guide](student-guide.md) · [Back to the README](../README.md)
