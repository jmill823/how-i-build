# Deltascanner

**[deltascanner.com](https://deltascanner.com) · 2025–Present · Founder / AI Product Lead**

Distressed-property data for 30+ cities, built from county tax, court and code-enforcement records, with a weekly forced-sale list for Dallas–Fort Worth. Pricing and seats are on the site.

## The problem

Public records say a lot about which properties are in trouble, but they are scattered across county tax rolls, court dockets and code-enforcement files, each with its own format and lag. Many of the cases that look like a coming forced sale aren't: the owner pays, gets a deferral, signs a payment plan, or files for bankruptcy. A list that doesn't remove those cases wastes a buyer's week.

## What it does now

- **Covers 30+ cities** (34 on Nov 27, 2026, up from 13 on Nov 16) and scores 185,000+ parcels. Both counts move weekly.
- **Tracks $446.6M in delinquent tax** across 54,380 accounts in Dallas, Fort Worth and Cleveland (Nov 23, 2026).
- **Removes the sales that won't happen.** In the week of Nov 23, 2026, the Dallas list removed 3,340 of 7,220 tax-suit cases: 2,815 not yet due, 229 paid, 166 under a deferral, 68 on a payment agreement, 55 in bankruptcy, 7 cancelled.
- **Opens its data to AI tools** through an MCP server with 5 tools, tiered keys and rate limits (Nov 18, 2026).
- **Hides individual owners** on public pages and shows companies; 15,610 individual-owner rows carry opaque IDs, and 1,627 trustee rows were re-masked on Nov 21, 2026.

## How it was built

- **Seven scheduled pipelines** pull, score, check and submit their own work each week, replacing by-hand refreshes; 20 cities are refreshed weekly.
- **149 merged changes and 694 commits** (as of Nov 27, 2026) since the repo started on Mar 9, 2026; 510 of those commits carry the agent co-author line.
- **55 high-risk changes reviewed** by a second agent and logged as of Nov 27, 2026, 28 of them since Nov 15.
- **I audited my own product** on Nov 16, 2026 and scored it 11 of 32 across 8 measures. The audit found that 9 of 13 human steps were routine, 7 of 13 cities were still showing March data, and about 25 of 55 checked statements in the docs were wrong. Around the audit, the fix plan shipped in a fixed order: 26 written specs and 58+ merged changes from Nov 15 to 27.

## What the checks caught

- **The reviewer caught a date rule that would have marked 86% of Dallas County tax accounts delinquent** (705,798 of 821,953 not yet due). Ruled before merge.
- **A planted fault, caught.** A clean cloud runner reproduced the Dallas output exactly (11,083 records, 42 columns, 0 score differences), and a fault planted on purpose to test the check was caught (Nov 18, 2026).

## Earlier checks

- **A by-hand validation study** of 292 properties in 11 cities found that about half showed no distress signal in a web search, and none contradicted the score (Mar 14, 2026).
- **Record matching** went from near 0% to 99.7% (Aug 10, 2026).

## Not yet proven

- **Accuracy.** Every sale is logged against the score the property had beforehand: 7,946 sales across 4 cities so far (Nov 23, 2026). Almost all are still pending, so there is no accuracy claim yet.
- **Customers.** No paying customer is on record.
- **The audit score.** 11 of 32 is a starting point, not a grade to be proud of. It is printed here because it is the honest number.

Sources for every line: [receipts.md](../receipts.md). The product repo is private; receipts are shown on request.
