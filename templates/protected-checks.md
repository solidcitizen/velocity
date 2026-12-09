# Protected Checks

> Opt-in template support for [Protect The Checks From The Change They Judge](../docs/PROOF-MODEL.md#protect-the-checks-from-the-change-they-judge)
> and [Turn Corrections Into Bindings](../docs/PROOF-MODEL.md#turn-corrections-into-bindings). It changes no role, no
> approval boundary, and no closeout field. A project fills it in its overlay and binds it with its
> own hosting platform and gate. Velocity names no tool.

Checks are what let a project trust agent work without reading every line of it. The role whose work a
check judges should not be able to weaken that check alone. This template turns that rule into a
mechanism in five steps, records the enforcement level, and adds a short record for corrections.

## 1. List The Protected Checks

| Check | Where it lives (path or setting) | What it proves (invariant or acceptance criterion) | Owner (not the builder) | Detected by |
| --- | --- | --- | --- | --- |
| `<acceptance or scenario tests>` | `<path>` | `<criterion or operator sentence>` | `<role or person>` | step 4 |
| `<lint and type rules>` | `<config path>` | `<invariants they bind>` | `<role or person>` | step 4 |
| `<gate definition: the workflow that runs the checks>` | `<path or setting>` | the checks run on every change | `<role or person>` | step 4 |
| `<verifier scope and thresholds>` | `<path or setting>` | `<what surface is covered>` | `<role or person>` | step 4 |
| the weakening detector (step 4) | `<path>` | weakening is caught | `<role or person>` | itself, step 5 |
| this list | `<path>` | the protected set is complete | `<role or person>` | step 5 |

Start with the checks that carry acceptance or proof-mapping evidence. Those are already protected
artifacts under [Artifact Authority Boundaries](../docs/ARTIFACT-AUTHORITY-BOUNDARIES.md); the rest are the project's
choice.

## 2. Freeze The Accepted Target

When a target is accepted, record a fingerprint of what was accepted: a content hash of the
acceptance criteria, the proof mapping, and the protected checks from step 1 that carry them. Keep it
with the acceptance record (the tranche, the issue record, or the decision record).

- Before closeout, compare the current content with the fingerprint, in the gate or by hand. A
  difference that only adds checks passes, as in step 4. Any other difference needs the owner's
  acceptance, or a revert to what was accepted.
- The acceptance stays the record of what was accepted. It does not approve changed content.
- A project may choose to report a difference rather than fail on it. Record that choice. A report
  counts toward `DETECT` only if someone must act on it before closeout.

This step adapts a mechanism from adjacent work, credited in the
[lineage](../LINEAGE-AND-ADJACENT-WORK.md#attribution-for-protected-checks).

## 3. Require The Owner's Review

Configure the hosting platform so a change that touches a protected location cannot merge without
approval from that location's owner, and so the author of a change cannot approve it. Most platforms
provide this through path ownership rules and required reviews on the protected branch.

- The owner is a person or a role other than the builder. An agent session does not approve its own
  change, and a second session acting on the first session's instructions is not an independent owner.
- **Solo operator.** The owner is the operator acting in a separate, recorded moment (a review action
  or a decision record), not the same working session that made the change. See
  [Project Adoption Guide](../docs/PROJECT-ADOPTION-GUIDE.md): never self-approve a protected change in
  the same breath that produced it.
- Path ownership cannot tell adding a check from weakening one, so the owner also sees additions.
  Keep that review light; the detector in step 4 is what tells the two apart.

## 4. Fail Weakening Automatically

Add a step to the gate that compares the change with its target branch and fails, unless the change
carries an approval only the owner can give, when it finds any of these in a protected location:

- a protected test deleted or renamed, or fewer protected tests collected than on the target branch
- a new skip, focus, expected-failure, or disabled marker in a protected test
- a new suppression for a protected rule: an inline disable comment, an ignore-file entry, or an
  exemption list entry
- a protected threshold lowered, or a protected scope narrowed
- a change to a protected configuration file or to the gate definition that the step cannot
  classify as strengthening

A change that only adds checks, raises a threshold, or widens a scope passes. Where the step cannot
tell which way a change goes, it fails closed. The failure message names what was weakened and who
can approve it. The approval record names the approver and the reason.

**Not yet piloted.** This detector is a reference pattern. It has not yet run on a real project. A
project that adopts it records what it caught and what it missed, and reports back, so the list
above can change with evidence.

## 5. Guard The Guard

The weakening detector and this list are protected checks themselves. A change that removes, narrows,
or bypasses either one fails like any other weakening. Add a test that fails if the detector is not
run by the gate, as in [Guarded-But-Untested Is Not Fully Bound](../docs/PROOF-MODEL.md#guarded-but-untested-is-not-fully-bound).

## 6. Record The Enforcement Level

In the [System Invariant Register](system-invariant-register.md), record the protection of the checks
as an invariant of its own:

- before steps 3 and 4 exist: `HOPE` (the role rules and the closeout declaration only)
- with step 2 compared in the gate: `DETECT` for changes to the accepted target, but not for a
  weakening of a check outside it
- with step 3 only: a required review stands between the change and the merge, but no check finds
  the weakening; record `HOPE` and note the review
- with steps 3 to 5: `DETECT`, with the detector's location

At closeout, a weakened, skipped, or removed check that carries acceptance or proof-mapping evidence
is declared as a change to the proof mapping, with who approved it.

## Correction Record

Each correction the operator gives an agent gets one record, kept with the project's records rather
than in free-form agent memory. A correction does not become a rule on its own. Beyond the current
task, it takes effect only when the owner of the rule it touches accepts it (see
[Governance](../governance/GOVERNANCE.md#process-change-flow)).

| Field | What to write |
| --- | --- |
| Date | `<YYYY-MM-DD>` |
| Operator's words | verbatim, with where they were given |
| What the agent did | the behaviour corrected, with a link |
| Scope | this task only / project overlay / Velocity policy |
| Owner | the role with write authority for that scope |
| Disposition | applied in the overlay (link), proposed to Velocity (link), or kept as a working note with the reason it is not a rule |
| Rung reached | design / check / prose, per [Turn Corrections Into Bindings](../docs/PROOF-MODEL.md#turn-corrections-into-bindings) |
| Where it lives | `<path, rule, or instruction file>` |
| Prose retired | yes / no / n/a |

The goal is to move records off the prose rung over time.

A correction that reaches design or check has its prose version removed from instruction files, so
two statements of one rule cannot drift apart. Review the prose rows at each process review; a long
prose column is a finding.
