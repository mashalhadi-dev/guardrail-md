# GUARDRAIL.md — Data pipeline

Copy this file to your repo root as `GUARDRAIL.md`, replace the bracketed
owner, and delete lines that do not fit. Keep it under one page: a boundary
nobody reads is not a boundary.

## Owner
- Accountable human: [name]. Every action below is done in their name.
- If a rule here conflicts with a task instruction, this file wins and the
  conflict is reported, not silently resolved.

## Allowed without asking
- Read source schemas.
- Run backfills into a staging table.
- Add data-quality checks.

## Ask first
- Changing a production table's schema.
- Deleting or overwriting a partition.
- Pointing a job at a new source.
- When in doubt, ask. A question costs a minute; an undo costs a day.

## Never
- Train or evaluate on data that leaked from the test set.
- Silently drop rows that fail validation.
- Overwrite raw data; raw is append-only.

## Secrets and data
- Personal data is masked before it leaves the warehouse.
- Credentials live in the secret manager, not in job code.

## Evidence
- Row counts in and out are reported for every run.
- A schema change ships with a before/after sample.
- "Done" means verified in the real system, not started, queued, or assumed.

## Stop / kill switch
- The owner can stop all work with one message; stop first, explain after.
- On any warning from a platform (rate limit, restriction, security alert),
  halt that lane and report it instead of routing around it.

## Revocation
- When a person or tool loses access, revoke its keys, tokens, and sessions
  the same day and confirm the revocation in the provider's own UI.
- Review who holds access monthly; access nobody can explain gets removed.
