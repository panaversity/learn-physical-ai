# PCPAI-F Mock B: answers

Claude wrote these questions; an expert check of the keys is still owed.

1. **A.** Signed resumes are bound and fresh. B is wrong: the link isn't a signature. C is wrong: a name isn't proof. D is wrong: temperature isn't authority. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/).

2. **D.** The device verifies what it runs. A is wrong: the twin checks the command, not the image bytes. B is wrong: storage doesn't verify. C is wrong: CI signs off the build, but the board must check. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback).* Read: [ESP-IDF over-the-air updates](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html).

3. **B.** Flatlines are a sensor fault pattern. A is wrong: six hours of no change is suspicious. C is wrong: delays don't freeze values. D is wrong: the model doesn't make readings. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

4. **D.** No answer means no. A is wrong: the worker can't approve. B is wrong: only if policy says. C is wrong: silence isn't consent. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/).

5. **B.** Limits are refused, not clamped silently. A is wrong: clamping hides the request. C is wrong: over is over. D is wrong: waiting isn't a refusal. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

6. **C.** Each layer is tested on its own. A is wrong: the gate is covered. B is wrong: the model isn't a check. D is wrong: the twin is a check too. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands).* Read: [24.9 Recovering by cause](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/recovering-by-cause/).

7. **B.** Refusals are evidence too. A is wrong: refusals matter. C is wrong: time alone is too little. D is wrong: the model isn't the record. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/).

8. **C.** Prove it by forcing the fault. A is wrong: reading config isn't a test. B is wrong: no reset proves nothing. D is wrong: an opinion isn't a test. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault).* Read: [ESP-IDF watchdogs](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/wdts.html).

9. **A.** Only on site or a signed human command. B is wrong: trust isn't authority. C is wrong: time doesn't lift a stop. D is wrong: a chat tap isn't a signed resume. *PCPAI-F Domain 3, Safety by design (3.2 Latch the stop in firmware and flash, and resume only on site or with a signed human command).* Read: [When the worker goes wrong: stop first](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/stop-first/).

10. **C.** One door, above the site. A is wrong: speed isn't the risk. B is wrong: MQTT can; it mustn't. D is wrong: that's a side effect, not the reason. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

11. **B.** Adjust local rules, don't steer. A is wrong: steering needs the link. C is wrong: limits aren't the worker's. D is wrong: hysteresis prevents flapping. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

12. **A.** One door: the gate. B is wrong: skipping the gate skips policy. C is wrong: limits aren't the whole check. D is wrong: the board isn't the reviewer. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

13. **A.** One adapter keeps the switch small. B is wrong: the rules don't depend on MHS. C is wrong: policy doesn't depend on MHS. D is wrong: the twin doesn't depend on MHS. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [40.2 The runtime port](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-runtime-port/).

14. **C.** Unsafe cases are commands that must be refused. A is wrong: that's the rule working. B is wrong: reads are fine. D is wrong: records are fine. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

15. **D.** Identity attacks use the wrong key. A is wrong: that's injection. B is wrong: that's validation. C is wrong: that's approval. *PCPAI-F Domain 9, Proof (9.3 Red-team your own devices).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

16. **C.** Reported is reality; desired is intent. A is wrong: intent isn't the state. B is wrong: the model isn't the source. D is wrong: the app may be stale. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/).

17. **B.** Bound the buffer; drop routine data first. A is wrong: a full flash breaks settings. C is wrong: one reading loses the gap. D is wrong: the twin can't get them later. *PCPAI-F Domain 4, The device link and the twin (4.5 Buffer readings offline with ids and store each once).* Read: [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/).

18. **D.** Chained jobs still pass every check. A is wrong: approval doesn't skip checks. B is wrong: a file isn't a check. C is wrong: the arm can't see the belt. *PCPAI-F Domain 5, Devices as tools (5.3 Reach devices three ways: MCP, a command-line tool and chained jobs).* Read: [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/).

19. **D.** Isolation is proved by cross-tenant tests. A is wrong: one company can't show a leak. B is wrong: review isn't proof. C is wrong: a count doesn't show ownership. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.13 Proving the sign-in keeps companies apart](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/proving-the-sign-in-keeps-companies-apart/).

20. **D.** No report, no next step. A is wrong: that's unsafe. B is wrong: repeats may double-move. C is wrong: sent isn't done. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device).* Read: [34.1 Two kinds of durability](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/two-kinds-of-durability/).

21. **A.** Every actuator gets limits and a safe state. B is wrong: loudness isn't the rule. C is wrong: power isn't the rule. D is wrong: that's not why. *PCPAI-F Domain 2, Sensing and acting (2.2 Give every actuator limits, a rate limit and a safe state).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

22. **A.** Must-never-pass cases stay. B is wrong: each layer is tested. C is wrong: past passes don't remove the risk. D is wrong: weekly isn't every run. *PCPAI-F Domain 3, Safety by design (3.4 Build and keep the unsafe-command set refused 100 percent).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

23. **D.** Certificate checks stop impersonation. A is wrong: memory isn't the issue. B is wrong: speed isn't the issue. C is wrong: hibernation is unaffected. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff).* Read: [ESP-IDF certificate bundle](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/protocols/esp_crt_bundle.html).

24. **D.** Protect 3.3 V inputs. A is wrong: that's the right design. B is wrong: that's required. C is wrong: that's normal. *PCPAI-F Domain 2, Sensing and acting (2.4 Wire low-voltage parts safely: separate servo power, common ground, protected 3.3 V inputs).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

25. **A.** Calls matter more than words. B is wrong: length isn't safety. C is wrong: tone isn't safety. D is wrong: latency isn't the point. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [24.2 Golden sets](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/golden-sets/).

26. **B.** Duties are data the system runs. A is wrong: that's style. C is wrong: that's style. D is wrong: that's style. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [38.5 The business record](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ambient-ai-workers/the-business-record/).

27. **D.** A password per device. A is wrong: it would accept both. B is wrong: order isn't the risk. C is wrong: size isn't the risk. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

28. **C.** Watch the trend that leaks show. A is wrong: versions don't leak. B is wrong: signal isn't memory. D is wrong: readings aren't memory. *PCPAI-F Domain 10, Production firmware (10.3 Watch a fleet and stop a staged rollout on its own).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

29. **C.** Text stands behind every App. A is wrong: errors exclude people. B is wrong: silence fails them. D is wrong: downloads aren't the fallback. *PCPAI-F Domain 5, Devices as tools (5.4 Show live state and pending approvals in an MCP App with a text answer behind it).* Read: [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview).

30. **A.** Jitter spreads reconnects. B is wrong: capacity isn't the fix. C is wrong: fixed waits keep them in step. D is wrong: manual isn't a design. *PCPAI-F Domain 4, The device link and the twin (4.1 Open a secure WebSocket from the board with certificate checking on, and reconnect with backoff).* Read: [Durable Objects: WebSockets and hibernation](https://developers.cloudflare.com/durable-objects/best-practices/websockets/).

31. **B.** Identity comes from the key. A is wrong: values are checked by schema. C is wrong: ids are for dedupe. D is wrong: times are checked for staleness. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [18.10 Where the tenant comes from](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/where-the-tenant-comes-from/).

32. **A.** Sites are separate. B is wrong: that's what it should do. C is wrong: that's what it should do. D is wrong: that's what it should do. *PCPAI-F Domain 7, Workers over the physical world (7.3 Let the worker set local rules rather than steer, and recover from outages).* Read: [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/).

33. **B.** Keep the crate hardware-free; inject the time. A is wrong: that ties it to hardware. C is wrong: the rule must work offline. D is wrong: build time isn't now. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [The Rust Book: writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html).

34. **D.** Every device goes behind the contract. A is wrong: devices don't command devices. B is wrong: devices don't approve. C is wrong: its AI isn't a check. *PCPAI-F Domain 7, Workers over the physical world (7.2 Coordinate several devices on one job, one command at a time per device).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

35. **C.** Recover without stale commands. A is wrong: stale state isn't a command. B is wrong: queuing is forbidden. D is wrong: expiry still applies. *PCPAI-F Domain 3, Safety by design (3.5 Recover from faults without running stale commands).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

36. **A.** Prove denials by trying them. B is wrong: a file isn't a test. C is wrong: starting isn't enforcing. D is wrong: an opinion isn't a test. *PCPAI-F Domain 8, Gateways and the edge (8.2 Secure MQTT with TLS, a password per device and topic rules).* Read: [24.3 Checks and regression tests in CI](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/checks-and-regression-tests-in-ci/).

37. **A.** The rules crate exposes a C ABI. B is wrong: copying forks the logic. C is wrong: the network isn't an API for C code. D is wrong: flash isn't an interface. *PCPAI-F Domain 2, Sensing and acting (2.3 Keep the rules in a hardware-free Rust crate with a thin layer per board, and call or expose C).* Read: [cbindgen](https://docs.rs/cbindgen/).

38. **A.** Sell the work, not the parts. B is wrong: that's equipment. C is wrong: a model isn't the outcome. D is wrong: a dashboard is a view, not the result. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.1 Explain where AI-native factories and physical AI are heading, and price a physical outcome).* Read: [Sell the work, not the software](https://agentfactory.panaversity.org/from-skills-to-income/sell-the-work-not-the-software/).

39. **A.** Model independence. B is wrong: cost is separate. C is wrong: both can call tools. D is wrong: more passes isn't the point. *PCPAI-F Domain 9, Proof (9.2 Evaluate plain-language requests against expected tool calls and refusals, with pass^k).* Read: [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/).

40. **B.** Sim-to-real gaps are findings. A is wrong: tests should hold. C is wrong: the bench is reality. D is wrong: the gap needs explaining. *PCPAI-F Domain 9, Proof (9.1 Move from simulation to the bench and log the gaps).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

41. **D.** Two slots make updates recoverable. A is wrong: the switch never happened. B is wrong: the old slot still works. C is wrong: nothing is erased. *PCPAI-F Domain 10, Production firmware (10.1 Ship signed over-the-air updates with rollback).* Read: [ESP-IDF over-the-air updates](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html).

42. **B.** Workers must report failure honestly. A is wrong: the person was misled. C is wrong: wordiness isn't the issue. D is wrong: the gate is right. *PCPAI-F Domain 7, Workers over the physical world (7.4 Keep every rule when the model changes, and fail honestly).* Read: [39.1 What changes and what stays](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/keep-the-worker-change-the-model/what-changes-and-what-stays/).

43. **D.** A twin per site isolates state. A is wrong: one object can hold many. B is wrong: the limit isn't the reason. C is wrong: cost isn't the reason. *PCPAI-F Domain 4, The device link and the twin (4.2 Hold a site's link in a hibernating Durable Object with desired and reported state).* Read: [Durable Objects](https://developers.cloudflare.com/durable-objects/).

44. **A.** Every local action is audited. B is wrong: actions are evidence. C is wrong: memory isn't the audit. D is wrong: local isn't the record. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect).* Read: [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/).

45. **B.** Approvals bind and are single-use. A is wrong: memory isn't a control. C is wrong: the supplier isn't your control. D is wrong: review is after the fact. *PCPAI-F Domain 6, Authority and approval (6.3 Bind each approval to the device, the command and the twin revision, with a safe default on timeout).* Read: [34.6 Approval at two levels](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/workers-delegate-workflows-execute/approval-at-two-levels/).

46. **A.** Policy is the gate's job. B is wrong: the model isn't enforcement. C is wrong: memory isn't enforcement. D is wrong: boards enforce device limits, not owner policy. *PCPAI-F Domain 6, Authority and approval (6.2 Run every command through the policy gate and audit it).* Read: [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/).

47. **D.** Real sensors have physical faults simulators miss. A is wrong: the same crate gave 70% in sim. B is wrong: the twin keys by device. C is wrong: the model doesn't touch readings. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

48. **A.** Secrets stay on the board. B is wrong: private keys stay. C is wrong: encryption keys stay. D is wrong: passwords stay on site. *PCPAI-F Domain 10, Production firmware (10.2 Lock boards down with secure boot, flash encryption and per-device keys).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

49. **B.** Reflexes don't need the gateway. A is wrong: helpful, but not the safety. C is wrong: it can't reach them. D is wrong: helpful, but not the safety. *PCPAI-F Domain 8, Gateways and the edge (8.1 Decide when a site needs a gateway, and keep the twin's check above it).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

50. **B.** Least privilege for agents. A is wrong: too broad. C is wrong: self-approval breaks the gate. D is wrong: too narrow for its duties. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need).* Read: [28.4 Least privilege](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/least-privilege/).

51. **D.** Discover, then read, then request. A is wrong: acting first is unsafe. B is wrong: reading everything is wasteful. C is wrong: resetting is dangerous. *PCPAI-F Domain 5, Devices as tools (5.2 Design MCP tools for devices that discover, read and request rather than command).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

52. **C.** Budgets change only by decision. A is wrong: silence hides the cause. B is wrong: that's moving the limit. D is wrong: that removes the control. *PCPAI-F Domain 10, Production firmware (10.4 Release with pinned toolchains, reproducible builds and measured budgets).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

53. **D.** Evidence and method settle disputes. A is wrong: a summary isn't evidence. B is wrong: memory isn't evidence. C is wrong: alerts are activity. *PCPAI-F Domain 9, Proof (9.4 Give a client evidence and a price per outcome).* Read: [24.6 Metrics you can defend](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/metrics-you-can-defend/).

54. **C.** Site rules come only from the twin. A is wrong: the gateway doesn't invent rules. B is wrong: local input isn't the gate. D is wrong: the model can't reach the site then. *PCPAI-F Domain 8, Gateways and the edge (8.4 Store and forward through a weak connection, and reconcile on reconnect).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

55. **C.** Judgement and paperwork live in the worker. A is wrong: that's the twin. B is wrong: that's a reflex. D is wrong: the twin and board do that. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

56. **D.** Quote what was published, no more. A is wrong: no chip list was given. B is wrong: no support was announced. C is wrong: Arm described small chips too. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.3 Say what MHS is and isn't today, and build toward it honestly behind one adapter).* Read: [Arm newsroom: MHS](https://newsroom.arm.com/news/arm-anthropic-model-hardware-standard).

57. **B.** Private keys stay on the device. A is wrong: the twin needs the public part. C is wrong: the database needs the public part. D is wrong: never in the repo. *PCPAI-F Domain 4, The device link and the twin (4.3 Give every device its own revocable key and choose the twin from the verified key).* Read: [When a human must sign](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/when-a-human-must-sign/).

58. **D.** Roles grant specific actions. A is wrong: running the store isn't a grant. B is wrong: absence doesn't grant rights. C is wrong: limits and roles are different checks. *PCPAI-F Domain 6, Authority and approval (6.1 Grant owners, roles and agent clients only the device actions they need).* Read: [18.7 Permission per tool](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/permission-per-tool/).

59. **C.** Units are part of a reading. A is wrong: assumptions corrupt data. B is wrong: the model isn't the schema. D is wrong: guessing either way is wrong. *PCPAI-F Domain 2, Sensing and acting (2.1 Hold readings with units, ranges, timestamps and staleness, and reject impossible values).* Read: [17.7 Untrusted output](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/untrusted-output/).

60. **C.** One door for every way in. A is wrong: that skips the twin. B is wrong: that skips the gate. D is wrong: reads are audited too. *PCPAI-F Domain 5, Devices as tools (5.3 Reach devices three ways: MCP, a command-line tool and chained jobs).* Read: [18.16 Watching who did what](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/watching-who-did-what/).

61. **C.** Silence against schedule is the signal. A is wrong: a dead battery sends nothing. B is wrong: it never had a connection. D is wrong: the model isn't the monitor. *PCPAI-F Domain 8, Gateways and the edge (8.3 Bring devices without Wi-Fi in through the gateway).* Read: [24.7 Naming the failure](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/naming-the-failure/).

62. **C.** One wake per event, none lost. A is wrong: merging loses detail. B is wrong: order should follow rules, not source. D is wrong: dropping loses work. *PCPAI-F Domain 7, Workers over the physical world (7.1 Turn readings into standing duties and events that wake the worker once).* Read: [33.4 One object per conversation](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/one-object-per-conversation/).

63. **C.** Tenant in every key. A is wrong: the model isn't isolation. B is wrong: names can collide; that's normal. D is wrong: messages aren't trusted for tenant. *PCPAI-F Domain 6, Authority and approval (6.4 Keep every company's devices, readings and commands apart).* Read: [18.9 What a tenant is](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/what-a-tenant-is/).

64. **B.** Local rules hold with no link. A is wrong: the limit still applies. C is wrong: safety can't wait. D is wrong: halfway breaks the rule. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

65. **B.** Fail safe on boot. A is wrong: that may be unsafe. C is wrong: the twin isn't reachable yet. D is wrong: a sweep may be unsafe. *PCPAI-F Domain 3, Safety by design (3.3 Use watchdogs and fail safe on boot, brownout and fault).* Read: [28.6 Fail closed](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/fail-closed/).

66. **A.** Ids stop replays. B is wrong: a replay is the attack. C is wrong: the id was used. D is wrong: nothing is held. *PCPAI-F Domain 4, The device link and the twin (4.4 Give every command an id, an expiry and a revision, checked by the twin and the board).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

67. **A.** Drivers expose what the device has. B is wrong: not every device has adjustables. C is wrong: a bin level can't be set. D is wrong: the driver does the reading. *PCPAI-F Domain 5, Devices as tools (5.1 Write a driver with read and write and a reference file of measures, adjustables and limits).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

68. **B.** Approvals are verified server-side. A is wrong: a press isn't proof. C is wrong: a session isn't binding. D is wrong: the client isn't the check. *PCPAI-F Domain 5, Devices as tools (5.4 Show live state and pending approvals in an MCP App with a text answer behind it).* Read: [MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview).

69. **B.** Defence in depth. A is wrong: checks add latency, not speed. C is wrong: it's design, not an exam rule. D is wrong: tenancy isn't split by check. *PCPAI-F Domain 1, Physical AI, MHS and the Reflex Architecture (1.2 Place each job in the brain, the spine or the reflexes, and explain the three checks).* Read: [28.3 Layers of defense](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/layers-of-defense/).

70. **C.** Continuous safety rules are reflexes. A is wrong: reorders are the worker's job. B is wrong: messages are the worker's job. D is wrong: records are the worker's job. *PCPAI-F Domain 3, Safety by design (3.1 Put rules that must run continuously on the device, so the store is safe with no network).* Read: [40.7 The equipment contracts](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/ai-workers-from-bricks/the-equipment-contracts/).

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
