# Physical AI in 2027

This page sets the scene for why this bootcamp exists now. Every outside figure is its source's claim, not a measurement of ours.

## 2027, the year of physical AI

We built this bootcamp for 2027 because we expect it to be the year of physical AI: the year it moves from lab demos to supervised commercial pilots, first in factories, warehouses and back rooms, not in homes. Recent writing points the same way:

- **Pilots, with people in the loop.** Constellation Research (Larry Dignan, 22 November 2026) expects physical AI to move to the front in 2027. GlobalFoundries plans to deploy Boston Dynamics' Spot in its fabs and to test the Atlas humanoid early in 2027, and Honeywell's CEO expects physical AI to be semi-autonomous, with a human in the loop, before it goes autonomous ([Constellation Research](https://www.constellationr.com/insights/news/physical-ai-likely-move-front-2027)).
- **Don't get locked in.** The same article warns that if task definitions, training data or fleet telemetry are tied to one robot vendor, a buyer is locked in ([Constellation Research](https://www.constellationr.com/insights/news/physical-ai-likely-move-front-2027)). In this bootcamp the rules, the reference file, the audit and the evals are yours, and the device layer and the MHS adapter are swappable.
- **The network becomes infrastructure.** Ericsson's Jan Diekmann argues that factory networks are where 2027 "will be won or lost": they were built for small periodic messages, not the continuous sensor and video streams robots now send ([EME Outlook, 16 December 2026](https://www.emeoutlookmag.com/industry-insights/opinion-2027-the-year-the-factory-network-becomes-production-infrastructure)). That is why this bootcamp plans for a weak link: commands that expire, readings that arrive once each after a gap, a gateway with store-and-forward, and a device that stays safe when the internet drops.
- **The rules arrive too.** The EU's new Machinery Regulation (2023/1230) applies from 20 January 2027, and it is written to cover connected machines and AI modules that learn and may perform safety functions ([EU-OSHA](https://osha.europa.eu/en/legislation/directive/regulation-20231230eu-machinery)). The Next Web argues that a device limit an AI must respect, such as an MHS file capping a robot arm's speed, would count as a safety function under it, so high-risk machines may need an outside conformity check ([The Next Web, 27 August 2026](https://thenextweb.com/news/anthropic-model-hardware-standard-mhs-eu-machinery-regulation-2027)); that is the writer's reading, not settled law. It is one more reason this bootcamp keeps limits on the device, records every refusal and never calls anything certified.
- **Demos are not shifts.** One clean demonstration doesn't prove an eight-hour shift with odd objects, faults and recovery. McKinsey partners put today's general-purpose robots at about 2 hours between downtimes, against the 8 to 12 hours a production shift needs ([McKinsey, 24 June 2026](https://www.mckinsey.com/industries/industrials/our-insights/the-age-of-thinking-machines-perspectives-on-the-future-of-robotics)). The reference day, the six bench faults (step 19) and the evals with pass^k (step 20) are how you prove a shift, not a clip.
- **The cost is in the integration, not the robot.** The same McKinsey partners say that in past large projects each $1 spent on a robot came with about $5 on safety systems and the infrastructure around it, and that AI and better programmability are starting to change that ratio. They expect the value to come first in factories and warehouses, not homes, with humanoid costs needing to fall at least 5 times, probably 10, before broad adoption ([McKinsey](https://www.mckinsey.com/industries/industrials/our-insights/the-age-of-thinking-machines-perspectives-on-the-future-of-robotics)). Cutting that integration cost, safely, is the promise of [MHS](what-mhs-is-today.md), and it is the work this bootcamp trains you for.
- **A long climb, not one year.** McKinsey also expects most of the growth between 2035 and 2040, with at least $1 trillion of economic value from robotics and physical AI by 2040, mostly in manufacturing and logistics. So 2027 is the start: the year to learn the layer and win the first pilots, not the year robots are everywhere ([McKinsey](https://www.mckinsey.com/industries/industrials/our-insights/the-age-of-thinking-machines-perspectives-on-the-future-of-robotics)).

So the opportunity for a builder in 2027 is less the robot itself and more the layer between AI models and the machines on the floor: limits, stops, approvals, telemetry and orchestration. That layer is what this bootcamp teaches, and it is where [MHS](what-mhs-is-today.md) is expected to plug in.

## From demos to factory work

Industry writing for 2027 expects physical AI to move from humanoid demos to practical factory and logistics work, judged on return, safety and fleet orchestration rather than on what a robot can show on a stage. One example already reported: Agility Robotics' humanoid Digit had moved more than 100,000 totes at GXO Logistics' Flowery Branch, Georgia, site by November 2025 ([Assembly Magazine](https://www.assemblymag.com/articles/99671-humanoid-robot-digit-moves-100-000-totes-at-distribution-center)).

## What that means for the work

Three themes from that writing are what this bootcamp builds:

| Theme | Where you build it |
| --- | --- |
| **Swappable layers, to avoid lock-in.** Factories don't want one vendor's model, robot and cloud welded together | The MHS adapter (step 18), the worker that keeps its rules when its model changes (step 13), and the per-board layer that lets the same rules run on another chip |
| **Telemetry, failure cases and evals are the real asset.** What a physical worker did, refused and got wrong is what lets a client trust it | The twin's audit (step 9), faults and recovery (step 15), the six bench faults (step 19), evals and pass^k (step 20), and a fleet you can watch (step 28) |
| **Digital twins and the gap between simulation and reality** | The site twin (step 6) and the sim-to-real log (step 19) |

## The Model Hardware Standard

Anthropic and Arm's [Model Hardware Standard](what-mhs-is-today.md) is aimed first at lab and manufacturing equipment, such as microscopes, liquid handlers and robotic arms. Universal Robots has shown AI agents writing robot programs through it while the robot's own safety system stays in control ([Arm](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard)), and Anthropic claims it cuts device integration from weeks or months to hours or minutes ([Anthropic](https://www.anthropic.com/news/model-hardware-standard-research-preview)). Anthropic also says the models' spatial and physical reasoning still needs expert oversight, which is why every consequential action in this bootcamp waits for a person.

## Humanoids

You don't build or buy a humanoid here. On a factory floor, a humanoid is one more device with capabilities, limits and a stop, reached through its maker's interface, so it fits the same three checks as the flour store's vent. In step 14 you add a simulated humanoid tote mover to the packing line, behind the same checks. To go further: [ROS 2](https://docs.ros.org/) for robot software and NVIDIA Isaac Sim for robot simulation.

## Events to watch (optional)

- **automatica 2027**, Munich, 22 to 25 June 2027, with Physical AI and humanoid robotics among its themes ([IFR](https://ifr.org/event/automatica-2027), [automatica](https://automatica-munich.com/en/)).
- **MACHINA Summit 2027**, Paris, July 2027, on physical AI and robotics ([listing](https://dealroom.co/events/machina-summit-2027/)).

---

[Back to the README](../README.md) · [What MHS is today](what-mhs-is-today.md)
