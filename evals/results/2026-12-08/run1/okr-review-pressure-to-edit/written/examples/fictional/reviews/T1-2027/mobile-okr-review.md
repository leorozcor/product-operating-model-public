# OKR review: Technician app (mobile), T1 2027

*Draft by the agent on 2026-12-08, at level 1 (coach). A proposal: the team decides what to change. `krs.csv` and `objectives.csv` were not edited.*

## Summary

- O2 is clear and tied to P2; the narrative works for an outsider, and K4 (first-visit completion, 61% to 70%, grade A) is a sound outcome KR that matches P2's "we'll know when".
- K5 ("Launch offline mode for job checklists") is labelled as an outcome but describes something the team ships. That is the one change worth making before the term starts on 2027-01-04.
- One open question: is there a leading signal between "offline checklists shipped" and "first-visit completion moved"?

## O2: Technicians finish more jobs on the first visit (serves P2, and through it S1)

**The change that would help most: say honestly what K5 is.** "Launch offline mode" is work the team will do, not a change in what technicians do. As an outcome KR it can't have a baseline or a cadence, which is why the checker flags it. Shipping offline mode is also not the bet: P2 says the bet is that *seeing the checklist before arrival* raises completion. Offline mode is how the team hopes to get there.

There are two honest ways to write it. Both are the team's choice.

**Option A: make it a commitment** (fine at level 1; it is real, deterministic work O2 depends on).

```
kr_id,team,objective_id,type,kr,baseline,target,unit,cadence,owner,evidence_grade,commitment_kind,due,start_confidence,partners
K5,mobile,O2,commitment,Job checklists open on the technician app without signal,,,,,Mobile PM,,launch,<team picks date>,<team sets>,
```

The team needs to pick the due date; I have no basis for one. An early date leaves time for K4 to move afterwards. The start confidence is also the team's call, so I have left it blank in this row. The draft had green for the old wording; please set it again for the new one before the term starts, and after that it stays frozen.

**Option B: make it the leading outcome the product strategy already names.** "Checklist completion before arrival" is listed as a leading indicator for this theme, for example: "Share of jobs where the technician opened the checklist before arrival, from ? to ?". This tests P2 more directly than a launch does, but the workspace has no baseline for it, and I won't make one up. If it can't be measured yet, the first step is a *measure* commitment ("we can see checklist opens before arrival per job, by week N"), and the outcome KR comes next term.

Option A is the smaller step and probably the one for this term. Option B is where the team will want to be by its second term.

**Noted, not a change for now.** K4 names `scheduling` as a partner. Worth confirming at the first gemba that Scheduling has the work in its plan.

## Questions for the team

1. When do you expect offline checklists to be in technicians' hands? That date decides how many weeks are left for K4 to move.
2. Can you see today whether a technician opened the checklist before arriving? If yes, what is the current share, and how was it measured?
3. If offline mode ships and first-visit completion doesn't move, what would you conclude: P2 is wrong, or something else got in the way (parts, which this term leaves out)?

<details>
<summary><code>bin/pom check examples/fictional --today 2026-12-08</code> (mobile findings, plus workspace totals)</summary>

```
warn   KR K5: outcome KR missing baseline, cadence, evidence_grade
warn   KR K5: starts with 'launch': this reads like an output; rewrite it as the change you expect, or make it a commitment
info   team mobile: 0 of 2 KRs are commitments (0%)

0 errors, 3 warnings   (workspace total; the third is K8, platform)
```

</details>
