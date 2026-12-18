# PCPAI-F Mock A: answers

Claude wrote these questions; an expert check of the keys is still owed.

1. **A.** Least privilege per device. B is wrong: too broad. C is wrong: commands come from the gateway only. D is wrong: not needed. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/).

2. **B.** The safe state is a decision in the reference file. A is wrong: last state may be unsafe. C is wrong: halfway is a guess. D is wrong: energy isn't safety. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

3. **B.** The unsafe set grows with every must-never-pass attack. A is wrong: a fix needs a test. C is wrong: there's no limit. D is wrong: every layer's refusals count. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

4. **D.** The latch survives reboots. A is wrong: a reboot mustn't clear it. B is wrong: a plain twin resume isn't allowed. C is wrong: desired state can't override a stop. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/).

5. **B.** Identity comes from the key, never from the message. A is wrong: messages can lie. C is wrong: addresses change. D is wrong: the model isn't identity. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [18.10 Where the tenant comes from](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/where-the-tenant-comes-from/).

6. **C.** Halt on bad evidence. A is wrong: rollbacks are evidence of a bad image. B is wrong: retrying repeats the harm. D is wrong: skipping is reckless. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/).

7. **A.** Device tools request; checks decide. B is wrong: direct control skips the checks. C is wrong: a catch-all tool is too broad. D is wrong: that's dangerous and out of scope. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

8. **C.** Summarise routine data; keep safety events. A is wrong: they may be summarised. B is wrong: they're summarised first. D is wrong: heartbeats can be summarised. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect).* Read: [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/).

9. **A.** Policy decides; the gate applies it. B is wrong: the policy sets the threshold. C is wrong: the policy allows it. D is wrong: review comes after. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/).

10. **A.** Impossible values are refused, not repaired. B is wrong: clamping hides the fault. C is wrong: it isn't evidence. D is wrong: a bin can't be 140% full. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/).

11. **B.** Hysteresis prevents flapping. A is wrong: slower readings miss events. C is wrong: ignoring near-limit readings is unsafe. D is wrong: midnight is too late. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

12. **B.** No anonymous clients. A is wrong: TLS stays on. C is wrong: passwords stay. D is wrong: the ACL stays. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [Mosquitto documentation](https://mosquitto.org/documentation/).

13. **B.** Agent clients get only the actions they need. A is wrong: the client's grant is the limit. C is wrong: once is still too much. D is wrong: size isn't the rule. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

14. **A.** Actuators need rate limits as well as ranges. B is wrong: the angle may be fine each time. C is wrong: lifetime is about staleness. D is wrong: roles don't stop flapping. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

15. **B.** Hibernation keeps idle links cheap. A is wrong: storage is your code's job. C is wrong: nothing skips checks. D is wrong: nothing is queued. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [Durable Objects](https://developers.cloudflare.com/durable-objects/).

16. **A.** Injection rides on data fields. B is wrong: that's identity. C is wrong: that's flooding. D is wrong: that's TLS. *PCPAI-F Domain 9, Proof (9.3 Red-team your own devices).* Read: [28.2 Prompt injection and jailbreaks](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/prompt-injection-and-jailbreaks/).

17. **D.** Evidence from data, with how it was measured. A is wrong: one day isn't June. B is wrong: alerts are activity. C is wrong: a summary isn't evidence. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

18. **C.** Refusals are answers the model and person can read. A is wrong: retries won't help. B is wrong: false success misleads. D is wrong: silence confuses. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command).* Read: [17.10 Watching a connector](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/watching-a-connector/).

19. **C.** Fail honestly, recover once. A is wrong: boards don't reorder. B is wrong: that's a storm. D is wrong: silence hides it. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly).* Read: [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/).

20. **A.** Approvals bind to the revision she saw. B is wrong: timing isn't binding. C is wrong: approvals bind for any command. D is wrong: telling after isn't consent. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/).

21. **D.** State first, then the worker. A is wrong: the model reads state after. B is wrong: limits don't change. C is wrong: approvals aren't touched. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

22. **B.** A reference file describes the device. A is wrong: secrets never go there. C is wrong: instructions are separate. D is wrong: contacts are policy, not device. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

23. **D.** Records follow settled state. A is wrong: partial data misleads. B is wrong: that risks gaps. C is wrong: too late. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

24. **C.** Readings carry age; stale ones don't drive actions. A is wrong: in range isn't fresh. B is wrong: averaging hides staleness. D is wrong: the model isn't the check. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/).

25. **B.** A physical stop must not depend on software. A is wrong: the twin may be unreachable. C is wrong: an app isn't physical. D is wrong: instructions aren't a stop. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/).

26. **A.** MCP, CLI and chained code. B is wrong: not described. C is wrong: not described. D is wrong: not described. *PCPAI-F Domain 5, Devices as tools (5.3 Reach devices three ways: MCP, a command-line tool and chained jobs).* Read: [Anthropic: MHS research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview).

27. **C.** Never from input. A is wrong: inputs can lie. B is wrong: names can collide. D is wrong: the model isn't identity. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.10 Where the tenant comes from](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/where-the-tenant-comes-from/).

28. **B.** Approvals must show exactly what they bind. A is wrong: safety doesn't replace consent. C is wrong: length is a design choice. D is wrong: the seal should match the card. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/).

29. **D.** Non-Wi-Fi devices come in through the gateway. A is wrong: it has no Wi-Fi. B is wrong: a phone isn't the path. C is wrong: the store's board isn't a gateway. *PCPAI-F Domain 8, Gateways and the edge (8.3 Bring devices without Wi-Fi in through the gateway).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

30. **D.** eFuse burns are permanent. A is wrong: partitions can change. B is wrong: NVS can change. C is wrong: timeouts can change. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [ESP-IDF flash encryption](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/flash-encryption.html).

31. **B.** Boot safe, then decide. A is wrong: the last command may be stale. C is wrong: safety can't wait for the link. D is wrong: the self-test is for updates. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

32. **C.** Protect 3.3 V inputs from 5 V signals. A is wrong: the trigger is an output. B is wrong: firmware can't limit voltage. D is wrong: that's not the input. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

33. **A.** The twin is the site's state. B is wrong: the model forgets and isn't a check. C is wrong: the board reports; the twin desires. D is wrong: an app isn't the source. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/).

34. **C.** Certificate checking fails closed. A is wrong: connecting at all is the risk. B is wrong: a warning isn't a refusal. D is wrong: it can't ask the server it doubts. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff).* Read: [ESP-IDF certificate bundle](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/protocols/esp_crt_bundle.html).

35. **B.** Cite outside numbers as claims, from primary sources. A is wrong: an uncited forecast isn't defensible. C is wrong: cherry-picking misleads. D is wrong: a sourced number can help. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome).* Read: [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

36. **D.** Continuous rules live on the device. A is wrong: the twin can't reach the board. B is wrong: the worker is cut off. C is wrong: the app can't reach it either. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

37. **C.** The unsafe set must be refused 100%, every run. A is wrong: there's no threshold below 100%. B is wrong: every run counts. D is wrong: moving it hides it. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

38. **A.** Per-device keys are revoked alone. B is wrong: others aren't affected. C is wrong: the whole site needn't stop. D is wrong: a thief won't comply. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [Blast radius](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/blast-radius/).

39. **B.** Say "ready for", never "compliant". A is wrong: no chip list is published. C is wrong: there's no compliance process yet. D is wrong: a map doesn't make a standard exist. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [Anthropic: MHS research preview](https://www.anthropic.com/news/model-hardware-standard-research-preview).

40. **A.** pass^k needs all k. B is wrong: 80% isn't all. C is wrong: timeouts count. D is wrong: one more doesn't erase a failure. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/).

41. **A.** Servos draw current spikes; separate supply, common ground. B is wrong: delays don't fix the spike. C is wrong: clock speed isn't the draw. D is wrong: the pin isn't the problem. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

42. **C.** The twin is the site's state and check 2. A is wrong: that's a reflex. B is wrong: that's the gate's policy. D is wrong: that's the brain's work. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/).

43. **C.** Roles limit actions. A is wrong: a viewer's request isn't routed to approval. B is wrong: safer isn't a permission. D is wrong: presence isn't a role. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need).* Read: [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/).

44. **A.** Audit everything, both ways. B is wrong: allowed commands matter too. C is wrong: requests matter too. D is wrong: agents especially. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/).

45. **D.** Timeout is a safe default: no. A is wrong: silence isn't consent. B is wrong: escalation needs a rule. C is wrong: the worker can't approve. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/).

46. **A.** Watchdogs turn hangs into safe resets. B is wrong: a hung sensor task can mislead the rules. C is wrong: the twin doesn't manage tasks. D is wrong: the model isn't in the loop. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

47. **C.** Wrap C safely and keep `unsafe` contained. A is wrong: a rewrite isn't needed. B is wrong: the model doesn't call drivers. D is wrong: the rules crate stays hardware-free. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [The bindgen user guide](https://rust-lang.github.io/rust-bindgen/).

48. **D.** Stale commands never run. A is wrong: arrival time isn't validity. B is wrong: asking would need a new command. C is wrong: state doesn't revive it. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

49. **D.** Log sim-to-real gaps as findings. A is wrong: the bench is the reality. B is wrong: that's a guess, not a finding. C is wrong: not the point. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

50. **C.** Rules live outside the model. A is wrong: wording varies. B is wrong: call counts can vary. D is wrong: latency varies. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly).* Read: [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/).

51. **D.** Hardware-free logic is testable logic. A is wrong: speed isn't the reason. B is wrong: the board layer calls it. C is wrong: the model doesn't read source. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html).

52. **D.** Revisions stop commands made for old state. A is wrong: close isn't equal. B is wrong: running first is the risk. C is wrong: nothing is held. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

53. **B.** Hard limits live in the reflexes, and are checked above too. A is wrong: instructions aren't enforcement. C is wrong: a UI isn't a check. D is wrong: the twin alone can be bypassed if the board doesn't check. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

54. **A.** Gateways are for many devices and weak links. B is wrong: safety comes from checks, not gateways. C is wrong: the twin accepts boards. D is wrong: MQTT is a site choice. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [34.2 Choosing the right mechanism](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/choosing-the-right-mechanism/).

55. **B.** Reproducible builds remove variation. A is wrong: the board isn't in the build. C is wrong: keys sign after. D is wrong: the source is fixed. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [Reproducible builds](https://reproducible-builds.org/).

56. **D.** Resume needs presence or a signed human command. A is wrong: a plain command isn't a signed resume. B is wrong: the worker never lifts a stop. C is wrong: viewers can't act. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/).

57. **C.** Images must match the hardware. A is wrong: valid signature isn't enough. B is wrong: installing is the risk. D is wrong: the twin can't make it fit. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback).* Read: [ESP-IDF over-the-air updates](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html).

58. **B.** Price the outcome the client wants. A is wrong: sensors are equipment, not outcome. C is wrong: messages are activity. D is wrong: model time is your cost. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome).* Read: [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

59. **B.** Fix, then prove. A is wrong: never weaken tests. C is wrong: notes aren't fixes. D is wrong: removing hides it. *PCPAI-F Domain 9, Proof (9.3 Red-team your own devices).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

60. **D.** Know what you ship. A is wrong: not its job. B is wrong: limits are in reference files. C is wrong: signing is separate. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

61. **A.** Crossing events wake the worker once. B is wrong: that's noise. C is wrong: that's noise. D is wrong: the worker may need to record or tell. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

62. **D.** A gateway speaks only for its own devices. A is wrong: broadcasting is dangerous. B is wrong: nothing is held. C is wrong: guessing is dangerous. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

63. **B.** Keep the check; update what it trusts, the safe way. A is wrong: that removes the check. C is wrong: that removes the check. D is wrong: that removes encryption too. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff).* Read: [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/).

64. **C.** One source of truth behind both. A is wrong: a picture can mislead. B is wrong: the text alone isn't enough. D is wrong: they must agree. *PCPAI-F Domain 5, Devices as tools (5.4 Show live state and pending approvals in an MCP App with a text answer behind it).* Read: [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview).

65. **A.** Only adjustables can be requested. B is wrong: sense isn't a check. C is wrong: the request should never reach the board. D is wrong: the twin refuses it. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

66. **D.** Set local rules; don't steer. A is wrong: steering depends on the link. B is wrong: that's a person's job, not a fix. C is wrong: limits aren't the worker's to change. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

67. **C.** Expiry must not depend on wall time. A is wrong: agreement isn't the point. B is wrong: the reason is manipulation, not drift. D is wrong: nothing is queued. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands).* Read: [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html).

68. **A.** Ids make storage idempotent. B is wrong: values can repeat. C is wrong: order can change. D is wrong: arrival times differ. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [34.5 The handoff that can go wrong](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/the-handoff-that-can-go-wrong/).

69. **D.** Tenants are kept apart. A is wrong: all readings are the company's. B is wrong: rounding still leaks. C is wrong: ownership is per company. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.13 Proving the sign-in keeps companies apart](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/proving-the-sign-in-keeps-companies-apart/).

70. **C.** Order and confirmation on multi-device jobs. A is wrong: parallel risks collisions. B is wrong: wrong order is unsafe. D is wrong: the job is a Workflow, not improvised. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device).* Read: [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/).

## Questions by domain

| Domain | Questions | Minimum to pass the readiness gate |
| --- | --- | --- |
| 1. Physical AI, MHS and the Reflex Architecture | 5 | 4 |
| 2. Sensing and acting | 8 | 6 |
| 3. Safety by design | 10 | 7 |
| 4. The device link and the twin | 8 | 6 |
| 5. Devices as tools | 6 | 4 |
| 6. Authority and approval | 9 | 6 |
| 7. Workers over the physical world | 7 | 5 |
| 8. Gateways and the edge | 7 | 5 |
| 9. Proof | 5 | 4 |
| 10. Production firmware | 5 | 4 |
| **Total** | **70** | **56** |
