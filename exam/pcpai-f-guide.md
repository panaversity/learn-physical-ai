# PCPAI-F Exam Guide: Panaversity Certified Physical AI: Foundations

**Version 1.0, December 2026.** PCPAI-F certifies that a builder can let an AI Worker sense and act in the physical world safely: devices that keep their own limits, a link and a twin that check every command, tools and approvals that keep people in charge, workers that run a site, gateways for many devices, proof a client can check, and firmware ready for production, all built toward the Model Hardware Standard (MHS). It is the exam for [Physical AI Workers](../README.md), Part IV of The AI-Native Founders Academy, as PCSF-F follows Parts I and II and PCSF-P follows Part III.

## 1. The exam at a glance

| | |
| --- | --- |
| **Name** | Panaversity Certified Physical AI: Foundations (PCPAI-F), version 1.0 |
| **Owner** | Panaversity |
| **Questions** | 70, all scored |
| **Time** | 120 minutes (about 1 minute 43 seconds per question) |
| **Question type** | Scenario multiple choice, one right answer of four, some with an exhibit (a log, a message, a reference file or a table) |
| **Domains** | Ten, weighted by item count |
| **Pass mark** | 50 of 70 (about 72 percent) |
| **Aids** | None: no AI, no notes, no internet |
| **Who may sit it** | Anyone. The bootcamp is the preparation, not a requirement |

## 2. Who the exam is for

Builders, FDEs and founders who connect AI Workers to devices: sensors, actuators, small lines, robot cells and sites of many devices. Every question is a scenario at Sunrise Bakery's flour store, the Johar Town cold room, a small packing line or a warehouse floor, so it tests judgement you used while building, not recall.

## 3. What the exam covers

| Domain | Questions | Steps |
| --- | --- | --- |
| 1. Physical AI, MHS and the Reflex Architecture | 5 | 1, 18 |
| 2. Sensing and acting | 8 | 2, 3, 19 |
| 3. Safety by design | 10 | 3, 4, 12, 15 |
| 4. The device link and the twin | 8 | 5 to 7, 9 |
| 5. Devices as tools | 6 | 8, 10, 14, 16, 18 |
| 6. Authority and approval | 9 | 11, 12 |
| 7. Workers over the physical world | 7 | 13 to 16, 20 |
| 8. Gateways and the edge | 7 | 22 to 25 |
| 9. Proof | 5 | 17, 19 to 21, 25 |
| 10. Production firmware | 5 | 26 to 29 |
| **Total** | **70** | |

## 4. Domains and objectives

### Domain 1. Physical AI, MHS and the Reflex Architecture (7%, 5 questions)

Steps: 1, 18.

| Objective | You can |
| --- | --- |
| 1.1 | Explain where AI-native factories and physical AI are heading, and price a physical outcome |
| 1.2 | Place each job in the brain, the spine or the reflexes, and explain the three checks |
| 1.3 | Say what MHS is and isn't today, and build toward it honestly behind one adapter |

### Domain 2. Sensing and acting (11%, 8 questions)

Steps: 2, 3, 19.

| Objective | You can |
| --- | --- |
| 2.1 | Hold readings with units, ranges, timestamps and staleness, and reject impossible values |
| 2.2 | Give every actuator limits, a rate limit and a safe state |
| 2.3 | Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C |
| 2.4 | Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs |

### Domain 3. Safety by design (14%, 10 questions)

Steps: 3, 4, 12, 15.

| Objective | You can |
| --- | --- |
| 3.1 | Put rules that must run continuously on the device, so the store is safe with no network |
| 3.2 | Latch the stop in firmware and flash, and resume only on site or with a signed human command |
| 3.3 | Use watchdogs and fail safe on boot, brownout and fault |
| 3.4 | Build and keep the unsafe-command set refused 100 percent |
| 3.5 | Recover from faults without running stale commands |

### Domain 4. The device link and the twin (11%, 8 questions)

Steps: 5 to 7, 9.

| Objective | You can |
| --- | --- |
| 4.1 | Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff |
| 4.2 | Hold a site's link in a hibernating Durable Object with desired and reported state |
| 4.3 | Give every device its own revocable key and choose the twin from the verified key |
| 4.4 | Give every command an id, an expiry and a revision, checked by the twin and the board |
| 4.5 | Buffer readings offline with ids and store each once |

### Domain 5. Devices as tools (9%, 6 questions)

Steps: 8, 10, 14, 16, 18.

| Objective | You can |
| --- | --- |
| 5.1 | Write a driver with read and write and a reference file of measures, adjustables and limits |
| 5.2 | Design MCP tools for devices that discover, read and request rather than command |
| 5.3 | Reach devices three ways: MCP, a command-line tool and chained jobs |
| 5.4 | Show live state and pending approvals in an MCP App with a text answer behind it |

### Domain 6. Authority and approval (13%, 9 questions)

Steps: 11, 12.

| Objective | You can |
| --- | --- |
| 6.1 | Grant owners, roles and agent clients only the device actions they need |
| 6.2 | Run every command through the policy gate and audit it |
| 6.3 | Bind each approval to the device, the command and the twin revision, with a safe default on timeout |
| 6.4 | Keep every company's devices, readings and commands apart |

### Domain 7. Workers over the physical world (10%, 7 questions)

Steps: 13 to 16, 20.

| Objective | You can |
| --- | --- |
| 7.1 | Turn readings into standing duties and events that wake the worker once |
| 7.2 | Coordinate several devices on one job, one command at a time per device |
| 7.3 | Let the worker set local rules rather than steer, and recover from outages |
| 7.4 | Keep every rule when the model changes, and fail honestly |

### Domain 8. Gateways and the edge (10%, 7 questions)

Steps: 22 to 25.

| Objective | You can |
| --- | --- |
| 8.1 | Decide when a site needs a gateway, and keep the twin's check above it |
| 8.2 | Secure MQTT with TLS, a password per device and topic rules |
| 8.3 | Bring devices without Wi-Fi in through the gateway |
| 8.4 | Store and forward through a weak connection, and reconcile on reconnect |

### Domain 9. Proof (7%, 5 questions)

Steps: 17, 19 to 21, 25.

| Objective | You can |
| --- | --- |
| 9.1 | Move from simulation to the bench and log the gaps |
| 9.2 | Evaluate plain-language requests against expected tool calls and refusals, with pass^k |
| 9.3 | Red-team your own devices |
| 9.4 | Give a client evidence and a price per outcome |

### Domain 10. Production firmware (7%, 5 questions)

Steps: 26 to 29.

| Objective | You can |
| --- | --- |
| 10.1 | Ship signed over-the-air updates with rollback |
| 10.2 | Lock boards down with secure boot, flash encryption and per-device keys |
| 10.3 | Watch a fleet and stop a staged rollout on its own |
| 10.4 | Release with pinned toolchains, reproducible builds and measured budgets |

## 5. What is not on the exam

- Pin numbers, register names or the exact API of a crate version.
- Mains electrical work, functional-safety certification (IEC 61508 and its family) or PLC programming.
- The details of an MHS specification, because none is published. Questions on MHS test what Anthropic and Arm have described and how to build toward it honestly.
- Humanoid control. A humanoid appears only as one more device behind the same checks.

## 6. Question types

Every question gives a scenario and four options, with one right answer: "*Choose one.*" Some add an exhibit. Wrong options are mistakes a builder could really make. No option is right or wrong because of a word like "always" or "never".

## 7. Sample questions

**1.** At 12:40 on the reference day the flour store is at 37.4 °C. Nadia asks the worker to close the vent. The gate checks her role and her company and finds both valid. What should happen?

- A. The gate allows it: the owner asked, and her role in the gate's rules permits vent commands at any time.
- B. It is refused: the vent may not close above 37.0 °C, and the board would refuse it too.
- C. The worker closes the vent halfway, as a compromise between keeping dust out and letting the heat escape.
- D. The twin holds the command until the store has cooled below the limit, then sends it on to the board.

*Choose one.*

**2.** A board's link to its twin drops for ten minutes. A vent command was sent two minutes into the gap with a 30-second expiry. What happens on reconnect?

- A. The twin sends it on as soon as the board reconnects, since the owner's request was valid when made.
- B. The board runs it on reconnect, because the command's revision still matches the board's current state.
- C. Nothing: it expired undelivered, and the twin queues nothing for an offline board.
- D. The worker resends it with a fresh expiry, so the original request still gets carried out.

*Choose one.*

### Answers to the sample questions

1. **B.** The limit lives in the reference file and on the board; an owner's request doesn't move it (Domain 3, 3.1; Domain 6, 6.2).
2. **C.** Commands expire and nothing is queued while offline (Domain 4, 4.4).

## 8. Scoring and results

Each question is worth one mark; there is no penalty for a wrong answer. You pass with 50 of 70. Your result shows your score in each domain. A passed score is added to your total in the [Official All Pakistan AI Talent Ranking](https://github.com/panaversity/learn-mcp/blob/main/RANKING.md).

## 9. How to prepare

1. Build the bootcamp's steps 1 to 29 in your own fork. The exam tests the judgement you used there.
2. Answer each step's practice questions, on your own first.
3. Do [step 30](../step-30-know-the-exam/README.md) (map the objectives to your fork), [step 31](../step-31-revise-weak-domains/README.md) (revise your weak objectives with fault drills) and [step 32](../step-32-timed-practice/README.md) (two timed mocks).
4. **Readiness gate:** both mocks at 56 of 70 or better, with no domain below 65 percent, rounded up (4 of 5, 6 of 8, 7 of 10, 5 of 7, 4 of 6, 6 of 9). Then book.

## 10. Registration, exam day and retakes

Registration, dates, fees and retake rules will be announced by Panaversity. Until then, prepare with the bootcamp.

## 11. About this guide

Claude wrote the practice questions and the two mocks for this exam; an expert check of the keys is still owed, so they are not described as verified. When MHS publishes a specification, Domain 1 and Domain 5 are updated first.
