# Be the architect, not Claude's orchestrator

If the bootcamp makes the decisions and Claude builds them, you end up orchestrating Claude: pasting prompts, approving plans and checking tests. The steps give you prompts for the building, but never for your decisions. Orchestrating is useful, but it isn't what a client pays an FDE or a founder for. Be the **architect**: you decide the shape of the system and the choices inside it, and Claude builds what you decided.

This matters even more when the worker moves things. Which actions need a person, how long a command lives, what the device does when the network is gone: these are judgements, and a plant manager will ask you to defend them.

## Rails, defaults and design calls

| Kind | Who decides | What you do | Examples |
| --- | --- | --- | --- |
| **Rail** | Fixed by the bootcamp, because getting it wrong hurts a client | Keep it, and be able to explain why it is there | The device enforces its own limits; the stop is latched and no agent can undo it; every command passes the gate and is audited; rules that must run continuously run on the device; low voltage only; identity from credentials, never from words; commands expire; certificates are checked; one door; one adapter for MHS |
| **Default** | Suggested by the bootcamp, so you have somewhere to start | Keep it or change it. If you change it, write why, and the step's tests must still pass | One Durable Object per site; Neon for records; thresholds from the reference day; the folder layout; Mosquitto on the gateway |
| **Design call** | **You** | Think it through yourself first, let Claude challenge you, decide, and defend it | The **Your design call** part of each step's brief |

The rails are listed in `AGENTS.md` under **The rails of this bootcamp** and **Multi-tenancy**, and explained in [Safety rules](safety-rules.md).

## Your architecture, from step 1

In step 1 you write `ARCHITECTURE.md` yourself: the brain, the spine and the reflexes, which part may call which, and the boundary rules in plain words (for example, only the twin sends to a board; nothing outside the adapter names MHS), written so a script can check them. Claude checks it against the rails but doesn't rewrite it, and follows it from then on. Every design call that changes the shape updates it, and `scripts/check-architecture.sh` fails any change that crosses a boundary. When coding agents write most of the code, nobody reads every line: the architecture you own is the control.

## How to make a design call

1. **Think first, without Claude.** Write the question in the Decisions table of the step's `NOTES.md`, at least two ways to answer it, the one you choose and why. Then commit it in GitHub Desktop (`step-NN: design call`) before you ask Claude anything about it.
2. **Let Claude challenge you, not answer for you.** Your prompt asks Claude ([the challenge brief](#let-claude-challenge-you)) for the options you missed, what each costs, how your choice could fail, and the one question most likely to change your mind. Claude is told (in `AGENTS.md`) never to make the call for you.
3. **Decide.** Keep your choice or change it. If you change it, add a new dated row saying what changed and why; don't rewrite the first one.
4. **Defend it.** The grader reads the Decisions table, and at each milestone you explain one design call in your project defence.

## Let Claude challenge you

Every step's brief says what to make the challenge sharp on; the rest is the same each time. Your challenge prompt should ask Claude to:

- read your design call in `NOTES.md` (and `ARCHITECTURE.md` if the call changes the shape), and **not** give you its own answer;
- check every claim you made about a crate, a board, a protocol or the book against its current docs, and say which are wrong or unverified;
- name the sound options you missed, what each costs, and how your choice could fail for Sunrise Bakery and Ledger Desk (or your venture);
- answer the step's sharp question (the brief names it);
- ask you the one question most likely to change your mind, and stop;
- once you have decided, record your final choice in the Decisions table marked **Me**, and build that choice.

One way to write it, which you should adapt to the step:

```text
Read my design call in NOTES.md. Don't give me your answer or rewrite my options. Check each claim I made against the current docs and tell me which are wrong or unverified. Then tell me which sound options I missed, what each costs, how my choice could fail for Sunrise Bakery and Ledger Desk, and [the step's sharp question]. End with the one question most likely to change my mind, and wait. When I have decided, record my choice in the Decisions table marked "Me".
```

Claude is told in `AGENTS.md` never to make the call for you, so if you ask it to choose, it will refuse and give you a smaller question instead.

## The Decisions table

```markdown
## Decisions

| Decision | Options I considered | Who decided | Why | What would change it |
| --- | --- | --- | --- | --- |
| How long a vent command lives (design call) | 10 s; 30 s; 2 min | Me | 30 s covers a slow approval round trip on the bakery's Wi-Fi but is far shorter than the 10-minute drop on the reference day, so nothing runs late | If the twin's measured round trip on the bench is over 10 s |
| One Durable Object per site | One per board; one per site | Default I kept | The site's devices share one stop latch and one revision | If one site had hundreds of boards |
| The stop is latched on the board | (none) | Rail | A stop the network or an agent can undo isn't a stop | Never |
```

For **Who decided**, write one of: **Me**, **Rail**, **Default I kept**, or **Claude's suggestion I accepted**. Be honest. The step's design call must say **Me**, with options you actually weighed.

## How it is graded

- The rubric in [SUBMITTING.md](../SUBMITTING.md#9-how-each-step-is-graded) gives a point in every step for **Own decisions**, and a committed design call is one of the three gates.
- Each [project defence](../SUBMITTING.md#10-defend-your-project) includes one decision you made yourself.

This is the same habit as [taking charge of your own learning](take-charge-of-your-own-learning.md): if you can't explain why it is built this way, you haven't learned it yet.

---

[Back to the README](../README.md) · [Safety rules](safety-rules.md) · [The Panaversity AI Method](panaversity-ai-method.md)
