# Link check — 2026-12-10

Checked with `python scripts/check_links.py` on 10 December 2026, before the
first publish. **19 ok, 6 guarded, 0 dead out of 25 links.**

## Guarded (site is up, it just won't talk to a script)

All six were verified alive by hand on the same day, through an independent
fetch that returned the live page:

- `aternos.org` — connection reset by the server for automated requests.
  Live homepage fetched 10 Dec 2026: "Minecraft servers. Free. Forever.",
  143,577,706 users, features list matches the README.
- `blog.freemcserver.net/faq/how-server-renewal-expiration-work/` — HTTP 525
  (Cloudflare). Page content fetched 10 Dec 2026 confirms the README: 4-hour
  renewal (6 with an ad), 30/60-minute inactivity timer, deletion after
  30 days without renewal.
- `falixnodes.net/free-minecraft-server-hosting` — HTTP 403.
- `guides.falixnodes.net/start/free-vs-premium` — connection reset. Page
  content fetched 10 Dec 2026 confirms the README exactly: new free game
  servers get 1 GB RAM, 75% of one core, 10 GB disk; servers created before
  2026-10-28 keep 3 GB; stops about 10 minutes after the last player leaves.
  Also confirmed SFTP and Google Drive backups on the free plan, now noted
  in the README.
- `minefort.com` and `minefort.com/pricing` — HTTP 403.

## Notes

- FreeMcServer's site showed a maintenance page on 26 November 2026 (per an
  independent comparison) and was back up when checked for this list.
- FalixNodes' free RAM changed in late October 2026 (2.5 GB shared in older
  docs, 1 GB for new servers now). Old articles still quote the old number;
  this list uses the provider's own current guide.
- Minehut's old 4-hour daily limit was removed in summer 2026; anything
  still quoting it is out of date.
