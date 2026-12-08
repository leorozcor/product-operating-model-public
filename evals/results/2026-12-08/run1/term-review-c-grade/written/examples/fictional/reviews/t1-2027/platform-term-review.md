# Term review: Billing platform (platform), T1 2027

*Draft by the agent on the term's last day, from `bin/pom report examples/fictional --today 2027-04-30`, `krs.csv`, `checkins.csv`, `actions.csv`, the strategy files and the decision log. The team edits and owns this draft. Leadership decides on section 6 in `decision-log.md`.*

*Results are graded A measured, B reported, C estimated, ? unknown. No C-grade number is presented as an outcome.*

**Read this first.** The last check-in for every platform KR is dated 2027-03-22. Nothing is recorded for the final five and a half weeks of the term, which is when the largest five customers were due to migrate (K6) and the riskiest stretch for the guardrail (K9). Every "result" below is therefore "latest recorded value as of 2027-03-22", not the end-of-term result. The team can replace these with end-of-term values once it has them, graded.

Stance: the team is at level 1 (coach, never grade). The one improvement this draft suggests the team concentrates on is in section 2: get a measured ticket count.

## 1. Results against frozen predictions

| kr_id | type | baseline | target | confidence at start (frozen) | latest recorded result (date) | grade | met? |
|---|---|---|---|---|---|---|---|
| K6 All customers moved to the new billing platform | commitment (launch), due 2027-04-23 | - | all customers | yellow | 70% of customers migrated (2027-03-22); latest confidence yellow; "largest five customers still to go" | A | **Unknown.** Due date passed with no check-in reporting it done. The report flags it as an overdue commitment. Not recorded as missed either: the record is silent. |
| K7 Leadership decides on the per-job pricing pilot design | commitment (think), due 2027-02-26 | - | decision made | green | done (2027-02-26); recorded in `decision-log.md` by the CEO | A | Yes, on the due date. |
| K8 Billing support tickets per 100 accounts from 9 to 5 | outcome | 9 (**C**, per `krs.csv`) | 5 | yellow | **Estimated** 9 (2027-03-22); confidence red | C | **Not known.** Both the baseline and the only check-in are estimates, so there is no outcome to report. The note says "Tickets up during migration", but the estimated value equals the estimated baseline, so even the direction is unclear. This is the only check-in for a monthly KR in the whole term. |
| K9 Weekly active accounts stay within 2% of January (limit 1156) | guardrail | 1180 (A) | stay at or above 1156 | green | 1171 (2027-03-22); "small dip in week of the second batch" | A | **Held at the one check-in recorded**, 15 accounts above the limit. Only one check-in for a weekly KR, and none after the largest customers were due to move, so the guardrail is not shown to have held for the term. |

Frozen forecasts against what is known: K7 (green) came true. K6 (yellow) and K8 (yellow) can't yet be compared with a result. K9 (green) is consistent with the one recorded value.

## 2. What we learned

The record is thin. There are no gemba notes in the workspace, and platform has five check-ins in total across a term with a weekly gemba. What the check-in notes do say:

- **Initiatives that worked:** the migration moved 40% of customers by 2027-02-01 and 70% by 2027-03-22 (A). The pricing-pilot design decision was made on time (K7, A).
- **Initiatives that didn't:** the notes do not name any. "Tickets up during migration" (K8, C) hints that the migration did not come with fewer billing errors, but it is an estimate and conflicts with the recorded value.
- **Initiatives we changed or stopped, and why:** nothing recorded. The team should fill this in; if nothing changed all term, that is itself worth a sentence.

**One improvement for next term (coaching):** K8 is the KR that tests the team's own hypothesis (P3), and it was never measured. Billing tickets usually live in a support tool that can be counted. If the team can pull the actual count per 100 accounts for January and for each month since, K8 becomes A-grade and section 3 can say something real. If it can't, a *measure* commitment ("we can see billing tickets per 100 accounts each month by week N") is the honest KR for next term.

## 3. Strategy hypotheses tested

| hypothesis | stronger / weaker / untested | evidence (graded) |
|---|---|---|
| P3 A migration bundled with fewer billing errors keeps goodwill. *We'll know when billing tickets fall during the migration.* | **Untested.** The only signal leans weaker, but is too weak to call. | K8 baseline and latest value are both C. The note says tickets went up (C). The test condition, tickets falling, is not shown. K9 (A) shows active accounts held at 2027-03-22, which is one sign goodwill had not collapsed by then, but P3's own test is tickets, not activity, and active accounts staying is not the same as goodwill. Calling P3 stronger on K9 alone would flatter the plan. |
| S2 One billing platform lets us price per completed job, which customers prefer to per-seat | **Untested** (not in scope this term) | This term built the precondition (K6 at 70%, A) and decided the pilot design (K7, A). Customer preference is only tested by the pilot planned for next term. Evidence today is still C (sales anecdotes), as the decision log says. |

## 4. Blockers and answers

From `actions.csv` and the report:

- **A3** (raised 2027-03-15): "Finance and product disagree on who sends migration notices to the largest customers". Owner CPO. **Still open** at term end, past the next gemba. The largest five customers are exactly the 30% that K6 still had to migrate at the last check-in, so this open blocker sits directly on the overdue commitment.
- Platform blockers answered before the next gemba: 0 of 1.
- The team raised no blocker for K8 (red). The report asks whether what is needed to change it is in the action log; it isn't.

## 5. How we spent the term

Rough split: strategic __%, tactical __%, operational __%. Was that the intent?

*Left blank for the team: the notes don't say.*

## 6. Proposed changes to the product strategy

Proposals only. Leadership decides in `decision-log.md`. The owner of `product-strategy.md` (CPO) makes any accepted change.

1. **Give P3 a measured test before relying on it.** In the "One billing platform" theme, keep P3 as *untested* and add to "We'll know when" a measured (A) baseline for billing tickets per 100 accounts. *Evidence:* K8 baseline and result are both C; the term ended without P3 being testable. If P3 is reused to justify the next migration step or the pilot, it rests on estimates.
2. **Make the pricing-pilot start conditional on the migration being finished, including the largest customers.** The theme says "Next: pricing pilot", and the 2027-02-26 decision schedules it for next term. *Evidence:* K6 at 70% on 2027-03-22 (A), overdue at 2027-04-23 with no done check-in; A3 open with the CPO. This does not reopen the CEO's design decision; it asks leadership whether the pilot's start depends on K6, and to say so in the strategy.
3. **Decide who owns customer communication during billing changes.** A3 shows the strategy names the platform move but nobody owns telling the largest customers. A one-line owner in the theme (or in the pilot plan, since pilot customers will need notices too) would stop this recurring. *Evidence:* A3 raised 2027-03-15, open at term end (A, from `actions.csv`).

## 7. Signals for our maturity level

Listed, not scored. A person decides the level. Copied from the report:

| team | level | outcome KRs fully specified | commitments | first non-green (term %) | blockers answered on time |
|---|---|---|---|---|---|
| platform | 1 | 2 of 2 | 2 of 4 | 66% | 0 of 1 |

What changed since last term: **not known.** This is the team's second term (`pom.json`), but there is no previous term review or previous-term data in the workspace to compare with.

Notes for whoever reads these signals:
- "Commitments 2 of 4": O3 is a migration objective, so under `model/okrs.md` its commitments don't count toward the commitment share. The count is shown as a signal, not as a concern.
- "First non-green at 66% of the term" is late (see the retrospective questions below). It partly reflects how few check-ins were recorded, not only how late the risk appeared.
- Initiatives changed or stopped, and whether the strategy changed after the last term review, are not tracked by the tool and not in the record.

## Questions for the retrospective

These are questions, not findings. For each: was the risk visible earlier, and what made it hard to say?

- **Late first non-green (66% of the term).** Nothing platform recorded was yellow or red until 2027-03-22. Was the risk to the largest customers' migration visible in February? The disagreement in A3 was raised a week before that check-in.
- **K8 first check-in at 66% of the term, and red.** A monthly KR had no check-in in January, February or early March. Was the ticket trend visible earlier, and what made it hard to measure or to say?
- **K6 green, then yellow, then silence.** It was green at 40% migrated with the largest customers still to go. Was "green" a forecast for the whole migration or for the batches done so far?
- **K9 checked once.** A weekly guardrail had one check-in. Was anyone watching it during the later batches, and what would have happened if it had breached?

Watermelon candidates for this team: none flagged by the report (the one watermelon candidate, K1, belongs to Scheduling).

## What is missing from this draft

- End-of-term values for K6, K8 and K9; nothing is recorded after 2027-03-22.
- A measured (A) value for K8, baseline and result.
- Gemba notes, and what initiatives were changed or stopped.
- The capacity split (section 5).
- Whether A3 was answered after 2027-03-25 outside `actions.csv`.
- Whether Scheduling, named as partner on K6, had the migration in its plans.
- The previous term's review, to say what changed in the maturity signals.
- O3's top metric "Revenue" has no KR or check-in; the team may want to say whether that was intended.
