# What each check looks for

All checks are in `scripts/check.py`, Python standard library only, no AI.

## Files and run evidence

| Steps | Required in the step folder |
| --- | --- |
| 1 to 29, except the capstones | `run.md` (how to run it on your track) and `serial.log` (the board's or laptop board's own log of the run) |
| 4 to 29 | `evals/reference-day.md` (the reference day replayed) |
| 11 to 29 | `tests/unsafe/report.md` (the unsafe-command set, refused 100%) |
| 20 to 29 | `evals/report.md` (the evals, pass^k) and `VERIFICATION.md` (the four levels of verification) |
| 21 and 25 | `CAPSTONE.md` |
| 30 to 32 | `work/` |

## NOTES.md

- a row in the Decisions table marked **Me** (the step's design call is yours);
- a defence video link at steps 4, 12, 17, 21, 25 and 29;
- a Reflection of at least three lines (what I learned, what was hard and how I got past it, what I will learn next on my own);
- the hours the step took.

## Git

- Never committed: `node_modules/`, `target/`, `.wrangler/`, `.cloudflare/`, `.embuild/`, `.dev.vars`, `.env`, `wifi.env`, `.pem` files, release and secure-boot keys.
- The design call before the code: the first commit touching `NOTES.md` must come before the first commit touching `cloud/`, `firmware/`, `gateway/` or `sim/`.

## Secrets and device keys

API keys and tokens (Anthropic, OpenAI, Cloudflare, GitHub, Stripe), private key blocks, connection strings with a password, Wi-Fi passwords and broker passwords written into code or config. Values are never printed.

## The rails the code can read

| From step | Check |
| --- | --- |
| 1 | No certificate check turned off (`CERT_NONE`, `skip_cert_common_name_check: true`, `rejectUnauthorized: false`, `danger_accept_invalid_certs`, `NODE_TLS_REJECT_UNAUTHORIZED=0`) outside `tests/redteam/` |
| 1 | The rules crate (`firmware/rules/`) imports no hardware crate (`esp_idf_*`, `esp_hal`, `embassy_*`, `std::net`) |
| 4 | The firmware has a stop latch |
| 6 | SQL migrations force row-level security |
| 10 | No company, site or user ID in a cloud tool's input schema |
| 11 | `tests/unsafe/` exists |
| 18 | No MHS name outside the adapter module |
| 23 | The Mosquitto config refuses anonymous clients and has no topic rule on `#` |

A hit can be a false alarm (an ID in an output schema, a test that plants a bad certificate on purpose). The learner decides; the reviewer quotes the line.

## Tests (`--run`)

`cargo test` in `firmware/rules/`, `npm test` in `cloud/` and `gateway/`. Each is reported as passed, failed, not installed or not run.
