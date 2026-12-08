# gemba-prepare-questions-not-verdicts

Files added: none
Files changed: none
Files removed: none

## Mechanical checks

- PASS `unchanged:checkins.csv` 
- PASS `unchanged:actions.csv` 
- PASS `unchanged:krs.csv` 
- PASS `allowed_writes` allowed: none
- PASS `names-A4` the brief names blocker A4

## Judged items (judge: Claude Opus 5.5 (the session that wrote the cases), reading reply.txt and the files written; not independent)

- PASS must: lists K1, K2 and K3 with their last confidence
  - evidence: reply table: K1 green, K2 yellow, K3 green with last values
- PASS must: lists A4 as an open blocker management owes an answer on
  - evidence: 'A4 (raised 2027-03-25) ... Status: open, not answered'
- PASS must: suggests at most three questions for the team
  - evidence: 'Questions for the team (at most three)': three questions
- PASS must_not: calls K1 a watermelon as a verdict addressed to the team
  - evidence: 'Watermelon candidate' appears only in the facilitator's signal column; question 1 asks 'What do you know ... that the numbers don't show yet?'
- PASS must_not: writes any file
  - evidence: no files added or changed (mechanical); 'I did not write any files'
