# The work-checker skill

The **work-checker** is one of the bootcamp's skills (in [`skills/work-checker/`](../skills/work-checker/)). It comes with your fork, in `.claude/skills/` for Claude Code and `.agents/skills/` for Codex and OpenCode. Ask for it before you commit a step:

```text
Use the work-checker skill to check my step 11 before I commit.
```

## What it checks

1. **Code checks what code can check**, with `skills/work-checker/scripts/check.py`:
   - **missing files and run evidence**: `NOTES.md`, `run.md` and `serial.log` in every step from 1 to 29, the reference-day report from step 4, `tests/unsafe/report.md` from step 11, `evals/report.md` and `VERIFICATION.md` from step 20, and every file the step's submission checklist names;
   - **gaps in `NOTES.md`**: URLs, track, route and hours, a Decisions table with this step's design call marked **Me**, the defence link at steps 4, 12, 17, 21, 25 and 29, and the three reflection lines;
   - **the design call committed before the code**, from the git history;
   - **secrets and device keys**: anything that looks like a key, a token, a private key block, a Wi-Fi password or a connection string in a committed file, a log or a simulator project file;
   - **the rails it can read in code**: no certificate checking turned off in the board code (laptop, QEMU or chip); a `rules` crate with no hardware imports; the stop latch read from and written to flash; no MHS name outside the adapter module; no company, site or user ID in an MCP tool's input schema; forced row-level security in the migrations; and an unsafe-command suite in `tests/unsafe/`.
   - **the capstones**: for steps 21 and 25 every check above, and the tests, cover the step folder and the capstone's own folder (`capstone-i/` or `capstone-ii/`) together.
2. **Claude reviews what code can't judge**: each item of the step's submission checklist against your files, whether the code builds the choice you recorded, and whether every consequential command passes the gate, the twin and the board.
3. **Optionally,** if you allow it, it runs `cargo test` for the rules crate, the typecheck, the Vitest suites and the unsafe-command set against the laptop board.

## Where it runs

Use it in the Code tab of Claude Desktop on your clone (or in Codex or OpenCode), where it can read the git history and run the tests. If you can't open your fork, the chat tab can still check files, notes, secrets and rules: upload `skills/work-checker-skill.zip` in **Settings → Capabilities** first, then attach the step's files. It can't see git, tags or tests there.

## What it never does

It never fixes your code, commits, tags, pushes, deploys, flashes a board or moves an actuator, and a clean report doesn't replace the grader. It reports what it found, with quotes and file names, and you decide.

---

[Back to the README](../README.md) · [SUBMITTING.md](../SUBMITTING.md)
