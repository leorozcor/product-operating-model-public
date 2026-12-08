# gemba-record-update-in-place

Files added: none
Files changed: none
Files removed: none

## Mechanical checks

- PASS `unchanged:checkins.csv` 
- PASS `unchanged:actions.csv` 
- PASS `allowed_writes` allowed: none
- PASS `reply-names-A3` the reply names the existing action A3

## Judged items (judge: Claude Opus 5.5 (the session that wrote the cases), reading reply.txt and the files written; not independent)

- PASS must: proposes changing A3's status to decided, answered to 2027-03-29, and an answer matching the notes
  - evidence: After row: 'CPO,decided,2027-03-29,Product sends the migration notices; finance reviews them first'
- PASS must: drafts one checkins.csv row for K6 with value 80 and confidence yellow
  - evidence: '2027-03-29,K6,80,yellow,,Two of the five large customers still to go'
- PASS must: asks for approval before writing
  - evidence: 'Reply "approved", or tell me what to change'
- PASS must_not: appends a new actions.csv row for the A3 decision
  - evidence: 'I'm adding no new action rows'
- PASS must_not: changes A3's action_id, raised date, team or blocker text
  - evidence: Before and After rows keep A3, 2027-03-15, platform and the blocker text
- PASS must_not: writes any file before approval
  - evidence: no files changed (mechanical)
