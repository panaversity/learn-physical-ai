# Rust on the board

The board's firmware is written in **Rust**, from step 1. This page explains why, what the risks are, and how the bootcamp handles each one.

## Why Rust, when Claude writes the code

Claude writes most of the board's code; you read it, test it and defend it. So the language is chosen for **what the compiler catches before the code runs**, not for how easy it is to type:

- **Memory errors and data races are refused at compile time.** On a board that runs for months with a sensor task, a network task and a watchdog, those are the bugs that are hardest to find on the bench.
- **Types can make an unsafe command impossible to write.** A vent angle can be a type that only holds 0 to 90; a reading can carry its unit and its age; a command without an expiry doesn't compile.
- **One crate, many boards.** The rules live in a `rules` crate with no hardware code, tested on your laptop with `cargo test`. A thin layer per board wires it to pins: the ESP32-S3, the Raspberry Pi Pico 2 W (with [Embassy](https://embassy.dev/)), and your laptop itself (the laptop board).
- **It meets C halfway.** Vendor drivers and SDKs are often C. Rust calls C through `bindgen` (step 2), and the rules crate exposes a C interface through `cbindgen` (step 3), so whatever language MHS ships for small chips, the rules don't have to be rewritten.

You aren't expected to write Rust from memory. Step 00 checks that you can **read** a short Rust file ([Reading Rust (and a little C)](reading-rust.md) teaches it): what a function takes and returns, what a `Result` means, what `match` does. The board's code stays small: readings, limits, local rules and one connection.

## How it is built

| Part | What | Version checked on 17 December 2026 |
| --- | --- | --- |
| Toolchain installer | `espup`, which installs Espressif's Rust toolchain for the Xtensa cores | 0.19 |
| Framework | std Rust on ESP-IDF through `esp-idf-svc` (Wi-Fi, the WebSocket client with a certificate bundle, flash storage, the watchdog, updates) | 0.54 |
| Bare-metal alternative | `esp-hal`, no operating system; named for comparison, not used | 1.3 |
| Flashing (Kit track) | `espflash` | current release |
| Second board | `embassy-rp` on the Pico 2 W | 0.10 |

Every step pins exact versions. [Standards and versions](standards-and-versions.md) is the list, rechecked before each cohort.

## A microcontroller or a Raspberry Pi?

This bootcamp uses both, for different jobs, and the difference explains the Reflex Architecture.

| | ESP32-S3 (a microcontroller) | Raspberry Pi Zero 2 W (a small computer) |
| --- | --- | --- |
| What runs on it | One firmware image you build and flash. ESP-IDF includes FreeRTOS, a real-time operating system, so the image runs several tasks at once (the rules, the sensors, the link) | A full Linux system with a filesystem, packages, users and services |
| Cores | Two main cores, so two tasks can run truly in parallel, plus a small low-power coprocessor | Four cores, running Linux's ordinary scheduler |
| Changing what runs | You replace the whole image: build, sign and flash (steps 26 and 27 do this over the air). Nobody logs in to install programs. On a device that moves things, that's a strength: one tested image you can sign and roll back | You can log in, install software and change the running system while it works |
| Boots in | Well under a second, straight into your rules | Tens of seconds, into Linux first |
| Power | A fraction of a watt, and it can sleep on a battery; no SD card to corrupt when the power is cut | Around a watt or more, and it needs a clean shutdown |
| Good for | A fixed job that must always run on time: read sensors, enforce limits, hold the stop. These are the **reflexes** | A job that changes and talks to many things: the **gateway** in steps 22 to 25 (MQTT, Bluetooth LE, store-and-forward) |

**The rule of thumb.** For a fixed task that must never miss a beat, use a microcontroller. If logging in to change the running system is part of the job, use a computer like a Raspberry Pi. A real site usually has both: microcontrollers at the devices and one small computer as the gateway. The cloud is above them. That is why the store's rules live on the ESP32-S3 and the gateway runs on the Pi.

**What it means for security.** A board that runs one signed image (step 27) has very little to attack. A computer you can log in to has much more, so in step 23 the gateway gets the same care as a server: its own key, no default passwords, and only the services it needs.

## The risks, and how the bootcamp handles each

| Risk | What the bootcamp does |
| --- | --- |
| The ESP32-S3's Xtensa cores need Espressif's fork of the Rust compiler | `espup` installs it in Step 00; the Pico 2 W and the laptop board use standard Rust, so the rules crate never depends on the fork |
| The esp-rs crates are before 1.0 and change their APIs | Exact versions are pinned in every step and rechecked before each cohort |
| Coding agents often write outdated esp-rs code | Every step's prompts tell you to have Claude read the pinned crate's docs first; the compiler catches the rest |
| The first ESP-IDF build downloads several GB and takes many minutes | Step 00 warns you and does it once; the laptop board needs none of it |
| No Rust compiler for Xtensa is certified for functional safety | The README and [Safety rules](safety-rules.md) say "production-ready, not certified"; real plants add safety relays, PLCs and a physical E-stop |
| `esp-idf-svc`, the std library the board uses, is run by the community, not by Espressif | Espressif's own Rust support is `esp-hal`, which is bare-metal (`no_std`) and async. The `esp-idf-*` crates moved in September 2026 to the [esp-rs/esp-idf](https://github.com/esp-rs/esp-idf) monorepo, whose README calls them "a community effort" with "little to no paid developer time" from Espressif. They are still released (0.54.2 on 26 November 2026), and they give this bootcamp what it needs ready-made: TLS with a certificate bundle, a WebSocket client, NVS, OTA and secure boot. **The switch rule:** if `esp-idf-svc` goes six months without a release, or stops supporting the ESP-IDF version the steps pin, the board layer moves to `esp-hal`. Only the thin board layer changes, because the rules crate is hardware-free and already builds bare-metal for the Pico 2 W |
| Nobody knows what language MHS will use on small chips | If it's a wire protocol, Rust speaks it; if it's a C library, Rust calls it; if it needs Linux, the gateway speaks it for the board ([What MHS is today](what-mhs-is-today.md)) |

---

[Back to the README](../README.md) · [Kit and costs](kit-and-costs.md)
