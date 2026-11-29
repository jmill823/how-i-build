# How I build

**Jeff Millett · Senior AI Product Manager · Builder / Operator · Former COO, Deepblocks**

I build production data products with AI agents doing the engineering and a review system I designed checking their work. Two are live.

## What's live

**[Deltascanner](https://deltascanner.com)** (2025–Present). Distressed-property data for 30+ cities, built from county tax, court and code-enforcement records, with a weekly forced-sale list for Dallas–Fort Worth. Seven scheduled pipelines pull, score, check and submit their own work. Each week the list removes the sales that won't happen: 3,340 of 7,220 Dallas cases in the week of Nov 23, 2026. → [products/deltascanner.md](./products/deltascanner.md)

**[Tilt](https://playtilt.io)** (from Nov 2023, when it started as Edge). A web app for private-group sports pools, live for the 2026 NFL season. Four hosts, 212 entries, about 200 weekly players, and 93–99% of entries picked every week for Weeks 1–10. → [products/tilt.md](./products/tilt.md)

## How I build (as of Nov 27, 2026)

- I write the spec. AI agents write the code. 642 merged changes across both products since March 2026.
- A second agent reviews every high-risk change before I merge. 288 reviews logged, 43 of them failures it caught.
- "Shipped" means the deployed version matches the merged one.
- Scoring changes are replayed against real past results before release: 59 pool-weeks, zero differences.
- Pass bars are set before a test runs. One test passed 3 of 4 conditions and I still failed it.

The method, and the name I give it, is on [how-i-build.md](./how-i-build.md). Every number on these pages, with its date and where the receipt lives, is in [receipts.md](./receipts.md).

## What isn't proven yet

Neither product has a paying customer on record. Deltascanner logs every sale against the score it had beforehand, but almost all of those sales are still pending, so there is no accuracy claim yet.

## Before this

Head of Product & Operations (COO) at Deepblocks, an AI real estate platform, Mar 2018–Feb 2023. I led the pivot from consumers to businesses and took it from 0 to 100+ clients in 10 months.

## In this repo

| Page | What it is |
|---|---|
| [how-i-build.md](./how-i-build.md) | The method: spec, builder, reviewer, merge, and the checks around them |
| [products/deltascanner.md](./products/deltascanner.md) | What Deltascanner is, what was built, what the reviewer caught |
| [products/tilt.md](./products/tilt.md) | What Tilt is, how it's used, the model benchmark |
| [receipts.md](./receipts.md) | Every check and catch cited here, dated, with its source |
| [templates/](./templates/) | The spec and review-log formats I use |
| [logs/review-log.md](./logs/review-log.md) | The reviewer's verdicts on changes to this repo |
| [archive/](./archive/) | The September 2026 version of this repo, kept with its claims marked retired |

[LinkedIn](https://www.linkedin.com/in/jeffrey-millett-productmanager1214/) · [GitHub](https://github.com/jmill823)
