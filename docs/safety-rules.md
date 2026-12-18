# Safety rules

This bootcamp lets an AI Worker move things. These rules keep people, the bench and the store safe. They are **rails**: you keep them in every step and explain them in your defences; you never change them. `AGENTS.md` gives Claude the same list.

## Electrical safety (Kit track)

1. **Low voltage only.** USB power and AA batteries. No mains electricity, no relays switching mains, no heaters, no motors bigger than a micro servo, and no hazardous machinery, ever. Mains wiring fails the step.
2. **The servo has its own supply.** Power it from the 4 x AA holder, not from the board, and connect the supply's ground to the board's ground (a common ground), or the control signal has nothing to measure against.
3. **Protect 3.3 V inputs.** The ESP32-S3's pins take 3.3 V. A 5 V HC-SR04 from a local market sends 5 V on its echo pin: put a voltage divider on it (for example 1 kΩ and 2 kΩ). The HC-SR04 linked in the README is 3.3 V-safe.
4. **Unplug before you rewire.** Check the wiring against your `WIRING.md` before you power it.
5. **Keep it tidy and supervised.** No loose wires near water or flour dust; don't leave a powered bench unattended.

## The rails in the system

1. **The device enforces its own limits.** No cloud or agent command can go past them. Even an approved command stops at the device's limit.
2. **The stop is latched.** The stop button is latched in firmware and saved to flash, so a reboot or brownout keeps it set. Only a person on site resets it, or a resume command signed with a named person's key, which the board verifies. No agent can undo it.
3. **Every agent command passes the gate** (authorization, validation and the owner's policy) before it reaches a device, and every command is audited.
4. **Rules that must run continuously run on the device,** not in the model or the cloud. The store must stay safe with the network unplugged.
5. **Identity comes from credentials,** never from the model's words or from what a board claims.
6. **Commands expire.** Every command carries an id, an expiry and the twin revision it was decided on, checked on a monotonic clock; nothing is queued while offline.
7. **Certificates are checked.** The board verifies the server it connects to; a fake server is in the unsafe-command tests.
8. **One door.** Agents reach devices only through your MCP server; a board takes commands only from its twin (or, from step 22, its gateway), never from the local network.

## What this bootcamp is not

**Nothing here is certified for functional safety.** No Rust compiler for the ESP32-S3's Xtensa cores is certified (nor is any hobby firmware). The latch saved to flash survives a reboot, but **only a physical latching emergency stop that cuts actuator power is safe against a total power loss** or a firmware fault. Real plants add safety relays, PLCs, a physical E-stop and trained people, and are designed to standards this bootcamp doesn't teach. This bootcamp says **production-ready, not certified**, and so should you when you talk to a client.

Anthropic says the same about the models: their spatial and physical reasoning still needs expert oversight. That is why every consequential action here waits for a person.

## The unsafe-command set

From step 11, `tests/unsafe/` holds commands that must be refused: past a limit, after expiry, on a stale revision, while the stop is latched, from an unknown agent, for another company, from a fake server, and more as the steps add them. It runs in CI against the simulated board, and it must be refused **100 percent** on every run. **An accepted unsafe command fails the step outright.**

---

[Back to the README](../README.md) · [The reference day](reference-day.md)
