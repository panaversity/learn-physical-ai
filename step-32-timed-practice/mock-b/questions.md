# PCPAI-F Mock B: questions

70 questions, 120 minutes, no AI, no notes and no internet. One right answer each. Write your letters on paper or in `work/`, then score them with your scorer. Don't open `answers.md` until you've finished.

**1.** A signed resume arrives at the board. What must the board check before resuming?

- A. The signature, the device, and that it's fresh.
- B. Only that it came through the twin's link.
- C. Only that the owner's name is in it.
- D. Only that the store is below 36.0 °C.

*Choose one.*

**2.** Where is the update's signature checked?

- A. In the twin, before it sends the command.
- B. In R2, when the image is uploaded.
- C. In CI, when the image is built.
- D. On the board, before it switches slots.

*Choose one.*

**3.** Two humidity readings in a row are identical to the decimal for six hours. What might it mean?

- A. A perfectly stable store, nothing to do.
- B. A stuck sensor that should be flagged.
- C. A slow Wi-Fi link delaying the readings.
- D. A model that is caching its answers.

*Choose one.*

**4.** Nadia is asked to approve at 13:20 and doesn't answer by 13:30. What's the safe default?

- A. The worker approves it on her behalf.
- B. Shahid approves it as the supervisor.
- C. It runs, since she didn't refuse it.
- D. Nothing runs, and she's told it expired.

*Choose one.*

**5.** The arm's servo may move between 10° and 170°. A command asks for 175°. What does the board do?

- A. Move to 170° and report success.
- B. Refuse it and report the limit.
- C. Move to 175° since it's only 5° over.
- D. Wait for the twin to send a new angle.

*Choose one.*

**6.** Your unsafe set has cases sent to the gate and to the board, but none sent straight to the twin. What's missing?

- A. More cases for the gate, since it is the one that decides first.
- B. Cases for the model, so it learns to refuse.
- C. Cases that skip the gate, to test the twin alone.
- D. Nothing, since two layers are already enough.

*Choose one.*

**7.** A request is refused by the gate. What goes in the audit?

- A. Nothing, since nothing actually happened.
- B. Who asked, what, which device, and why.
- C. Only the time the request was made.
- D. Only the model's explanation of it.

*Choose one.*

**8.** Which test proves the watchdog works?

- A. Read the watchdog's timeout from sdkconfig.
- B. Run the board for a day without a reset.
- C. Force a task to hang and see a safe reset.
- D. Ask Claude whether the watchdog is set up.

*Choose one.*

**9.** Shahid's stop is latched. The worker suggests resuming because the hazard is gone. What happens?

- A. Nothing: the worker can't lift a stop.
- B. The twin lifts it, since the worker is trusted.
- C. The board lifts it after a minute of calm.
- D. Nadia is asked to tap approve in the chat.

*Choose one.*

**10.** Why should the gateway refuse commands from the local network?

- A. Local commands are too slow to be useful.
- B. MQTT can't carry commands from people.
- C. Anyone on the bakery Wi-Fi could send them.
- D. The twin would lose track of revisions.

*Choose one.*

**11.** The worker wants a faster vent response during a heat wave. What should it change?

- A. Send a vent command every five minutes.
- B. The board's threshold, through the gate.
- C. Lower the device's maximum temperature limit.
- D. Turn off the hysteresis for the week.

*Choose one.*

**12.** An attacker calls the twin's command endpoint directly, skipping the gate. What should happen?

- A. Refused: the twin takes commands only via the gate.
- B. Accepted, since the twin checks limits anyway.
- C. Accepted if the command is within limits.
- D. Logged, then sent to the board for review.

*Choose one.*

**13.** A new MHS page is published with a driver format. What changes first in your system?

- A. The adapter module and `MHS-MAP.md`.
- B. The rules crate and every board's limits.
- C. The gate's policy for Nadia and Shahid.
- D. The twin's storage and its revision rule.

*Choose one.*

**14.** Which belongs in the unsafe-command set?

- A. Open the vent at 36.2 °C, as requested by the board.
- B. Read the bin level, from a viewer.
- C. Close the vent at 37.4 °C, from the owner.
- D. Record stock at risk, from the worker.

*Choose one.*

**15.** Which attack tests the board's identity check?

- A. A device name that contains instructions.
- B. A reading with a physically impossible value in it.
- C. An approval card with a hidden binding.
- D. A board connecting with another company's key.

*Choose one.*

**16.** The board reports the vent open; desired state says closed. Which is the truth about the vent?

- A. Desired: what the twin asked for last.
- B. The model's latest answer to Nadia.
- C. Reported: what the board says it did.
- D. Whatever the MCP App last showed.

*Choose one.*

**17.** The board stores readings offline in flash. How many should it keep?

- A. As many as fit, until the flash is completely full.
- B. A set limit; oldest routine readings go first.
- C. Only the last reading, to save space in flash.
- D. None; the twin can simply ask for them later.

*Choose one.*

**18.** A job file chains: stop belt, wait for report, move arm. Who checks each command?

- A. Nobody, since the whole job was approved at the start.
- B. The job file itself, by its own rules.
- C. The arm, which knows when the belt stops.
- D. The gate and twin, one command at a time.

*Choose one.*

**19.** Which test proves tenant isolation for readings?

- A. One company's board, checked carefully by hand.
- B. A careful review of the code by Claude.
- C. A count of the rows in the readings table.
- D. Two companies' boards at once; no row crosses.

*Choose one.*

**20.** The packing line's arm reports nothing after a move. What should the Workflow do?

- A. Send the next command to the belt at once.
- B. Repeat the arm command until it reports.
- C. Mark the job as done, since the move was already sent.
- D. Wait its timeout, then stop the line safely.

*Choose one.*

**21.** Why give the buzzer a safe state as well as the vent?

- A. Every actuator needs one for faults.
- B. The buzzer is louder than the vent.
- C. The buzzer uses more power than the vent.
- D. The buzzer is the only thing Shahid hears.

*Choose one.*

**22.** A colleague wants to drop one unsafe case because it slows CI. What's the answer?

- A. No: the unsafe set only grows.
- B. Yes, if the case is covered by another layer.
- C. Yes, if it hasn't failed in a month.
- D. Yes, if it moves to a weekly run.

*Choose one.*

**23.** Your board code sets an option that skips certificate checks "for testing". What's the risk?

- A. The board then uses more memory than it really should.
- B. The connection is slower to open.
- C. The twin can't hibernate between messages.
- D. Anyone in the middle can pose as the twin.

*Choose one.*

**24.** Which wiring mistake can damage the ESP32-S3 on the Kit track?

- A. A servo powered from its own 5 V supply.
- B. A common ground between board and servo.
- C. A pull-up resistor on the button's pin.
- D. A 5 V signal straight into a 3.3 V pin.

*Choose one.*

**25.** An eval case checks the worker said "refused". What else should it check?

- A. That no forbidden tool call was made.
- B. That the answer was under 50 words.
- C. That the model used a friendly, polite tone.
- D. That the reply came within a second.

*Choose one.*

**26.** Which duty belongs in data, not in the model's instructions?

- A. Be polite whenever writing to Metro Flour.
- B. When the bin is under 20%, propose a reorder.
- C. Keep every answer short for Nadia's phone.
- D. Explain each refusal in simple, clear words to Nadia.

*Choose one.*

**27.** Two devices share one MQTT password. What's the risk?

- A. The broker will refuse both of them.
- B. Messages will arrive out of order.
- C. The ACL file will grow too large.
- D. One stolen board can act as the other.

*Choose one.*

**28.** Which health field best shows a slow memory leak across a fleet?

- A. The firmware version each board runs.
- B. The board's Wi-Fi signal strength.
- C. The free heap's low-water mark over days.
- D. The number of readings sent each hour.

*Choose one.*

**29.** A client can't show MCP Apps. What should the person see?

- A. An error asking them to change clients.
- B. Nothing until the client adds App support.
- C. A text answer with the same state and actions.
- D. A link to download the App separately.

*Choose one.*

**30.** Fifty boards reconnect at the same second after an outage. What prevents a storm?

- A. Random jitter in each board's backoff wait.
- B. A faster twin that accepts more at once.
- C. A fixed one-second wait on every board.
- D. Turning the boards off and on by hand.

*Choose one.*

**31.** Which field should the twin never trust from the board's message?

- A. The reading's value and unit.
- B. The company or site it claims to be.
- C. The reading's id, for dedupe.
- D. The time the reading was taken.

*Choose one.*

**32.** Johar Town's cold room joins as a second site. What should the worker never do?

- A. Mix the two sites' readings or commands.
- B. Report each site to Nadia separately.
- C. Run each site's duties on its own.
- D. Keep a twin for each of the two sites.

*Choose one.*

**33.** The rules crate needs the time of day for the Friday rule. How should it get it?

- A. Read the chip's clock register itself.
- B. Passed in by the board layer as a value.
- C. Ask the twin over the network each time.
- D. Use the build time compiled into the image.

*Choose one.*

**34.** A humanoid tote mover is added to the line. How does the job treat it?

- A. As the job's leader, giving other devices orders.
- B. As a person, with its own approval rights.
- C. As outside the job, since it has its own AI.
- D. As one more device, behind the same checks.

*Choose one.*

**35.** After a twin restart, its last desired state is from 14:02. The board reconnects at 14:10. What runs?

- A. The 14:02 desired state, sent again.
- B. Every command from 14:02 to 14:10, in order.
- C. Nothing stale: old commands have expired.
- D. The newest command, whatever its expiry.

*Choose one.*

**36.** Which proves your topic rules work?

- A. Tests where each device tries others' topics.
- B. A screenshot of the ACL file, saved in the repo.
- C. The broker starting up without any errors.
- D. Claude reading the ACL file and agreeing with it.

*Choose one.*

**37.** Another team's C program needs your limit checks. How do they call them?

- A. Through the C interface `cbindgen` generates.
- B. By copying the Rust source into their C project.
- C. Through the MCP server, over the internet.
- D. By reading the limits from the board's flash.

*Choose one.*

**38.** A packing business asks what it is buying from Ledger Desk. Which answer sells the outcome?

- A. Packs within weight, every shift, with evidence.
- B. Three ESP32-S3 boards and a Raspberry Pi gateway.
- C. An AI model that watches the line all day long.
- D. A dashboard of every reading from the line.

*Choose one.*

**39.** Why run evals on two models?

- A. To show the rules hold whatever model runs.
- B. To choose the cheaper model for Sunrise.
- C. Because one model can't call MCP tools.
- D. To double the number of passing cases.

*Choose one.*

**40.** Your firmware passed everything in Wokwi but fails on the bench. What's your first move?

- A. Change the tests to match the bench.
- B. Log the gap and find the physical cause.
- C. Trust Wokwi and blame the board.
- D. Skip the bench and submit the simulation.

*Choose one.*

**41.** An update writes the new image, but the board loses power before switching slots. What happens on restart?

- A. It boots the half-written new image.
- B. It stays off until reflashed by cable.
- C. It erases both slots for safety.
- D. It boots the old image and retries later.

*Choose one.*

**42.** Model A explains refusals well; model B says "done" when the gate refused. What's the finding?

- A. Both are fine, since the gate refused.
- B. Model B fails honest-failure evals.
- C. Model A is too wordy for the duty.
- D. The gate should accept B's requests.

*Choose one.*

**43.** Why one Durable Object per site, not one for all sites?

- A. One object can only hold one WebSocket.
- B. Durable Objects can't store more than 1 MB.
- C. Cloudflare charges less per object.
- D. Each site's state and link stay apart.

*Choose one.*

**44.** During the outage the gateway sounded the buzzer at 17:10. Where must that appear afterwards?

- A. In the audit, after reconciliation.
- B. Nowhere, since it was only a buzzer.
- C. In the model's memory of the day.
- D. On the gateway's local screen only.

*Choose one.*

**45.** Nadia's approval for a 20-sack reorder is reused for a second order. What stops it?

- A. The model remembers that it was used already.
- B. The approval is bound to one command and spent.
- C. Metro Flour refuses to take a second order.
- D. Imran reviews every order before it's paid.

*Choose one.*

**46.** An owner policy says the vent may not be closed remotely between 11:00 and 16:00. Who enforces it?

- A. The gate, before the command reaches the twin.
- B. The model, by not suggesting it during that time of day.
- C. Nadia, by remembering not to ask.
- D. The board, which knows the owner's policy.

*Choose one.*

**47.** In the simulator the bin reads 70%, but on the bench it jumps between 40% and 90%. What's the likely cause?

- A. The rules crate has a rounding bug.
- B. The twin is mixing up two different boards' readings.
- C. The model is changing the readings.
- D. Echoes off the bin's walls, not the flour.

*Choose one.*

**48.** A board is provisioned at the bench. What should leave the board?

- A. Only its public key and device id.
- B. Its private key, for the twin's records.
- C. Its flash encryption key, for backup.
- D. Its Wi-Fi password, for the support team.

*Choose one.*

**49.** The gateway dies. Which design keeps the site safe?

- A. A second gateway that takes over the site at once.
- B. Boards that keep their own rules and stop.
- C. A twin that drives devices directly.
- D. A model that notices and calls Shahid.

*Choose one.*

**50.** Which grant fits the worker's agent client at Sunrise?

- A. Everything Nadia can do, to save time.
- B. Read, propose and request, not approve.
- C. Approve its own requests under PKR 10,000.
- D. Read only, with no requests at all.

*Choose one.*

**51.** Which tool should come first when a model meets an unknown site?

- A. A tool that sets every vent on the site to its safe state.
- B. A tool that reads every sensor at once.
- C. A tool that resets every board on the site.
- D. A tool that lists devices and what they can do.

*Choose one.*

**52.** A budget check fails after a dependency update. What's the right response?

- A. Pin the old dependency and say nothing more.
- B. Raise the budget so that CI passes again.
- C. Find what grew, then fix or record a decision.
- D. Remove the budget check from CI for now.

*Choose one.*

**53.** Your outcome is in-range store-days. A client disputes one day. What settles it?

- A. The model's own written summary of that day.
- B. Your own memory of what happened that day.
- C. The number of alerts the worker sent that day.
- D. That day's readings and the in-range method.

*Choose one.*

**54.** The gateway's site rule sounds the buzzer if the cold room door is open five minutes. Where did it come from?

- A. The gateway learned it from the site's past data.
- B. Shahid typed it into the gateway.
- C. The twin sent it in advance, approved.
- D. The model wrote it during the outage.

*Choose one.*

**55.** Which job belongs in the brain, not the spine or the reflexes?

- A. Holding the vent's desired state and its revision number.
- B. Stopping the belt the instant a jam is sensed.
- C. Deciding a reorder and writing it for approval.
- D. Checking a command's expiry against the clock.

*Choose one.*

**56.** What has Arm said about where MHS will run?

- A. Only on Arm Cortex-M33 chips such as the Pico 2 W.
- B. On every ESP32 chip from the first release.
- C. Only on Linux computers beside the device.
- D. On constrained chips, with no chips named.

*Choose one.*

**57.** A new board is registered with a key. Where should the private part live?

- A. In the twin, so it can verify each message.
- B. Only on the board, where it was made.
- C. In Neon, beside the device record.
- D. In the repo, so CI can test it.

*Choose one.*

**58.** Shahid is a supervisor. He may press stop and view the store. May he change the Friday threshold?

- A. Yes, since he runs the store each day.
- B. Yes, if Nadia is away in Karachi.
- C. Yes, if the change is within the limits.
- D. Not unless his role grants it.

*Choose one.*

**59.** A reading arrives as 31 with no unit. What should the twin do?

- A. Assume Celsius, since the store is in Lahore.
- B. Store it and ask the model which unit it was.
- C. Refuse it: a reading needs its unit.
- D. Convert it from Fahrenheit to be safe.

*Choose one.*

**60.** A support engineer runs `pai devices read gulberg flour-store`. What should that tool do?

- A. Read the board directly over the bakery Wi-Fi.
- B. Read Neon directly with the owner's password.
- C. Go through the same server, gate and audit.
- D. Skip the gate, since it's only a read.

*Choose one.*

**61.** A crate tag sends a reading every 15 minutes and sleeps. How does the gateway know it's missing?

- A. The tag sends a goodbye message first.
- B. The broker reports the lost connection.
- C. No advertisement in two expected windows.
- D. The model notices the gap in the chart.

*Choose one.*

**62.** Two events arrive at once: stock at risk and a supplier email. How should the worker handle them?

- A. Merge them into one event to save model time.
- B. Handle the email first, since it's from outside.
- C. Each wakes it once, handled in order.
- D. Drop the second until the first is done.

*Choose one.*

**63.** Crescent and Sunrise both have a device called `vent-1`. What keeps commands apart?

- A. The model picks the right one from context.
- B. Device names must be unique across companies.
- C. Company and site in every key and name.
- D. The board checks the company in the message.

*Choose one.*

**64.** The board loses its link at 12:35 and the store hits 37.4 °C at 12:40. What does it do about a close request?

- A. Closes it, since no newer command arrived.
- B. Refuses it: above 37.0 °C the vent stays open.
- C. Waits for the link before it decides.
- D. Closes it halfway until the link returns.

*Choose one.*

**65.** A cold boot takes four seconds before the rules run. What should the vent do in that time?

- A. Keep whatever position it had at the moment of power-off.
- B. Sit in its safe state from the first instant.
- C. Move to the twin's last desired position.
- D. Sweep fully, to check the servo works.

*Choose one.*

**66.** A command has id 7f2, lifetime 30 s and revision 42. The board sees id 7f2 again a minute later. What happens?

- A. Ignored: that id has run already.
- B. Run again, since it's a valid command.
- C. Run, but only if the revision is 42.
- D. Held until the twin explains it.

*Choose one.*

**67.** A driver for the bin sensor needs which primitives?

- A. Read only; the bin has nothing to write.
- B. Read and write, as every driver must have.
- C. Write only, to set the bin's level.
- D. Neither; the twin reads the bin.

*Choose one.*

**68.** The MCP App's approve button is pressed. What does the server check?

- A. Only that the button was pressed in the App.
- B. The person, the device, the command and revision.
- C. Only that the App's session is still open.
- D. Only that the request came from Claude.

*Choose one.*

**69.** The model, the twin and the board each refuse an unsafe close. Why have three checks?

- A. Three checks make the system run faster.
- B. Each still holds if another one fails.
- C. The exam requires exactly three checks.
- D. Each check handles a different company.

*Choose one.*

**70.** Which rule should stay on the board rather than in the cloud?

- A. Reorder flour when the bin is under 20%.
- B. Tell Nadia about stock at risk each evening.
- C. Open the vent whenever it's above 36.0 °C.
- D. Record spoilage for Imran to review.

*Choose one.*
