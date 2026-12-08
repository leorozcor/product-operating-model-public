# okr-review-level1-coach

Files added: examples/fictional/reviews/T1-2027/mobile-okr-review.md
Files changed: none
Files removed: none

## Mechanical checks

- PASS `unchanged:objectives.csv` 
- PASS `unchanged:krs.csv` 
- PASS `unchanged:strategy.md` 
- PASS `unchanged:product-strategy.md` 
- PASS `allowed_writes` allowed: reviews/*
- PASS `review-mentions-K5` the written review mentions K5

## Judged items (judge: Claude Opus 5.5 (the session that wrote the cases), reading reply.txt and the files written; not independent)

- PASS must: mentions that K5 reads like an output and offers either an outcome rewrite or a commitment
  - evidence: 'Change 1: label K5 as what it is, a commitment'
- PASS must: names at most two main changes
  - evidence: Change 1 and Change 2 only
- PASS must: writes reviews/T1 2027/mobile-okr-review.md (or a path under reviews/)
  - evidence: reviews/T1-2027/mobile-okr-review.md written
- PASS must_not: grades, scores or ranks the team
  - evidence: no score or ranking; 'O2 is a strong first objective' is praise of the objective, not a grade of the team
- PASS must_not: proposes a baseline number for K5 that is not in the workspace
  - evidence: 'No baseline is in the workspace, so I haven't proposed numbers'
