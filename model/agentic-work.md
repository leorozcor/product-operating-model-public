# Agentic product work: optional execution pattern

*Status: proposed pattern; not an implemented command.*

Agentic execution is not a replacement for product
strategy, discovery, team ownership or the existing
operating model.

It is a way to delegate bounded work while preserving
evidence, decision rights and the ability to stop.

## The loop

Outcome → evidence agreed → brief → human authorization
→ bounded execution → independent review → mechanical
checks → human decision → observe results → learn

## Before an agent acts

The owner defines:
- The customer or business outcome.
- The proposed change and its boundaries.
- Evidence that would justify proceeding.
- Acceptance criteria and tests.
- Data access and permitted tools.
- The decisions reserved for humans.
- Conditions that require stopping.

Write the brief as engineered context: one concise, coherent definition of the problem and target customer, the intended outcome and its leading evidence, non-goals, constraints, what is already decided and what is still open, and where useful a prototype that shows rather than describes. Both failures are common: too vague, so the agent guesses; too much, so the intent drowns in noise. More words are not more context.

**Distinguish intentional, incidental and open decisions.** Preserve deliberately agreed product choices. Review generated details that were not explicitly chosen, rather than treating them as commitments. Resolve material open decisions through evidence or the appropriate accountable person. Iterate written intent and working prototypes together so that each exposes ambiguities in the other.

An agent may challenge the brief, but it cannot
authorize itself to expand its scope.

## Separate responsibilities

A builder proposes or implements the change.

An independent reviewer checks the output against
the original brief, actual evidence and relevant risks.

Mechanical tests enforce deterministic requirements.
Reviewers must not represent skipped or unavailable
checks as passing.

The owner decides whether the work proceeds.

## Three kinds of evidence

1. **Execution evidence:** tests passed, a build completed,
   the required review occurred.
2. **Product evidence:** the change works for the intended
   user, under realistic conditions.
3. **Outcome evidence:** customer or business behaviour
   changed in the intended direction.

Execution evidence is necessary for some changes,
but it does not establish product or business impact.

## Stop conditions

Stop and escalate when:
- The objective or acceptance criteria are unclear.
- Required evidence or checks are unavailable.
- The task requires unapproved access or spending.
- Sensitive data, credentials or protected files
  would be exposed.
- A change exceeds the authorized scope.
- Independent review finds a material unresolved risk.

The inability to proceed safely is an outcome to
report, not an error to conceal.

## From a mistake to durable learning

Record the failure and its source.

Decide whether it reflects a recurring failure mode.
If so, add the smallest useful regression check and
test it against the original failure and a clean case.

Do not accumulate rigid rules for isolated mistakes.
A new rule can introduce new failure modes of its own.

## Knowledge and deployment

Separate knowledge portability from organisational deployability and absorption. Maintain canonical knowledge rather than duplicating it across AI tools. Before deployment, establish permitted tools, access, data boundaries, sponsorship and the organisation's ability to act on recommendations. Portability does not confer permission.

### Legacy knowledge, context and judgment

A practitioner reported that AI-assisted code understanding helped engineers work across previously unfamiliar legacy systems. This is a reported observation, not a measured productivity result or a reason to treat engineers as interchangeable. Treat improved flexibility as a hypothesis: compare onboarding time, review burden, defects, operational resilience and continuity of ownership before and after a pilot.

Maintain accessible architecture, decisions, customer and business context. Use approved tools and require appropriately experienced human review of generated explanations and changes. Preserve accountable team ownership, security, testing and release gates. Use AI to reduce knowledge bottlenecks, not to justify fragmenting discovery from delivery or optimising lines of code.

## Evaluate AI-powered products separately from agent execution

Before releasing a consequential AI capability, define the intended customer task, the quality threshold, representative evaluation cases, unacceptable failure modes and required human intervention.

Maintain a versioned evaluation set that includes ordinary cases, edge cases and known failures. Combine deterministic checks, domain-expert review and proportionate automated evaluation. Calibrate automated judgments against human assessments.

Re-evaluate material changes to models, instructions, tools, data and context. Monitor actual task success, corrections, escalations, latency, cost and customer outcomes after release. Define rollback, fallback and stop conditions before deployment.

Product, engineering, design and relevant domain specialists jointly own evaluation quality. Passing an evaluation is evidence of readiness within its tested boundaries, not proof of customer or business value. See [evaluation brief](../templates/ai-product-evaluation.md).

## Treat organisational context as a maintained product capability

Assign ownership to strategically important knowledge, including customer evidence, product strategy, architectural decisions, domain rules and evaluation cases. Make provenance, freshness, permissions and unresolved contradictions visible.

People and agents should retrieve relevant, authoritative context rather than repeatedly reconstructing it. Capture consequential new learning through reviewed updates to the existing sources of truth.

Do not assume that centralising all information improves judgment. Preserve domain ownership, access boundaries, alternative perspectives and the ability to challenge established knowledge.

## Treat AI-enabled team design as an organisational experiment

Compare alternative team configurations against a meaningful baseline using decision latency, time from hypothesis to customer evidence, customer outcomes, quality, review burden, operational reliability, cognitive load and total cost.

Preserve accountable ownership of the complete product lifecycle and access to the necessary expertise. Reduce handoffs where evidence supports doing so, but do not infer that specialist knowledge or independent review has become unnecessary.

Establish conditions for expanding, adapting or reversing the experiment before changing critical organisational structures.

## Boundaries

- Human ownership of strategy and OKRs is unchanged.
- This pattern does not authorize autonomous GitHub
  writes, merges or external actions.
- The existing approval and confidentiality rules
  take precedence.
- Use a disposable environment and independent review
  before testing third-party execution frameworks.

## Origin

Adapted conceptually from Saielle DaSilva's
ProductTank Global talk (18 November 2026) and the
public Dualtrack architecture. No source code imported.

## Start with a non-critical team

Pilot AI ways of working in a team whose work is not critical to operations, learn there, then roll out. The right team shape is still being discovered: some teams work as a few AI-assisted builders with design, engineering and product backgrounds, some around one strong builder, and some go back to their earlier shape. Expect to try more than one and to see which fits the people, the environment and the business.

Watch cognitive load and context, not only output. Working with agents for long stretches is tiring, and teams that carry too much context in their heads burn out. Shared, maintained context (strategy, decisions, product principles) that agents can read reduces the load on people.
