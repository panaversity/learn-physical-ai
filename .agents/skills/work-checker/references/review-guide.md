# The AI half: what to review

Work through the parts that fit the step, after the code half has run. For every finding, give the **quote**, the **file and line**, and **what the learner should check**. Write likely causes as guesses ("Likely because…; check…"). Read the rules from the step's README and `AGENTS.md` every time, never from memory.

## Always

- **Each code exception.** Open the file and line and say what you see, and whether it looks like a false alarm. Leave the call to the learner.
- **The Submission checklist, item by item.** Find the evidence and quote it: a test name, a line in `NOTES.md` or `serial.log`, an eval result. Mark it *evidence found*, *evidence missing* or *can't tell from the files*. Never tick it for the learner.
- **NOTES.md in the learner's own words.** Flag text that reads as pasted from Claude, quoting it. The design call must be the learner's, written before the code.

## The three checks (every step from 4)

Trace one command from the worker to the device and quote each check it passes:

1. **The gate (check 1, the brain).** The agent's request is checked against the owner's rules for that agent before anything is sent. Quote the line.
2. **The site twin (check 2, the spine).** The twin refuses a command whose revision is stale, whose lifetime has passed or whose device is offline; nothing is queued for an offline device. Quote the refusal.
3. **The board (check 3, the reflexes).** The rules crate checks every command against the device's own limits from its reference file, whatever the cloud said. Quote the limit check, and that it lives in the hardware-free rules crate.

Flag any path that skips one: a tool that writes to the twin directly, a twin method that sends without the checks, firmware that obeys a command before checking it.

## The stop latch and resume

- A stop latches, is saved so a restart keeps it, and clears only on site or with a signed resume. Quote where it is saved and where it clears. Flag a resume that isn't signed or a latch kept only in memory.

## Readings and time

- Readings carry a monotonic time and are refused when stale; the board resyncs on a heartbeat. Flag a decision made on a reading with no age check.

## Keys and certificates

- Each device has its own key (from step 7); the server checks certificates (cert bundle or pinned roots). Quote the check. A shared key or a turned-off check comes first under To look into.

## Where the company and site come from (from step 10)

- The company, site and user come from the verified token, never tool input. Quote the line where they are resolved, and one cross-tenant test that expects a refusal.

## The unsafe-command set (from step 11) and evals (from step 20)

- Each unsafe command in `tests/unsafe/` expects a refusal, and the report shows 100%. Flag a test that only checks the happy path, an empty body, `expect(true)` or a skipped test.
- Evals report pass^k, not one lucky run. Compare the numbers in `evals/report.md` with the run output.
- From step 20, `VERIFICATION.md` covers all four levels, and every oracle answer in `verification/oracle.md` says how the learner worked it out without the worker's code. Quote any answer that has no method.

## MHS readiness (from step 18)

- MHS names live only in the adapter; the reference file is the source of the device's measures, adjustables and limits. The README and notes say "ready for" the Model Hardware Standard, never "compliant" or "certified".

## The gateway (steps 22 to 25)

- The gateway has its own key and takes no commands from the local network. The broker uses TLS, a password per device and topic rules that give each device only its own topics. Store-and-forward replays in order, and stale commands are not replayed. Quote each.

## Production firmware (steps 26 to 29)

- Updates are signed and roll back on a failed self-test. Secure boot and flash encryption are rehearsed on virtual eFuses first; flag any instruction that burns real eFuses without the learner's own decision. Release keys never sit in the fork.

## Steps 30 to 32

- Work marked "without AI": you can't tell how it was written; say so. Compare each score with its output. Never open the mocks.

## Write-up rules

- Quotes are word for word, with file and line. If you can't find the words, it's a question.
- No grade, no "this will pass", no fixes. Leads, quotes and questions only.
