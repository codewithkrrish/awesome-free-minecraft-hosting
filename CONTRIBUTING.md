# Contributing

Thanks for helping keep this list honest. Free hosting tiers change fast,
and a list that goes stale is worse than no list — so corrections are the
most welcome contribution of all.

## Adding a host

A new entry needs all three of these, or it doesn't go in:

1. **A free tier that actually exists** — no card required, no trial clock,
   no "free" that turns into a bill. If the free option is really a
   time-limited demo, it belongs in the "Free demos" section, not with the
   free hosts.
2. **A link to the provider's own plan or pricing page** showing the free
   tier. A blog post or a forum thread is not a source.
3. **The catch, written next to the limits.** Every free tier pays for itself
   somehow — a queue, a sleep timer, a renewal click, ads, a player cap.
   Say what it is, plainly.

Add the host to the comparison table, add a section in the same order, and
add every link you used to `links.json` (the tests fail if a README link
isn't in there).

## Fixing a number or a dead link

Open a PR with the corrected figure and the provider page it came from.
If a host changed its free tier, say so in the PR description — "FalixNodes
cut new free servers from 2.5 GB to 1 GB in October 2026" is more useful
than a silent edit.

## What doesn't belong here

- Paid-only hosts, even good ones. They go in "Dead ends" at most.
- Affiliate or referral links. Link the provider's plain homepage.
- "Free" VPS trials that bill after 30 days, or crypto-earning schemes.
- Anything that breaks Mojang's EULA or a host's terms.

## Checks

Before opening a PR, run these from the repo root:

```bash
python -m pytest tests/ -q
python scripts/check_links.py
```

The link checker runs weekly on GitHub Actions too, and it will fail the
build on any dead link — so if a site blocks automated requests (403), the
script reports it as guarded rather than dead, and that's fine.
