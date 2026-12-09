# Velocity Manifesto

This document is direction, not policy.

It records where Velocity should evolve and why. It is not a lifecycle rule, not a protected lifecycle artifact in the sense governed under `docs/` and `governance/`, and not yet tested practice. Velocity policy holds the line today. This manifesto says where the line should move next.

Positioning reviewed 2026-09-09. Earlier exclusivity language reflected the gap Velocity set
out to address; it is preserved in Git history, not asserted as a verified first-ever claim.
See [development history and adjacent methods](LINEAGE-AND-ADJACENT-WORK.md).

## Thesis

Velocity v1 is governance for AI-assisted delivery.

Velocity v2 is governance for *partially autonomous* AI-assisted delivery.

v1 establishes the substrate: lanes, proof classes, authority boundaries, role separation, lifecycle modes, control planes. It defends against the dominant failure of fluent agents collapsing seven roles into one unreviewed turn.

v2 keeps those boundaries and aims to reduce the human work needed to move between them.
The point is to let an agent proceed when accepted proof and explicit authority allow it,
and to seek a human decision when they do not. Existing policy already permits explicit
delegation; how much time it saves must be measured. The v1/v2 framing here describes a
direction, not a released semantic version or an authorization to bypass current policy.

## One Core, Two Lifecycles

The thesis above moves along one axis: how much autonomy an agent is granted. There is a second
axis, and it is the direction the maintainer set in September 2026: what kind of system Velocity
governs at all.

**The core rule was never about software.** Read Velocity's substrate without the word "code" in
it and what remains is a set of rules for any productive system that includes autonomous agents:
who may change the goal, who may change the criteria, what bounds a piece of work, what counts as
proof that it is done, who owns a decision, and how automation is allowed to expand. Software
delivery is the first system Velocity was applied to. It is not the definition.

**The same five questions recur at every scale.** What are we trying to do (the intent); who decides; what is
being done now; how do we know it is done; what did we learn. From one project, to a function, to
a company, to a portfolio of them, the actors change and the questions do not. That recurrence is
the evidence that the substrate is real rather than domain-specific. At the scale of an entity the
same questions become decisions at several levels, from strategic goals and portfolio investment
through initiative development to execution and ongoing operations; a small project simply holds
all of them in one owner.

**Relationship to the build-measure-learn loop.** Eric Ries's *The Lean Startup* (2011) describes
a proof loop: a hypothesis is a claim, an experiment is its proof, and persevere-or-pivot is an
operator decision. That loop never needed an authority layer, because humans did all the
building. Once agents do the building, a loop with no separated write authority will quietly
rewrite its own hypotheses. Velocity is that loop plus the rule about who may change the claim
and the criteria.

**What the system may redesign about itself.** Max Tegmark's *Life 3.0* (2017) sorts systems by
how much of themselves they can redesign. Applied to an organization the question becomes: may
the company rewrite its own process, and may its agents? Velocity already answers it, and the
answer does not change with scope. The system may learn and rewrite its process, through the
proposal path that exists today. Write authority over goals, criteria, and rules stays with a
human operator, and urgency never grants it. Helping a governed entity establish its goals and find
ways to reach them is part of the direction; it never gives an agent permission to adopt goals of
its own or to rewrite the standards used to evaluate its work.

**Structure: one core, two lifecycles.** The authority, proof, and decision-ownership rules stay
one shared core. Software delivery and entity development are two lifecycles that consume it.
This protects the delivery half from dilution and stops the entity half from reinventing rules
that already exist. There is never a second core.

**What the groundwork has to do.** Connect purpose, authority, evidence, resources, and the next
action in a way that works for an ordinary TODO file and for a program governed through investment
gates alike, connects to the management systems people already use, and continues across AI
vendors. Task throughput alone is not evidence of better decisions.

**What earns a place in the core.** Five tests, and a candidate must pass all five:

1. It can be stated without naming a kind of system. If it cannot, it is an overlay.
2. It governs a boundary — who may change what, or what proves what — not a practice. Practices
   belong in the field guide and the examples.
3. It has run on at least one real system before it becomes canon. Direction may be written
   ahead of proof; rules may not.
4. It keeps the operator's surface one shape. A new operator-facing page arrives as a proposal,
   never as a local variant.
5. It adds a lifecycle that consumes the core, rather than a core of its own.

**A fourth scope is emerging, not claimed.** One operator across many entities is a real
position, and the only rule Velocity has for it today is the cross-desk pointer. It is named here
as direction so the gap is visible, not as something the standard currently supports. Its first
explorations are the experimental decision-level and portfolio-record templates. Strategic
goal-setting lies beyond it. On 2026-10-04 the maintainer selected it for a bounded discovery
effort with its own authority and evidence contract, recorded in its
[charter](proposals/2026-10-04-strategic-goal-setting-charter.md); nothing it finds enters the core
before that charter's review gate. The separately owned Entity Development
Lifecycle proposal, which explores entity-level views, remains open; this statement of direction
does not accept it.

This section records direction. The practice behind it is the maintainer's own reported
experience across private projects, described in the
[development history](LINEAGE-AND-ADJACENT-WORK.md#development-history-and-historical-claims);
it is not independently reproducible evidence, and it authorizes no rule change on its own.

## Iterating On Intent

Direction set by the maintainer in December 2026: iterating on intent is Velocity's paradigm for
goal setting. It comes before the operating-model layer below, because an organization's design and
objectives are intent at that scale. It changes no rule on its own.

**Intent.** Intent is what an owner is trying to achieve and what good would look like, in the
owner's own words. It answers the first of the five questions, "what are we trying to do", and it
exists at every level: an organization's purpose and goals, an initiative's outcome, the need behind
one piece of work. Velocity calls the recorded form the *stated intent*. For a piece of work it has
been called the operator sentence, which has been a protected artifact from the start.

**Iterating on intent is the paradigm.** A goal is not set once and then executed. It is the current
statement of an intent, committed to for a period and given measures. Each cycle produces evidence,
and the evidence is compared with the intent. A difference is a finding, and it can point either
way: the work missed the intent, or the intent was wrong, incomplete, or overtaken by what was
learned. Setting goals is iterating on intent with commitments attached. The build-measure-learn
loop above has the same shape: to persevere is to keep the intent, and to pivot is to revise it.

**Two failures bracket it.** In *drifting intent*, the work quietly rewrites the intent to match
what was built. Velocity was built against this failure, and its protections all aim at it. In
*frozen intent*, an intent that the evidence has overtaken is still pursued because nobody owns the
question of revising it, so work is delivered to a goal nobody holds anymore. Velocity names the
first failure and has not named the second. Iterating on intent sits between them: intent changes,
often, but only on evidence, only by its owner, and in the owner's own words.

**What separated write authority adds.** Newer AI-era methods use the word intent and treat it as
the source from which specifications, plans, and tests are derived. They say less about who may
change it. Velocity's core rule supplies that:

- Anyone, agents included, may propose a revision to an intent, with evidence. Proposing is
  valuable: restating an intent back to its owner, finding its contradictions, and suggesting how to
  measure it are things agents do well.
- Only the intent's owner revises it, in their own words. A paraphrase is not the intent.
- Each revision can be identified, so work can say which revision it serves. What was derived from
  an earlier revision is revisited when the intent changes, just as an acceptance is revisited when
  the work changes.

**Intent, goal, requirement, criterion.** Four words that are easy to blur:

| Term | What it is | Where it lives in Velocity |
|---|---|---|
| Intent | what the owner is trying to achieve and what good looks like, in their words | the stated intent: the operator sentence for work, purpose and accepted outcome for an initiative, charter and goals for an organization |
| Goal | an intent committed to for a period, with measures | strategy-level goals, key results, an initiative's benefit review |
| Requirement | a checkable statement derived from intent | the requirement levels of the proof model's V-model mapping |
| Acceptance criterion | the test that a requirement is met for one piece of work | a tranche's acceptance criteria and proof mapping |

Revising an acceptance criterion never changes the intent. Revising the intent can retire
requirements and criteria.

**Where the iteration happens.** The decision levels and the standing review loop released in 1.9.0
(frame, select, execute, assess, decide and adjust, at work, initiative, and portfolio level) were
built for goal-driven management. They left goal setting itself as future work: the loop read the
accepted purpose as given and adjusted plans beneath it. Iterating on intent completes that loop.
Its last step may now send a finding to the intent's owner and revise the intent, not only the plan.
See the [management reference](examples/management-reference/README.md#the-standing-method).

**Terms.** Velocity keeps "requirement" for checkable statements and adopts "intent" and "stated
intent" as defined terms. Two labels change because the old ones implied that intent is captured
once, at the start: the first product-lifecycle stage becomes *Intent capture*, and the operator
sentence is called the stated intent, with its old name kept beside it. Either way the record keeps
the owner's exact words.

**The gaps it exposes.** Carrying the paradigm through the canon shows where Velocity treated intent
as fixed. It does not yet separate who owns a stated intent from who keeps its record, or say how
an intent's revision is identified. It does not say what happens to a period's commitments when the
intent behind them changes, how intent written by an agent that breaks a larger intent into work
gets accepted, or how frozen intent is noticed. The
[proposal](proposals/2026-12-08-iterating-on-intent.md) records each gap with its disposition. Some
are settled there and the rest stay open, which is the paradigm applied to Velocity itself.

Against the five tests for the core: the paradigm is stated without naming a kind of system
(test 1). Who may revise an intent is a boundary; how to restate or measure one is practice
(test 2). The protected operator sentence is released canon and is used by consuming projects, and
the maintainer's decision log for Velocity records rulings that revise its direction on evidence.
A loop in which intent revisions are numbered has not yet run anywhere (test 3). There is no new
operator surface (test 4), and the paradigm consumes the core (test 5). Parallels in earlier work
are credited in the [lineage](LINEAGE-AND-ADJACENT-WORK.md#imported-lineage).

## The Operating-Model Layer

Direction set by the maintainer in December 2026. It fills in the entity half of "One Core, Two
Lifecycles" and changes no rule.

**The chain.** Building an organization runs through five layers:

1. Goals, turned into clear objectives.
2. Strategic choices: where the organization concentrates and how it expects to succeed there.
3. The operating design needed to deliver those choices.
4. Operations: the organization as it actually runs.
5. Objectives and key results for a year or a quarter, delivered through execution.

Most of the effort goes into the last layer. Every layer above it is where the learning from
execution lands. That is iterating on intent at the scale of an organization; see
[Iterating On Intent](#iterating-on-intent). Velocity already holds both ends: the strategy level and the goal-setting
charter at the top, and the Work Board, the initiative record's benefit-review fields, the
Check-in Desk and the proof model at the bottom. The middle is missing: the design of how the
organization runs, its operations measured against that design, and a governed way to change
the design.

**The operating design.** A versioned, reviewable statement of how the organization intends to
run. It says who is accountable for what. It names the units that each own a domain and its
records, the processes that cross units and their handoffs, and the rules that must hold. It says
which system keeps the authoritative copy of each kind of record. It points to where records
live and does not copy them. Not every source of truth lives in the design, but the design says
where each one is and how changes to it are reviewed.

**Operations, measured against the design.** Control theory gives a helpful picture: the design
works like a controller that holds the target, operations like the plant where the work happens,
and the measured gap between them is the feedback. The picture is description. The defined terms
are "operating design" and "operations", because they fit the words Velocity already uses. A
difference between the design and what actually happens is a finding, not noise. It is recorded with the rule at stake, its evidence and an owner,
and it starts a change. The change may fix operations, or it may fix the design: the design is a
hypothesis, tested by the organization's own results and by the systems around it. Adopting a
design establishes mandate and decision rights. It does not establish that anything works. What
the design intends, what people actually do, and what can be shown with evidence are three
different claims, and a practice with weak evidence is not the same as a practice that does not
exist. This is the [proof model](docs/PROOF-MODEL.md) applied to an organization, and it needs no
new vocabulary.

**Which side is which depends on where you stand.** One system's design is part of another
system's operations. An investor treats a startup's design and execution together as something
its own design evaluates. Customers' contracts, auditors, boards and regulators impose
constraints that enter an organization's design, and a unit inside it, such as a function, can
keep a design and operations of its own. The same rules apply at every level: the five questions
above, recurring again.

**Four levels kept apart.** Mixing these causes most of the confusion in practice:

| Level | What it holds | Where it sits in Velocity |
|---|---|---|
| The method | the principles, the split between design and operations, how the design changes | Velocity's core and its two lifecycles |
| The organization's design | objectives, strategic choices, organizational and process design, rules | a new record between strategy and initiative (candidate) |
| Status against the design | what is in place, how mature it is, what can be shown | the proof model applied to the organization: observed versus claimed |
| Objectives for the period | this year's or this quarter's key results | strategy-level goals carried into initiative benefit-review fields |

Evidence from execution revises the organization's design when the design was wrong. It revises
the method when the method failed, for example when something could not be observed or a change
was not caught. The four levels map onto what Velocity already has, plus one new record. They are
not another ladder beside the decision levels and the L0–L5 abstraction layers.

**Why it matters for objectives.** Deriving objectives and key results takes five inputs: the
organization's goals, the time period, its limits (people, money, runway and AI usage), the key
decisions of the period, and the organization's design. Velocity has a place for the first four,
some of them so far only as research questions in the goal-setting charter. It has none for the
fifth, and without it a key result cannot be traced to the unit or process that must deliver it.
A template that derives key results produces proposals, not goals. A derived key result stays
labelled proposed until its named owner adopts it, and no goal-setting method enters the canon
before the charter's review gate.

**A template, not a constraint.** At Entity scope Velocity offers an operating design as a
starting point. It does not constrain what an organization decides. An organization may follow
the template or depart from it; a departure is its own choice and is evidence for Velocity. The
core's rules are unchanged: agents propose changes to the design and never adopt them, and write
authority over the design stays with the human who owns it.

**What comes next.** Each step goes through the normal proposal path:

1. This direction.
2. Experimental, opt-in templates at Entity scope, each with a synthetic example. First a
   portfolio view: one read-only page that rolls up every desk and board an operator owns, by
   needed-by date, which already runs in practice in two versions. Then an operating-design
   record, the design-change lifecycle, a maturity rubric for processes, and a drift-check record
   that a person, a scheduled agent or a monitoring tool can run.
3. Rules only after evidence, through a review gate like the goal-setting charter's.

Against the five tests for the core: the material is stated without naming a kind of system
(test 1). The split between design and operations, the source-of-truth rule, and who may change
the design are boundaries, and later candidates for the core; the change stages, the rubric and
the drift-check record are practices, and belong in templates (test 2). The design-change
lifecycle and its finding register have run in one consuming organization, the rubric on two of
its processes, and the drift check not yet (test 3). The portfolio view arrives as a proposal,
not a local variant (test 4). The layer consumes the core and adds no core of its own (test 5).

The practice behind this direction is the maintainer's and one consuming organization's,
reported rather than independently reproducible. It authorizes no rule change on its own.
Parallels in earlier work are credited in the
[lineage](LINEAGE-AND-ADJACENT-WORK.md#imported-lineage).

## Frontier Velocity Is Built To Address

The wider AI-coding conversation is currently most active and least settled around questions Velocity already has substrate for:

- When is the agent allowed to ship something without a human?
- How much proof is required for which kind of claim?
- Who is allowed to mutate the criteria the agent is being evaluated against?
- What does observability and forensics look like when the developer was an agent?
- How do multiple humans operating their own controllers coordinate over shared protected artifacts?

Published playbooks and methods now address several of these questions directly. The
[dated comparison](LINEAGE-AND-ADJACENT-WORK.md#comparison-reviewed-2026-09-09) identifies
both related work predating this repository and current convergence. Velocity should learn
from their executable workflows while making compatibility with its authority and proof rules
explicit.

Velocity's substrate — lanes, proof classes, protected artifacts, authority boundaries, control planes — is unusually well-shaped to give principled answers. The evolution work is deploying that substrate against the frontier questions, not inventing new substrate.

## The Unlock: Delegation Grades

The single highest-leverage move in v2 is making the degree of autonomy an explicit, declared property of work.

Today Velocity says, in effect, that the human gates promotion and other protected actions. Tomorrow it should say which actions, under which proof, in which lane, with which protected-artifact scope, may proceed without explicit human acceptance — and what the recovery path is when that judgment turns out wrong.

A sketch of the levels:

**Unadopted design sketch.** These grades are not current defaults. In particular, Grade 1's
timeout-based acceptance is unresolved and is not enabled by the v1.4 templates. A version bump,
an unattended run, or a missing human response grants no new authority.

- *Grade 0 — Strict human gate.* Every closeout requires explicit human acceptance. Default for architecture-decision and promotion lanes, and for any tranche that touches protected artifacts.
- *Grade 1 — Human review, default-accept.* Closeout is proposed; human may reject within a declared window; otherwise auto-closes. Default for staging-lane work that does not touch protected artifacts.
- *Grade 2 — Proof-gated auto-close.* Auto-closes if the specified proof class passes and protected-artifact scope is unchanged. Default for local-implementation work on non-protected files.
- *Grade 3 — Continuous auto-close.* Routine tranches — lints, formatting, dependency bumps, generated-doc updates — auto-close on proof. Default for repo-lane changes that touch no logic.

Each grade must declare: required proof class, allowed protected-artifact scope, escalation conditions, and recovery path if the auto-close was wrong (rollback at staging, PR-revert at repo, incident trigger at promotion).

Delegation grades are one candidate for making changes in autonomy deliberate and recoverable.
They should be adopted only where a measured pilot shows that their proof and recovery contracts
work without weakening protected authority.

## Near-Term Work: Measured Automation

Velocity v1.4.0 supplies optional [evaluation](templates/agent-evaluation-pack.md),
[transition](templates/automation-transition-contract.md), and
[pilot](templates/automation-pilot.md) templates within existing policy. Its next evidence gate
is a project pilot, not a claim of autonomous delivery already achieved.

- Evaluate changes to the development agent with protected fixtures, expected outcomes, and
  both successful and denied-action cases.
- Connect accepted artifacts to bounded next actions through qualified transition contracts.
- Measure delivery time, active human effort, waiting, rework, defects, and resource use.
- Feed observed failures into evaluated process improvements with the correct authority owner.

Keep the method portable. Put runtime adapters and collected results in consuming projects;
bring demonstrated reusable lessons back through process evolution.

## Secondary Directions

Listed in rough order of leverage. Each is a place where Velocity has unusually well-shaped ingredients to engage with an active frontier in the broader space.

*Proof-as-spec.* Explore treating scenario proof as a primary durable artifact from which
implementation tranches are derived. Preserve the operator's intent and its change authority;
a test suite can still be incomplete or wrong.

*Role-aware compute and tool allocation.* Codify the mapping of role → model class → thinking budget → tool scope. Velocity has the authority discipline; modern agent runtimes have the compute primitives; the two have not been formally joined.

*Context provenance as a tranche field.* Record what code the agent committed to reading before acting and surface that in closeout. Addresses the live failure mode where agents confidently extend code they never loaded.

*Lane taxonomy for agent-native runtimes.* Extend the lane vocabulary to name browser-session lane, sandbox lane, MCP-tool runtime lane, and agent-internal-memory lane. Attach authority and proof rules to each.

*Inter-controller protocol.* Define how independent controllers — typically one per human — negotiate over shared protected artifacts. Slot under MCP and A2A transport as those standards stabilize.

*Operations and forensics for agent-merged code.* Connect observed failures to the agent
configuration, accepted artifact, enforcing control, and recovery record. Adjacent playbooks
also address this; Velocity should contribute tested authority and proof mappings.

## Anti-Directions

The following moves look attractive and should be resisted.

- *More lifecycle docs.* The current doc mass is already at the edge of intelligibility. New mass costs adoption. Future additions belong in templates, examples, overlays, or this manifesto — not in `docs/`.
- *Unnecessary lifecycle machinery.* New concepts need a clear contract and a small adoption
  path. Keep reusable rules compact; put optional record shapes in templates and populated
  records in project overlays. Do not make a small effort imitate a portfolio office merely
  to express its governing context.
- *More roles.* Seven is at the limit of useful separation. Sub-roles belong in overlays.
- *Vocabulary refactors.* The current vocabulary is one of the framework's strengths. Churning it adds friction without unlocking capability.
- *Specific-framework reference implementations published as Velocity.* Coupling to CrewAI, LangGraph, or any single agent runtime trades the framework's portability for short-term adoption. Substrate-agnostic is the durable position.
- *Scaling claims without measurement.* The autonomy-multiplier argument is real but unproven. Public claims need empirical backing; private use does not.

## Operating Principle for Evolution

The reason to evolve Velocity rather than rest on v1 is that the world is moving fast toward more agent autonomy and away from human-in-every-loop.

v1 holds the line.

v2 holds the line *while letting the autonomy compound*.

Velocity's contribution is making proof, authority, and lane explicit for each consequential
action, then testing whether that discipline enables more useful autonomy with less human work.
Its value should be demonstrated in consuming projects as adjacent methods continue to evolve.

The framework should evolve in directions that deploy that substrate against frontier questions. It should not evolve in directions that grow the substrate for its own sake.
