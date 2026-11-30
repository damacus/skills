---
name: start
description: >-
  Use for migrations, ambiguous work with consequential decisions, or work
  that requires costly implementation or verification.
---

# Start

## Establish the current behaviour

- Read the latest recorded decisions and inspect the relevant entry points,
  tests, or operating procedure. Confirm which behaviour must survive.
- Identify existing work and live jobs before touching shared resources. For
  migrations, use `migrate` to establish the scope and acceptance evidence.

## Resolve decisions before expensive work

- Ask the owner only about unresolved choices that could change the outcome
  or cause substantial rework. Explain the evidence, your recommendation,
  and the practical trade-off. Use `grilling` if several decisions interact.
- Continue independent work while awaiting answers. Use the existing decision
  record to capture the agreed outcome, compatibility changes, and the
  evidence that will prove delivery. Use the latest decision in tests and review.

## Verify the candidate

- Choose focused checks that answer the open question, then run the required
  acceptance checks against the exact candidate. Refresh the integration base
  before costly final checks. Repeat affected checks if the candidate changes.
- Diagnose setup failures separately from application failures. If two
  evidence-based fixes fail, inspect actual runtime behaviour or persisted
  state before trying another fix.
- Keep exact job handles. Check the existing job after a polling timeout before
  deciding whether to restart it.

Read [the MedTracker retrospective](references/retro-findings.md) when a
similar failure recurs or the work needs deeper preparation.
