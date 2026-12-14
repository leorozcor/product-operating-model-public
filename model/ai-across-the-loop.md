# AI across the loop

*Status: synthesis of the beliefs in section 6 and of practice so far. Points marked (hypothesis) are not yet tested with a team.*

The model doesn't need an AI layer on top. Each existing practice says what changes when building is cheap. The thesis is at the top of `BELIEFS.md` section 6.

For the executive overview of strategy, organisation and investment, see [AI-enabled operating model](ai-enabled-operating-model.md). This page covers practical implications across the loop; specialist model pages remain the authoritative operational guidance.

## AI in how we work

| Practice | What changes with AI | Watch for |
|---|---|---|
| Strategy and term guidance | AI bets are named like any other bet, with a learning commitment and quality measures (`strategy-cascade.md`) | AI as a theme without a customer problem |
| Discovery | Value risk can be tested in hours: a prototype changed during the customer conversation shows behaviour, not imagined answers. A shared research memory makes past evidence searchable | AI summaries and "synthetic users" treated as evidence: grade them C at most until checked against real behaviour. A research memory is only useful if citations, dates and segments survive the summary |
| Data and analysis | Queries, segment cuts and first explanations take minutes | Cheap, confident analysis. Keep observation, explanation, test, decision and learning apart; judge data work by the decisions it changes |
| OKRs | Measure outcomes, never throughput | The throughput illusion: more shipped, nothing better. Ask "what did we choose not to build even though it was cheap?" |
| Delivery | Bounded agent work under a brief (`agentic-work.md`); intermediate builds reviewed while corrections are cheap; decision rights written down for people and for agents | Review effort moving to fewer, more tired people; the PM becoming an approver of every detail |
| Gembas | Ask what AI made faster and what it made worse | Cognitive load and context overload |
| Term review | Did cheaper building change any decision, or only the volume? | Counting AI usage as success |

## Build more, ship less

With cheap building, the product manager's question moves from *is this worth building?* to *is this worth shipping?*: a curator, not only a prioritiser. Try more, discard more, and release only what customers value. Don't turn freed capacity into automatic backlog clearance: reinvest it in discovery, quality, refinement and technical health. It can be rational to ship less than was built.

## AI in what we build

AI in what we build is a different question from AI in how we build. For an AI feature, the four risks sharpen:

- **Value:** does the output actually help the user decide or act?
- **Usability:** can users judge when to trust it?
- **Feasibility:** does it meet the quality bar, shown by evaluations agreed before launch? The evaluations are the acceptance criteria (hypothesis).
- **Viability:** cost per use, data rights and regulation, for example the EU AI Act (hypothesis: check what applies).

Add guardrail KRs for wrong or harmful output. Keep a human in the loop where an error is costly or hard to reverse.

**Quality is the product, scope is negotiable.** A small dependable AI feature beats a grand untrustworthy one.

- **A demo proves little.** One good interaction says nothing about reliability across the range of real inputs. Test with varied cases and grow the evaluation set from real use after release.
- **Behaviour can change without a release.** A new model, prompt or knowledge source changes it, and so can a world that moves on while the model doesn't. Evaluate continuously, not once at launch.
- **Watch for silent failure.** A plausible but wrong answer rarely becomes a bug report: users re-check, redo the work elsewhere or quietly stop trusting it. Read four kinds of signal together: operational (is it working?), behavioural (retries, abandonment, rework), what users say, and human judgement of whether it is good enough.
- **Autonomy in proportion to risk.** When an agent acts for a user, decide when it should ask, when it may assume and when it must get approval. For irreversible or consequential actions, "assume and finish" is not a safe default.
- **Design the unit economics in.** Inference and tool costs grow with use; more use isn't automatically more value.

**Agents can reproduce the organisation's unresolved contradictions.** Conflicting policies, incentives, knowledge sources and instructions can produce inconsistent AI behaviour. Before treating this as a prompt-engineering problem, identify whether the organisation has made the underlying decision. Maintain coherent policies, explicit precedence, accountable decision owners and evaluations that expose contradictory behaviour.

## A quality bar set by consequence, not by enthusiasm

Decide in advance when AI-produced work is good enough to ship:

- **Reversible and low-stakes:** use proportionate checks and pre-agreed human decision rights.
- **Touches customers or money:** add review appropriate to the consequences of failure.
- **Irreversible, safety-critical or regulated:** require explicit authorization from the accountable person and any applicable formal approvals.

The extent of autonomy depends on the decision's scope, risk and recoverability. Mechanical checks do not themselves confer release authority.

## Measure adoption honestly

Count time from idea to evidence, decisions changed and quality held, not prompts sent or seats licensed. Keep AI cost (models, tokens, tools) as its own visible line in the budget (`finance-and-funding.md`).

*Credits: see `sources.md`.*
