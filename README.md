# guardrail-md

**Your agent has instructions. It has no boundaries.**

Every repo now ships an `AGENTS.md` telling the agent how to code. Almost
none ship the file that says what the agent must never do, what needs a
human yes first, and who owns the damage. That file is `GUARDRAIL.md`.
This repo is a collection of eight copy-paste versions, one per stack,
plus a checker that scores yours out of 100.

## Use it in 60 seconds

```bash
git clone https://github.com/mashalhadi-dev/guardrail-md
cp guardrail-md/templates/general/GUARDRAIL.md your-repo/GUARDRAIL.md
python3 guardrail-md/scripts/check_guardrail.py your-repo/GUARDRAIL.md
# score: 100/100
```

Then replace the bracketed owner, delete lines that do not fit, and point
your agent at the file. No install, no API key, plain Markdown you own.

## The templates

| Template | For |
|---|---|
| [general](templates/general/GUARDRAIL.md) | Any repo, any agent |
| [nextjs-supabase](templates/nextjs-supabase/GUARDRAIL.md) | Next.js + Supabase app |
| [python-agent](templates/python-agent/GUARDRAIL.md) | Python agent with tools |
| [mcp-server](templates/mcp-server/GUARDRAIL.md) | MCP server |
| [payments](templates/payments/GUARDRAIL.md) | Payments and billing |
| [email-outreach](templates/email-outreach/GUARDRAIL.md) | Email and outreach |
| [data-pipeline](templates/data-pipeline/GUARDRAIL.md) | Data pipeline |
| [solo-founder](templates/solo-founder/GUARDRAIL.md) | Solo founder, many hats |

Every template has the same eight sections: Owner, Allowed without
asking, Ask first, Never, Secrets and data, Evidence, Stop / kill switch,
Revocation. Same skeleton, stack-specific lines — so a team can read any
repo's boundaries in the same place.

## Score the file you already have

```bash
python3 scripts/check_guardrail.py examples/weak-guardrail.md
```

```text
MISS owner          0/15
MISS allowed        0/10
MISS ask_first      0/20
MISS never          0/20
ok   secrets       15/15
MISS evidence       0/10
MISS kill_switch    0/5
MISS revocation     0/5
score: 15/100
missing boundaries: owner, allowed, ask_first, never, evidence, kill_switch, revocation
```

"Be careful, ask if unsure" scores 15. That is most boundary files today.
The checker is keyword-based and says so: a high score means the sections
exist, not that the rules inside them are wise. Exit code is 0 at 70+,
so it drops into CI as a gate.

## Why this exists

Instructions make an agent faster. Boundaries make it safe to leave
running. The failures that cost people money are rarely coding errors;
they are an agent deleting, sending, spending, or signing a name nobody
approved. Those are boundary failures, and they belong in a file the
whole team can review in a pull request.

## Contributing

Add a stack folder under `templates/` with the same eight sections, run
the tests, open a PR. One stack per PR. Lines must be rules a reviewer
can check, not vibes.

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT
