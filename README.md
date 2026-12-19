# awesome-free-minecraft-hosting

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Link check](https://github.com/codewithkrrish/awesome-free-minecraft-hosting/actions/workflows/links.yml/badge.svg)](https://github.com/codewithkrrish/awesome-free-minecraft-hosting/actions/workflows/links.yml)
[![Last checked](https://img.shields.io/badge/last%20checked-2026--12--10-brightgreen)](docs/link-check-2026-12-10.md)

Every genuinely free way to host a Minecraft server — Java and Bedrock — with the
real limits written next to each one: RAM, storage, player slots, what happens
when nobody is playing, and the catch that pays for it.

I run my own friends' survival server (TheLiquidCraft, Paper 1.21) on a free
tier, and I got tired of answering the same question in DMs: "where can I host
a server for free?" Every list I found was either three years stale, stuffed
with paid hosts dressed up as free, or copied from another list without anyone
checking a single link. So I made the list I wanted to send people: every
number below was read on the provider's own pages (or, where the provider hides
it, in a comparison that cites those pages), and every link is re-checked
weekly by the script in `scripts/`.

The one thing to know before you pick: **no free host keeps your server online
24/7.** They all take something back — a start queue, a sleep timer, a renewal
click, or an ad. The right host is the one whose catch bothers you least.

## Pick in 30 seconds

| Host | Free RAM | Storage | Players | When nobody plays | Bedrock | The catch |
| --- | --- | --- | --- | --- | --- | --- |
| [PowerUpStack](#powerupstack) | 3 GB | 4 GB | Unlimited (10 recommended) | Shuts down a few minutes after the last player leaves | Yes | 4 GB storage; plugins from its workshop |
| [Aternos](#aternos) | Set per version (2,400 MB for Vanilla 1.20.1) | 4 GB | Unlimited | Stops after a countdown | Yes | Start queue at peak times; no custom jars, no FTP |
| [FreeMcServer](#freemcserver) | Up to 4 GB with ads (about 1.7 GB without) | 10 GB | Unlimited | Stops after 30 min (60 with an ad) | Yes, crossplay | Renew every 4 hours (6 with an ad), even while people play |
| [FalixNodes](#falixnodes) | 1 GB shared (new servers) | 10 GB NVMe | Unlimited | Stops about 10 min after the last player leaves | Yes | Only in listed countries; 1 GB is tight for modpacks |
| [Minehut](#minehut) | 1 GB | 10 GB | 10 | Sleeps, wakes when a player joins | Yes, crossplay | 5 servers per account, 1 online at a time |
| [Minefort](#minefort) | 1 GB | 10 GB | 10 | Sleeps, wakes when a player joins | Yes | Free servers can be locked after a few days of inactivity |
| [Kixa](#kixa) | 2 GB | 10 GB | 15 | Sleeps within 2 hours of the last player leaving | Yes, built in | Newer, smaller host; 2 servers per account, 1 running at a time |

Free tiers change. The numbers above are what the providers' own pages said on
**10 December 2026** — check the plan page on the day you move a world you care
about. If a number here is out of date, open a PR; the link checker runs weekly
but it can't read a pricing page for you.

## Contents

- [PowerUpStack](#powerupstack)
- [Aternos](#aternos)
- [FreeMcServer](#freemcserver)
- [FalixNodes](#falixnodes)
- [Minehut](#minehut)
- [Minefort](#minefort)
- [Kixa](#kixa)
- [Free demos, not free forever](#free-demos-not-free-forever)
- [Run it yourself, still free](#run-it-yourself-still-free)
- [When free stops being enough](#when-free-stops-being-enough)
- [How to pick](#how-to-pick)
- [Dead ends I checked](#dead-ends-i-checked)
- [How this list is checked](#how-this-list-is-checked)
- [Contributing](#contributing)

## PowerUpStack

[powerupstack.com](https://www.powerupstack.com/games/minecraft/plans/free-minecraft-server-hosting) — the
one I actually use. My server, TheLiquidCraft, runs on this free tier: Paper,
15 plugins, Bedrock players joining through Geyser, and it has been fine for a
small friends group.

- **Free tier:** 3 GB RAM, 2 CPU threads, 4 GB NVMe storage. No payment details
  to sign up, no third-party ads anywhere.
- **Players:** unlimited slots, 10 recommended.
- **Java and Bedrock**, plugins from its workshop or your own uploads.
- **Start-on-connect:** a player joining wakes the server; it shuts itself down
  a few minutes after the last player leaves.
- **Regions:** Europe, France, Germany, UK, North America, Central Canada,
  India, Singapore, Australia — the only free host I found with an India
  region, which is what my group plays on.
- **The catch:** 4 GB of storage is the tightest number here once a world grows
  and you keep backups. Free-plan availability and inactivity rules apply, so
  don't treat it as permanent storage for a world you never back up.

## Aternos

[aternos.org](https://aternos.org) — the oldest free host on this list (running
since 2013) and still the default answer for a reason. No paid tier exists at
all, so there is no upsell waiting behind the free plan.

- **Free tier:** RAM is assigned per software and version — Aternos's help
  center gives 2,400 MB for a Vanilla 1.20.1 server as the example. You don't
  choose it, and you can't raise it. Storage is 4 GB per server.
- **Players:** unlimited slots; in practice 5–10 people online at once is the
  comfortable ceiling.
- **Software:** Java and Bedrock, Paper, Purpur, Forge, NeoForge, Fabric,
  Quilt, and ready modpacks from CurseForge, Modrinth, ATLauncher and the FTB
  App. Plugins and mods come from its own library only — no custom jar
  uploads, no FTP.
- **Backups:** automatic backups to your own Google Drive, custom domains,
  shared access for friends, DDoS protection.
- **The catch:** the start queue. When Aternos is busy, starting a server
  means waiting in line (a few minutes off-peak, longer on weekend evenings),
  and the server stops a few minutes after the last player leaves. Servers
  that aren't started for about 3 months are deleted. There is a RAM boost
  through its Medal partnership (500 MB for 7 days per uploaded clip, up to 5
  boosts), but the Medal app is Windows-only. If you outgrow Aternos, the same
  team runs [exaroton](https://exaroton.com) as a separate pay-per-use host.

## FreeMcServer

[freemcserver.net](https://freemcserver.net) — the most RAM of any managed free
host here, and the most hands-on. If you don't mind clicking renew, nothing
else free gives you this much memory.

- **Free tier:** up to 4 GB RAM with ads (about 1.7 GB without), 10 GB NVMe
  storage, unlimited player slots, free locations in Canada, Germany and
  Finland.
- **Software:** Forge, Fabric, Paper, Purpur, Spigot, modpacks as server packs
  over FTP. You can upload your own plugin and mod files, and a custom `.jar`
  after account verification.
- **Extras:** full FTP access, a free MySQL database, a free
  `.enderman.cloud` subdomain, manual backups with Google Drive sync, public
  server pages anyone can start or renew from without logging in. No start
  queue.
- **The catch:** renewal. A free server runs for 4 hours (6 if you watch an
  ad) and then needs renewing, even while people are playing. With nobody
  online it stops after 30 minutes (60 with an ad). Inactive servers are
  deleted after 30 days. This is the host to pick if you play in sessions and
  someone in the group will actually click renew — and the wrong one if nobody
  wants that job.

## FalixNodes

[falixnodes.net/free-minecraft-server-hosting](https://falixnodes.net/free-minecraft-server-hosting) —
a fixed free plan with a real upgrade path on the same panel, which is the
thing Aternos can't offer.

- **Free tier (new servers):** 1 GB of shared RAM, 75% of one CPU core, 10 GB
  of NVMe storage, one free server per account. Servers created before
  28 October 2026 keep 3 GB — if you made one back then, don't delete it.
- **Players:** unlimited slots.
- **Software:** plugins, mods and modpacks through a one-click installer
  (Forge, Fabric, Quilt, NeoForge). Bedrock supported. SFTP access and
  Google Drive backups are included on the free plan.
- **The catch:** the free plan is only offered in listed countries (most of
  Europe, the US and Canada, Australia and New Zealand, Japan, South Korea,
  Taiwan, Singapore). A free server stops about 10 minutes after the last
  player leaves. And 1 GB is honest about what it is: fine for vanilla and
  light plugins, not enough for a big modpack — Falix's own panel warns that
  modpacks usually need 6 GB or more.

## Minehut

[minehut.com](https://minehut.com) — the friendliest free host for a plugin
server that other players can actually find, because it comes with a lobby and
a server list built in.

- **Free tier (Starter):** 1 GB RAM, 10 player slots, 10 GB storage, no
  credit card, no playtime limit. The old 4-hour daily limit was removed in
  summer 2026 — anything still quoting it is out of date.
- **Servers:** up to 5 free servers per account, but only 1 online at a time.
- **Software:** Paper, Velocity, Fabric. No cap on plugin slots — install as
  many plugins as 1 GB will hold. Java and Bedrock crossplay.
- **The catch:** it sleeps when empty and wakes when a player joins, so the
  first player in waits a moment. Free servers get no custom ports, which
  means no voice-chat mod on the free plan. 1 GB is the real ceiling: vanilla
  or a modest plugin set, not a modpack.

## Minefort

[minefort.com](https://minefort.com) — a small Dutch host with a clean free
plan and the best wake-on-join behaviour here: a player joining wakes a
sleeping server without anyone opening the panel.

- **Free tier:** 1 GB RAM, 10 player slots, 10 GB storage, no payment card to
  start. Up to 3 servers per account.
- **Software:** Paper, Fabric and Forge, one-click plugins and supported
  modpacks, your own address on minefort.com. Java and Bedrock connection
  paths are both documented.
- **The catch:** inactivity. A free server that sits unused for a few days can
  be locked, and Minefort says there is currently no automatic unlock — you
  have to sort it out with them. No free backup slots and no FTP on the free
  plan either; those come with the paid plans (from $5.99/month). Good for
  testing and small survival worlds you play on regularly, risky for a world
  you leave alone for a month.

## Kixa

[kixa.host](https://kixa.host) — the newest host on this list, and the one I'd
watch rather than bet a two-year world on yet. Included because its free tier
is genuinely better than Minehut's on paper, and it says so on its own pages.

- **Free tier:** 2 GB RAM, 15 player slots, 10 GB storage, no payment card.
  Up to 2 free servers per account, 1 running at a time.
- **Software:** plugin and mod installer from Modrinth, or upload your own.
  Bedrock is built in on Paper, Purpur, Folia and Leaf (Minecraft 1.19 and
  newer). SFTP access for the owner on every plan, and 1 manual backup slot.
- **The catch:** it sleeps — at most 2 hours after the last player leaves,
  sooner if the node is busy. Kixa is a small host with a short track record,
  so keep your own backups and don't treat it as the only copy of a world
  that matters.

## Free demos, not free forever

These will show up in "free Minecraft hosting" searches. They are real and
usable, but they are trials with a clock on them — don't build a permanent
world on one.

- **[Server.pro](https://server.pro)** — free plan is explicitly a
  time-limited demo: 2 GB RAM, 2 cores, 8 GB disk, no dedicated IPv4,
  service-only file access, no custom `.jar` uploads, no automatic backups,
  and you renew it by hand **every hour**. Inactive servers are kept for 24
  hours. Useful for testing whether a modpack or plugin setup starts
  correctly; useless as a home for a survival world.
- **[Exaroton](https://exaroton.com)** — not free, but the cheapest honest
  next step if you like Aternos: 1 credit (worth €0.01) per GB of RAM per
  hour, 2–16 GB, from the Aternos team. A 4 GB server costs 4 cents an hour
  while it's online, and nothing while it's off. Good for a weekend event,
  not a daily driver unless you do the maths first.
- **[PepeHost](https://pepehost.eu/en/)** — a free 7-day test of a paid
  Premium plan: 3 GB DDR5 RAM, 2.5 vCPU on a Ryzen 9 9950X, 15 GB NVMe,
  Warsaw, online 24/7 during the test. No card or payment needed to claim
  it. It can be upgraded to a paid plan at any time; after the 7 days you
  get 14 days to pay, after that the server may be deleted. Good for
  checking how a modpack or plugin setup runs on fast hardware; not a free
  home for a world.

## Run it yourself, still free

If you can follow a tutorial and open a port, a cloud free tier beats every
managed host above on RAM — and the server stays online as long as you keep
the instance running. The price is your afternoon, not money.

- **[Oracle Cloud Always Free](https://www.oracle.com/cloud/free/)** — the
  strongest free compute offer for this job: an Ampere A1 ARM instance with
  up to 4 OCPUs and 24 GB of RAM, plus 200 GB of block storage, free with no
  expiry. That comfortably runs a Paper server for 10–15 players. Two honest
  warnings: you need a card for verification (it isn't charged for Always
  Free use), and Ampere capacity in popular regions is often full, so you may
  have to try another availability domain or retry at off-peak hours. The
  allowance is metered in OCPU-hours, so the exact shape you can hold depends
  on your tenancy.
- **[Google Cloud free tier](https://cloud.google.com/free)** — includes a
  small e2-micro VM free each month in selected regions. 1 GB of RAM is only
  enough for a tiny vanilla server, but it is a real always-free VM if Oracle
  has no capacity.
- **[AWS free tier](https://aws.amazon.com/free)** — 750 hours a month of a
  t2.micro or t3.micro for the first 12 months. Same idea as Google's: small,
  but enough to learn on. After 12 months it starts billing, so set a budget
  alert on day one.
- **Panels, if you go the VPS route:** [Pterodactyl](https://pterodactyl.io)
  and [PufferPanel](https://www.pufferpanel.com) are free, open-source game
  server panels — the same kind of panel most hosts on this list run under
  the hood. And if you just want a server in Docker,
  [itzg/docker-minecraft-server](https://github.com/itzg/docker-minecraft-server)
  starts a real Paper server with one command.

## When free stops being enough

The moment any of these is true, stop hunting for a better free tier and pay
a few euros — the free hosts above will only frustrate you past this point:

- the world has to be reachable at 3am with nobody online to wake it
- a modpack needs more than 4 GB of RAM
- more than 10–15 players are online at once, regularly

Cheapest honest upgrades, from the hosts already on this list: Exaroton at
about €0.01 per GB of RAM per hour; PowerUpStack's Budget tier from €5.45 a
month (3–8 GB RAM, 24/7); Minefort's Cottage at $5.99 a month (2 GB, 35
players, always online). All three were checked on their pricing pages in
December 2026 — prices move, check before you pay.

## How to pick

Three questions, then stop reading and just start one:

1. **Friends only, or a public server?** Friends only: any host above works.
   Public, with strangers joining whenever: you need always-on, which no free
   tier gives you — go to [Run it yourself](#run-it-yourself-still-free) or
   pay for the cheapest tier.
2. **Vanilla/plugins, or a modpack?** Vanilla or plugins: Aternos, PowerUpStack
   or Minehut. A real modpack: FreeMcServer for the RAM (and accept the
   renewals), or Oracle Cloud if you'll set it up yourself.
3. **Any Bedrock players?** Phones, consoles, Windows Bedrock: Aternos,
   Minehut, FreeMcServer, FalixNodes, Minefort, PowerUpStack and Kixa all
   support Bedrock joins. If you're self-hosting Java, add
   [Geyser](https://github.com/GeyserMC/Geyser) — it's what most of these
   hosts run under the hood for crossplay.

## Dead ends I checked

Hosts that show up in "free Minecraft hosting" results but have no free tier
on their pricing pages: **Apex Hosting, BisectHosting, Shockbyte.** They are
fine paid hosts; they are not free hosts, and a list that includes them as
free is copying someone else's list without checking.

Also worth knowing: FreeMcServer's site showed a maintenance page on
26 November 2026 and was back up when I checked it for this list. If a host's
site is down when you visit, that alone isn't proof it's gone — check again
the next day before writing it off.

## How this list is checked

- Every link in this README is also in `links.json`, and
  `scripts/check_links.py` checks that both sets are alive:
  `python scripts/check_links.py`. Sites that block automated requests (403)
  are reported as guarded, not dead — a 403 means the site is there, it just
  doesn't like scripts.
- The numbers in the table were read on the providers' own plan, pricing and
  help pages on **10 December 2026**. Independent comparisons I cross-checked
  against while writing: the Aternos/Minehut/FalixNodes/Minefort comparisons
  at [space-node.net](https://space-node.net/blog/best-free-minecraft-server-hosting-comparison-2026),
  [folly.io](https://folly.io/articles/aternos-alternatives) and
  [powerupstack.com](https://www.powerupstack.com/blog/best-aternos-alternatives).
  Where sources disagreed (FalixNodes' RAM changed in late October 2026; old
  articles still quote the old number), I went with the provider's own current
  guide.
- The full result of today's check is in
  [docs/link-check-2026-12-10.md](docs/link-check-2026-12-10.md).
- Free tiers change often. If you spot a wrong number or a dead link, open a
  PR — that is the whole point of keeping this in a repo instead of a blog
  post.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: a new entry needs a
free tier that actually exists, a link to the provider's own plan or pricing
page showing it, and the catch written next to it. No paid-only hosts, no
affiliate links, no "free trial" dressed up as a free plan.

## License

MIT — see [LICENSE](LICENSE). If this list saved you an evening of googling,
a star helps other people find it.
