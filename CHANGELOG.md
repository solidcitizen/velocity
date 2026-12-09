# Changelog

Velocity lifecycle canon. Consuming projects pin to a tagged version (git submodule)
rather than a moving branch. Versions are canon releases, not software:

- **MAJOR** — a change that makes previously-conformant delivery non-conformant
  (a rule is removed, narrowed, or reversed such that prior closeouts must be re-judged).
- **MINOR** — additive doctrine, new templates, or new guidance that does not
  invalidate prior conformance.
- **PATCH** — clarifications, typos, link fixes, non-normative edits.

## [1.12.0] — planned

### Added — Direction: iterating on intent as the goal-setting paradigm

- The manifesto makes iterating on intent the paradigm for goal setting.
  - Intent is what an owner is trying to achieve and what good looks like, in their own words. A
    goal is its current revision, committed to for a period with measures.
  - Evidence from each cycle may change the work or the intent. Only the owner revises an intent, in
    their own words, and what was derived from an earlier revision is revisited.
  - Two failures are named: drifting intent and frozen intent.
  - One table separates intent, goal, requirement, and acceptance criterion.
  - The proposal records ten gaps and nuances with their dispositions; three stay open.
- The management reference's review loop, released in 1.9.0, now reads the stated intent and its
  revision, and can send a finding about the intent to its owner. Before, the loop adjusted plans
  beneath a purpose it took as given.
- The goal-setting charter gains research question 14, and its question 9 says "aims".
- The lineage credits two parallels: commander's intent and Bungay's *The Art of Action*.

### Added — Desk rulings carry the operator's words

- A closed Check-in Desk ask may record `operator_words` (the operator's reply, verbatim),
  `given_in` (`{channel, ref}`: where the words were given, precise enough to find again), and
  `recorded_by`. The ledger shows the words and their source after the ruling, and a `relayed`
  source reads "relayed, not first-hand".
- An opt-in check from a start date (`--require-operator-words-since YYYY-MM-DD`, or
  `"desk_requires_operator_words_since"` in `records.json`) refuses an answered ask without the
  words and their source, and refuses one that rests on another agent's or session's report.
  Withdrawn asks are exempt. Earlier closures are not back-filled and show "words not recorded".
- The desk template states what a closure proves and what it does not: it is evidence of the
  operator's answer to this question, not proof of identity. It also names the enforcement level.
- A desk without the new fields, rendered without the switch, is byte-for-byte unchanged. See the
  [proposal](proposals/2026-12-07-desk-rulings-carry-the-operators-words.md).

Approved by Mike as Velocity Maintainer on 2026-12-09 (desk CK-90 A) and merged via PR #29 by the
CPO session under Delegated Mechanics.

### Clarified — The stated intent

- "Stated intent" is adopted as a defined term, and the operator sentence keeps its old name beside
  the new one.
- The first product-lifecycle stage is renamed `Intent capture`, and any later stage may send a
  finding back to the intent's owner.
- The authority boundaries, proof model, role authority, task frame, and the tranche, review-pack,
  handoff, issue, initiative, and decision-levels templates use the new term.
- The task frame's and tranche's `Goal` quotes or links the stated intent.
- The tranche closeout gains an `Intent finding:` line.
- The closeout states the revision the work was accepted against when the owner revised the intent
  during the work.
- The agent entry fragment gains a short *Intent* section.

**MINOR**: relabelled terms with their old names kept, direction, should-doctrine, one optional
template line, and one closeout line that applies only when the intent was revised. Nothing that
conformed before stops conforming. See the [proposal](proposals/2026-12-08-iterating-on-intent.md).

Approved by Mike as Velocity Maintainer on 2026-12-08 (desk CK-89 A) and merged via PR #28 by the
CPO session under Delegated Mechanics.

### Added — Direction: the operating-model layer of entity development

- The manifesto records the middle of the entity lifecycle: an operating design that states how
  an organization intends to run, its operations measured against that design, and a governed way
  to change the design. A difference between the two is a finding with evidence and an owner, and
  it may change either side. Which side a thing is on depends on the system in focus. Four levels
  are kept apart (the method, the organization's design, status against the design, objectives
  for the period) and mapped onto what Velocity already has, plus one candidate record. The
  operating design is the missing input for deriving objectives and key results, which stay
  proposals until a named owner adopts them. Templates come next as experimental and opt-in,
  starting with a portfolio view; rules come only after evidence. The lineage credits two
  parallels. See the [proposal](proposals/2026-12-08-operating-model-layer.md).

**MINOR**: additive direction. No lifecycle rule, role, approval boundary, proof obligation,
template, or schema changes, and nothing that conformed before stops conforming.

Approved by Mike as Velocity Maintainer on 2026-12-08 (desk CK-84 A) and merged via PR #27 by the
CPO session under Delegated Mechanics. The control-loop analogy stays in the description, not the
defined terms, at his note.

### Added — Protect the checks from the change they judge

- Proof model: adding a check is ordinary work, and weakening one is a protected change. The new
  section defines weakening (delete, skip, disable, loosen, suppress, exempt, narrow the gate),
  treats a written justification as a weakening rather than an exemption, and puts the protection
  outside the builder's write authority, with the detector guarding itself. Where one session can
  change code, tests, and gate together, the protection is recorded as `HOPE`. Weakening a check
  changes the proof that a criterion is met, not the criterion. A fingerprint of what was accepted
  makes a later change visible, and the acceptance does not cover the changed content.
- Proof model: an operator's correction to an agent is an invariant. It is designed out first,
  checked automatically second, and written down only when neither is possible yet, with the
  reason. The prose is retired once a check replaces it.
- New opt-in template, [Protected Checks](templates/protected-checks.md): protected-check list with
  owners, a fingerprint of the accepted target, required owner review, an automatic weakening
  detector (marked as not yet piloted), enforcement level in the register, a correction record, and
  the solo-operator case. Names no tool.
- Lineage: the fingerprint, the revision binding, and the operator-approved check are adapted from
  AWS's AI-DLC workflows and credited there, with the dated comparison refreshed. Velocity claims scope and authority on this point, not origination.
- Proof model: a proof or an acceptance names the revision it covers. A later change reopens it
  for the changed scope, a changed check reopens the proofs it produced for work not yet accepted,
  and the revision promoted must be the revision accepted. The review pack gains `Covers revision:`
  and the tranche closeout `Accepted revision:`.
- Proof model and tranche template: the check that will produce each proof is named, runnable as
  written, says what it will not cover, and is accepted before the proof is collected. A narrower
  check is a proof-mapping change. With no runnable check, the tranche says so and stops.
- Governance: an operator correction never becomes a rule on its own. One that would change
  acceptance criteria, proof mapping, or policy takes effect when that artifact's owner accepts it.
  The template's correction record gains the operator's words, scope, owner, and disposition.
- Agent entry fragment: a short *Checks And Corrections* section.

### Clarified — Weakening a check is a change to the artifact it carries

- Artifact authority boundaries: a check that carries acceptance or proof-mapping evidence is part
  of that protected artifact, so the Fixer may propose weakening it but should not apply that change
  alone. The closeout line on changed criteria or proof mapping names a weakened, skipped, or removed
  check. Role authority carries the matching Fixer line and a Process Reviewer duty for repeated
  corrections. No new closeout field.

**MINOR**: additive doctrine, a new opt-in template, and clarifications of existing protections.
Nothing that conformed before stops conforming. See the
[proposal](proposals/2026-11-16-protect-the-checks.md).

Approved by Mike as Velocity Maintainer on 2026-12-08 (desk CK-87 A) and merged via PR #25 by the
CPO session under Delegated Mechanics.

## [1.11.0] — 2026-10-12

### Added — A discovery charter for strategic goal-setting

- The maintainer selected strategic goal-setting (`VEL-PF-2`) for bounded discovery, with a
  consuming organization's planning cascade as the system it is proven on. The
  [charter](proposals/2026-10-04-strategic-goal-setting-charter.md) states the decision rights
  (agents never set or rewrite a goal), the research questions, the exclusions, an evidence
  contract on the measured-pilot template, and a review gate derived from a rule and never earlier
  than December 2026. Each goal names one accountable human. An outside methodology review shaped
  the final text. The manifesto and the decision-levels template now point to it. Requested in
  issue #20.

### Clarified — Desk pointers and initiative owners

- Desk rule 8: `owned_by.project` carries the owning desk's `project` string exactly as that desk
  writes it, so a pointer matches the owner's page header. No schema rule, renderer, or validation
  change, and every conforming desk renders unchanged. Requested in issue #18.
- Initiative record: the owner line holds one accountable human or `Blocked: <decision>` with the
  candidates. While it is blocked, no initiative-level stage or investment decision for that record
  is recorded as `accepted`. Posture is unaffected. Requested in issue #19, from a register in which
  two of seven initiatives could not honestly name an owner.

**MINOR**: an additive direction record, and template support in the desk and experimental templates. No
lifecycle rule, role, approval boundary, proof obligation, or schema rule changes, and nothing that conformed
before stops conforming.

Approved by Mike as Velocity Maintainer on 2026-10-12 (desk CK-71 A) and merged via PR #21 and PR #23
by the CPO session under Delegated Mechanics, for release as `v1.11.0`. See the
[charter record](proposals/2026-10-04-strategic-goal-setting-charter.md).

## [1.10.0] — 2026-10-04

### Clarified — Work Board: two weeks of pilot evidence

- Rule 2: a held item's `event` names the observable trigger and what brings it, not the work that
  follows; an item waiting on two events is two items. The schema description says the same.
  Reported by an operator who could not tell what held items were waiting on.
- Adoption notes: a wrapper may refresh a control's `last_completed` and `proof` from the newest
  receipt matching its `evidence` pattern. That is stamping, not a local variant, and it keeps a
  board current where the project is most automated. The receipt pre-flight stays as the
  backstop, and publishing to the operator's surface is still an agent step.
- Pilot record: three boards after two weeks (102, 26, and 42 items; 81 of 83 closes carry proof,
  and the other 2 predate adoption), the renderer fixes of v1.9.0 and v1.9.1, and the first project's finding that
  its in-motion count drifted when moves were not republished in the same turn.

**MINOR**: clarification and adoption guidance. No renderer, schema rule, or validation change. A
board that validated before still validates, and the template's example renders unchanged.

Approved by Mike as Velocity Maintainer on 2026-10-04 (desk CK-68 A) and merged via PR #22 by the
CPO session under Delegated Mechanics, for release as `v1.10.0`. See the
[proposal record](proposals/2026-10-04-work-board-pilot-evidence.md).

## [1.9.1] — 2026-09-24

### Fixed — Times with a UTC offset no longer crash either renderer

- A desk or board file that mixed a time with a UTC offset (`2026-10-09T17:00-07:00`) and one
  without passed `--check`, then crashed the render with no page and no repair block. Both
  renderers now read every time as written in the operator's zone and ignore any offset, so the
  two forms show the same on the page. The contracts and schemas say so; write local times
  without an offset. Reported by a pilot project the day 1.9.0 shipped.
- Upgrade note for projects moving from `v2.0.0-experimental.1`: the only change in rendered pages
  is the footer's version line. Reported by the same pilot after its re-pin.

**PATCH**: a crash fix and a clarification. No file that passed `--check` before fails now, and
every page that rendered before renders byte-for-byte the same.

Approved by Mike as Velocity Maintainer on 2026-09-24 (desk CK-55 A) and merged via PR #17 by the
CPO session under Delegated Mechanics, for release as `v1.9.1`. See the
[proposal record](proposals/2026-09-24-naive-local-times.md).

## [1.9.0] — 2026-09-24

### Added — Experimental templates by adoption scope, from the reconciled 2.0 line

The 2.0 experimental line becomes the trunk, reconciled with 1.8.0. Its content ships in the 1.x
series because none of it makes prior conformance non-conformant. Every addition is opt-in and is
placed by the scope it serves; none is a requirement at any scope.

- **Entity.** The [Work Board](templates/work-board.md): a data file, schema, and renderer for an
  agent-maintained work list, with controls for recurring assurance work and a repair block when
  the file is broken, piloted on real work. The [work contract](templates/work-management.md)
  gives every way of keeping work the same state meanings; a
  [Markdown work tracker](templates/work-tracker.md) is a first-class alternative; the
  [file helper](templates/project-records.md) makes guarded, recoverable updates to desk and
  board data.
- **Automation.** The [portable project records profile](templates/portable-project-records.md)
  and [artifact index](templates/artifact-index.md), for continuing a project across agents,
  tools, and vendors.
- **Portfolio, emerging.** [Decision levels](templates/decision-levels.md) (work, initiative,
  portfolio), [decision and management records](templates/decision-records.md), and
  [tracker binding and handoff](templates/tracker-binding-and-handoff.md).
  [ADR-0002](adrs/0002-decision-context-and-work-bindings.md) is accepted for experimental adoption
  only.
- Examples: portable records, a decision-level walkthrough, a
  [management reference](examples/management-reference/README.md) design, and a dated
  [snapshot of Velocity's own trial](examples/velocity-self-adoption/README.md), each with its
  proof limits stated.
- The adoption guide gains [Pin a Release](docs/PROJECT-ADOPTION-GUIDE.md#pin-a-release) and a
  section on adopting the portable-records profiles; the docs index lists templates by scope.

### Changed — Check-in Desk

- A desk entry may carry an optional `decision_level`. A desk without levels is complete. A project
  that wants every open decision labeled declares it in its overlay and checks with
  `--require-decision-levels` (or `"desk_requires_decision_levels": true` for the file helper).
- A broken desk file still shows every ask: the renderer lists every violation in a **Needs
  repair** block at the top, marks each missing field in place, and exits 1. Before, it produced
  no page. `--check` is unchanged. A desk that conformed renders byte-for-byte as before. Both
  renderers are tested against every single-field fault in their examples.

### Clarified — Direction

- The manifesto's direction section states the decision levels an entity holds, that helping an
  entity set its goals never lets an agent adopt goals of its own, what the groundwork has to do,
  and where strategic goal-setting and the open Entity Development Lifecycle proposal stand. The
  1.8.0 guard against new mass under `docs/` is kept, and a companion guard against unnecessary
  lifecycle machinery is added.
- The lineage document records the PMI and Stage-Gate material reviewed on 2026-09-21. Velocity
  credits them there and describes its own method in its own words; it implements neither.
- The agent guide fragment adds one sentence: agent memory is not the authority, and changing
  models or tools does not change role authority.

**MINOR**: additive, opt-in templates and clarifications. No lifecycle rule, role, approval
boundary, or proof obligation changes, and prior conformance is unchanged. The published
`v2.0.0-experimental.1` prerelease stays as history.

### Upgrading from `v2.0.0-experimental.1`

Every template, schema, renderer, and example in the prerelease is present. These paths moved, so
update links to them:

| Prerelease path | In this release |
|---|---|
| `docs/DECISION-SCOPES.md` | [`templates/decision-levels.md`](templates/decision-levels.md) |
| `docs/WORK-MANAGEMENT.md` | [`templates/work-management.md`](templates/work-management.md) |
| `docs/PORTABLE-PROJECT-RECORDS.md` | [`templates/portable-project-records.md`](templates/portable-project-records.md) |
| `examples/decision-scopes/` | [`examples/decision-levels/`](examples/decision-levels/README.md) |
| `docs/MANAGEMENT-REFERENCE.md` | [`examples/management-reference/README.md`](examples/management-reference/README.md) |
| `docs/EXPERIMENTAL-ADOPTION.md` | retired: [Pin a Release](docs/PROJECT-ADOPTION-GUIDE.md#pin-a-release), and each profile's own "Adopting the profile in a project" section |
| `ARTIFACTS.md`, `TODO.md`, `INITIATIVES.md`, `PORTFOLIO.md` | [`examples/velocity-self-adoption/`](examples/velocity-self-adoption/README.md), as a dated snapshot |

The data contracts are unchanged: `decision_level` keeps its name and values, and
`--require-decision-levels` keeps its meaning. One behavior changed: the file helper no longer
requires levels on every desk. A project that relied on that sets
`"desk_requires_decision_levels": true` in its `records.json`.

Rulings by Mike as Velocity Maintainer on 2026-09-24: the 2.0 line becomes the trunk, reconciled
(desk CK-45); decision levels are an optional tag with the strict check as a declared opt-in
(CK-48); PMI and Stage-Gate are credited in the lineage only (CK-49); the version follows the
SemVer rule, so 1.9.0 (CK-50). See the
[proposal record](proposals/2026-09-24-reconciled-trunk.md).

Approved by Mike as Velocity Maintainer on 2026-09-24 (desk CK-52 A) and merged via PR #16 by the
CPO session under Delegated Mechanics, for release as `v1.9.0`.

## [1.8.0] — 2026-09-23

### Added — Direction: one core, two lifecycles, and adoption scopes

- The manifesto gains a second axis alongside the autonomy thesis: what kind of system Velocity
  governs. The core rule is stated without naming software; the same five questions are shown to
  recur from a project to a portfolio; the relationship to the build-measure-learn loop and to the
  question of what a system may redesign about itself is made explicit; and five tests state what
  earns a place in the core.
- The adoption guide gains "Choose Your Scope": Delivery, Automation, and Entity, each a bundle of
  rules and templates that already exist, each containing the one before it. A scope holds no rule
  of its own. Portfolio is named as emerging and is not a scope.
- The README opens on the standard's reach rather than on software delivery alone, and sends a new
  reader to a scope: start with one project, and be limited to neither one project nor to software.
- The lineage document credits the two named influences on this direction.

**MINOR**: additive direction and adoption guidance. No lifecycle rule, role, approval boundary,
proof obligation, or prior conformance changes; every scope is a view of rules that already exist.

Approved by Mike as Velocity Maintainer on 2026-09-23 as the framing to write down, and accepted by
him the same day by merging PR #15, for release as `v1.8.0`. See the
[proposal and acceptance record](proposals/2026-09-23-goal-framing-and-scopes.md).

## [2.0.0-experimental.1] — 2026-09-21

**Experimental prerelease**, explicitly available for opt-in project adoption on
`codex/2.0-experimental`. Stable canon remains v1.7.2. The 2.0 prefix identifies the experimental
direction; it does not yet declare a final major-version compatibility change. Pin this tag
or its commit and follow the [adoption guide](https://github.com/solidcitizen/velocity/blob/v2.0.0-experimental.1/docs/EXPERIMENTAL-ADOPTION.md).

- Define the standing reference method and baseline artifacts at work, initiative, and portfolio
  levels, with a shared review loop. One Desk is the default within its ownership/access scope;
  every request is qualified by decision level, while management views retain status and outcomes.
- Add `decision_level` to the shared Desk schema and renderer, a strict profile check for open
  Decide entries, and level retention through the guarded file helper. Legacy standalone desks
  remain compatible; supplied labels appear with open asks, pointers, and decision history.
- Extend the scoped trial with `INITIATIVES.md` and explicitly separate AI execution from human
  accountability. Acknowledge PMI's 2026 AI standard and agent-team guidance; full-standard
  comparison and AI-entity capability gaps remain unverified.
- Add decision scopes connecting strategy, portfolio investment, initiative development, and
  execution. Adopters inherit a small authority/capacity context; business cases and stage gates
  are conditional. Distinguish work state, development stage, investment posture, and rulings.
- Define common work semantics with Markdown TODO as a first-class authoritative tracker,
  alongside structured JSON and external bindings. No automatic Markdown parser/renderer is supplied.
- Add management-record templates, a proposed ADR, synthetic decision walkthroughs, and
  Velocity's scoped artifact index, TODO, and portfolio. Strategic goal-setting is future
  portfolio candidate VEL-PF-2, with no execution commitment.
- Add an opt-in profile and shared artifact index for project-owned records, independent of
  an AI vendor's memory or artifact panel. Public code and private operational records may
  have separate homes; Git and GitHub remain optional.
- Integrate the existing Work Board pilot with the Check-in Desk. Add empty startup and local
  guarded updates with revision checks, retry identities, recoverable coupled writes, view
  receipts, and complete record/history exports, using the existing shared renderers.
- Add tracker-binding and handoff guidance, exact normalized-snapshot comparison, and archive
  labeling/write retirement after an authorized cutover. No live tracker connector is included.
- Add a runnable synthetic TODO/Desk/Work example and qualification record. Local checks do
  not establish cross-vendor operation, external-tracker integration, or live migration.

Implementation authorized by Mike as Velocity Maintainer on 2026-09-21: "I like it proceed",
then the explicit request to formalize decision levels and record future strategic goal-setting
using Velocity's own framework. Requirements apply only on adoption of this development profile;
prior conformance is unchanged. Related Entity Development Lifecycle work remains separately owned.
Mike subsequently accepted the one-Desk/qualified-decision framing and instructed this Codex
session to publish the work to GitHub, allowing an experimental 2.0 release branch. That is
the authority for experimental acceptance and release stamping as `v2.0.0-experimental.1`.
It does not authorize a stable-main merge, unrelated proposal acceptance, or project migrations.
See the [proposal and implementation record](proposals/2026-09-21-portable-project-records.md).

[2.0.0-experimental.1]: https://github.com/solidcitizen/velocity/releases/tag/v2.0.0-experimental.1

## [1.7.2] — 2026-09-20

### Clarified — Documentation currency and delegated release mechanics

- Governance now states the two mechanics the maintainer may delegate in writing: merging a
  proposal the maintainer has explicitly approved, and release stamping. Delegation transfers no
  approval authority and creates no eighth role; every acceptance record names the approval it
  acted on. Practice since v1.5.1 is now written down.
- Protected paths are stated once, as directories, matching `AGENTS.md` and recorded practice:
  `docs/`, `governance/`, `templates/`, `adrs/`, and `AGENTS.md`.
- A proposal's header lines (Status, version, Disposition) are updated at acceptance, so no
  merged proposal reads "not merged". Three accepted proposals corrected.
- The README states the core invariant once and links to its canonical statement instead of
  paraphrasing it, and points to the adoption guide for what stays in a project repository.
- Release link definitions in this changelog now cover every release; the issue form's version
  placeholder no longer names a specific release.

**PATCH**: clarifications and corrections of existing rules and records. No lifecycle rule,
role, approval boundary, proof obligation, or prior conformance changes.

Prompted by the maintainer's observation of stale references on 2026-09-20 and two independent
read-only audits the same day. Accepted by Mike as Velocity Maintainer on 2026-09-20 for merge and
release as `v1.7.2`. See the [proposal and acceptance record](proposals/2026-09-20-documentation-currency.md).

## [1.7.1] — 2026-09-19

### Clarified — Check-in Desk pointers close with their owner

- A pointer entry (an ask owned by another desk) now closes when the owning ask closes: state
  `answered` or `withdrawn`, the same date, a ruling naming the owner's decision, and `owned_by`
  kept; the renderer lists it under Already answered with "owned by <project> CK-n". The 1.7.0
  schema described pointers as open-only, which left a decided question showing as open.
- The renderer tolerates a withdrawn ruling that already begins with the word "withdrawn".

**PATCH**: clarification of an existing rule plus a renderer and schema fix. No new field is
required; desks built on 1.7.0 render unchanged.

Reported from a consuming project's migration on 2026-09-19 as a template gap rather than a
local variant, which is the intended path. Accepted by Mike as Velocity Maintainer on 2026-09-19 for
merge and release as `v1.7.1`. See the [proposal and acceptance record](proposals/2026-09-19-desk-pointer-closure.md).

## [1.7.0] — 2026-09-19

### Changed — Executive Check-in Desk, repeatable by construction

- The desk is now built from a data file (`templates/executive-checkin-desk.example.json`,
  defined by `templates/executive-checkin-desk.schema.json`) with a dependency-free renderer
  (`templates/render-checkin-desk.py`) that validates the file against the contract and computes
  the header totals, ordering, and reply examples. The HTML starter is now the renderer's output.
- The contract states what was previously implied: exact headings and field labels, the `CK`
  prefix everywhere, the time of day in the header stamp, a maintainer slot, and an ID on every
  team decision. Only the project name, operator, maintainer, time-zone label, and color tokens
  vary per project.
- Three gaps closed: withdrawn asks keep their ID and close with a reason; one ask open on two
  desks has one owner and a pointer on the other; team-decision status opens with one of four
  fixed words.
- Adoption guidance: the desk is a shared surface across an operator's projects; a need the
  data file cannot express is raised as a Velocity proposal, never met with a local variant.

**MINOR**: additive files and a tightened optional template. No lifecycle rule, role authority,
proof obligation, or delivery closeout is re-judged. Desks instantiated before this release
should be migrated per the template's migration steps; the migration keeps every existing ID.

Proposed under Mike's request, as Velocity Maintainer, after a maintainer-reported audit of five
private consuming desks. Accepted by Mike as Velocity Maintainer on 2026-09-19 for merge and release
as `v1.7.0`. See the [proposal and acceptance record](proposals/2026-09-19-checkin-desk-repeatability.md).

## [1.6.0] — 2026-09-19

### Added — Executive Check-in Desk Template

- Optional reusable template: a standing, ID-tracked page of everything the project's Operator
  must decide or do, with a Markdown skeleton (`templates/executive-checkin-desk.md`) and a
  generic, dependency-free HTML starter (`templates/executive-checkin-desk.html`) with light/dark
  theming and placeholder content only.
- Silence is never consent: an ask stays open until the Operator answers it, and decisions within
  the team's own authority are made, owned, and recorded in a "Decided by the team" ledger rather
  than parked for a veto window. (Revised 2026-09-18 on maintainer review, which rejected the
  first draft's "if silent, it stands" default.)
- Companion to the existing Handoff Packet and Review Pack Template: those carry one piece of
  work to its next owner; this is the cross-cutting surface of every open ask to the Operator.
- New "Executive Check-in Discipline" guidance in the Project Adoption Guide; linked from the
  docs index.

**MINOR**: additive template and adoption guidance only. No changed authority boundary, proof
obligation, role definition, or prior conformance. The template documents an existing practice
from a private consuming project (in use there since 2026-09-14 under a project-specific name)
generalized to remove any project-specific naming, data, or secrets. Affected protected
artifacts: `templates/` (one new Markdown file, one new HTML file) and `docs/INDEX.md`;
`docs/PROJECT-ADOPTION-GUIDE.md` gains one adoption-guidance section.

Proposed under Mike's request, as Velocity Maintainer, to generalize the pattern into reusable
canon. Accepted by Mike as Velocity Maintainer on 2026-09-19 for merge and release as `v1.6.0`.
See the [proposal and acceptance record](proposals/2026-09-18-executive-checkin-desk-template.md).

## [1.5.1] — 2026-09-19

### Clarified — Public References and Examples

- Replace private-project references in the README and docs index with a self-contained,
  illustrative project overlay and a policy/project mapping.
- Generalize private project names and inaccessible implementation identifiers in historical
  proposals and changelog entries. Label those accounts as maintainer-reported private work;
  retain original acceptance dates, policy text, and the rationale for adopted rules.
- Update the field-guide address to the approved `velocitystandard.org` domain.

**PATCH**: publication and example cleanup only. No lifecycle rule, role authority, proof
obligation, template, or prior conformance changes. The only affected protected artifact is
`docs/INDEX.md`, whose example links change. Historical tags and Git history remain intact.

Proposed under Mike's request to remove reliance on private projects from the public repo.
Accepted by Mike as Velocity Maintainer on 2026-09-19 (merge of PR #7) for release as `v1.5.1`.
See the [proposal and acceptance record](proposals/2026-09-09-public-reference-cleanup.md).

## [1.5.0] — 2026-09-09

### Added — ADR Recordkeeping Support

- Optional complete Architecture Decision Record template: context, alternatives, rationale,
  review/acceptance, enforcement links, consequences, delivery, and supersession.
- Adoption guidance connects ADRs to the existing Architect review, invariant-binding,
  project ownership, and promotion rules. Existing project ADR formats remain usable.
- Credit the established ADR tradition, including Michael Nygard's 2011 account.

### Clarified — Public Presentation And Attribution

- Replace the imported artifact-filename convention in the adoption guide with Velocity's
  existing Capture, Decision, Tranche, and issue-record vocabulary.
- Credit Anthropic's influence on the September automation additions beside the comparison.
- Link the public field guide and qualify project adoption accounts and historical examples.
- Align a proof-mapping comment with the existing named-deferral rule; clarify that a role
  brief follows the project's declared index policy and distinguishes artifact ownership from
  live-promotion approval wording.

**MINOR**: additive template and recommended guidance, plus editorial corrections. No changed
authority boundary, proof obligation, or prior conformance. No universal per-change ADR
requirement or historical migration is introduced. Authority: Mike's request to publish and
clean up Velocity, credit external concepts, keep the standard primary, and embed ADR discipline
on 2026-09-09. Affected protected artifacts: `docs/PROJECT-ADOPTION-GUIDE.md`, `docs/INDEX.md`,
and `templates/architecture-decision-record.md`.
Other protected editorial corrections: `docs/PROOF-MODEL.md` and `templates/role-brief.md`.

Accepted by Mike as Velocity Maintainer on 2026-09-09 for merge and release as `v1.5.0`.
See the [proposal and acceptance record](proposals/2026-09-09-public-standard-and-adrs.md).

## [1.4.0] — 2026-09-09

### Added — Measured Automation Support

- Three optional reusable templates: `agent-evaluation-pack.md` for regression-testing the
  development agent/configuration, `automation-transition-contract.md` for accepted-artifact
  handoffs within existing authority, and `automation-pilot.md` for baseline comparisons,
  bounded rollout, deterministic monitoring, and quality/effort/resource measures.
- A synthetic worked example under `examples/measured-automation/` with twelve case designs
  and a tabletop trace. It is not a running integration or measured success.
- Adoption steps and control-plane pointers folded into existing docs and linked from the
  index and README. Runtime adapters, real fixtures, and measured results stay in project overlays.

### Changed — Dated Positioning And Comparison

- First-party comparison of Anthropic's AI-Native SDLC Playbook, AWS AI-DLC, GitHub Spec Kit,
  BMad Method, Kiro, Superpowers, and OpenAI harness engineering in `LINEAGE-AND-ADJACENT-WORK.md`.
- Historical context separates the method's development from its 2026-05-11 repository
  extraction and distinguishes original exclusivity language from a verified priority claim.
- Manifesto direction now acknowledges convergence and explains that its delegation grades,
  including timeout-based acceptance, remain an unadopted sketch.

### Compatibility And Acceptance

**MINOR** under this changelog's versioning rules: additive, opt-in templates and guidance;
no new universal conformance requirement, changed approval boundary, or retroactive re-judgment.
The manifesto's v2 ambition does not require a 2.0 release for these compatible additions.
No consuming project is migrated or enabled by this change. Runtime and pilot outcomes remain
unmeasured. Accepted by Mike as Velocity Maintainer on 2026-09-09 for merge and release as
`v1.4.0`; the acceptance amendment records that decision and finalizes release labels.

Proposal and authority record:
[`proposals/2026-09-09-measured-automation.md`](proposals/2026-09-09-measured-automation.md).

## [1.3.0] — 2026-07-05

### Added — Role-Brief Template

One new template, no Core/policy surface change. Source: maintainer-reported experience in
two private projects — a software application (Coordinator / Product-Owner briefs) and an
operations framework (Product-Director / Tactical / Reviewer briefs). Both reportedly
converged on the same artifact shape; promoted to core via the adoption guide's overlay-experiment→promote path
(`proposals/2026-07-05-role-brief-template.md`).

- **`templates/role-brief.md`** — a per-role **cold-start onboarding brief** that boots an agent
  *into* a Velocity role. It fills the gap between `docs/ROLE-AUTHORITY.md` (what a role owns and
  must not do) and instantiation (the artifact handed to an agent so it operates *as* that role
  from a cold start). Authority is instantiated **by reference**; two load-bearing template rules:
  **status-free** (point to living status, never a frozen paste) and **link, don't restate**
  (never paraphrase a canon rule into a drift-prone second copy — in one adopter a paraphrased
  hard-stop list silently dropped two safety-critical items). Populated per-role briefs remain
  project-overlay artifacts, as with the System Invariant Register. Linked from `docs/INDEX.md`
  and the `PROJECT-ADOPTION-GUIDE` template list.
- **`README.md`** gained an "Adoption in Practice" note about two private projects —
  maintainer-reported background, not policy or independently reproducible evidence.

### Acceptance amendment

- The template's fill-in instructions gained one line: on instantiation into a consuming project,
  **repoint the canon links** to the project's pinned Velocity reference — a dead canon link
  defeats *link, don't restate*.

## [1.2.1] — 2026-06-27

### Added — Direction & positioning artifacts admitted at root (non-normative)

No new `docs/` mass and no Core/policy surface change (per the manifesto anti-direction).
These are direction/context, not lifecycle policy, so they land at repo root and are not added
to `docs/INDEX.md`; both are linked from `README.md` under "Direction & Positioning".

- **`MANIFESTO.md`** admitted at repo root — the v2 thesis (delegation grades), secondary
  directions, and the anti-directions. It is the source of the "no new `docs/` mass"
  anti-direction that v1.1.0 and v1.2.0 both cite by name; committing it closes a dangling
  by-name dependency. Remains "direction, not policy" — not in `docs/INDEX.md` or GOVERNANCE
  Protected Paths.
- **`LINEAGE-AND-ADJACENT-WORK.md`** admitted at repo root — a positioning essay (Velocity vs.
  agent frameworks; imported lineage; what Velocity does not provide), carrying a "positioning,
  not policy" disclaimer.

### Changed — adoption & sizing guidance folded into existing canon

- **Scaling the role split** (scale-down framing; solo/pair/small-team/high-risk separation)
  and an **Overlay Experiments** protocol folded into `docs/PROJECT-ADOPTION-GUIDE.md`; its
  overlay checklist gained role-map, cadence-integration, issue-profile, and
  incident-escalation items.
- **Issue Record Profiles** (Minimal / Standard / Full) folded into
  `templates/issue-record-template.md`.
- **Tranche sizing heuristics** (split / keep-together) folded into `docs/LIFECYCLE-MODEL.md`.

### Not admitted

Candidate standalone docs `docs/ADOPTION-SCALING.md` and `docs/TRANCHE-MODEL.md` were **not**
admitted — their primitives are already defined in existing canon (`LIFECYCLE-MODEL`,
`ROLE-AUTHORITY`, `tranche-template`); only their non-redundant slivers were folded.

## [1.2.0] — 2026-06-27

### Added — Criticality Does Not Grant Mutation Authority

Folded into `docs/ROLE-AUTHORITY.md` (its natural home; no new core doc, per the manifesto
anti-direction) plus minimal pointer and template edits. Source: a maintainer-reported
incident in a private application (2026-05-14), where an agent read urgency language (`critical`) as
sufficient authority to dispatch a production promotion workflow after staging proof, without
an explicit production-promotion approval sentence.

- **Core Rule** — `critical`, `urgent`, `prod fix`, `production issue`, `ready`, `ship it`,
  and similar urgency/destination words describe priority and target relevance; they do **not**
  grant authority to mutate production or any protected live environment. The new
  `## Criticality Does Not Grant Mutation Authority` section in `docs/ROLE-AUTHORITY.md`
  enumerates what critical authorizes, what it does not, the explicit operator approval
  sentences that *do* authorize production mutation, and the signals that are **not** sufficient
  (including successful staging proof and prior-tranche approval).
- **Default closeout** — after staging/host-qualified proof, the default state is the
  promotion-readiness disposition (cross-referenced to Branch Hygiene and Lifecycle Model
  `Promotion mode`, not restated): *Ready for production promotion; awaiting explicit operator
  approval.* When capable-but-unapproved, the correct result is the existing `Blocked`
  disposition (reason: missing production-mutation authority), not improvisation.
- **Pointer + obligations** — one new row in the `docs/ARTIFACT-AUTHORITY-BOUNDARIES.md`
  Protected Artifacts table (Production / live-lane mutation → Operator unless delegated);
  `docs/PROJECT-ADOPTION-GUIDE.md` Overlay Requirements now requires the overlay to define the
  exact production-mutation approval phrase(s), including whether `ship it` qualifies.
- **Template block** — a `Promotion Authority` field block (Target live lane / Requested
  mutation / Exact approval sentence / Approved by / Approval timestamp / Commit-ref / Promotion
  mechanism; *"if any field is missing, do not mutate the live lane"*) added to the existing
  `templates/review-pack-template.md`, with the two decisive fields mirrored into
  `templates/handoff-packet.md`. No new template.

### Compatibility

**Additive doctrine (MINOR)**, not a breaking change. Existing canon already required explicit
approval/delegation for production mutation (`ROLE-AUTHORITY` Operator: "production mutation
approval unless explicitly delegated"; `LIFECYCLE-MODEL` `Promotion mode`: "live or higher-lane
mutation has been explicitly approved"; "do not cross from one mode to another implicitly"). Any
closeout that promoted on bare urgency language was already non-conformant under v1.1.0; this
makes that constraint enforceable and adds the explicit-approval-sentence requirement plus the
template block. It invalidates an **informal overlay shorthand** (`critical` / `prod fix` /
`ready` as live-mutation authority), not a Velocity-conformant practice, so it does not trip the
MAJOR re-judge test.

Proposal of record: [`proposals/2026-05-14-critical-does-not-authorize-production.md`](proposals/2026-05-14-critical-does-not-authorize-production.md).

## [1.1.0] — 2026-06-27

### Added — Invariant-Binding Doctrine

Folded into `docs/PROOF-MODEL.md` (its natural home; no new core doc, per the manifesto
anti-direction against growing `docs/` mass) plus two reusable templates. Source: the
maintainer-reported integrity pilot in a private application (2026-06-26/27), where an audit
identified 11 load-bearing invariants without enforcement. The pilot informed this doctrine;
its implementation and review artifacts are not publicly reproducible evidence.

- **Core Rule** — an invariant is real only if a mechanism enforces it; proof must map to
  every invariant a change *touches*, not only the one the tranche *declared*.
- **Proof Mapping** — narrowed: a load-bearing invariant may no longer close as
  `residual` / `out of scope`; it is bound (with an `Enforcement:` rung + `file:line`) or
  explicitly deferred to a named owner.
- **New `## Invariant Binding` section** — the enforcement ladder
  (`PREVENT > DETECT > RUNTIME_GUARD > HOPE`); loudness-as-binding; Detect-decays /
  Prevent-is-permanent; blast × silence × reversibility triage with a lethal quadrant that
  MUST reach `PREVENT`; sequence-the-lethal-quadrant-first; seam invariants + a design-time
  seam-review gate; bind-to-touched (not bind-to-declared); no-residual-for-load-bearing;
  the standing System Invariant Register; guarded-but-untested-is-not-fully-bound; and five
  binding-quality lessons reported while implementing reversible operations:
  gate–guard parity, know-what-your-guard-can-see, durable-prevention-survives-the-toolchain,
  bind-the-whole-surface-not-a-sample, and adversarial-per-slice-verification-with-pin-to-head.
- **New templates** — `templates/system-invariant-register.md` (standing register format) and
  `templates/adr-enforcement-field.md` (inline ADR `Enforcement:` field convention), both
  linked from `docs/INDEX.md`.

### Compatibility

The pre-existing bare `residual / blocked` proof-mapping disposition is intentionally
invalidated **for load-bearing invariants** — they must be bound or explicitly deferred to a
named owner. Existing closeouts that leaned on `residual` for a load-bearing invariant are
retroactively non-conformant and should be re-triaged. Non-load-bearing invariants are
unaffected. (Treated as MINOR rather than MAJOR: the canon line is new — v1.0.0 was the
establishing commit with no downstream conformance history to break beyond the triggering
pilot, which drove the change.)

Proposal of record: [`proposals/2026-06-27-invariant-binding-doctrine.md`](proposals/2026-06-27-invariant-binding-doctrine.md).

## [1.0.0] — Velocity lifecycle canon established

Initial canon: lifecycle model, role authority, artifact-authority boundaries, control planes,
proof model, branch hygiene, project-adoption guide, governance, and the core template set.

[1.11.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.11.0
[1.10.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.10.0
[1.9.1]: https://github.com/solidcitizen/velocity/releases/tag/v1.9.1
[1.9.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.9.0
[1.8.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.8.0
[1.7.2]: https://github.com/solidcitizen/velocity/releases/tag/v1.7.2
[1.7.1]: https://github.com/solidcitizen/velocity/releases/tag/v1.7.1
[1.7.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.7.0
[1.6.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.6.0
[1.5.1]: https://github.com/solidcitizen/velocity/releases/tag/v1.5.1
[1.5.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.5.0
[1.4.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.4.0
[1.3.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.3.0
[1.2.1]: https://github.com/solidcitizen/velocity/releases/tag/v1.2.1
[1.2.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.2.0
[1.1.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.1.0
[1.0.0]: https://github.com/solidcitizen/velocity/releases/tag/v1.0.0
