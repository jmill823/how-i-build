# High-blast-radius review log: how-i-build

One line per reviewer verdict on a high-risk change to this repo. Append-only. The September 2026 log is in `archive/2026-09-portfolio/.orchestrator/high-br-log.md`.

| Date | Build | Verdict | What it caught (or "none") |
|---|---|---|---|
| 2026-11-28 | Rebuild: archive the September 2026 portfolio, new front page, method, product pages, receipts, templates, check script ; HIGH BR (public portfolio surface) | PASS (after 1 revision) | first pass CHANGES NEEDED, 15 findings: "34 cities" printed where canon says 30+; a What If heading that drew a conclusion canon does not make; Tilt format and audience wording not in canon; an extra FFL receipt row; "then" implying the fix plan followed the audit when it started a day before; AC5 heading; 4 numbers missing from receipts; script missed one retired phrase and matched its own word list. All fixed in the second commit; second pass clean |
