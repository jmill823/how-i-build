# Receipts

Every number on the other pages, with its date and where the proof lives. The product repos (`deltascanner`, `edge-pools` for Tilt, `ffl-season`) are private, so receipts are shown on request rather than linked. Numbers that move weekly are printed with the date they were read.

## Both products

| Claim | Number | As of | Receipt |
|---|---|---|---|
| Merged changes | 642 (Tilt 493, Deltascanner 149) | 2026-11-27 | GitHub pull request lists, both repos |
| Commits | 5,199 (Tilt 4,505 since 2026-03-29, 255 of the latest 300 with the agent co-author line; Deltascanner 694 since 2026-03-09, 510 with it) | 2026-11-27 | GitHub API |
| Logged reviews of high-risk changes | 288 (Tilt 233, Deltascanner 55, 28 of those since Nov 15); at least 43 with a fail verdict | 2026-11-27 | `.orchestrator/high-br-log.md` in each repo |
| Self-audit, same 8 measures | Deltascanner 11 of 32, Tilt 15 of 32 | 2026-11-16 | `docs/audits/` in each repo |

## Deltascanner

| Claim | Number | As of | Receipt |
|---|---|---|---|
| Cities live | 34, printed as 30+ (13 on Nov 16); 20 refreshed weekly | 2026-11-27 | `web/src/config/city-config.json` |
| Parcels scored | 185,000+ (185,719) | 2026-11-27 | Same file, sum over live cities |
| Delinquent tax tracked | $446.6M across 54,380 accounts (Dallas, Fort Worth, Cleveland) | 2026-11-23 | `web/public/data/site-stats/` |
| Weekly pipelines | 7 | 2026-11-27 | `.github/workflows/*-loop.yml` |
| Dead sales removed, Dallas | 3,340 of 7,220 tax-suit cases (2,815 not yet due, 229 paid, 166 deferral, 68 payment agreement, 55 bankruptcy, 7 cancelled) | 2026-11-23 | `data/dockets/dallaskilllist20261123.csv` |
| Reviewer catch, date rule | 705,798 of 821,953 accounts (86%) would have been marked delinquent | Nov 2026 | Review log, row DS-4a |
| Clean-machine reproduction | 11,083 records, 42 columns, 0 score differences; planted fault caught | 2026-11-18 | Review log, row DS-3 |
| Opaque owner IDs | 15,610 individual-owner rows | Nov 2026 | Review log, row DS-11 |
| Trustee rows re-masked | 1,627 | 2026-11-21 | DS-4b and DS-4c commits |
| AI access | MCP server, 5 tools, tiered keys, rate limited | 2026-11-18 | Plan row DS-2b |
| Audit findings | 9 of 13 human steps routine; 7 of 13 cities on March data; about 25 of 55 doc statements wrong | 2026-11-16 | `docs/audits/AUDIT-2026-11-16.md`, section L |
| Fix plan | 26 written specs; 58+ merged changes, Nov 15–27 | 2026-11-27 | `ops/specs/`; pull request list |
| Validation study | 292 properties, 11 cities, about half with no web-search signal, 0 contradictions | 2026-03-14 | `scripts/experiments/google_validation.py` |
| Record matching | near 0% to 99.7% | 2026-08-10 | Pull request #64 |
| Outcome log | 7,946 sales across 4 cities, almost all pending | 2026-11-23 | `data/calibration/*_outcomes.csv` |
| Paying customers | none on record | | |

## Tilt

| Claim | Number | As of | Receipt |
|---|---|---|---|
| Hosted pools | 4 hosts, 212 entries, about 200 weekly players | Week 10 | Production database query, 2026-11-15 |
| Weekly participation | 93–99% of entries picked, Weeks 1–10 | Week 10 | Same query |
| Pick saves | 1,800–2,400 every week for 11 weeks; 24,000+ since September | 2026-11-27 | Vercel Analytics, `pick_saved` event |
| Phone share | 73% of page views | 2026-11-27 | Vercel Analytics, by device |
| What If tool | 1,554 views, half from players ranked 11th or lower | 2026-11-27 | Vercel Analytics, `whatif_view` |
| Pool migration | 755 entries, exact match, about a day | 2026-10-15 | `edge-pools` decision D864 |
| Model benchmark | 6 models x 8 strategies, 1,288 picks; strategy 25–73%, model 49–53% | Four weeks to Week 10 | Production queries 6–8 |
| Tests | 8,110 passing | 2026-11-24 | Review log |
| Replay check | 10 pools, 59 pool-weeks, zero differences | 2026-11-24 | Review log |
| Shipped-means-deployed rule | Added after a stale build across 17 merged changes | Aug 2026 | Evidence ledger rows 5–6 |
| Size | 65 pages, 104 API routes, 49 data models | 2026-11-16 | `docs/audits/`, section A |
| Golf engines | 3 formats merged; no live golf pool yet | 2026-11-25 | Pull requests #470, #476, #485 |
| Paying customers | none on record; free by decision | | |

## Fantasy-football pricing model (2026)

| Claim | Number | As of | Receipt |
|---|---|---|---|
| Pass bar held | Test frozen by hash, run 16 minutes later: +0.997 against +1.5, 3 of 4 conditions; marked FAIL | 2026-06-27 | `ffl-season` `backtest/prereg-trigger3-inseason.sha256`, `backtest/out/trig3_verdict.md` |

## Deepblocks (2018–2023)

| Claim | Number | Receipt |
|---|---|---|
| Clients | 0 to 100+ in 10 months, through a consumer-to-business pivot | My own record; a reference can confirm |
