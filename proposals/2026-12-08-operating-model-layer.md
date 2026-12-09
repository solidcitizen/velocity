# The Operating-Model Layer of Entity Development

- Status: Accepted
- Date: 2026-12-08
- Authority owner: Mike, Velocity Maintainer
- Mode: Process evolution
- Source: The maintainer's direction of 2026-12-08, given while he worked on a consuming
  organization's operating model and carried to the CPO session as a brief from that
  organization's session. He wants an abstraction of how an organization is designed and run that
  is independent of any one company, placed in Velocity: from goals and strategic choices, through
  the design of how the organization operates and the organization as it runs, to the objectives
  and key results delivered through execution. He corrected one term in the brief the same day:
  he never adopted "controller and plant" as the formal terms for the design and the running
  organization, though the analogy is welcome as description (CK-84 A). The
  framing he did agree to is that which side a thing is on depends on the system in focus, and
  that the framework applies recursively. He approved writing this direction on the Velocity
  Check-in Desk (CK-83 A, 2026-12-08), adding: "all things will evolve; this is a step forward."
- Disposition: Velocity repo proposal (direction only); merged via PR #27 on 2026-12-08. Release
  waits on the maintainer's word, with the other 1.12.0 work.
- Planned version: 1.12.0 (minor)

## Change

Add one section, "The Operating-Model Layer", to `MANIFESTO.md` after "One Core, Two
Lifecycles". It sets out the five-layer chain and names the missing middle. It defines the
operating design and operations measured against it, and says which side a thing is on depends
on where you stand. It keeps four levels apart and maps them onto what Velocity already has. It
explains why the operating design is the missing input for deriving objectives and key results.
It says the operating design is offered as a template, not a constraint. It sets the order of
what comes next, and reads the material against the five tests for the core.

Add one paragraph to `LINEAGE-AND-ADJACENT-WORK.md` crediting two parallels: Beer's Viable System
Model, for the recursion, and Lafley and Martin's *Playing to Win*, for the strategy questions
behind the layer of strategic choices. Neither work's vocabulary or method is adopted.

## Why

Velocity already holds the two ends of an organization's lifecycle. At the top are the strategy
level and the goal-setting charter. At the bottom are the Work Board, the initiative record's
benefit-review fields, the Check-in Desk and the proof model. The decision-levels template notes
recurring operations as a work pattern but does not model them. Nothing describes how the
organization is designed to run, how its operations compare with that design, or who may change
the design. Without that middle, a key result cannot be traced to the unit or process that has to
deliver it, which is the input the charter's derivation question (research question 7) depends
on.

One consuming organization already runs part of this middle on Velocity. Its operators keep
desks and boards on Velocity's templates, and it has built a portfolio rollup across its desks in
two versions, because Velocity has none. It keeps an append-only change record for its running
systems. It also keeps a control list that applies the proof model to configuration, where a
control found only in an unapproved draft is a candidate and not a requirement. One of its
charters says that adoption establishes mandate and not that a capability works. That practice is why this
direction can be written now. Rules still wait for evidence (manifesto, test 3).

## The four open calls, and how this proposal settles them

The brief left four calls to the maintainer. This proposal recommends an answer to each one, and
approving the pull request accepts them.

1. **What to call the two sides.** "Operating design" and "operations". "Operations" is already
   Velocity's word for the running organization: the manifesto's "ongoing operations" and the
   decision-levels template's "recurring operations". "Control plane" keeps the one meaning it
   has in [Control Planes](../docs/CONTROL-PLANES.md), delivery governance and automation
   governance. Using it for the design as well would give it a second meaning, and the consuming
   organization's records already use it a third way. That either side depends on where you stand
   is stated in plain words, without the word "plane". "Controller and plant" is not a defined
   term. The maintainer is sympathetic to the analogy and does not want it dismissed: it belongs in
   descriptions, not in the formal definitions, because Velocity already has its operating terms
   (CK-84 A). The manifesto uses it once that way.
2. **The open Entity Development Lifecycle proposal (pull request 11).** Kept separate; this
   direction does not accept it. Its board half has since shipped as the Work Board (v1.9.0). Its
   peer-exchange half continues as its own proposal, and pull request 11 closes when that one
   lands. The portfolio view proposed here is a different page: it rolls up many desks rather than
   framing one.
3. **The consuming organization's name for its framework.** Not used in Velocity. The material
   becomes part of the entity development lifecycle, in Velocity's words, and the organization's
   name stays with its instance.
4. **Which scope.** Entity, with no new scope. An operating design belongs to one organization.
   Portfolio stays emerging.

## Scope and Authority

- Protected artifacts changed: none.
- Other artifacts: `MANIFESTO.md` (one new section, direction), `LINEAGE-AND-ADJACENT-WORK.md`
  (one attribution paragraph), `CHANGELOG.md`, this record.
- Classification: additive direction. No lifecycle stage, role, approval boundary, proof
  obligation, template, schema, or conformance rule changes.
- Authority basis: the maintainer's direction of 2026-12-08 and his approval to write it (CK-83 A).
  Merge and release remain subject to explicit maintainer approval.
- Compatibility: MINOR. Nothing that conformed before stops conforming.
- Project-specific leakage: the consuming organization, its people, systems, records and
  repository paths are not named. Its practice is described only in the general terms the
  manifesto already uses for reported evidence.
- Provenance: the direction reached the CPO session through another session's brief; the
  maintainer's ruling on CK-83 is the authority relied on, not the relayed quotations.

## Proof and Disposition

Relative links and anchors in the changed files checked by script, including the new
`#the-operating-model-layer` anchor. The changed files were searched for the consuming
organization's names, the terms the maintainer set aside, and borrowed strategy vocabulary; none
appears outside this record's own account of the terminology call. `git diff --check` clean.

Approved by Mike as Velocity Maintainer on 2026-12-08 (desk CK-84 A), with the note on the
analogy recorded under call 1, and merged via PR #27 by the CPO session under Delegated Mechanics.
The release stamp waits for the maintainer's word that the related operating-model updates are
ready, and goes out with the other 1.12.0 work.

Branch disposition: `proposal/operating-model-layer` merged via PR #27 and deleted.
