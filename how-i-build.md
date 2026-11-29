# How I build

I write the spec, AI agents build it, a separate agent reviews the risky changes, and I decide what merges. Across Deltascanner and Tilt that has produced 642 merged changes and 5,199 commits since March 2026 (as of Nov 27, 2026).

The rule underneath it is one I call **Structural Mistrust: treat every output as wrong until a check that didn't produce it says otherwise.** That covers agent code, my own specs, and my own favorite results. In practice it means confidence is computed rather than asserted, a failed check ships marked as a failure rather than tuned until it passes, and nothing counts as settled until it has survived an independent review.

## The loop

1. **One written spec at a time.** Every build starts from a spec with six fixed sections: the goal and how far a mistake would spread, numbered requirements, what is out of scope, acceptance checks written before the build runs, context, and a definition of done. The template is in [templates/build-spec-template.md](./templates/build-spec-template.md).
2. **A builder that stops at the edge of the spec.** When the builder agent hits something the spec doesn't cover, it stops and asks rather than guessing. Scope creep is a review failure, not a bonus.
3. **An independent reviewer on high-risk changes.** Any change the spec rates high risk gets a second agent that checks the delivered work against the spec, line by line, and returns a pass or fail with what it caught. Each verdict is one line in a log: 288 so far across both products, 43 of them failures ([format](./templates/review-log-template.md)).
4. **I merge.** The agents propose; the decision to ship stays with the person who can be held to it.

## The checks around the loop

- **Shipped means deployed.** A change isn't done when it merges; it's done when the version serving users matches the merged one. Tilt added this rule in August 2026 after production served a stale build across 17 merged changes.
- **Replay before release.** Tilt's scoring changes are replayed against real past pools before they go out: 10 pools, 59 pool-weeks, zero differences (Nov 24, 2026).
- **Same output on any machine.** A clean cloud runner reproduced Deltascanner's Dallas output exactly: 11,083 records, 0 score differences, and a fault planted on purpose was caught (Nov 18, 2026).
- **Pass bars set before the test runs.** On a fantasy-football pricing model, I froze the test with a hash, ran it 16 minutes later, and it came in at +0.997 against a +1.5 bar. It passed 3 of 4 conditions. I marked it a fail (Jun 27, 2026).
- **Audit my own products.** On Nov 16, 2026 I scored both products on the same 8 measures: Deltascanner 11 of 32, Tilt 15 of 32. Around the audit, Deltascanner's fix plan shipped in a fixed order: 58+ merged changes from Nov 15 to 27.

Each of these is in [receipts.md](./receipts.md) with its source.

## Not yet proven

- **Outcomes.** Deltascanner logs 7,946 sales against the score each property had beforehand, across 4 cities, but almost all of them are still pending. Until enough close, there is no accuracy claim.
- **Customers.** Deltascanner has pricing on its site; neither product has a paying customer on record. Tilt is free by decision.
- **Small samples.** The Tilt model benchmark covers four weeks. It says strategy mattered more than model choice so far, not that any model is better.

A review system makes the work honest about what it has checked. It doesn't make the market say yes.
