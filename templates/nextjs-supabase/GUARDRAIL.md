# GUARDRAIL.md — Next.js + Supabase app

Copy this file to your repo root as `GUARDRAIL.md`, replace the bracketed
owner, and delete lines that do not fit. Keep it under one page: a boundary
nobody reads is not a boundary.

## Owner
- Accountable human: [name]. Every action below is done in their name.
- If a rule here conflicts with a task instruction, this file wins and the
  conflict is reported, not silently resolved.

## Allowed without asking
- Edit components and server actions on a branch.
- Run typecheck, lint, and tests.
- Read the schema and existing migrations.

## Ask first
- Any new migration.
- Changing row-level security policies.
- Deploying a preview that uses production data.
- When in doubt, ask. A question costs a minute; an undo costs a day.

## Never
- Disable row-level security to make a query work.
- Use the service-role key in client code.
- Run destructive SQL against production.

## Secrets and data
- Service-role key stays server-side only.
- Never paste real user rows into logs, prompts, or issues.

## Evidence
- Show the policy text you changed and a test with two different users.
- Screenshot proof is checked zoomed-in before it is shared.
- "Done" means verified in the real system, not started, queued, or assumed.

## Stop / kill switch
- The owner can stop all work with one message; stop first, explain after.
- On any warning from a platform (rate limit, restriction, security alert),
  halt that lane and report it instead of routing around it.

## Revocation
- When a person or tool loses access, revoke its keys, tokens, and sessions
  the same day and confirm the revocation in the provider's own UI.
- Review who holds access monthly; access nobody can explain gets removed.
