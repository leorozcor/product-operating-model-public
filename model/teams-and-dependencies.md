# Teams, decision boundaries and dependencies

*Serves: BELIEFS 2.3 (conditions for autonomy), 3.9 (cross-functional accountability), 4.9 (authority follows the value model), and the strategy-to-OKR loop.*

## The team is the unit of accountability

Product, Engineering and Design are peers in solving a customer and business problem, not departments passing work down a chain. The team owns the outcome together; relevant technical, design, commercial, data and operational expertise should influence the decision while it is still open. People can have different responsibilities without creating a hierarchy of whose evidence counts.

A team's mission and decision space must be explicit. Leadership sets strategic direction, constraints, investment boundaries and cross-team trade-offs; the team ordinarily chooses how to investigate and solve the problem inside those boundaries. A named accountable person makes a decision when a choice crosses the agreed boundary or is materially irreversible. A PM is not a substitute for the judgment of engineers, designers or domain specialists.

**Constraints rather than prescribed solutions.** Leadership should communicate the problem, intended outcome, success measures and genuine boundaries, while leaving teams meaningful freedom to investigate and choose solutions. Distinguish non-negotiable requirements from assumptions and preferences. A set of constraints that leaves only one acceptable solution should be recognised as a prescribed solution, regardless of its label. Teams must be able to challenge constraints through evidence and escalate those beyond their authority. This is a practical interpretation of Jim Morris's constraints-versus-requirements distinction (LinkedIn post supplied 8 December 2026; see sources.md).

Before saying a team is empowered, ask: Does it have the authority, skills, context and access to users and data to be accountable for its outcome? If not, name the missing condition and its sponsor instead of calling the team autonomous.

**Collaborate around shared intent, not sequential artifacts.** AI enables people from different disciplines to contribute working prototypes, analyses and proposed solutions. Treat these contributions as inputs to shared discovery rather than as requirements imposed on downstream functions. Let expertise determine who leads a particular activity while preserving collective outcome ownership, specialist quality standards and explicit decision rights.

## The extended team is real

Sales, Customer Support, Operations, Finance, Legal, Security, Research and Analytics can be essential to an outcome without being full-time members. Involve them during discovery where their knowledge changes the problem or constraints, rather than collecting approvals after a solution is chosen. Record actual regulatory or financial sign-offs; do not invent a universal approval chain.

For a platform or enabling team, ask which downstream team outcome its capability makes possible. Track operational health separately, and avoid measuring the platform only by tickets delivered to requesting teams.

**Treat enabling capabilities as products.** Platform and developer-experience teams serve internal customers. They should understand those customers' problems and measure reductions in friction, cognitive load, waiting time and operational risk.

Delivery-performance metrics, including DORA measures, provide diagnostic evidence but should not become standalone productivity targets. Connect enabling-team outcomes to the capabilities and outcomes of the teams they serve.

**Stakeholder prioritisation is an input to product judgment.** Stakeholders can contribute evidence, commercial context, constraints and their assessment of problem importance. Their ranking of opportunities should not automatically become a committed backlog.

Teams integrate that input with customer evidence, alternative solutions, feasibility, dependencies and opportunity costs. Leadership retains responsibility for portfolio decisions and trade-offs beyond team authority.

## Include the right people; make the trade-off explicit

For a contested or consequential decision, map involvement per decision, not per job title. Use Ravi Mehta's Awareness–Alignment–Inclusion (AAI) as a practical heuristic: inclusion is for partners who shape the work and commit at material steps; alignment is for partners whose input, capacity or support is needed; awareness is for people affected who need meaningful updates and a way to raise overlooked impacts. AAI is about involvement, not authority. Preserve the team's decision space, name the person with authority to make the call when necessary, and respect formal regulatory, security and financial approval rights. Include materially affected people whose knowledge would otherwise be missed, irrespective of seniority.

Gather independent perspectives before a joint debate when disagreement is material. Understand the underlying need, incentives and evidence rather than negotiating the requested feature. Make the trade-off against the shared outcome and constraints. If the team has authority, it should decide; if the decision exceeds its boundaries or remains blocked, escalate to the person who owns that decision, with a clear question, options and recommendation. Escalation is normal ownership, not failure (BELIEFS 2.10). Match deliberation to urgency, reversibility and the consequences of getting it wrong.

Communicate the choice, reasoning, commitments and review trigger. Disagree and commit means actively supporting a fair test of the chosen approach, not pretending to agree, suppressing new evidence or abandoning safety, legal or ethical obligations. Reopen when agreed evidence warrants it. For material decisions, record this in the existing decision log; use the gemba and action log for unresolved cross-team or management blockers. Do not introduce a mandatory stakeholder meeting, approval step or new reporting ritual.

**Customer-facing diagnostic (hypothesis):** excessive configuration, competing calls to action, fragmented journeys or contradictory AI instructions may be symptoms of unresolved internal trade-offs being transferred to customers. Investigate with customer evidence and decision history; legitimate diversity of needs, accessibility or regulatory requirements can justify complexity. Do not simplify merely to remove evidence of organisational structure.

**Use Conway's law deliberately.** Start with the desired customer experience and product architecture, then examine which communication paths, capabilities, team boundaries and decision rights would enable them. This is sometimes called the inverse Conway manoeuvre.

Do not assume that reorganising people automatically improves architecture or customer outcomes. Test whether changes reduce dependencies, decision latency, duplicated work and fragmentation while preserving necessary expertise and operational resilience.

## Before freezing term OKRs: a dependency handshake

`partners` in `krs.csv` signals a relationship; it does **not** prove the other team has agreed to do the work. For material dependencies, have the teams and relevant leader briefly agree:

1. Which outcome or KR needs help, and why the dependency matters.
2. What contribution or decision is needed, from whom, by when, and what evidence shows it is usable.
3. What each team is choosing not to do, or what must be reprioritised to make room.
4. Who can resolve a conflict that neither team can solve, and by when.

Use `templates/dependency-handshake.md` only when a dependency is consequential or repeatedly stalls. A short conversation and recorded agreement beat a standing committee. Dependencies discovered during the term belong in the gemba's blocker discussion and `actions.csv` when management action is required. Review repeated dependency failures as **system design problems**, not team defects.

## Team charter and aligned managers

**A short team charter:** the customer problems the team owns and the one north-star measure it moves. When the trio reports to different functional lines (product, design, engineering), those managers must give the same direction; a trio pulled three ways isn't a team.

## Questions for a term review

Did the team own an outcome or merely receive tasks? Did cross-functional input arrive before or after the decision? Did partners actually reserve capacity? Which dependency needed leadership intervention? What should change in team boundaries, incentives or decision rights next term?

*Credits: see `sources.md`.*
