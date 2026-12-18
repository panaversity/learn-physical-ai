# From Lahore Foods' cold room to Sunrise's flour store: carrying the book's labs into the bootcamp

The book's Part V, *Physical AI Workers*, and this bootcamp teach the same ideas on two different sites. **That is on purpose.** If you can only keep the one room you practised on safe, you have learned a recipe, not a skill. This page shows what carries over unchanged, what you build again yourself, and which assumptions you must check again.

## The two sites

| | Book and labs (Chapters 41 to 45) | This bootcamp |
| --- | --- | --- |
| Who builds the worker | **Brightline**, an AI-native services firm | **Ledger Desk**, your own venture from the Academy |
| The site | **Lahore Foods'** cold room, then its butter-packing line and its whole warehouse | **Sunrise Bakery's** Gulberg outlet flour store, then its packing line, a second site and a site of many devices |
| Who decides | **Farah Malik**, the owner; **Kamran**, the shift supervisor; **Sana Iqbal**, the quality lead | **Nadia Hussain**, the owner; **Shahid**, the shift supervisor; **Imran Qadir**, the reviewing accountant |
| What is kept in range | A cold room: 2.0 to 5.0 °C, with a compressor, a fan and a door alarm | A dry store: the vent opens above 35.0 °C and may not close above 37.0 °C; humidity and the flour bin are watched |
| The reference day | Wednesday 9 June 2027 | [Tuesday 8 June 2027](reference-day.md) |
| How you build | A request to Claude Code for each task, with **What good looks like**, a kit test and an answer key per task | A design call you make first, numbered directions and prompts, evidence you commit, graded by the rubric and defended without AI |
| What runs | The lab's laptop board, a kit's stand-ins (a broker, a twin, a vendor's mover) and recorded model replies | Your own board (the laptop board, QEMU, Wokwi or the bench), your own Cloudflare Worker and site twin, Neon, real model calls and, from step 22, a real gateway |

The shape of the day is the same on purpose: the board acts on its own when a limit is crossed; the owner asks for something the limit forbids and is refused with the reason; the Wi-Fi drops from 14:00 to 14:10, a command sent at 14:03 expires and never runs, and the ten readings from the gap arrive once each; the supervisor presses the stop at 15:00, and a request to restart at 15:20 is refused because only that person can reset it. So the checks you passed in a lab are the checks you pass here, on a different room.

## What carries over unchanged

These are the ideas. They hold on any site, and your work should keep them word for word:

- **The Reflex Architecture.** The brain (the worker and its gate), the spine (the site twin) and the reflexes (the device), with the device having the last word.
- **Three checks.** The gate (check 1), the twin (check 2) and the device's own limits (check 3). Nothing reaches an actuator around them.
- **Safe with no network and no AI.** Every rule that keeps the site safe runs on the board.
- **A software stop is not a safety function.** A wired emergency stop and the device's own limits protect people; the stop in software is how the worker stops asking.
- **One link per device, opened by the device**, with its own key and the server's certificate checked.
- **Every command carries an id, an expiry and the twin revision** it was decided on. An expired command never runs, and nothing is queued for later.
- **An approval is bound to what the person saw.** A resume after a stop needs that person's own signed approval.
- **Jobs, never joint movements**, for a vendor's robot or a humanoid.
- **Ready for the Model Hardware Standard, never "built on" or "compliant".** Everything about it sits in one adapter inside the MCP server, below the tools and the gate.

## What you build again

These are implementations. The lab gave you one; here you design your own.

| In the lab | In the bootcamp |
| --- | --- |
| The cold room's limits, given in the lab | The flour store's limits, written by you into the reference file in step 1 and traced to where each comes from |
| `fixtures/reference-day.jsonl`, written for you | Sunrise Bakery's fixtures and answer key, written by you and frozen before the first run |
| A twin that runs in the kit's tests | Your own site twin, a Durable Object deployed on your Cloudflare account, holding a real WebSocket |
| Test keys the kit makes on your laptop | A key per device, issued and revoked by you, provisioned at the bench (step 7) |
| Recorded model replies | Real model calls, with real cost and real variation between runs |
| The kit's stand-in Mosquitto broker | A real Mosquitto with TLS on your gateway (step 23) |
| Firmware images signed by the kit | Your own signed over-the-air updates, with two app slots and rollback (step 26) |
| One kit test per task | Your own tests, an unsafe-command set and eval suites, with thresholds you set and defend |

## Assumptions to check again

These held at Lahore Foods. Don't assume they hold at Sunrise Bakery. Check each one and write down what you found in `NOTES.md`:

1. **Which way is safe.** In the cold room, the safe state keeps the compressor cooling. In the flour store, the vent's safe state is **open**, and above 37.0 °C it may not close at all. Work out the safe state of every actuator yourself.
2. **Stop state and safe state.** The book separates them: on a stop the cold room's fan and buzzer go off while the compressor keeps cooling. Decide, actuator by actuator, what the flour store does on a stop, and say why.
3. **Who may reset.** Kamran resets the cold room's stop; at Sunrise it is Shahid, on site or with a resume signed with his own key. Nadia owns the business, but she can't reset his stop.
4. **What is at risk, and who reviews it.** In the cold room, stock is at risk above 8.0 °C for 30 minutes and Sana judges it. In the flour store it is humidity above 70% for two hours, and Imran reviews any write-off.
5. **What the worker may buy.** The lab's worker never orders. Here a low bin becomes a reorder from Metro Flour that Nadia must approve, with the bank balance after it.
6. **The second company.** Acme in the book; Crescent Sweets and its look-alike store here. Nothing from one may reach the other.
7. **The board is real.** A lab's board is a program on your laptop. Here, when you move to QEMU, Wokwi or the bench, memory, timers and certificates behave like a chip's, so measure them again.

## When to do each lab

The labs are optional. Each one is a short, guided version of a milestone, with a kit that tells you when you got it right. Do it first if a milestone feels too big to start from a blank page.

| Lab | Do it before | Why |
| --- | --- | --- |
| [Lab 41](https://agentfactory.panaversity.org/physical-ai-workers/the-reflex-architecture/lab/): keep the cold room in range with the link cut | Step 04 | The same proof as step 4: every rule holds with the network unplugged |
| [Lab 42](https://agentfactory.panaversity.org/physical-ai-workers/the-link-the-twin-and-mhs/lab/): a link, a twin, and a driver Claude wrote | Step 09 | Milestone 2 in one sitting: the secure link, the twin, time on a weak link and a driver written from a reference file |
| [Lab 43](https://agentfactory.panaversity.org/physical-ai-workers/devices-the-worker-can-use/lab/): a setpoint, a defrost and a refusal | Step 12 | Milestone 3: device tools, the gate, the unsafe-command set and a signed resume |
| [Lab 44](https://agentfactory.panaversity.org/physical-ai-workers/robots-lines-and-humanoids/lab/): a packing line, a tote mover and a fault run | Step 20 | A line, a humanoid tote mover, an attack on your own site and a fault run a client could read |
| [Lab 45](https://agentfactory.panaversity.org/physical-ai-workers/sites-gateways-and-production-firmware/lab/): a site of many devices behind a gateway | Step 25 | A gateway, an outage, a signed update that rolls back, and a release a client can read |

> 📖 Part V goes live with the book's next release. If a lab link doesn't open yet, start from the step itself.
