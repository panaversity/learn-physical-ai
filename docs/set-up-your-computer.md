# Set up your computer: Windows, Apple Silicon Mac or Linux

You need no board to start. Everything in this bootcamp runs on the laptop or PC you already have, using free simulators. This page gets that computer ready. Find your system below, do its part once, then go back to [Step 00](../step-00-readiness-check/README.md). Step 00's check 3 has a prompt that has Claude run each install and ask you before each one. This page tells you what that prompt will do on your system, and what only you can do.

| | Windows 10 or 11 | Mac with Apple Silicon (M1 to M5) | Linux (Ubuntu or Debian; others similar) |
| --- | --- | --- | --- |
| Where the work runs | **Inside WSL2 (Ubuntu)**, a Linux system built into Windows | macOS itself | Linux itself |
| Claude Code | The **Code** tab of Claude Desktop, in a **WSL session** | The **Code** tab of Claude Desktop | The **Code** tab of Claude Desktop for Linux (beta, Ubuntu and Debian) |
| Commit, tag and push | GitHub Desktop on Windows, or VS Code's **Source Control** view (see below) | GitHub Desktop | VS Code's **Source Control** view (GitHub Desktop has no official Linux version) |
| Free disk space | About 15 GB, inside WSL2 | About 10 GB (the maintainers' test used about 9 GB) | About 10 GB |
| Simulators | Laptop board, QEMU (both in WSL2), Wokwi in the browser | All three | All three |

**The same on every system:** your fork, the Rust toolchain, the laptop board, QEMU, Node.js 24, the Cloudflare CLI run by Claude, and Wokwi in any browser. Only the installs differ.

## Windows: work inside WSL2

**Why WSL2.** On native Windows, ESP-IDF builds hit Windows' limits on path length, and this bootcamp's step folders are deep. The `esp-idf-svc` project's own template says that WSL2 doesn't have these path-length problems ([esp-idf-template](https://github.com/esp-rs/esp-idf-template)). (The laptop board alone would build on native Windows, but the ESP32-S3 build wouldn't.) So on Windows you do the whole bootcamp inside WSL2, and then follow the Linux steps.

1. **Install WSL2 with Ubuntu.** Open PowerShell as administrator and run `wsl --install`, then restart. Open **Ubuntu** from the Start menu, and choose a Linux user name and password. This is [Microsoft's guide](https://learn.microsoft.com/windows/wsl/install).
2. **Keep your fork inside Linux, not on `C:`.** Clone it under your Linux home folder, for example `~/code/learn-physical-ai`. Projects under `/mnt/c/...` build slowly and can fail with "OS Error 2" ([esp-idf-template](https://github.com/esp-rs/esp-idf-template)). Your Part III fork goes beside it, in `~/code/`.
3. **Do the Linux steps below** in the Ubuntu terminal.
4. **Claude Code: the Code tab, in a WSL session.** Install `git` inside Ubuntu (`sudo apt-get install -y git`). In Claude Desktop on Windows, start a new session in the **Code** tab and choose your Ubuntu distribution as where it runs: open **Runs on**, then **Other machines** (or look under **WSL** in the environment selector). Then pick your fork's folder, such as `/home/<you>/code/learn-physical-ai`, and trust it. Claude, its tools and git then run inside Ubuntu, with the Linux toolchain ([Claude Code Desktop in WSL](https://code.claude.com/docs/en/desktop-wsl)). In a WSL session you can't edit files in the file pane; ask Claude to make changes, as the steps do anyway. Claude never commits or pushes.
5. **Committing.** First try GitHub Desktop on Windows: **File**, then **Add local repository**, then the WSL path, for example `\\wsl.localhost\Ubuntu\home\<you>\code\learn-physical-ai`. If GitHub Desktop is slow or refuses the path, use VS Code with its WSL extension instead ([guide](https://code.visualstudio.com/docs/remote/wsl)). Its **Source Control** view does the same jobs: review every changed file, commit, tag and push, all by hand.
6. **Kit track only: the USB cable.** WSL2 can't see USB devices until you share them. Install [usbipd-win](https://learn.microsoft.com/windows/wsl/connect-usb) and attach the board to WSL2. If that fails, flash from Windows instead: install `espflash` on Windows and flash the built file, which Windows can read at `\\wsl.localhost\...`.

## Mac with Apple Silicon

1. **Install Apple's command-line tools:** run `xcode-select --install` in Terminal.
2. **Install [Homebrew](https://brew.sh/).** Then install the build tools ESP-IDF needs and the libraries QEMU needs ([QEMU guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html)):
   `brew install cmake ninja dfu-util python3 libgcrypt glib pixman sdl2 libslirp`
3. **Use native Apple Silicon Rust, not Intel Rust.** Install Rust with [rustup](https://rustup.rs/). Then run `rustc -vV` and check that the `host:` line says `aarch64-apple-darwin`. If it says `x86_64-apple-darwin`, you have Intel Rust running under Rosetta, which is slower and can break builds. If so, run `rustup toolchain install stable-aarch64-apple-darwin` and then `rustup default stable-aarch64-apple-darwin`.
4. **Kit track only:** the ESP32-S3's USB port shows up as `/dev/cu.usbmodem…`. No driver is needed.

Then continue with **Every system** below.

## Linux (Ubuntu or Debian)

**Claude Desktop for Linux** is in beta for Ubuntu and Debian (x64 and arm64), with Claude Code in its **Code** tab ([download](https://claude.com/download)). Use it as on Windows and Mac. On another distribution, run the `claude` command in the step folder with the same prompts.

1. **Install the build packages** ([esp-idf-template](https://github.com/esp-rs/esp-idf-template), [QEMU guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html)):
   `sudo apt-get install -y git wget flex bison gperf python3 python3-pip python3-venv cmake ninja-build ccache libffi-dev libssl-dev dfu-util libusb-1.0-0 libudev-dev pkg-config build-essential curl libgcrypt20 libglib2.0-0 libpixman-1-0 libsdl2-2.0-0 libslirp0`
   On Fedora, Arch or other systems, install the same packages under their names.
2. **Install Rust** with [rustup](https://rustup.rs/).
3. **Kit track only:** add yourself to the group that may use serial ports, with `sudo usermod -aG dialout $USER`, then log out and back in.

Then continue with **Every system** below.

## Every system (in WSL2 on Windows)

Step 00's check 3 prompt does these steps for you. It asks before each install, and it records every version in `NOTES.md`.

0. **On a Mac, check your Rust is native.** `rustc -vV` should say `host: aarch64-apple-darwin`. Many Macs still carry an old Intel copy of Rust from years ago; if yours does, `rustup default stable-aarch64-apple-darwin` makes the native one the default (the old one stays installed until you remove it).
1. **Espressif's Rust toolchain:** `cargo install espup --locked`, then `espup install`. On macOS, Linux and WSL2, add it to every new terminal with `cat $HOME/export-esp.sh >> ~/.zshrc` (on a Mac) or `>> ~/.bashrc` (on Linux and WSL2) ([Rust on ESP book: toolchain](https://docs.espressif.com/projects/rust/book/getting-started/toolchain.html)).
2. **The build helpers:** `cargo install ldproxy espflash cargo-generate`.
3. **ESP-IDF itself:** don't install it by hand. The first ESP32-S3 build downloads it ([esp-idf-template](https://github.com/esp-rs/esp-idf-template)); in the maintainers' test that took about 7 minutes, and rebuilds took seconds. By default each project gets its own copy of over 4 GB, so Claude sets `ESP_IDF_TOOLS_INSTALL_DIR` to `global` in the workspace's `.cargo/config.toml`, and every step shares one copy.
4. **QEMU for the ESP32-S3:** Espressif ships ready-made QEMU for x86_64 and arm64 Linux and macOS ([QEMU guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html)). Claude installs it with ESP-IDF's own `idf_tools.py install qemu-xtensa`, from the copy of ESP-IDF that the first build downloaded. QEMU runs the chip's flash, timers, watchdog and networking (through emulated Ethernet), but not Wi-Fi, analog inputs, PWM, I2C or Bluetooth; step 5 has Claude write one script for its set-up. It has been tested on a Mac; Espressif publishes Windows and Linux builds too, but the maintainers haven't yet run this bootcamp's QEMU set-up inside WSL2.
5. **Node.js 24** (from [nodejs.org](https://nodejs.org/) or your package manager). The Cloudflare CLI then runs through `npx`, and Claude runs it. On a new Cloudflare account, open **Workers & Pages** in the dashboard once and choose a workers.dev subdomain before the first deploy (step 5, or step 00b): until you do, Cloudflare refuses every deploy. The name is public.
6. **Wokwi** (optional) needs only a browser and a free account.

7. **Claude's commands and the toolchain.** Each command Claude runs starts a fresh shell, which may not read your `~/.zshrc` or `~/.bashrc`. So every ESP32-S3 build, flash or QEMU command Claude runs begins with `. ~/export-esp.sh &&` in the same line; the laptop board and the rules crate don't need it. Long-running jobs (QEMU, the serial monitor, a local twin) you run in your own terminal window, or Claude runs them in the background and stops them when the test ends. Your Wi-Fi name and password go in a git-ignored `firmware/wifi.env` that you type yourself, never Claude.

**Check it worked:** `cargo --version`, `rustc +esp --version`, `espflash --version` and `node --version` all print a version. Step 00's check 4 then builds "hello, flour store" on the laptop board and in QEMU or Wokwi.

## If something fails

Copy the exact error into Claude and ask what it means before you ask it to fix anything. Then check the [esp-idf-template](https://github.com/esp-rs/esp-idf-template) notes and the [Rust on ESP book](https://docs.espressif.com/projects/rust/book/). If you're still stuck, open an issue in the bootcamp repo with your system, the command and the full error. Never paste a key or a password into the issue.

---

[Back to the README](../README.md) · [Step 00](../step-00-readiness-check/README.md)
