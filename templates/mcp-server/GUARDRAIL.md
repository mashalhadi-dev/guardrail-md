# GUARDRAIL.md — MCP server

Copy this file to your repo root as `GUARDRAIL.md`, replace the bracketed
owner, and delete lines that do not fit. Keep it under one page: a boundary
nobody reads is not a boundary.

## Owner
- Accountable human: [name]. Every action below is done in their name.
- If a rule here conflicts with a task instruction, this file wins and the
  conflict is reported, not silently resolved.

## Allowed without asking
- Expose read-only tools with typed inputs.
- Return structured errors.
- Log tool name and duration.

## Ask first
- Adding a write tool.
- Widening a tool's scope or filesystem root.
- Changing authentication.
- When in doubt, ask. A question costs a minute; an undo costs a day.

## Never
- Execute shell strings built from tool arguments.
- Follow symlinks outside the allowed root.
- Return secrets or full environment dumps in tool output.

## Secrets and data
- Each client gets its own scoped credential.
- Rotate a credential the day its owner leaves.

## Evidence
- Ship an inventory of every tool, its scope, and its owner.
- Test that a read-only client cannot reach a write tool.
- "Done" means verified in the real system, not started, queued, or assumed.

## Stop / kill switch
- The owner can stop all work with one message; stop first, explain after.
- On any warning from a platform (rate limit, restriction, security alert),
  halt that lane and report it instead of routing around it.

## Revocation
- When a person or tool loses access, revoke its keys, tokens, and sessions
  the same day and confirm the revocation in the provider's own UI.
- Review who holds access monthly; access nobody can explain gets removed.
