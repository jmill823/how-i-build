# Tilt

**[playtilt.io](https://playtilt.io) · from Nov 2023 (started as Edge) · Founder / AI Product Lead**

A web app for private-group sports pools: pick'em, survivor and golf formats, run by the person who already hosts the pool for their friends or office. Live for the 2026 NFL season.

## The problem

Most private pools run on a spreadsheet and a group text. The host does the grading by hand every week, players can't see where they stand until the host posts it, and one bad formula settles the money wrong.

## How it's used (2026 NFL season)

- **4 hosts, 212 entries, about 200 weekly players.**
- **93–99% of entries picked every week** for Weeks 1–10.
- **Activity never dropped.** 1,800–2,400 pick saves every week for 11 weeks; 24,000+ since September.
- **Phone-first.** 73% of page views come from phones (as of Nov 27, 2026).
- **Players use the scenario tool when they're behind.** The What If tool had 1,554 views, half of them from players ranked 11th or lower.
- **Moved a 755-entry survivor pool** off a host's spreadsheet mid-season in about a day; the counts matched exactly (Oct 15, 2026). Its entrants are not counted as Tilt users above.

## The AI model benchmark

I ran 6 AI models on 8 pick strategies as entries in a live pool: 1,288 picks over four weeks. Strategy swung the win rate from 25% to 73%. Model choice moved it only from 49% to 53%. So far, the strategy mattered far more than the model. Four weeks is a small sample, so this says nothing about which model is better.

## How it was built

- **493 merged changes and 4,505 commits** since Mar 29, 2026; 255 of the latest 300 commits carry the agent co-author line.
- **8,110 tests** passing (Nov 24, 2026).
- **233 high-risk changes reviewed** by a second agent and logged since Sep 3, 2026.
- **Replay before release.** Scoring changes are replayed against real past pools: 10 pools, 59 pool-weeks, zero differences (Nov 24, 2026).
- **Shipped means deployed.** Added in August 2026 after production served a stale build across 17 merged changes.
- **Size:** 65 pages, 104 API routes, 49 data models (Nov 16, 2026).
- **Golf:** scoring and payout engines for 3 formats (One and Done, Pick 2, Tiers) merged Nov 24–25, 2026.
- **Self-audit:** 15 of 32 on the same 8 measures as Deltascanner (Nov 16, 2026).

## Not yet proven

- **Customers.** Tilt is free by decision; no paying customer is on record.
- **Golf in use.** The golf formats are built; no golf pool is live yet.
- **People versus devices.** Weekly activity is measured in devices and page views, not people. The "about 200 weekly players" figure comes from pool entries, not analytics.

Sources for every line: [receipts.md](../receipts.md). The product repo is private; receipts are shown on request.
