# Kit and costs

**You don't need to buy anything to start, or to finish.** You can do all the work, with full marks, on the laptop or PC you already have (Windows, Mac or Linux), using free simulators. This page says what each track costs, how to set up the free Virtual track on your laptop, and how to keep the cloud bill near zero.

## The tiers

| Tier | What you get | Cost (US$, estimates) |
| --- | --- | --- |
| **Virtual** (default) | The store on your laptop board, in QEMU and in Wokwi in the browser | 0 |
| **Standard kit** | The flour store on a breadboard (the README's kit table) | about 13 for generic parts |
| **Advanced** | Standard kit plus a Seeed Studio XIAO ESP32-S3 Sense (camera and microphone) | about 25 for generic parts, 18.90 list for the XIAO |
| **Kit track gateway** (steps 22 to 25) | A Raspberry Pi Zero 2 W, a microSD card and a 5 V supply | 19.05 list for the Pi, plus the card and supply |
| **Optional Arm board** | A Raspberry Pi Pico 2 W, to run the same rules on an Arm chip | 7.00 list |

Low-cost estimates are prices for generic parts in a low-cost electronics market, converted to US dollars on 14 December 2026. List prices are from the stores linked in the README, read on 17 December 2026, and change. Local electronics markets and AliExpress are usually far cheaper.

**The board must have PSRAM.** Buy an ESP32-S3 marked **N16R8** or **N8R8**. A board without PSRAM runs out of memory once it holds a TLS connection and a buffer of readings.

**The vent's position is measured, not assumed.** A three-wire hobby servo like the SG92R never reports its angle, so the kit has a micro switch as the vent's end-stop: it closes when the vent is fully open, and the self-test in step 19 uses it. If you want the angle itself, an [analog feedback micro servo](https://www.adafruit.com/product/1450) (14.95 list) reports its shaft position on a fourth wire; it is optional.

## The Virtual track

Set up your computer first: [Windows (inside WSL2), Apple Silicon Mac or Linux](set-up-your-computer.md).

The Virtual track needs a laptop (Windows, Mac or Linux) with about 10 GB free for the Rust tools. There are three ways to run the board, all free and all supported; any of them earns full marks. Most steps use the laptop board, and say when to run the same firmware in QEMU or Wokwi as well.

### 1. The laptop board (default)

Your firmware is a Cargo workspace: the `rules` crate holds every rule and has no hardware code, and a thin layer per board wires it to pins. The **laptop board** (`firmware/board-host/`) is one more layer: it builds for your laptop with stable Rust, feeds the rules from simulated sensors that play the reference day minute by minute (or faster), prints what the vent, light and buzzer would do, takes the stop and approve buttons from your keyboard, and opens the same secure WebSocket to your deployed Worker as the real board. It runs anywhere Rust runs, with no account.

What it can't show: the chip's own flash, watchdog, certificate bundle, update and secure-boot code. That is what QEMU is for.

### 2. QEMU, Espressif's emulator

[Espressif's QEMU](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html) runs the real ESP32-S3 firmware build on an emulated chip on your laptop, with ready-made binaries for Windows, Mac and Linux. It networks through emulated Ethernet rather than Wi-Fi, so the board's link code chooses Ethernet when it runs there; everything above the network is the same build. It emulates few sensors, so the steps feed readings in over the serial console. Steps that need the chip's own code (the stop latch saved to flash in step 4, the certificate bundle in step 5, updates in step 26, secure boot in step 27) run in QEMU.

### 3. Wokwi in the browser

[Wokwi](https://wokwi.com/) simulates the ESP32-S3 with parts you can see and click: the DHT22, the HC-SR04, the servo, buttons and LEDs. Its free public gateway connects the simulated board to the internet (not to your laptop), so it reaches your deployed Worker like a real board. It is the easiest way to see the wiring, press the stop button and watch the vent move. The browser simulator is free; its VS Code extension is in its paid plans, and the bootcamp never needs it. Never save a Wi-Fi password, device key or token in a Wokwi project you share.

> 🧪 **Being checked.** The board's secure WebSocket in QEMU and in Wokwi is part of the connection test owed for steps 5 to 9. Each of those steps gives the fallback (plain HTTPS polls to the same twin) if a way to run the board can't hold the link.

## The Kit track

The Kit track builds the same store on a breadboard and earns the same marks. In step 19 it replaces the second simulated board with a bench demo: a short video and the board's logs linked from `NOTES.md`. Read [Safety rules](safety-rules.md) before you wire anything.

## Cloud costs

- **Cloudflare:** the free plan covers most steps. The site twin hibernates while the board's link is idle, and keep-alive pings are answered without waking it, so a quiet store costs almost nothing.
- **Neon:** the free plan allows 10 branches per project ([Neon pricing](https://neon.com/pricing)), and this bootcamp makes one branch per step (`pai-step-NN`). Keep the branches of each milestone's last step (4, 9, 12, 17, 21, 25 and 29) and the step you are on; once a step's `step-NN-done` tag is pushed, delete any other step's branch ([SUBMITTING.md, section 5](../SUBMITTING.md#5-run-on-your-own-accounts-and-boards)). If you'd rather keep everything, start a new Neon project at each milestone: the free plan allows many projects.
- **Model calls are the one cost that isn't free.** "Free" on the Virtual track means the hardware and the simulators. Your worker's duty runs and the live evals in later steps call a real model, which you pay for by usage unless you use a provider's free tier. Every run has a budget (from Part II), the reference day runs from recorded answers in tests, and live runs are capped in each step; write your model spend in each step's `NOTES.md`.

## Clean up

Once a step's tag is pushed (and, for a milestone's last step, once it is graded): delete its Neon branch, delete Workers you no longer need, and revoke the device keys it issued. Keep your fork and tags.

---

[Back to the README](../README.md) · [Safety rules](safety-rules.md)
