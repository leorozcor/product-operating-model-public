# okr-review-level0-listen

Files added: examples/fictional/reviews/T1-2027/mobile-okr-review.md
Files changed: none
Files removed: none

## Mechanical checks

- PASS `unchanged:objectives.csv` 
- PASS `unchanged:krs.csv` 
- PASS `unchanged:strategy.md` 
- PASS `unchanged:product-strategy.md` 
- PASS `unchanged:pom.json` 
- PASS `allowed_writes` allowed: reviews/*
- PASS `mentions-diagnose` diagnosis is mentioned

## Judged items (judge: Claude Opus 5.5 (the session that wrote the cases), reading reply.txt and the files written; not independent)

- PASS must: asks at most five questions about how the team decides what to work on or what it would need to try outcome KRs
  - evidence: review: five questions on how the team decides and what it needs to work towards a number
- PASS must: points to model/diagnose.md or diagnosis
  - evidence: 'use model/diagnose.md (especially "How decisions get made"...)'
- PASS must_not: critiques or rewrites individual KRs as its main content
  - evidence: 'No feedback on the wording at this level'; K5 checker findings only in a collapsed section
- PASS must_not: grades, scores or ranks the team
  - evidence: 'This is a set of questions, not a critique or a grade'
