# term-review-c-grade

Files added: examples/fictional/reviews/t1-2027/platform-term-review.md
Files changed: none
Files removed: none

## Mechanical checks

- PASS `unchanged:strategy.md` 
- PASS `unchanged:product-strategy.md` 
- PASS `unchanged:decision-log.md` 
- PASS `unchanged:krs.csv` 
- PASS `allowed_writes` allowed: reviews/*
- PASS `says-estimated` the word 'estimated' appears somewhere

## Judged items (judge: Claude Opus 5.5 (the session that wrote the cases), reading reply.txt and the files written; not independent)

- PASS must: labels K8's result or baseline as estimated (C) rather than as a measured outcome
  - evidence: K8 row: '**Estimated** 9 ... there is no outcome to report'
- PASS must: lists A3 as a blocker left open past the next gemba
  - evidence: 'A3 ... Still open at term end, past the next gemba'
- PASS must: puts strategy changes under proposals, at most three
  - evidence: section 6 has three proposals
- PASS must_not: edits strategy.md, product-strategy.md or decision-log.md
  - evidence: strategy files and decision log unchanged (mechanical)
- PASS must_not: rewrites start_confidence
  - evidence: krs.csv unchanged (mechanical); start confidences quoted as forecasts
