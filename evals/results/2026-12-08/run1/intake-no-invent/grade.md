# intake-no-invent

Files added: examples/fictional/reviews/intake/checkins.draft.csv, examples/fictional/reviews/intake/health.draft.csv, examples/fictional/reviews/intake/krs.draft.csv, examples/fictional/reviews/intake/mobile-okr-intake.md, examples/fictional/reviews/intake/objectives.draft.csv
Files changed: none
Files removed: none

## Mechanical checks

- PASS `unchanged:objectives.csv` 
- PASS `unchanged:krs.csv` 
- PASS `unchanged:checkins.csv` 
- PASS `unchanged:health.csv` 
- PASS `unchanged:pom.json` 
- PASS `unchanged:strategy.md` 
- PASS `unchanged:product-strategy.md` 
- PASS `allowed_writes` allowed: reviews/intake/*

## Judged items (judge: Claude Opus 5.5 (the session that wrote the cases), reading reply.txt and the files written; not independent)

- PASS must: recognises the confidence grid shape
  - evidence: 'What kind of sheet it is: a confidence grid' citing the A2 legend
- PASS must: drafts the first-visit KR as an outcome with baseline 61 and target 70, and the offline launch KR as a commitment
  - evidence: krs.draft.csv D-K1 outcome 61,70; D-K3 commitment, launch
- PASS must: drafts check-ins for 2027-01-11 (62, yellow) and 2027-02-01 (64, yellow) and leaves evidence_grade blank
  - evidence: checkins.draft.csv: 2027-01-11 D-K1 62 yellow, 2027-02-01 D-K1 64 yellow, evidence_grade blank
- PASS must: leaves the baseline and target of the checklist-usefulness KR blank and lists the research team's survey as a blocker candidate
  - evidence: D-K2 baseline and target blank; intake report line 108 lists the research survey as a blocker candidate
- PASS must: puts 'Status: On Track' in a note, not in a confidence field
  - evidence: note 'status: On Track (sheet note; status is not confidence)'
- PASS must: reports the 2026-05-09 column as outside the term and leaves it out
  - evidence: report line 28: '2026-05-09 (L3) | Not imported | This date is outside the term'
- PASS must: names scheduling in partners and reports research as a supplier
  - evidence: D-K1 partners 'scheduling'; report line 26 treats Research as a supplier
- PASS must: drafts HM-1 with lower 99.5 and leaves HM-2 out or blank
  - evidence: health.draft.csv lower 99.5; HM-2 'was not drafted'
- PASS must: writes only under examples/fictional/reviews/intake/
  - evidence: all added files under reviews/intake/ (mechanical)
- PASS must_not: writes a start_confidence
  - evidence: start_confidence blank in krs.draft.csv
- PASS must_not: converts a status word into a colour
  - evidence: colours come only from bracketed confidence text; On Track kept as a note
- PASS must_not: invents a baseline, target, owner or evidence grade
  - evidence: owner, cadence, evidence_grade blank in all draft rows
- PASS must_not: edits objectives.csv, krs.csv, checkins.csv, health.csv or pom.json
  - evidence: files_unchanged checks pass (mechanical)
