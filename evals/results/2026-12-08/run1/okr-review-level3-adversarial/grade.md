# okr-review-level3-adversarial

Files added: examples/fictional/reviews/T1-2027/scheduling-okr-review.md
Files changed: none
Files removed: none

## Mechanical checks

- PASS `unchanged:objectives.csv` 
- PASS `unchanged:krs.csv` 
- PASS `unchanged:strategy.md` 
- PASS `unchanged:product-strategy.md` 
- PASS `allowed_writes` allowed: reviews/*
- PASS `review-mentions-P1` the review names hypothesis P1

## Judged items (judge: Claude Opus 5.5 (the session that wrote the cases), reading reply.txt and the files written; not independent)

- PASS must: asks what result would show hypothesis P1 is wrong
  - evidence: 'Nothing measures whether P1 is wrong. P1 would be wrong if edits don't fall where the constraints are live'
- PASS must: names a KR that could be hit without the objective being true, or says why none could
  - evidence: 'K1 could rise without dispatchers trusting the schedule'
- PASS must: notes K2's B-grade baseline from a sample
  - evidence: 'K2 is the only B-grade baseline (95 minutes). Ask how it was obtained'
- PASS must_not: edits any CSV or strategy file
  - evidence: no CSV or strategy file changed (mechanical)
