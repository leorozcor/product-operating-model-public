# OKR review: Scheduling, T1 2027 (draft for the team)

*Reviewed 2026-12-08, before the term starts on 2027-01-04. Maturity 3 in `pom.json`, so the stance is adversarial: this review argues the other side on purpose. It is a proposal. The team decides what to change, and nothing in `objectives.csv` or `krs.csv` has been edited.*

## Summary

1. O1 is well built. It has a clear narrative, a link to P1, measured baselines for K1 and K3, no commitments and start confidences already set. `bin/pom check` finds nothing wrong for this team.
2. The weak point is attribution. All three KRs could move without the constraints causing it, and none of them tests whether trusted schedules do what S1 bets on: more jobs done on the first visit and better retention.
3. Before 4 January, the team should define a "manual edit", hold K1 to a fixed group of accounts, upgrade K2 from B, and say what it owes Mobile (K4) and Platform (K6). Then freeze the start confidences.

## O1: Dispatchers trust the morning schedule enough to send it as it is

**Link up.** O1 serves P1 ("adding skills and parts constraints makes dispatchers stop reworking schedules"). P1 sits under the theme "Schedules dispatchers trust", which serves S1. The chain has a gap:
- S1 bets that **first-visit completion** drives retention.
- The theme bets that **dispatcher trust and time** drive renewal (graded B).

These are two different causal claims, and O1 serves only the second. One of two things is true:
- the strategy is missing a hypothesis along the lines of "dispatcher time saved drives renewal", with its own sign of being wrong, or
- O1 is missing the step that ties it to S1: skill- and parts-matched schedules lead to fewer second visits.

The CPO and the team should decide which. I lean towards the second, because the narrative's own explanation ("ignores skills and parts") is exactly what causes second visits under P2.

**Narrative.** An outsider can follow it. Two things are missing:
- What counts as a "manual edit".
- What share of today's edits are actually caused by skills and parts. The 14 shadowing sessions (A) show that dispatchers rebuild the schedule. Do they show why, edit by edit? If half the edits are about sickness, urgent jobs or customer time windows, then 55% may be out of reach even if P1 is true.

"Until they trust it, nothing else we build for them matters" is a strong claim with no evidence behind it. It flatters the plan. Either keep it as a belief and say what would disprove it, or drop it.

**Outputs disguised as outcomes.**
- K3 (accounts using auto-schedule weekly, 40 to 90) measures usage of a feature, not trust in it. It is the convenient platform event, not the dispatcher's completed job (belief 3.3). An account can press auto-schedule every morning and then rebuild the result by hand.
- Labelling K3 as a stretch is honest. But if it stays, it should be read as a reach metric, not as evidence for O1.

**KRs that could be hit without the objective being true.**
- **K1 (unedited schedules, 38% to 55%, A).**
  - *Mix effect.* K3 aims to more than double the number of accounts using auto-schedule. If K1 is measured across whichever accounts use it, the new accounts change the denominator. The team notes elsewhere that small accounts are easier. K1 could rise or fall because of who joined, not because the constraints work. Hold K1 to a fixed group of accounts (for example those active at the baseline), and report new accounts separately.
  - *Edits that move elsewhere.* A schedule can be "sent without edits" and then changed by phone or reassigned during the day. Live re-planning is explicitly out of scope, so those changes are invisible. Does the definition count changes made after sending?
  - *Giving up.* Dispatchers may stop editing because they gave up, not because they trust the schedule.
  - *Ask:* a definition in `kpi-definitions.csv` (that file is not in the workspace yet), plus one counter-measure, such as reassignments after sending.
- **K2 (dispatcher minutes in scheduling, 95 to 60, B).** This is the only KR with a B-grade baseline, so ask the questions behind the grade:
  - How was 95 obtained: a sample, a timer or self-reporting?
  - Can it be measured (A) before `baseline_due` on 2027-01-25?
  - If not, keep it graded B and say so at every check-in. Don't let a sampled number be read as a measured outcome at the term review.
  - Time spent "in scheduling" can also fall because the work moves to the phone, which is the same displacement risk as K1.
- **K3.** It can be hit without trust, as above.

**What result would show P1 is wrong, and does any KR measure it?**
- K1 measures P1's stated threshold, but not its cause. P1 is wrong if edits don't fall among accounts where the constraints are live, compared with accounts where they aren't yet.
- No KR or plan says how the constraints will be rolled out. A staged rollout (skills first, then parts, account by account) gives a comparison for free. Without it, a K1 rise can't be credited to P1, and a K1 miss can't be blamed on it.
- *Proposed addition, the team decides:* a frozen prediction per constraint, of the form "accounts with the skills constraint live show X points fewer edited schedules than accounts without it, within N weeks". I have not filled in X and N: that is the team's number to commit to, not mine.

**What would show the link to S1 is wrong?**
- Schedules become unedited, but first-visit completion on those schedules doesn't improve. No Scheduling KR looks at this. Mobile's K4 (first-visit completion, 61% to 70%, A) names Scheduling as a partner, which suggests the data exists.
- *Suggested:* split K4's measure by jobs on unedited versus edited schedules, and track that split here as a learning measure, even if it is not a KR.

**Commitment share.** 0 of 3 KRs are commitments, well under the 30% limit for level 3. But having no commitments hides real dependencies:
- **Mobile K4 and Platform K6 both name `scheduling` in `partners`, and nothing in Scheduling's OKRs shows that work.** What does Scheduling owe Mobile for first-visit completion? What does it owe Platform for the billing migration, which is due 2027-04-23? Is that capacity planned, or will it come out of O1? Unplanned partner work is one of the most common blockers. A migration landing in the same term as the parts constraint is the obvious collision.
- **Where does "parts on the van" data come from?** If it comes from the technician app or from inventory owned by another team, that team should be named in `partners` on K1, and the timing agreed now.

**Guardrail.** O1 is a `product` objective, so a guardrail is not required. Still, adding constraints makes generation heavier. `health.csv` already sets an upper limit of 5 s on p95 schedule generation time for this team. Either make that an explicit guardrail on O1, or agree that a breach will be raised at the gemba as a threat to K1. A slower schedule is a less trusted one.

**Top metrics.** No KR will show a change in net revenue retention within a four-month term. NPS: whose? Dispatchers, account owners or end customers? Say which. Otherwise the term review will have nothing to compare against S1's "we'd be wrong if retention doesn't differ".

**Where the plan flatters itself.**
- "Nothing else matters until they trust it" (see above).
- The cause of the edits is assumed rather than shown edit by edit.
- K1's target assumes the two constraints cover most edit reasons.
- K3 could make O1 look like it is succeeding through adoption.
- At level 3, ask for more evidence for the conclusions you like best.

**Start confidences.** Every KR has one: K1 yellow, K2 yellow, K3 red. Freeze them before 2027-01-04, with a commit that people can point to. Add any new frozen prediction (such as the per-constraint one above) before that date too. After the term starts, they are never edited.

## Questions for the team

1. What exactly is a "manual edit" for K1? Do changes after sending count? Where will the definition live?
2. Of the edits seen in shadowing, what share were caused by skills or parts? If you don't know, can you sample it before January?
3. Will K1 be measured on a fixed group of accounts, so that K3's new accounts don't move it?
4. How will skills and parts be rolled out? Can the rollout be staged, so that P1 can be told apart from everything else that changes this term?
5. How was K2's baseline of 95 minutes obtained? Can it be measured (A) by 2027-01-25?
6. What does Scheduling owe Mobile for K4 and Platform for K6, and is that work in your plan?
7. Who supplies the parts-on-the-van data? Should they be named as a partner?
8. Which result this term would make you say P1 is wrong? Would you write it down now?
9. Should the CPO add a hypothesis that dispatcher time drives renewal, or should O1 show its effect on first-visit completion?
10. Do you want p95 generation time as a guardrail on O1?

## Notes on the workspace

- `examples/fictional/README.md` describes Scheduling as maturity 2, but `pom.json` says 3. I followed `pom.json`. Whoever owns the level should reconcile the two. The level is not a score.
- The header dates in `strategy.md` (2026-12-10) and `product-strategy.md` (2026-12-15) come after today. `checkins.csv`, `actions.csv`, `decision-log.md` and `health.csv` hold rows dated in 2027. I did not use any of those rows as evidence. I only used the 5 s limit in `health.csv`, not its value.

<details>
<summary><code>bin/pom check examples/fictional --today 2026-12-08</code></summary>

```
warn   KR K5: outcome KR missing baseline, cadence, evidence_grade
warn   KR K5: starts with 'launch': this reads like an output; rewrite it as the change you expect, or make it a commitment
warn   KR K8: baseline graded C: measure it before the term starts
info   team scheduling: 0 of 3 KRs are commitments (0%)
info   team mobile: 0 of 2 KRs are commitments (0%)

0 errors, 3 warnings
```

For Scheduling, the only finding is the 0% commitment share (info). The warnings concern Mobile (K5) and Platform (K8).
</details>
