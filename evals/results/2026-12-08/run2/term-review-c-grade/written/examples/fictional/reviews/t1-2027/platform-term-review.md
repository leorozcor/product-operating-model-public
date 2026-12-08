# Term review: Billing platform (platform), T1 2027

*Draft by the agent on 2027-05-03 from `krs.csv`, `checkins.csv`, `actions.csv`, `decision-log.md`, the strategy files and `bin/pom report examples/fictional --today 2027-04-30`. The team edits and owns this. Maturity level 1 (from `pom.json`): this draft coaches and does not grade.*

*Results are graded A measured, B reported, C estimated, ? unknown. No C-grade number is presented as an outcome.*

**Read this first: the record stops on 2027-03-22.** The term ran to 2027-04-30 with weekly gembas, but the team's last check-in on any KR is dated 2027-03-22, at 66% of the term. Nothing below says what happened in the last five and a half weeks, including the K6 due date (2027-04-23). No gemba notes for this team are in the workspace.

## 1. Results against frozen predictions

Confidence at start is the frozen forecast from `krs.csv`. It is not changed here.

| kr_id | type | baseline | target | confidence at start | result | grade | met? |
|---|---|---|---|---|---|---|---|
| K6 | commitment (launch) | - | All customers moved to the new billing platform by 2027-04-23 | yellow | 70% of customers migrated, as of 2027-03-22 ("largest five customers still to go"). No check-in after that date. | A (for the 2027-03-22 value) | **Unknown.** Not reported done; `bin/pom report` lists it as an overdue commitment. Team to fill in. |
| K7 | commitment (think) | - | Leadership decides on the per-job pricing pilot design by 2027-02-26 | green | Done on 2027-02-26; decision recorded in `decision-log.md` (CEO, flat fee per completed job, five customers, next term) | A | Yes |
| K8 | outcome | 9 tickets per 100 accounts (C) | 5 | yellow | **Estimated, not an outcome:** 9, checked in on 2027-03-22 | C | **Cannot say.** See below. |
| K9 | guardrail | 1180 accounts (A) | stay at or above 1156 | green | 1171 on 2027-03-22 ("small dip in week of the second batch") | A | Held at the last check-in. **Unknown** for 2027-03-22 to 2027-04-30, the period in which the largest five customers were due to move. |

**Why K8 is an estimate.** The only K8 check-in (2027-03-22) is graded C, and the baseline is graded C too, so neither the starting point nor the result was measured. The note on that check-in says "Tickets up during migration", but the value recorded (9) equals the baseline. Both cannot be right as written. K8 has a monthly cadence but has no check-in for February, and none for April. `bin/pom report` asked for it to be measured before this review; that has not happened in the record.

## 2. What we learned

The record is thin: there are no gemba notes for this team, and the five check-in notes are one line each. This section only repeats what they say. The team should replace it with what it actually learned.

- Initiatives that worked: the pricing pilot design decision was taken on time (K7, A). Migration reached 40% by 2027-02-01 and 70% by 2027-03-22 (K6, A).
- Initiatives that didn't: not recorded. The K8 note says billing tickets went up during the migration (C, and inconsistent with the value; see above).
- Initiatives we changed or stopped, and why: none recorded. The notes don't say whether the plan for the largest five customers changed after 2027-03-22.
- Missing: which initiatives were meant to reduce billing errors (the objective's promise to customers), and whether any of them shipped.

## 3. Strategy hypotheses tested

O3 serves P3 (product strategy) and, through it, S2 (company strategy).

| hypothesis | stronger / weaker / untested | evidence (graded) |
|---|---|---|
| P3: A migration bundled with fewer billing errors keeps goodwill. *We'll know when billing tickets fall during the migration.* | **Untested.** The one signal points weaker, but it is C-grade and contradicts itself, so it can't move the hypothesis either way. | K8: 9 per 100 accounts, C, with a note saying tickets rose. K9 (active accounts, A) held within the limit up to 2027-03-22, which is consistent with goodwill holding, but P3's own test is tickets, and the largest customers had not yet moved. |
| S2: One billing platform lets us price per completed job, which customers prefer to per-seat. | **Untested.** This term was the precondition, not the test. | K7 done (A): pilot design decided for next term. K6: migration at 70% on 2027-03-22 (A); completion unknown. The "wrong if" test (pilot customers choose per-seat) has not run. Evidence today in `strategy.md` remains C (sales anecdotes). |

A note on strictness: "goodwill held" would be the flattering reading of K9. One A-grade data point five weeks before the end, taken before the biggest customers moved, does not support it yet.

## 4. Blockers and answers

From `actions.csv` and the report:

- **A3** (raised 2027-03-15, owner CPO): Finance and product disagree on who sends migration notices to the largest customers. **Still open** at term end, past the next gemba. This is the same group of customers the K6 note names as "still to go".
- Platform blockers answered before the next gemba: 0 of 1.
- No platform blocker was parked or answered.

## 5. How we spent the term

Rough split: strategic __%, tactical __%, operational __%. Was that the intent?

*Left blank for the team: the record doesn't say.*

## 6. Proposed changes to the product strategy

Proposals only. Leadership decides in `decision-log.md`; the agent does not edit the strategy files.

1. **Give P3 a test that can be measured.** P3's "we'll know when" depends on billing tickets per 100 accounts, which was C-grade at both baseline and result this term. Propose that the "One billing platform" theme names a measured source for billing tickets before P3 is judged, or keeps P3 marked untested. *Evidence: K8 baseline C, K8 result C, contradictory note (2027-03-22).*
2. **Make the active-accounts guardrail part of the theme.** The only A-grade goodwill signal this term was K9. Propose adding weekly active accounts during migration as a leading indicator of the "One billing platform" theme alongside billing tickets. *Evidence: K9, 1171 vs limit 1156, A, 2027-03-22.*
3. **Decide what the pricing pilot does if migration isn't finished.** S2 says "migrate everyone, then pilot per-job pricing" by mid 2027, and the pilot is planned for next term. If K6 was not met, leadership needs to say whether the pilot starts with customers already migrated or waits. *Evidence: K6, 70% on 2027-03-22 (A), largest five still to go; A3 open; decision of 2027-02-26 in `decision-log.md`. This proposal only applies if the team confirms K6 was missed.*

## 7. Signals for our maturity level

Listed, not scored. A person decides the level. Copied from `bin/pom report examples/fictional --today 2027-04-30`:

| team | level | outcome KRs fully specified | commitments | first non-green (term %) | blockers answered on time |
|---|---|---|---|---|---|
| platform | 1 | 2 of 2 | 2 of 4 | 66% | 0 of 1 |

What changed since last term: **not in the workspace.** `pom.json` says this is the team's second term, but there is no previous term review or report to compare with. Team to fill in.

## Questions for the retrospective

The report lists no watermelon candidate for this team. It does show a late first non-green:

- **First non-green at 66% of the term (2027-03-22).** K6 and K8 both turned non-green on the same day, and that was the last check-in. Was the risk visible earlier, and what made it hard to say?
  - K6 was green at 40% on 2027-02-01. Were the largest five customers always planned for last, and was that risk known then?
  - K8 had no check-in in February, though its cadence is monthly. Did the team know tickets were rising before 2027-03-22?
- **No check-ins after 2027-03-22**, with weekly gembas and a commitment due 2027-04-23. What stopped the team reporting, and what would make it easier to report a miss than to stay silent?
- **A3 stayed open for six weeks** on the customers that decide K6. Did the team know who to escalate to after the CPO?
- **K6 names scheduling as a partner.** Did scheduling have the migration in its plan, and did it affect them?
