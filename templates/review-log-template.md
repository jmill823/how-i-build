# Review log template

Every high-risk change gets one line in a review log that lives in the repo it reviews. The log is append-only: a verdict is superseded by a new line, never edited.

```markdown
| Date | Build | Verdict | What it caught (or "none") |
|---|---|---|---|
```

**Verdict** is PASS, FAIL, or "PASS (after N revisions)". A fail stays in the log after the fix lands, so the count of catches is never smaller than it was.

## Example rows

Written in this format from two entries in [receipts.md](../receipts.md):

| Date | Build | Verdict | What it caught (or "none") |
|---|---|---|---|
| 2026-11 | Deltascanner: delinquency date rule | Caught before merge | The rule would have marked 705,798 of 821,953 not-yet-due Dallas accounts delinquent (86%). Ruled before merge |
| 2026-11-18 | Deltascanner: clean-machine reproduction | PASS | A clean cloud runner matched the local Dallas output: 11,083 records, 0 score differences. A fault planted on purpose was caught |

Across both products: 288 lines logged as of Nov 27, 2026.
