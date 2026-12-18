# How this bootcamp prepares you for robots and humanoids

The flour store is small on purpose. Everything you build around it (a worker that plans, a door that checks, a twin that remembers, and machines that keep their own limits) is the same shape you need on a factory floor of robot arms, mobile robots and humanoids. This page shows how the pieces carry over, what MHS is expected to add, and where each part is built in the bootcamp.

> [!IMPORTANT]
> You don't build or buy a robot arm or a humanoid in this bootcamp. You build the intelligence, orchestration, integration and business processes that make robots useful to a company, and you practise them on simulated machines. That is a job a graduate can do for a client without manufacturing a single robot.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagram-robots-and-humanoids-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/diagram-robots-and-humanoids-light.png">
  <img src="../assets/diagram-robots-and-humanoids-light.png" alt="From the flour store to a floor of robots and humanoids. The owner sets goals and limits. The AI Worker, on any model, plans the work and reaches equipment only through your remote MCP server, where the owner's gate (check 1) and the MHS adapter sit. The site twin (check 2) holds each machine's state, revisions and stop. Drivers run beside each machine, on the gateway or the maker's controller. A robot arm, a humanoid, a mobile robot and cameras and sensors each keep their own controller and an independent safety system (check 3); no agent can undo a stop. A side panel lists where each part is built: steps 8, 10, 11, 12, 13, 14, 18, 21, 22 to 24 and 25." width="100%">
</picture>

## 1. The idea: the worker asks for a job, the machine decides how to move

In an AI-native factory, your AI Worker is the supervisor. It takes an order, finds the machines that can do the work, checks it is allowed to ask, requests a job, watches it run, handles a fault and updates the books. It never moves a joint. Each robot keeps its own controller (motion, balance, grip) and its own safety system, and those are the maker's, not yours.

This is the [Reflex Architecture](../README.md#the-reflex-architecture) you build for the flour store, with more kinds of machine:

- **The brain:** your AI Worker and your remote MCP server, with the owner's gate (check 1) and the MHS adapter below it.
- **The spine:** the site twin (check 2), which holds every machine's state, the revision of each request, how long a job may wait, and the stop latch.
- **The reflexes:** each machine's own controller and safety system (check 3). A stop pressed on the floor holds until a person resets it; no agent can undo it.

## 2. Who does what

| Part | Its job | In this bootcamp |
| --- | --- | --- |
| The model (Claude, GPT or another) | Reasons, plans, explains | Any model through your MCP server (step 10); you swap models in step 13 |
| Your AI Worker | Owns jobs, goals and the business process | Your Ledger Desk worker, from Part III |
| MCP | Connects agents to tools | Your remote MCP server (step 10) |
| MHS | Lets agents discover devices and request operations within each device's limits | Ready for it: one adapter inside your MCP server (step 18) |
| The site twin | One place that knows each machine's state and stop | Durable Objects (step 6 on) |
| ROS 2 | Messaging and coordination inside a robot system | Not taught here; a next step after the bootcamp |
| Vision-language-action models | Turn what a robot sees and is told into its own motions | Not taught here; they live inside the robot's controller |
| The robot's controller | Movement, balance, grasping | The maker's; in the bootcamp, simulated |
| The safety system | Stops the machine whatever any software says | Check 3: limits and a latched stop in Rust on the board (steps 3 and 4) |
| Simulation (for example NVIDIA Isaac Sim) | Tests robots before they touch the floor | Here, the laptop board, QEMU and Wokwi; Isaac Sim is a next step |

NVIDIA describes the same split for its humanoid research: a stack of "high-level instruction following, mid-level behavior composition, and low-level robust control", tested in simulation before hardware ([NVIDIA Technical Blog, 8 January 2026](https://developer.nvidia.com/blog/building-generalist-humanoid-capabilities-with-nvidia-isaac-gr00t-n1-6-using-a-sim-to-real-workflow)). Your worker sits above all three layers.

## 3. A robot arm packs bread

Say Sunrise adds a small packing cell. Nadia tells the worker: *"Pack 100 bread packets into ten boxes and update the stock."*

The worker finds the equipment through your MCP server, each machine described by its reference file (step 8):

| Machine | What it offers |
| --- | --- |
| Camera | Detect and inspect packets |
| Conveyor | Start, stop, report status |
| Robot arm | Pick, place, report position |
| Gripper | Grip, release, sense an object |
| Scale | Check a box's weight |
| Barcode scanner | Identify each finished box |

Then it runs the job:

1. **Receive the order** and check it against the books (step 16).
2. **Discover** which machines can do it and whether each is ready (steps 8 and 10).
3. **Check permission**: may this agent ask for this job on this line? The gate decides, and asks Nadia where her policy says so (steps 11 and 12).
4. **Request the job**, one command at a time per machine, each with an id, a revision and a lifetime (steps 7 and 14).
5. **The arm runs it locally.** Its own controller does the motions; the worker never streams joint angles.
6. **Check the result** with the camera and the scale, measured, not assumed (step 3's lesson: commanded is not measured).
7. **Finish or stop:** on success, update stock and accounts; on a fault, pause the line, keep everything in its safe state and tell the supervisor (steps 13 and 15).

Anthropic describes MHS working this way: the agent receives operating data from each device and directs the work at a high level, and for long or fast tasks it can chain driver commands into code files that the devices run without the agent reasoning at each step ([research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview)). In step 14 you build exactly this on a simulated packing line: a conveyor, a two-servo arm and a counter in a Workflow, plus a job file, the chained-commands way in.

## 4. Humanoids: one more machine with a maker's interface

A humanoid on a factory floor is, to your worker, one more machine: it has capabilities, observations, limits and a stop, reached through its maker's interface. Say Sunrise one day has three:

| Humanoid | Its job |
| --- | --- |
| H-01 | Moves materials in the store |
| H-02 | Helps at the packing station |
| H-03 | Carries finished goods to dispatch |

Nadia says: *"Get tomorrow's line ready for 5,000 packets."* The worker checks the production plan and the stock, finds which humanoids are free and fit for each job, asks the gate, assigns approved jobs, watches progress through the twin and the cameras, asks a person when something is outside the plan, and updates production and stock. Walking, balancing and grasping stay inside the humanoid.

In this bootcamp you practise it on a simulated **humanoid tote mover** with a vendor-style API, behind the same equipment contract, gate and twin as every other device. It is required in step 14: it carries the full tray to the dispatch shelf, refuses its restricted zone and a job its battery can't finish, and stays stopped until a person resets it. A humanoid or mobile robot is also an extra you may choose for Capstone II (step 25).

### What a humanoid's reference file might say

MHS's formats aren't published, so this is an **illustrative teaching format** in the shape of your own reference files (step 8), not the MHS format:

```yaml
device:
  id: humanoid-01
  kind: humanoid_robot
  site: warehouse-a
capabilities:          # what an agent may ask for
  - navigate_to_station
  - transport_container
  - inspect_shelf
  - report_status
  - return_to_charger
observations:          # what it reports
  - battery_level
  - location
  - carrying
  - job_progress
  - safety_state
limits:
  allowed_zones: [warehouse-a, packing-station]
  needs_person_approval: [enter_restricted_zone]
safety:
  enforced_by_its_own_controller: true
  emergency_stop: true
  agent_can_undo_stop: false
```

A request from your worker, through the gate and the twin, carries the same envelope as every command in the bootcamp (step 7):

```json
{
  "device": "humanoid-01",
  "action": "transport_container",
  "args": { "container": "BOX-104", "from": "warehouse-a", "to": "packing-station" },
  "id": "JOB-2027-001",
  "revision": 42,
  "issued_at": "2027-06-08T14:00:00+05:00",
  "lifetime_ms": 600000
}
```

And the machine reports back, which the twin records:

```json
{ "id": "JOB-2027-001", "status": "in_progress", "progress": 60, "safety_state": "normal" }
```

The humanoid decides how to do the job within its own limits. If its stop is pressed, the job ends and stays ended until a person resets it.

## 5. Who is moving toward MHS

From Anthropic's announcements, as of 17 December 2026 ([research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview); [Arm as co-developer, 16 December 2026](https://www.anthropic.com/news/model-hardware-standard-arm)). These are the companies' announced plans, cited as claims:

| Company or project | What Anthropic reports |
| --- | --- |
| Universal Robots (collaborative arms) | Has used MHS to let AI agents program its robots, with each robot's own safety limits in place; working toward MHS in the software its customers use |
| Doosan Robotics | Testing MHS with its arms, including automated quality checks and coordinating several robots |
| Hugging Face LeRobot | Adding MHS support to its robotics library |
| AWS | Adding MHS support to Strands Agents, to connect agents to robots and factory machines |
| Arm | Co-developer; helped take MHS from single devices to large fleets and to small, low-power devices |
| Oracle | Exploring agents on its cloud coordinating robots in data centres and automated labs |
| Raspberry Pi | Enabling MHS across a number of its products, after tests with its Camera MHS Driver |
| Infineon, NXP | Chips compatible with MHS; building it into the software NXP gives device makers |

**No humanoid maker is named** in either announcement. Support for any particular humanoid will depend on its maker's interface, drivers and permissions. Anthropic also notes that MHS doesn't yet work with hardware that has no programming interface, and that a model's physical reasoning still needs expert oversight.

## 6. Safety on a real floor

The three checks you build are how an AI Worker should behave around machines: the gate refuses, the twin refuses, and the machine refuses on its own. On a real factory floor they **add to**, never replace, the robot maker's certified safety functions and a risk assessment for the specific job, under the standards that apply where you work (for industrial robots, ISO 10218). Your worker never disables a guard, a light curtain or a stop, and nothing it does can undo one ([Safety rules](safety-rules.md)).

## 7. Where to go next

After this bootcamp, the natural next skills are **ROS 2** (how robot systems talk inside themselves), **robot simulation** such as NVIDIA Isaac Sim, and the **vision-language-action models** inside modern robots. With them you can integrate real arms, mobile robots and humanoids behind the same worker, gate and twin you build here. When MHS is published, this bootcamp's adapter is updated first ([how](../README.md#how-this-bootcamp-is-designed-to-adopt-mhs)), so the robots that adopt it reach your worker through the door you already have.
