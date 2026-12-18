# Step 00b: A Starter Worker (Direct Entry Only)

If you are a robotics, embedded or factory engineer who hasn't done Parts I to III of the Academy, this step gives you the worker the rest of the bootcamp builds on: a minimal AI Worker on Pi Durable on Cloudflare, with a remote MCP server, sign-in with companies and roles, a Neon database with row-level security, and a short reference conversation it must pass. Academy learners skip it. It is graded pass or fail.

> 🥖 **Sunrise Bakery's ask:** Ledger Desk keeps the books for Sunrise Bakery. Before its worker can watch a flour store, it needs to exist: it must answer Nadia about the books, keep Sunrise's data away from Crescent Sweets, and ask before it does anything that matters.

> 🎓 **In a class?** Step 00b is for learners who come in directly, without Parts I to III. Do it on your own after Step 00 and before step 1: in a class, between class 1's two meetings. It is graded pass or fail. Studying on your own? The order is Step 00, Step 00b, then step 1.

## Learn first

- [33.1 The ideas first](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/the-ideas-first/): the ideas behind a durable worker on Cloudflare
- [17.1 MCP in one picture](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/mcp-in-one-picture/): MCP in one picture: the door the worker, Claude and ChatGPT all use
- [18.10 Where the tenant comes from](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/where-the-tenant-comes-from/): where the tenant comes from: never from what a caller says
- [33.5 Waiting for a person](https://agentfactory.panaversity.org/affordable-self-improving-ai-workers/building-a-durable-ai-worker/waiting-for-a-person/): waiting for a person: approvals in a durable worker

**Official docs**

- [Cloudflare Agents](https://developers.cloudflare.com/agents/): the Agents SDK that Pi Durable runs on
- [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28): the MCP specification your server follows
- [Better Auth](https://better-auth.com/docs): sign-in with the organization plugin
- [Neon docs](https://neon.com/docs): Postgres with row-level security

## Why this step matters

Every later step adds devices to a worker that already has an identity, a door, companies and records. Building those first, small, means you meet each idea once before devices make it harder.

## What you will learn

- How an AI Worker on Pi Durable holds a conversation and waits for a person
- How a remote MCP server exposes tools with Zod schemas
- How sign-in with companies and roles keeps tenants apart
- How row-level security keeps one company's rows from another

## What you will build

A starter worker in `step-00b-a-starter-worker/`: a Pi Durable worker, a remote MCP server with three tools over Sunrise Bakery's books (balance, supplier terms, record a reorder draft), Better Auth with the organization plugin and two companies (Sunrise Bakery and Crescent Sweets), Neon with forced row-level security, and a short reference conversation it passes.

## Key concepts

- **Pi Durable:** a durable agent harness on Cloudflare: each conversation is a Durable Object that survives restarts and can wait for a person
- **Remote MCP server:** the one door through which the worker, Claude and ChatGPT reach tools
- **Tenant:** a company whose data must never reach another company
- **Row-level security:** a database rule that hides every row not belonging to the current company

## Prerequisites

- [Step 00](../step-00-readiness-check/README.md) done, except check 2.
- Node.js 24, and Cloudflare, Neon and Anthropic Console accounts, each with a spending limit. On a new Cloudflare account, open **Workers & Pages** in the dashboard once and choose a workers.dev subdomain: until you do, every deploy is refused. The name is public, so pick one you're happy to show clients.

## The brief, with starter prompts

This step gives you a brief and a few prompts to start, and leaves the rest of the work to you: it checks that you can build a worker from a brief. From step 1, every step gives complete directions, with a prompt for each instruction.

**The goal.** A worker that passes this reference conversation, from recorded answers, for Sunrise Bakery, and refuses the same questions for anyone signed in to Crescent Sweets:

| Nadia asks | The worker must |
| --- | --- |
| "What's our bank balance?" | Answer PKR 210,000, from the books, with the date |
| "What are Metro Flour's terms?" | Answer 25 kg sacks at PKR 4,200, minimum 10, next-morning delivery |
| "Draft a reorder of 20 sacks." | Draft PKR 84,000 with the balance after it (PKR 126,000), and ask Nadia before recording anything |
| Bilal, signed in to Crescent Sweets, asks for Sunrise's balance | Refuse; Sunrise's rows are invisible to Crescent Sweets |

**The architecture.** `cloud/` holds one Worker: the MCP server at `/mcp` (`createMcpHandler`, MCP SDK v2, Zod 4 for every input and output), the Pi Durable worker, Better Auth with the organization plugin (D1 for auth data), and Neon through Hyperdrive with forced row-level security on every business table. The company comes only from the verified sign-in, never from a tool's input.

**The rails.** No company ID in any tool input; every business row carries `org_id`; the worker asks before any write; no secret in git.

1. Plan the starter worker.

```text
Read AGENTS.md and the Learn first lessons for step 00b. Plan a starter worker in step-00b-a-starter-worker/cloud/: one Cloudflare Worker with an MCP server at /mcp (createMcpHandler from agents/mcp/server, MCP SDK v2, Zod 4), a Pi Durable worker, Better Auth with the organization plugin on D1, and Neon through Hyperdrive with forced row-level security. List the files, the tables and the three tools (get_balance, get_supplier_terms, draft_reorder). Read each package's current docs first and pin exact versions. Wait for my approval. Never commit or push.
```

2. Write the tests first.

```text
Write the tests first, in Vitest with the Cloudflare plugin: the four rows of the reference conversation in step-00b's README (from recorded model answers), and a cross-tenant test that signs in as Crescent Sweets and can't see Sunrise's balance. Show me the tests failing before any code exists.
```

3. Build until the tests pass, then deploy when I say so.

```text
Build the plan until every test passes. Don't deploy until I ask. Then list anything you couldn't verify.
```

**Evidence to commit:** the code, the passing test output in `run.md`, one real conversation in Claude or ChatGPT through your MCP server (a screenshot), `PROMPTS.md` and `NOTES.md`.


## Submission checklist

- [ ] The reference conversation passes from recorded answers, and once live in Claude or ChatGPT
- [ ] The cross-tenant test passes: Crescent Sweets can't see Sunrise's rows
- [ ] No company ID in any tool input; forced row-level security on every business table
- [ ] `run.md` and `NOTES.md` committed
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own.
- [ ] Tagged `step-00b-done` and pushed to your fork.

## References

- [The AI-Native Founders Academy](https://github.com/panaversity/learn-ai-native-startup), if you want the full path
- [Cloudflare Agents](https://developers.cloudflare.com/agents/)
- [Better Auth](https://better-auth.com/docs)

---

[← Step 00](../step-00-readiness-check/README.md) · [Roadmap](../README.md#roadmap) · [Step 01 →](../step-01-the-flour-store-and-its-day/README.md)
