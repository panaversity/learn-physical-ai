# What the Model Hardware Standard is today

The **[Model Hardware Standard](https://www.anthropic.com/news/model-hardware-standard-arm) (MHS)** is a specification for AI agents to safely operate physical devices, such as lab instruments, robot arms and sensors, from a single interface, with safety limits for each device. It is in research preview: the specification itself isn't public yet. Getting you ready for it is this bootcamp's first key objective. This page keeps what is known, what isn't, and how the bootcamp uses it, in one place, with a changelog. **We update it, and the steps it touches, as soon as more MHS information is published.**

## What has been announced

| Date | What | Source |
| --- | --- | --- |
| 27 August 2026 | Anthropic opens MHS as a research preview, with HHMI's Janelia Research Campus, where it began | [Anthropic](https://www.anthropic.com/news/model-hardware-standard-research-preview), [Claude changelog](https://claude.com/changelog/model-hardware-standard-preview) |
| 16 December 2026 | Arm is named co-developer, bringing fleets, networking and small devices; Arm contributes its Device Connect project | [Anthropic](https://www.anthropic.com/news/model-hardware-standard-arm), [Arm newsroom](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard) |
| Ongoing | Access by application, for scientific research labs and advanced manufacturers first; to be open-sourced, with no date given | [modelhardwarestandard.com](https://modelhardwarestandard.com) |

## The shape, as Anthropic and Arm describe it

- **A standard driver** sits between a computer and a device, with simple primitives such as **read** and **write**, and makes the device discoverable in a standard format.
- **A reference file.** The owner describes the device in plain language (or an agent interviews them), and the driver generates a reference file: **what the device can measure, what can be adjusted, and its safety limits**.
- **Three ways in.** Agents reach a device through **MCP**, a **command-line tool**, or **code files** (APIs) that chain driver commands, so a device can run a long task without the agent reasoning at each step.
- **Safety at the device.** Each device keeps its own safety limits. Anthropic describes safety evaluations and a physical safety roadmap in progress, and says the models' spatial and physical reasoning still needs expert oversight.
- **Model-agnostic,** and for any device with a programmable interface. It doesn't work only with Claude: any agent harness can reach it through standard protocols such as MCP. That is the main hint for builders: **your MCP server is where MHS is expected to plug in.** So this bootcamp keeps the worker on any model and makes its MCP server (step 10) the one door to the devices, with the MHS adapter inside it, below its tools and the gate (step 18). A device needs a programmable interface; where a small device can't hold a driver itself, the driver can run on a computer beside it, which in this bootcamp is the gateway (steps 22 to 24).
- **Small devices and fleets (Arm).** Anthropic calls Arm a leading co-developer of MHS: Arm helped build the networking features that let agents find and run many devices, extended MHS to low-memory chips, and works with the hardware and cloud partners adopting it. In this bootcamp, the networking side is discovery by capability (step 8), the gateway and many devices (steps 22 to 25) and the fleet (step 28); the low-memory side is a small, hardware-free rules crate and one adapter on the board, so a chip-level MHS driver has little to wrap. Arm says MHS can run on constrained chips, for example the chip inside a temperature sensor, with no separate computer to relay readings, and that authorised agents can find and operate many devices across a network. No chips are named. Arm's three foundations from its Device Connect work: a description of what each device can do, discovery and coordination across a network, and owner controls on which actions an agent may request.
- **Partners named:** Infineon (making its chips compatible), NXP (exploring it in its eIQ AI software), Universal Robots (AI agents writing robot programs through MHS while the robot's safety system stays in control), AWS (Strands Agents and Strands Robots) and Oracle (exploring an orchestration layer). Integrations named include Hugging Face LeRobot and a Raspberry Pi Camera MHS driver.

## What partners have shown

Two short videos on Arm's YouTube channel show partners using the preview. They are the speakers' claims in demonstrations, not a specification.

- **AWS** describes MHS as a protocol layer between models and devices, simulated or real, and shows Claude Code using an MCP server for MHS to control several robots at once ([How Arm and AWS are coordinating multiple robots with AI agents through the Model Hardware Standard](https://www.youtube.com/watch?v=vjd5lhp2-9I), Arm, checked 18 December 2026).
- **Universal Robots**, part of Teradyne Robotics, says it has built MHS into PolyScope X, its robot software, so that agents can find what a robot can do. It shows agents running four robots from Claude, and says a gap remains where safety compliance comes in ([How Arm and Universal Robots are integrating agentic AI into industrial robotics with MHS](https://www.youtube.com/watch?v=w740XMcwRaI), Arm, checked 18 December 2026).

Arm's Drew Henry, executive vice president of Physical AI, described the split of control this way: "Operators decide what agents can ask each device to do", and each device enforces its own safety limits ([The Independent, 17 December 2026](https://www.independent.co.uk/tech/anthropic-ai-agent-machine-hardware-arm-b3104480.html)). In this bootcamp that is the owner's gate (check 1) and the device's own limits (check 3). Anthropic's Elizabeth Kelly said in the same report that MHS was created for science but reaches across industry, manufacturing and robotics.

SiliconANGLE reports that the preview drew 46 times more requests to take part than expected, and that Anthropic and Arm are working with dozens of chipmakers, robotics firms and cloud providers, aiming to release MHS as an open-source standard in the coming months ([SiliconANGLE, 16 December 2026](https://siliconangle.com/2026/12/16/anthropic-brings-arm-onboard-to-advance-the-model-hardware-standard-for-physical-ai-devices/)).

**What comes next.** The partners plan to add support for more devices and developer tools before open-sourcing MHS, with more details expected in the first half of 2027 ([aec+tech, 18 December 2026](https://www.aecplustech.com/blog/arm-model-hardware-standard-robotics)). The same piece notes that the specification's safety, permission, logging and liability details are not public yet, and that how MHS relates to OPC UA and ROS is worth watching; step 18 compares OPC UA for that reason.

A Chinese report, translated by 36Kr, also names Doosan Robotics, QIAGEN and Tecan among partners and says Unitree's G1 humanoid connects through Hugging Face LeRobot's MHS support. It is a secondary report built on company figures, so treat these as unverified ([36Kr, 18 December 2026](https://eu.36kr.com/en/p/4117343054024961)).

Both match the plug-in point this bootcamp uses: the agents reached the robots through MCP. The safety-compliance gap is why the device keeps the last word here (check 3), and why nothing in this bootcamp is called certified. The book covers the same videos in [42.4 The Model Hardware Standard](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/the-model-hardware-standard/).

## What isn't published

No specification, no driver format, no reference-file format, no wire protocol and no SDK. So **nothing in this bootcamp is MHS-compliant or built on MHS, and nothing may claim to be.** It is **ready for** MHS.

## How the bootcamp gets you ready

| MHS idea | Where you build it |
| --- | --- |
| A driver with read and write | Step 8 |
| A plain-language description that becomes a reference file of measures, adjustables and safety limits | Step 8, modelled on the W3C Web of Things Thing Description until MHS publishes its format |
| Discovery by what a device can do and where it is | Step 8 |
| MCP, a command-line tool, chained jobs | Steps 10, 8 and 14 |
| Limits the device keeps itself | Steps 3 and 4 |
| A signed human command before a stopped machine resumes | Step 12 |
| The AI writes the driver | Step 18 |
| Fleets and many devices | Steps 22 to 25 and 28 |
| One adapter module, so the switch is small | Step 18, and the `mhs-port` skill |

**The adapter rule.** Nothing outside one adapter module knows about MHS. Your reference file, your driver's read and write, and your three checks are your own contracts; the adapter maps them to MHS. When the specification is published, the [`mhs-port` skill](../skills/mhs-port/SKILL.md) reads it, maps your reference file and driver to it, rewrites only the adapter, and reruns the contract tests, the unsafe-command set and the reference day to show nothing else changed. You rehearse it in step 18 against a mock specification you write.

## Which board, and the routes into MHS

Nobody has shown MHS on the ESP32-S3 (its cores are Xtensa; the chip makers named so far are Arm-based). The bootcamp covers each outcome:

1. **Through a driver beside the device** (the main route): the Raspberry Pi gateway of steps 22 to 24, or your laptop, runs the MHS driver for the boards behind it. This works whatever chip the board has.
2. **On an Arm board:** the same Rust rules run on the Raspberry Pi Pico 2 W (Arm Cortex-M33), built in CI on every change. If a small-chip MHS SDK leaves out the ESP32, the Pico 2 W becomes the default board in the next update.
3. **On the chip itself,** if MHS ships a wire protocol or a C library that runs on small boards: Rust speaks the protocol, or calls the C library (step 2 already calls a C driver), and the rules crate exposes a C interface (step 3).
4. **On a named partner board:** when Infineon or NXP publish MHS support for a named development board, it becomes a third tested board.

## Should you apply for the preview?

Access is by application, for labs and advanced manufacturers first. A learner building a capstone for a real manufacturer may have a reason to apply with that client; this bootcamp doesn't require it, and nothing in it depends on preview access.

## Changelog

- **18 December 2026 (later):** added SiliconANGLE's report of demand and the open-source aim, Arm's description of operator control from The Independent, and the first-half-2027 timeline (aec+tech) and a secondary partner report (36Kr).
- **18 December 2026:** added [What partners have shown](#what-partners-have-shown) (the AWS and Universal Robots videos on Arm's channel); removed two details no published source supports (lab-pilot machine types, and an AWS signed-resume test). Still no specification published.
- **17 December 2026:** first version, from Anthropic's research-preview post, its changelog entry, the Anthropic and Arm announcement, Arm's newsroom post and modelhardwarestandard.com. No specification published.

---

[Back to the README](../README.md) · [Step 18: Ready for MHS](../step-18-ready-for-mhs/README.md)
