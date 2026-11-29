# Build spec template

Every build starts from a spec in this shape. The sections are fixed so the reviewer can check delivered work against them mechanically: requirements, non-goals and acceptance checks always live in the same place.

```markdown
# Spec: <what this build delivers>

## 1. Goal
One or two sentences: what this build delivers and why. No implementation detail.
- Blast radius: low / medium / high. How far a wrong version spreads.
  Anything public, frozen, or feeding many outputs is high. When in doubt, round up.

## 2. Requirements
1. One testable statement per line.
2. If it isn't listed here, the reviewer won't check it.

## 3. Out of scope
- What this build must not do or change.
- This is what the scope-creep check reads.

## 4. Acceptance criteria
- AC1 (R1): a falsifiable check and the observable proof (a test passes, an output matches, a number moves).
- Written before the build runs. They are the build's pass bar, set in advance.
- Any code change includes at least one executable check, with its output in the pull request.

## 5. Context & constraints
Stack, files and paths touched, conventions, known gaps. Flag what you don't know; don't guess.

## 6. Definition of done
- All acceptance criteria met.
- Review gate by blast radius:
  - Low: review optional.
  - Medium: the reviewer returns PASS before a pull request opens.
  - High: PASS before a pull request opens, and the verdict is logged as one line in the review log.
```

## Rules

- Every requirement has at least one acceptance criterion. A requirement with no check is cut or rewritten.
- The builder stops and asks when the work reaches the edge of the spec.
- The builder never grades its own work. A separate reviewer checks it against sections 2, 3 and 4.
- The person who wrote the spec merges.
