# Standards and versions

Every step pins exact versions. This page lists what the bootcamp uses and how mature each piece is, **checked on 17 December 2026**. Recheck before each cohort; when one changes, update this page in the same change as the step.

## Board and firmware

| Piece | Version or status | Used in |
| --- | --- | --- |
| ESP32-S3 with PSRAM (N16R8 or N8R8) | Espressif's current module | Every step |
| `espup` (installs Espressif's Rust toolchain for Xtensa) | 0.19 | Step 00 |
| `esp-idf-svc` (std Rust on ESP-IDF; community-maintained in the esp-rs/esp-idf monorepo, latest 0.54.2 on 26 November 2026; [switch rule](rust-on-the-board.md#the-risks-and-how-the-bootcamp-handles-each)) | 0.54 (pre-1.0) | Steps 1 to 29 |
| `esp-hal` (no operating system) | 1.3; named for comparison only | Step 1 |
| `embassy-rp` (Raspberry Pi Pico 2 W) | 0.10 (pre-1.0) | Built in CI from step 3 |
| `bindgen`, `cbindgen` | current releases | Steps 2, 3, 18 |
| Espressif QEMU (`qemu-system-xtensa`, machine `esp32s3`) | the release ESP-IDF's tools install | Virtual track |
| Wokwi (browser) | free plan, public gateway | Virtual track |

## Cloud

| Piece | Version or status | Used in |
| --- | --- | --- |
| Cloudflare CLI (`cf`) | 1.0 | Every step |
| Durable Objects, WebSocket Hibernation API, `setWebSocketAutoResponse` | generally available | Steps 6 to 29 |
| Cloudflare Workflows | generally available | Step 14 |
| `agents` and Pi Durable | 0.35 and 1.8 | Steps 1, 13 |
| MCP specification | 2026-07-28 | Steps 10 to 29 |
| MCP SDK v2 (`@modelcontextprotocol/server`), `createMcpHandler` | the version your `agents` release lists | Steps 10 to 29 |
| MCP Apps (`@modelcontextprotocol/ext-apps`) | extension, rolling out across clients | Step 16 |
| Zod | 4 | Every step |
| Better Auth (organization plugin) | current release | Step 11 |
| Neon Postgres | serverless, row-level security | Steps 6 to 29 |

## Gateway (steps 22 to 25)

| Piece | Version or status | Used in |
| --- | --- | --- |
| Raspberry Pi Zero 2 W, Raspberry Pi OS Lite (64-bit) | current release | Kit track |
| Node.js | 24 LTS | Gateway |
| Eclipse Mosquitto (MQTT 5 broker) | 2.x | Step 23 |
| Bluetooth LE from Node.js on the Pi Zero 2 W | not yet checked by the maintainers; fallback: a second ESP32 relays the battery sensor over MQTT | Step 23 |

## Standards

| Standard | Status | How the bootcamp uses it |
| --- | --- | --- |
| Model Hardware Standard (MHS) | research preview; no published specification | Built toward, behind one adapter; never claimed ([What MHS is today](what-mhs-is-today.md)) |
| Arm Device Connect | open source, Apache 2.0, no tagged release; Python | Read and compared in step 18 |
| W3C Web of Things Thing Description 1.1 | W3C Recommendation | The model for the reference file (step 8) |
| OPC UA | the factory standard (IEC 62541) | Compared in steps 18 and 22 |
| MQTT 5 | OASIS standard | The gateway's devices (step 23) |
| SiLA 2, ROS 2 | lab and robot standards | Named as what MHS sits over, not replaces |

---

[Back to the README](../README.md)
