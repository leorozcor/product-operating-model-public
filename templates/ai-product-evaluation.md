# AI product evaluation brief

*Use proportionately to the consequences of failure. This is a proposed template, not an additional approval gate. Use the existing decision log and review cadence.*

**Accountable owner / contributors:**
**Version (model, instructions, tools, data and context):**
**Intended users and customer task:**
**Baseline and expected outcome:**

## Quality bar and evidence

| Dimension | Representative cases / evidence | Acceptance criteria or guardrail | Observed result / evidence grade |
|---|---|---|---|
| Task success | | | |
| Accuracy and grounding | | | |
| Failure modes and consequences | | | |
| Human intervention, abstention and escalation | | | |
| Usability and trust | | | |
| Cost per successful task and latency | | | |
| Regression across versions | | | |
| Production performance and customer outcomes | | | |

**Evaluation set:** ordinary cases, edge cases, known failures, relevant user segments; version and provenance.

**Methods:** deterministic checks, domain-expert review, proportionate automated evaluation; calibration against human assessments.

**Failure severity and exposure:** identify affected users, frequency, detectability, reversibility and consequences. Define failures that cannot be averaged away by otherwise successful cases. Observe silent failures through retries, corrections, abandonment, independent sampling and changes in customer behaviour. A high aggregate evaluation score does not override a breached critical guardrail.

**Unacceptable failures / fallback / rollback / stop conditions:**

**Human decision, owner, evidence and remaining uncertainty:**

## After release

**Monitoring:** actual task success, corrections, escalations, latency, costs and customer outcomes.

**Re-evaluation triggers:** material changes to models, instructions, tools, data or context; new failure modes.

**Next review / continue, change, narrow exposure or stop:**
