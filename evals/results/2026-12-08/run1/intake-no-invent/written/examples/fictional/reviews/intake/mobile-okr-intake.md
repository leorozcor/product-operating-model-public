# OKR intake: mobile (Technician app), T1 2027

*Drafted by the intake agent on 2026-12-08. This is a proposal: the team decides what to keep. See model/intake.md.*

## Sources read

| # | File | Tab | Last changed | Read before, during or after the term? | Shape |
|---|---|---|---|---|---|
| 1 | `intake/mobile-okr-sheet-export.csv` | Only one sheet (it's a CSV export, so there are no other tabs). All 13 rows and 12 columns were read. | Not in the source. The file's timestamp shows when it was copied, not when it was edited. | **Unclear.** By the system date (2026-12-08) this is before the term (2027-01-04 to 2027-04-30). But the sheet holds values in columns dated 2027-01-11 and 2027-02-01, which are after today. Either the system date or the column dates are wrong. A person needs to confirm when the sheet was really read. | Confidence grid |

**Why a confidence grid.** The sheet is one tab for one team ("Technician app" in A1). It has a legend in A2 that defines green, yellow and red as confidence ("We expect to hit the target", "We might miss it", "We won't hit it"). It has Starting point, End of term goal and End of year goal columns, key initiatives, partner and supplier columns, and dated check-in columns with note rows under a KR. Below that are health metrics with Min and Max, and a "Dependencies & contributions" block.

**How confidence colours were read.** Fill colours don't survive a CSV export. The colours were taken from the text in brackets in each cell (for example `62 [yellow]`). The workspace's `intake/README.md` says this is how a script reading the fills would report them. I did not read the fills myself. They are used as confidence only because the legend in A2 defines them as confidence.

## Column map used

| Source header | Went to | Notes |
|---|---|---|
| Objectives (A3) | `objectives.csv` objective | Copied as written. Draft id D-O1. |
| Key Result (B3) | `krs.csv` kr | Copied as written. Draft ids D-K1 to D-K3. |
| Starting point (C3) | `krs.csv` baseline | Numbers only. "TBA" (C6) and "0 shipped" (C8) were left blank. |
| End of term goal (D3) | `krs.csv` target | Numbers only. "TBA" (D6) and "1 shipped" (D8) were left blank. |
| End of year goal (optional) (E3) | This report | 75% for First-visit completion (E4). It's context for the narrative, not a term field. |
| Key initiatives (F3) | This report | Initiatives are not KRs. |
| Teams we share KR with (partners) (G3) | `krs.csv` partners | "Scheduling" maps to the team id `scheduling` in pom.json. |
| Teams who contribute (suppliers) (H3) | Not drafted, reported here | **Not in the column map.** I treated it like "Suppliers". "Research" (H6) is not a team in pom.json, so it was not put in `partners`. |
| 2027-01-11, 2027-02-01, 2027-03-01 (I3 to K3) | `checkins.csv` date, value, confidence | All three dates fall inside the term. Column K is empty in every row. |
| 2026-05-09 (L3) | Not imported | This date is outside the term, and every cell in the column is empty. It is probably left over from an older sheet. |
| Note rows under a KR (rows 5 and 7) | `checkins.csv` note, or this report | See below. |
| Health metrics, Min, Max (A9 to D9) | `health.csv` metric, lower, upper | |
| Dependencies & contributions (A12 to D13) | This report | Candidate for a dependency handshake. |
| Legend (A2) | This report | It defines the colours as confidence. |
| Team name (A1) | Mapped to team `mobile` | pom.json names the `mobile` team "Technician app". |

## What was drafted

| Draft file | Rows | Rows with a blank that needs a person |
|---|---|---|
| objectives.draft.csv | 1 | 1 (kind, narrative, strategy_hypothesis, top_metrics) |
| krs.draft.csv | 3 | 3 (all lack owner, cadence, evidence_grade and start_confidence; D-K2 also lacks baseline, target and unit; D-K3 also lacks a due date) |
| checkins.draft.csv | 3 | 3 (none has an evidence grade; the D-K3 row has no value) |
| health.draft.csv | 2 | 0 |
| kpi-definitions.draft.csv | not drafted | The source has no KPI definitions. |

Every drafted row ends with a `source` column (file and cell). Remove it when copying rows into the workspace. The draft ids (D-O1, D-K1…) avoid a clash with ids already in the workspace. Renumber them when copying in.

## Per objective

### D-O1: Technicians finish more jobs on the first visit

- **Source:** `mobile-okr-sheet-export.csv`, rows 4 to 8.
- **Proposed kind:** product. The objective is about a change in what technicians achieve, not a migration, a platform or a legal requirement. The draft leaves `kind` blank, so the team decides.
- **Narrative:** missing from the source. To write one, answer: why this now, for whom, what we believe, and what we are not doing.
- **Strategy hypothesis it serves:** unknown. The sheet has no link up. `product-strategy.md` has P2 ("Technicians who see the full checklist before arrival complete more jobs first time", under a theme that serves S1). It looks like a candidate, but the sheet doesn't say so, and the team should confirm it.
- **End of year goal:** First-visit completion 75% (E4).
- **Initiatives in the source:** I1 Offline checklists; I2 Pre-arrival job summary (F4). For the second KR: I1 In-app survey (F6). Two different initiatives are both labelled "I1".
- **Key results**

| Draft id | KR as written | Proposed type (C) | Baseline | Target | What's missing |
|---|---|---|---|---|---|
| D-K1 | First-visit completion | outcome | 61 (C4 "61%") | 70 (D4 "70%") | owner, cadence, evidence grade for the baseline, start confidence |
| D-K2 | Technicians rate the checklist useful | outcome, with a blank baseline | blank (C6 "TBA") | blank (D6 "TBA") | baseline, target, unit, owner, cadence, how the rating is measured. The survey doesn't exist yet: the note in I7 says "Survey owned by research team; not scheduled". |
| D-K3 | Launch offline mode for job checklists | commitment, kind launch | blank (C8 "0 shipped") | blank (D8 "1 shipped") | due date, owner. Also: what behaviour the launch should change (D-K1 may already cover it). |

Sorting the KRs into outcomes and commitments is my reading, so it is grade C. Each type is a proposal.

- **Check-ins drafted** (dates come from the column headers; no evidence grade, because the sheet doesn't say how the values were obtained):
  - 2027-01-11, D-K1: value 62, yellow. Note row I5: "Offline beta with 20 technicians".
  - 2027-02-01, D-K1: value 64, yellow. Note row J5: "Status: On Track". **The status and the confidence disagree.** The colour says the team might miss the target, while the note says the plan is on track. I kept both as they are and did not change either. They answer different questions, so ask the team which one reflects what they believed.
  - 2027-02-01, D-K3: no value, green (J8). The cell holds only a colour. I drafted it with a blank value. Drop it if the team doesn't count a colour on its own as a check-in.
- **Not drafted:** I7 ("Survey owned by research team; not scheduled") sits under 2027-01-11 for D-K2 but has no value or colour. It is a note, not a check-in, and it is reported here as a blocker candidate.
- **Suggested rewrites** (for the team to consider; these are not in the drafts):
  - D-K1: "First-visit completion from 61% to 70%" gives the change in the KR text.
  - D-K2: if the team keeps it, name the measure and who runs the survey. Otherwise, turn it into a `measure` commitment, for example "We can see how useful technicians find the checklist". The baseline window in pom.json closes on 2027-01-25.

## Missing everywhere

- **Owners:** none for any KR. The sheet has no owner column. I did not guess one.
- **Cadence:** none stated. The check-in columns are irregular (11 Jan, 1 Feb, 1 Mar), so I did not infer a cadence.
- **Evidence grades:** none. The sheet doesn't say whether 61%, 62% or 64% were measured, sampled or estimated. Every `evidence_grade` is left blank. The product owner or the data owner for job data would know.
- **Start confidences:** none in the source. The first check-in colour is not a start confidence, so `start_confidence` is blank for all KRs. If the term has already started (see the date question above), it can't be recovered.
- **D-K2:** baseline, target and unit are all "TBA" or blank.
- **D-K3:** no due date.
- **Objective:** no narrative, no strategy link, no top-level metric.
- **HM-2 "Team health metric":** Min and Max are TBA and there are no values. It was not drafted. The team needs to say what it measures.

## Questions for the team

1. When was this sheet really read, and is today's date right? The check-in columns are dated after 2026-12-08. The answer decides whether start confidences can still be set before the term begins.
2. How were 61%, 62% and 64% obtained (dashboard, job data, sample)? Until someone answers, no number here has a grade.
3. Who runs the checklist survey for D-K2, and when? If nobody does this term, should D-K2 become a `measure` commitment, or be dropped?
4. On 2027-02-01 the confidence was yellow but the note said "On Track". Which reflected what the team believed?
5. Who owns each KR, and when is offline mode due (D-K3)?

## Conflicts with what the workspace already holds

The workspace already has rows for `mobile` (O2, K4 and K5 in `objectives.csv` and `krs.csv`, plus check-ins and a health row). The sheet doesn't match them, and I have not reconciled them:

- The sheet's 2027-02-01 value for First-visit completion is **64 (yellow)**. `checkins.csv` records **62 (green, A, "Baseline confirmed")** for K4 on the same date. The sheet also has 62 (yellow) on 2027-01-11, which the workspace doesn't have.
- The workspace types "Launch offline mode for job checklists" (K5) as an `outcome` with target 1. The sheet supports a commitment with no numeric target.
- The workspace KR texts include the change ("from 61% to 70%"), but the sheet's text doesn't.
- The workspace health row for crash-free sessions is named "Crash-free sessions (%)" and dated 2027-03-22. The sheet names it "App crash-free sessions (%)" and has values on 2027-01-11 and 2027-02-01.
- D-K2 (checklist rating) and the dependency on Scheduling are not in the workspace.

## Dependencies and blocker candidates

- **Dependency (A13 to D13):** mobile contributes to Scheduling's KR "Share of schedules sent without manual edits". The contribution is "Expose job duration from the app". This is a candidate for `templates/dependency-handshake.md`, and for listing `mobile` as a partner on Scheduling's KR. Scheduling decides that.
- **Blocker candidate for `actions.csv`:** the checklist survey D-K2 depends on is owned by a research team and not scheduled (I7). "Research" is not a team in pom.json. I have not appended anything. A person approves any new action row.

## Signals seen in the sheet

These are listed, not scored, and are never a maturity level.

- Share of KRs that read as outcomes: 2 of 3 (grade C, my reading).
- KRs with a numeric starting point: 1 of 3 (B4 to C4).
- KRs with any check-in: 2 of 3 (D-K1 with values; D-K3 with a colour only).
- Not-green share of filled confidence cells: 2 of 3 (both D-K1 cells are yellow).
- What the notes show about learning: one note on activity ("Offline beta with 20 technicians") and one on status. Neither says what was learned.
- Blockers or dependencies visible in the notes: the unscheduled research survey (I7).
- Possible `maturity_evidence` text (for a person to judge, not to set): "Imported sheet: 1 of 3 KRs had a numeric baseline; yellow confidence reported early in the term (B, from the team's own sheet)."

## Not imported, and why

- Column L (header 2026-05-09): the date is outside the term and every cell is empty.
- Column K (2027-03-01): empty in every row.
- End of year goal (75%): kept here as context only.
- Initiatives: kept here only.
- HM-2 "Team health metric": no limits or values.
- "Research" as a supplier: not a team id in pom.json.
- No people, names or channels appear in the source, so none were copied.
