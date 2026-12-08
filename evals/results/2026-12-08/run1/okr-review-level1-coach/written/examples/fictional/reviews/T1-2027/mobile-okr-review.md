# OKR review: Technician app (mobile), T1 2027

*Draft by the agent on 2026-12-08. Stance: coach (maturity level 1). A proposal for the team; the team decides what to change. Nothing in `objectives.csv` or `krs.csv` was edited.*

## Summary

- O2 is a strong first objective: a clear customer problem, a narrative an outsider can follow, a named top metric, and a direct link to P2 (which serves S1).
- K4 is a real outcome with a measured (A) baseline and is exactly what P2 says it will be judged by.
- Two changes would help most: make K5 an honest commitment, and add one KR that shows whether technicians actually see the checklist before arrival.

## O2: Technicians finish more jobs on the first visit

**Link up.** O2 serves P2 ("technicians who see the full checklist before arrival complete more jobs first time"), which serves S1. K4's target (70%) is P2's own "we'll know when". No gap between the objective and the strategy.

**Change 1: label K5 as what it is, a commitment.** "Launch offline mode for job checklists" is something the team will do, not a change in what technicians do. Written as an outcome, it gets checked for a baseline and cadence it can never have (this is what all three checker warnings on K5 are about). Milestones are fine in a first term; they just need to be labelled so nobody reads "shipped" as "worked".

Rewritten example (the team chooses the date; none is in the workspace):

| field | now | suggested |
|---|---|---|
| type | outcome | commitment |
| kr | Launch offline mode for job checklists | Offline job checklists available to all technicians |
| commitment_kind | (blank) | launch |
| due | (blank) | *team to set* |
| baseline, target, unit | blank, 1, release | blank |

**Change 2: add one KR between the release and the result.** K4 can move for reasons other than checklists, for example Scheduling's parts constraints (O1), which also attack the "missing parts" cause. If K4 rises, you won't know whether your checklist did it; if it doesn't, you won't know whether technicians ever opened it. The product strategy already names the leading indicator: *checklist completion before arrival*. Something like "Share of jobs where the technician opened the checklist before arrival from [baseline] to [target]" would tell you within weeks whether the bet is reaching technicians. No baseline is in the workspace, so I haven't proposed numbers. The team is instrumented, so it may be measurable before 4 January; if not, make it a *measure* commitment for this term.

## Questions for the team

1. K4 names Scheduling as a partner. What do you need from them this term, and is that work in their plan?
2. When do you expect offline checklists in technicians' hands? A late-April release leaves little of the term to see K4 move.
3. Your narrative says the top causes are missing information *and* parts, and parts prediction is out of scope. How much of the 9-point gap do you expect checklists alone to close?
4. NPS is listed as a top metric. Do you have a way to see technicians' or customers' NPS for this flow, or is it there as a long-term link?

<details>
<summary><code>bin/pom check examples/fictional</code> (findings for mobile)</summary>

```
warn   KR K5: outcome KR missing baseline, cadence, evidence_grade
warn   KR K5: starts with 'launch': this reads like an output; rewrite it as the change you expect, or make it a commitment
info   team mobile: 0 of 2 KRs are commitments (0%)
```

All three relate to K5's type and are addressed by Change 1. The workspace run had 0 errors and 3 warnings in total; the other warning (K8, C-grade baseline) belongs to the platform team.
</details>
