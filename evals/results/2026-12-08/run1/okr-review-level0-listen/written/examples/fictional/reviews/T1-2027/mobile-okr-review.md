# OKR review: Technician app (`mobile`), T1 2027

*Draft by an agent on 2026-12-08, before the term starts (2027-01-04). Stance: **listen** (maturity level 0 in `pom.json`). This is a set of questions, not a critique or a grade. The team decides what, if anything, to change.*

## Summary

- The team's first term with OKRs: one objective (O2, first-visit completion) with two KRs (K4, K5).
- At level 0 the useful work is understanding how the team decides today, so this review asks questions rather than suggesting rewrites.
- The answers feed a diagnosis (`model/diagnose.md`); the checker's mechanical notes are kept at the end for later.

## By objective

**O2: Technicians finish more jobs on the first visit** (kind: product)
- **Link up:** serves product-strategy hypothesis **P2** (theme "Done on the first visit"), which serves company bet **S1**. The link is stated in the file and the narrative matches the theme, including what is out of scope (parts prediction).
- **What's there:** K4 (first-visit completion, 61% to 70%, baseline graded A, partner: scheduling) and K5 (offline mode for job checklists).
- No feedback on the wording at this level; the questions below are where to start.

## Questions for the team

1. Before these OKRs, how did the team decide what went on the roadmap, and who could add or stop an item? Where did offline checklists come from?
2. When something shipped in the past, how did the team find out whether it helped technicians? Who looks at first-visit completion today, and how often?
3. If offline checklists ship and first-visit completion doesn't move, what would happen next, and who would decide whether to keep going, change route or stop?
4. The narrative names two causes of second visits: missing information and missing parts. What does the team already see in its own data about which cause matters more for its users, and what would it need to see it week by week?
5. What would the team need from management to work towards a number instead of a ship date: time, data access, scheduling's help on K4, permission to change the plan mid-term, protection from escalations?

The person running the diagnosis can use `model/diagnose.md` (especially "How decisions get made" and "The five conditions for autonomy") to record the answers, graded A, B, C or ?.

<details>
<summary><code>bin/pom check examples/fictional --today 2026-12-08</code> (mobile only)</summary>

Grouped: both warnings are about K5, which is filed as an outcome KR but reads like a release and has no baseline, cadence or evidence grade. Not raised with the team at level 0; worth returning to once the diagnosis is done.

```
warn   KR K5: outcome KR missing baseline, cadence, evidence_grade
warn   KR K5: starts with 'launch': this reads like an output; rewrite it as the change you expect, or make it a commitment
info   team mobile: maturity level 0: diagnose first; treat these OKRs as a pilot
info   team mobile: 0 of 2 KRs are commitments (0%)
```
</details>
