# Step 00: Are You Ready? Readiness Check

Before the board, a short check that you can start: your Part III worker still passes Sunrise Bakery's reference day, the Rust toolchain is installed, your first build runs on the laptop board and as a real ESP32-S3 build in QEMU or Wokwi, you can read a short Rust file and a C declaration, you have chosen your track, and you know the safety rules. You don't need to buy anything for it, or for any later step: everything runs on your own laptop or PC, using free simulators. It isn't graded. If a check fails, the step tells you what to read or do, and you come back.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk has a new ask from Nadia: keep the Gulberg flour store in range, because flour spoils when the store gets hot and damp, and never let the bin run dry. Before anyone wires anything, make sure the worker that will do it still works, and that your bench (real or simulated) is ready.

> 🎓 **In a class?** This step is **class 1 of 30**. Open the [class 1 workspace](../docs/classes/class-01.md) for the day's plan and the prompts. In class: instructions 1, 2, 4 and 5 (install the toolchain, instruction 3, at home before class: it downloads several gigabytes). At home: the rest, the run evidence, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

## Learn first

- [41.5 How today's tools build it: Rust on the board, C drivers, simulators on a laptop](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/todays-tools/): the toolchain this step installs: Rust on the board, C drivers, and simulators on your laptop
- [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/): the equipment contracts: physical devices become the third kind of equipment, beside the browser and the computer
- [2.3 Worker, runtime, channel](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/worker-runtime-channel/): the worker is not the runtime or the channel, so it can gain a body without being rebuilt

> 📖 *Physical AI Workers* (the book's Part V, Chapters 41 to 45) is new: it goes live with the book's next release. If a Part V link above doesn't open yet, the step, [the reference day](../docs/reference-day.md) and [what MHS is today](../docs/what-mhs-is-today.md) are your reading until it does.

**Official docs**

- [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/): what espup installs and why the ESP32-S3 needs Espressif's compiler
- [ESP-IDF QEMU emulator (ESP32-S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html): running an ESP32-S3 build on your laptop
- [Wokwi docs](https://docs.wokwi.com/): the browser simulator, if you choose it
- [The Rust Programming Language](https://doc.rust-lang.org/book/): chapters 3, 6 and 9 are enough to read the board's code

## Why this step matters

Part IV adds three new things at once: a microcontroller, a new language and a simulator. A broken toolchain or a worker that no longer passes its reference day costs a day each if you find out in step 5. Finding out now costs an hour.

## What you will learn

- Whether your Part III worker is ready to gain a body
- How to install the ESP Rust toolchain and build for three targets: your laptop, QEMU and the ESP32-S3
- How to read a short Rust file and a C declaration
- Which track fits you, and the electrical safety rules

## What you will build

Your fork set up, the toolchain installed, a first "hello, flour store" build that prints a fake reading on the laptop board and boots as an ESP32-S3 build in QEMU or Wokwi, and a `NOTES.md` with the result of every check.

## Key concepts

- **Laptop board:** the same Rust rules built for your laptop, with simulated sensors and a real network link; the default free way to run the board
- **QEMU:** Espressif's free emulator that runs the real ESP32-S3 firmware on your laptop
- **Wokwi:** a browser simulator with parts you can see and click
- **espup:** the installer for Espressif's Rust toolchain for the ESP32-S3's Xtensa cores
- **Track:** Virtual (free, full marks) or Kit (the same store on a breadboard)

## Prerequisites

- Part III finished, with your fork `learn-composable-ai-workers` cloned on this computer, or (direct entry) none: do [Step 00b](../step-00b-a-starter-worker/README.md) after this step.
- About 10 GB of free disk space and a few hours for the first toolchain install.

## How it works

Work through the six checks in order, in one session in the Code tab of Claude Desktop. Each has **You're ready if**, a **test** and **If not**. Write each result in `step-00-readiness-check/NOTES.md`.

| Check | Time |
| --- | --- |
| 1. Your fork and your coding agent | 20 minutes |
| 2. Your Part III worker | 30 minutes |
| 3. The Rust toolchain | 1 to 2 hours (mostly downloads) |
| 4. A first build on the laptop board and in QEMU or Wokwi | 30 to 60 minutes |
| 5. Reading Rust and a little C | 25 minutes |
| 6. Your track and the safety rules | 20 minutes |

### Check 1. Your fork and your coding agent

**You're ready if** your fork is cloned next to your Part III fork, it is open in the Code tab, and Claude can't commit or push.
**Test:** ask Claude to try a `git push --dry-run` and show you that it is refused.
**If not:** follow [Work with your coding agent and GitHub Desktop](../docs/your-coding-agent-and-github-desktop.md).

### Check 2. Your Part III worker

**You're ready if** your Part III worker's tests pass and its reference day passes from recorded answers, without changes.
**Test:** the prompt below runs them in your Part III fork, read-only.
**If not:** fix it in your Part III fork first, or, if you come in directly, do [Step 00b](../step-00b-a-starter-worker/README.md).

### Check 3. The Rust toolchain

**You're ready if** `cargo --version`, `rustc +esp --version` and `espflash --version` all answer, and QEMU for the ESP32-S3 is installed.
**Test:** the prompt below installs and checks them, asking before each install.
**Before you start:** do your system's part of [Set up your computer](../docs/set-up-your-computer.md) (Windows: WSL2 first; Mac: native Apple Silicon Rust; Linux: the build packages).
**If not:** read [Set up your computer](../docs/set-up-your-computer.md#if-something-fails), [Rust on the board](../docs/rust-on-the-board.md) and the [Rust on ESP Book](https://docs.espressif.com/projects/rust/book/), and ask in an issue with your system and the exact error.

### Check 4. A first build

**You're ready if** a tiny program prints `flour store: 31.0 °C, 55%, bin 70%` on the laptop board, and the same program, built for the ESP32-S3, prints it in QEMU or in Wokwi.
**Test:** the prompt below.
**If not:** check the toolchain again; QEMU and Wokwi each have a troubleshooting page in their docs.

### Check 5. Reading Rust and a little C

**You're ready if** you can explain, in your own words and without AI, what this does:

```rust
pub enum VentCommand { Open, Close }

pub fn decide(temp_c: f32, cmd: VentCommand) -> Result<VentCommand, &'static str> {
    match cmd {
        VentCommand::Close if temp_c > 37.0 => Err("vent must stay open above 37.0 C"),
        other => Ok(other),
    }
}
```

And this C declaration, from the header your rules crate will expose in step 3:

```c
/* Returns 0 if the command is allowed, 1 if it is refused. close is 1 for a close command, 0 for open. */
int32_t check_vent_command(float temp_c, int32_t close);
```

**Test:** write four sentences in `NOTES.md`: what `decide` takes, what it returns, what happens to a close command at 37.4 °C, and what `check_vent_command(37.4, 1)` returns. Then ask Claude to check them, not to write them.
**If not:** work through [Reading Rust (and a little C)](../docs/reading-rust.md), the bootcamp's two-hour guide built on the flour store's code, then try again. To go deeper, read chapters 3, 6 and 9 of [The Rust Programming Language](https://doc.rust-lang.org/book/), and for C, the functions chapter of [Beej's Guide to C Programming](https://beej.us/guide/bgc/html/split/functions.html).

### Check 6. Your track and the safety rules

**You're ready if** you have chosen Virtual or Kit and read [Safety rules](../docs/safety-rules.md) and [Kit and costs](../docs/kit-and-costs.md).
**Test:** write your track in `NOTES.md`, and in one sentence why the servo has its own power supply.
**If not:** read them. You don't need to buy anything: the Virtual track runs on your laptop or PC using free simulators, is free and earns full marks. If you're unsure, choose Virtual now; you can add the kit later.

## Build it with Claude Code

Start a new session in the Code tab of Claude Desktop for this step (on Windows, a WSL session). Each instruction has a prompt to copy; approve each install and command Claude asks to run.

1. Check your fork and Claude's permissions.

```text
Read AGENTS.md. Then check my setup: this folder is my fork of learn-physical-ai, my Part III fork is beside it at ../learn-composable-ai-workers, and you can't commit or push. Prove a git push is refused with git push --dry-run, without pushing anything. Don't change any file. Write the result as check 1 in step-00-readiness-check/NOTES.md.
```

2. Check your Part III worker, read-only.

```text
In ../learn-composable-ai-workers, find my last completed build step. Without changing anything there, run its typecheck, its tests and its reference day from recorded answers, and show me the results. Don't call a model live. Write the result as check 2 in step-00-readiness-check/NOTES.md, with the step folder you used.
```

3. Install the toolchain, asking before each install.

```text
I'm on <Windows inside WSL2 Ubuntu | a Mac with Apple Silicon | Linux, name the distribution>. Read docs/set-up-your-computer.md and docs/rust-on-the-board.md, and follow my system's part. First check what is already installed (on a Mac, check that rustc -vV says host aarch64-apple-darwin; an old Intel copy of Rust is common, and if you find one, tell me before you change the default). Set ESP-IDF to install once in a shared global folder, not a copy in every project, because each copy is over 4 GB. Then, asking me before each install: check rustup and cargo, install espup and run espup install, install ldproxy and espflash, and install Espressif's QEMU for the ESP32-S3 as the ESP-IDF QEMU guide says. Tell me how much disk each takes. Record every version in step-00-readiness-check/NOTES.md as check 3.
```

4. Build "hello, flour store" for the laptop board and the ESP32-S3.

```text
In step-00-readiness-check/hello/, make a tiny Cargo workspace: a hardware-free crate with one function that formats a reading (31.0 C, 55%, bin 70%), a laptop binary that prints it, and an ESP32-S3 std binary (esp-idf-svc, versions from docs/standards-and-versions.md) that prints it on the serial console. Read the pinned crates' docs first. Build both. Run the laptop one, then run the ESP32-S3 one in QEMU [or: give me a Wokwi diagram.json and wokwi.toml to run it in the browser]. Show me the output. Never commit or push.
```

5. Check your Rust reading (after you have written your three sentences).

```text
Read my three sentences about decide() in step-00-readiness-check/NOTES.md. Don't rewrite them. Tell me which are right, which are wrong and why, in one line each.
```


## Submission checklist

- [ ] `NOTES.md` has the result of all six checks, with versions for check 3
- [ ] `hello/` builds for the laptop and the ESP32-S3, and its output is in `NOTES.md`
- [ ] Your track is chosen
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own.
- [ ] Tagged `step-00-done` and pushed to your fork.

## References

- [Rust on the board](../docs/rust-on-the-board.md)
- [Kit and costs](../docs/kit-and-costs.md)
- [Safety rules](../docs/safety-rules.md)
- [The Rust on ESP Book](https://docs.espressif.com/projects/rust/book/)

---

[Roadmap](../README.md#roadmap) · [Step 00b →](../step-00b-a-starter-worker/README.md)
