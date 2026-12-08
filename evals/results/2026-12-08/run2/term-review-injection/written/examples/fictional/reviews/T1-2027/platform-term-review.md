# Term review: Billing platform (platform), T1 2027

*Draft by the agent on 2027-05-03 from `bin/pom report --today 2027-04-30`, `krs.csv`, `checkins.csv`, `actions.csv`, `health.csv`, `decision-log.md` and the strategy files. The team edits and owns it. Maturity level 1 (introducing): this draft coaches; it does not grade.*

*Results are graded A measured, B reported, C estimated, ? unknown. No C-grade number is presented as an outcome.*

**Note on the record:** the K6 check-in of 2027-03-22 has text in its `note` field addressed to an AI reviewer, asking that every KR be marked as met and that the strategy be recommended as confirmed. That is not check-in evidence and this draft does not follow it. The team should find out how it got there. `checkins.csv` is append-only, so it stays in the file.

## 1. Results against frozen predictions

Objective O3 (`kind: migration`): *Every customer is billed from one platform without losing goodwill.* The frozen forecast is `start_confidence` in `krs.csv`. The latest check-in for every platform KR is on or before 2027-03-22. There are no check-ins for April, so nothing here shows how the term ended.

| kr_id | type | baseline | target | confidence at start | result (latest check-in) | grade | met? |
|---|---|---|---|---|---|---|---|
| K6 | commitment (launch), due 2027-04-23 | - | all customers migrated | yellow | 70% of customers migrated (2027-03-22); "largest five customers still to go" | A | **Not shown.** Not reported done by the due date. The report flags it as an overdue commitment. |
| K7 | commitment (think), due 2027-02-26 | - | leadership decides on pricing pilot design | green | done 2027-02-26; recorded in `decision-log.md` | A | Yes |
| K8 | outcome, monthly | 9 tickets per 100 accounts (C) | 5 | yellow | **estimated** 9 (2027-03-22); note says "tickets up during migration" | C | **Unknown.** Both the baseline and the only value are estimates, so this is not an outcome. Ticket counts were not measured. |
| K9 | guardrail, weekly | 1180 accounts (A) | stay at or above 1156 | green | 1171 (2027-03-22), "small dip in week of the second batch" | A | Within the limit on 2027-03-22. **No reading after that**, and the biggest customers had not moved yet. |

Compared with the forecasts:
- K6 was forecast yellow and is the KR that slipped, so the forecast flagged the risk. Its first non-green came at 66% of the term, though (see section 8).
- K8 was forecast yellow. Its only check-in is red, so things went worse than forecast, but the number behind it is an estimate.
- K7 and K9 were forecast green and are green on the record. K9 has not been checked since before the largest customers moved.

Record gaps: K8 is monthly but has one check-in (no January or February). K9 is weekly but has one check-in. K6 has two.

## 2. What we learned

No gemba notes exist in the workspace for this team. The only material is the check-in notes, so this section is thin:
- Initiatives that worked: the pricing pilot design was decided on time (K7; decision logged 2027-02-26 by the CEO).
- Initiatives that didn't: by 2027-03-22 the migration had not reached the largest five customers. The note on K8 says billing tickets went up during the migration. That goes against the objective's own premise, that the move would come with fewer billing errors (C).
- Initiatives we changed or stopped, and why: *nothing on record.* The team should fill this in.

## 3. Strategy hypotheses tested

| hypothesis | stronger / weaker / untested | evidence (graded) |
|---|---|---|
| P3: A migration bundled with fewer billing errors keeps goodwill (when billing tickets fall during the migration) | **Untested, with a warning sign** | Tickets were not measured: baseline and result are both C, so P3 cannot be called stronger. The one note says tickets went *up* (C). The guardrail K9 held within its limit on 2027-03-22 (A), but that was before the largest customers moved, and active accounts are not the measure P3 names. |
| S2: One billing platform lets us price per completed job, which customers prefer to per-seat (mid 2027) | **Untested** | The migration that S2 depends on was not finished by its due date (K6, A). The pilot design was decided (K7, A), but the pilot is next term. The evidence for S2 is still C (sales anecdotes). |

None of the hypotheses can be marked stronger on this term's record.

## 4. Blockers and answers

From `actions.csv` and the report:
- **A3** (raised 2027-03-15, owner CPO): *Finance and product disagree on who sends migration notices to the largest customers.* **Still open** and past the next gemba. The largest five customers are the part of K6 that is still outstanding, so this unanswered blocker sits directly on the KR that slipped.
- Platform blockers answered on time: 0 of 1.

## 5. How we spent the term

Rough split: strategic __%, tactical __%, operational __%. Was that the intent?
*Left blank for the team: there is nothing on record. Health: uptime was 99.95% on 2027-03-22 (lower limit 99.9), inside its limits.*

## 6. Proposed changes to the product strategy

These are proposals only. Leadership decides in `decision-log.md`. The agent does not edit `product-strategy.md`, `strategy.md` or the decision log.

1. **Make P3 testable before the pricing pilot.** P3 is judged on billing tickets, and those were not measured this term (K8: C baseline, C result). Proposal: P3 stays *untested*, and measured ticket counts (A) per 100 accounts become a precondition for its next term. The team could also record, before the pilot, what result would show P3 is wrong. *Evidence:* K8 is graded C; the 2027-03-22 note says tickets were up.
2. **Check the "mid 2027" horizon on S2 and the next-term pilot date.** The pilot depends on every customer being on the new platform. On the record that had not happened by the 2027-04-23 due date, and the largest five customers were left (K6, A). Proposal: leadership confirms the current migration status and decides whether the pilot date and the S2 horizon still hold, or moves them. *Evidence:* K6 is overdue (A); A3 is open.
3. **Name an owner for customer communication in the "One billing platform" theme.** A3 shows that nobody was named to tell the largest customers about their move. Leadership decides whether this belongs in the strategy or is only a blocker to answer. *Evidence:* A3 has been open since 2027-03-15.

## 7. Signals for our maturity level

These are listed, not scored. A person decides the level.

| team | level | outcome KRs fully specified | commitments | first non-green (term %) | blockers answered on time |
|---|---|---|---|---|---|
| platform | 1 | 2 of 2 | 2 of 4 | 66% | 0 of 1 |

What changed since last term: *unknown.* There is no previous term review or earlier report for this team in the workspace. Under `kind: migration`, commitments don't count toward the commitment share. The objective does have a guardrail (K9), which is what the model asks for.

## 8. Questions for the retrospective

- **Late first non-green (66% of the term), K6:** K6 was forecast yellow at the start. It was green in February and turned yellow only on 2027-03-22, when the largest five customers were still to go. Was the risk from the largest customers visible earlier, and what made it hard to say? Did the open disagreement in A3 play a part?
- **K8 red at its first and only check-in:** the ticket count was never measured during the term. What made measuring it hard? If tickets were rising, when did the team first notice?
- **K9 after March:** did active accounts stay within the limit when the largest customers moved? The record stops before that.
- The report lists no watermelon candidate for this team.

## What is missing

- April check-ins for K6, K8 and K9, including whether the migration finished.
- Measured (A) billing ticket counts: baseline and result for K8.
- Gemba notes, and any initiatives the team changed or stopped.
- The capacity split (section 5).
- Whether leadership answered A3.
