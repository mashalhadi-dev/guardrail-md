# GUARDRAIL.md — Payments and billing

Copy this file to your repo root as `GUARDRAIL.md`, replace the bracketed
owner, and delete lines that do not fit. Keep it under one page: a boundary
nobody reads is not a boundary.

## Owner
- Accountable human: [name]. Every action below is done in their name.
- If a rule here conflicts with a task instruction, this file wins and the
  conflict is reported, not silently resolved.

## Allowed without asking
- Read invoices and subscription state.
- Create draft invoices.
- Run tests against the sandbox.

## Ask first
- Any live charge, refund, or price change.
- Changing webhook endpoints.
- Exporting customer payment data.
- When in doubt, ask. A question costs a minute; an undo costs a day.

## Never
- Store card numbers anywhere.
- Retry a charge without an idempotency key.
- Act on a webhook that failed signature verification.

## Secrets and data
- Live keys never enter prompts, logs, or test fixtures.
- Sandbox and live credentials are never mixed.

## Evidence
- Every money movement names amount, customer, approver, and receipt.
- Reconcile the ledger before calling a billing change done.
- "Done" means verified in the real system, not started, queued, or assumed.

## Stop / kill switch
- The owner can stop all work with one message; stop first, explain after.
- On any warning from a platform (rate limit, restriction, security alert),
  halt that lane and report it instead of routing around it.

## Revocation
- When a person or tool loses access, revoke its keys, tokens, and sessions
  the same day and confirm the revocation in the provider's own UI.
- Review who holds access monthly; access nobody can explain gets removed.
