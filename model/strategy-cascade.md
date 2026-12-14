# Strategy cascade, both ways

*Serves: 4.1 strategy and OKRs refine each other; 4.2 strategy is a set of falsifiable bets; 3.11 strategic impact is explicit.*

## Down: from purpose to initiatives

```
Purpose and vision                    why we exist; changes rarely
  └─ Company strategy (multi-year)    where we play and how we win
       └─ Product strategy            the product bets that deliver it; reviewed every term
            └─ Yearly objectives      what must be true by the end of the year
                 └─ Term OKRs per team    outcomes for this term, with KRs
                      └─ Initiatives      hypotheses about how to move the KRs

Alongside, not inside:  operational health (health metrics, SLAs, BAU), monitored against limits
```

Every term objective names the strategy hypothesis it serves (`strategy_hypothesis` in `objectives.csv`). An objective that serves no hypothesis is an orphan: either the strategy is missing something or the objective is not strategic. Both are worth knowing.

## Term guidance from management

At the start of each term, before teams write OKRs, the management team gives them short written guidance: one page if that is enough, five at most. Product leadership drafts it with the technology lead; the management team edits and owns it. It replaces informal start-of-term direction; it is not another planning exercise. It covers:

1. **Link to strategy:** which company objectives this term serves, and why now.
2. **Bets:** three or four named bets, each with its share of the teams' attention.
3. **What we won't do:** two or three explicit exclusions, each with its reason. Saying what is not a focus is as useful as saying what is.
4. **Signals and horizon:** leading signals teams can move within the term, and the lagging results management will watch over a longer horizon. A bet that needs more than a term gets a learning commitment in measurable form and a continue, change or stop decision at the term review.

Teams still write their own OKRs against the bets and choose their own solutions. The test of the guidance is whether it changed any choice.

**Weighing a bet** (heuristic). For a consequential bet, talk through six questions rather than computing a score: how likely is it to work, how big is the benefit if it does, how long until we know, what does it cost in money, time and people, can we reverse it, and what does it enable or prevent later. Speed up for reversible bets; slow down for one-way doors.

**A test before the term starts:** "If every team hits its targets, how will the company be better positioned next year?" If nobody can answer in a sentence, the guidance or the OKRs have lost the strategy.

**AI bets go in the guidance like any other bet:** named, with a share of attention, a learning commitment that includes quality measures (not only usage), and a continue, change or stop decision at the term review. Leaving AI out of the guidance doesn't keep it out of the work; it only makes it invisible.

**Decision usefulness test.** Before finalising term guidance, identify at least one consequential choice it should help a team make differently: which problem to investigate, which investment to prioritise, or which otherwise attractive opportunity to defer.

At the term review, ask teams which decisions the guidance actually influenced. If virtually any existing initiative can be justified against the guidance, investigate whether leadership has communicated ambitions without making strategic choices.

Material new evidence or commercial urgency can justify revisiting priorities during the term. Make the displaced work and the reason for the change explicit. The planning cadence must not become a barrier to responding to reality.

**Distinguish three strategic uses of AI:** creating customer value through AI-enabled products, improving the product development system through AI-assisted work, and improving organisational decision-making and coordination. Evaluate each against its own outcomes, risks and economics. Do not treat tool adoption as evidence of customer value or organisational transformation.

## Up: from the work back to strategy

1. **Gembas** surface learning and blockers every week to month. Management answers blockers before the next gemba.
2. **Term reviews** test the term's frozen hypotheses against results and say which strategy hypotheses got stronger, weaker or untested.
3. **Strategy updates** happen once a term. Leadership accepts, rejects or parks each proposed change in `decision-log.md`, with the evidence grade behind it. The company strategy changes less often, but only with evidence.

If a full year passes and the product strategy has not changed at all, the term reviews are not reaching leadership. Treat that as a finding.

## Strategic, tactical, operational

These definitions are a proposal for this toolkit, not a standard. Adapt them to the company's language.

| Kind | What it is | Where it lives | How it is judged |
|---|---|---|---|
| **Strategic** | Choices about where we play and how we win, written as falsifiable hypotheses with a horizon | `strategy.md`, `product-strategy.md` | Did the evidence over several terms support the bet? |
| **Tactical** | Yearly objectives, term OKRs and initiatives that test and deliver the strategy | `objectives.csv`, `krs.csv` | Did the outcomes move, and what did we learn? |
| **Operational** | Running the business: health metrics, SLAs, support, maintenance (BAU) | `health.csv` | Is it inside its limits? |

Operational work is not put into OKRs by default, because a KR that only says "keep things running" hides the work it should explain. The exception is a **breached limit**: when a health metric leaves its range and stays out, fixing it can become a KR for the next term. `bin/pom report` lists breached health metrics as candidates.

A useful question in any review: how much of this team's capacity went to strategic, tactical and operational work last term, and is that the split leadership intended? (See belief 4.10, urgency displaces importance.)

## Strategy quality check

Use these questions when drafting or challenging a strategy.
They are prompts for judgment, not a scoring framework.

1. **Starting point:** What is true today, including inconvenient
   facts, capabilities and constraints?
2. **Strategic choice:** Which customers, problems and markets
   are we choosing, and which are we excluding?
3. **Differentiation:** Why would those customers choose us
   over their alternatives? What makes our advantage durable?
4. **Economics:** How does the customer value create or
   protect business value? Which assumptions must hold?
5. **Sequencing:** What is the smallest independently valuable
   step towards the longer-term ambition?
6. **Evidence:** What would indicate that our strategy is
   working, failing or in need of revision?
7. **Shared understanding:** Can the people expected to execute
   the strategy explain its choices, trade-offs and rationale
   in their own words?

A strategy need not answer every question with certainty.
Uncertainty should be explicit, owned and investigated.

Do not confuse an ambitious goal, a roadmap, a prioritisation
score or a list of initiatives with a strategy.

**Separate direction, destination and route.** Anchor strategy in customer problems and a defensible way to create value. Make the intended future experience tangible through a narrative, wireframe or North Star prototype at the fidelity appropriate to the decision. Sequence near-term investments according to what each step learns, delivers or enables. Revise the roadmap as evidence changes without automatically abandoning the strategic direction.

**Test whether outcomes compound into strategic advantage.** Ask what each investment enables next, whether the resulting capabilities reinforce one another and whether local improvements impose costs elsewhere in the system. Hitting every team's targets does not establish that the company is moving toward its intended strategic position.

For consequential strategic choices, examine probability, impact, feedback latency, cost, reversibility and second-order effects. Use these as prompts for judgment, not a weighted scoring formula. Record assumptions, alternatives, relevant evidence and conditions for changing course.

## Product strategy on one page

`templates/product-strategy.md` uses five parts for each strategic theme: the problem, the business value, the user value, the leading indicators, and what comes first and next. Keep it to a page per theme.
