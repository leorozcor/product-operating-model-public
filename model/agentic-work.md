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
