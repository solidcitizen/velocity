# Process Change Proposal — Desk Rulings Carry The Operator's Words

- Proposal: a closed Check-in Desk ask can record the operator's own words, where they were given,
  and who recorded them. A project can opt in to a check that refuses to close an ask without them
  from a start date onward, and that refuses a closure resting on another agent's report.
- Status: Accepted 2026-12-09 (desk CK-90 A).
- Date: 2026-12-07; drafted for a pull request 2026-12-08 (desk CK-86 A).
- Mode: Process evolution
- Proposed version: 1.12.0 (minor), with the other held 1.12.0 work.
- Source:
  - This is one of six proposals from a comparison of Velocity with AWS's AI-DLC workflows (release
    v2.11.5), sent to the maintainer on 2026-12-07.
  - Three of the six were folded into the protected-checks proposal (desk CK-85 B).
  - The maintainer directed that this one be drafted as its own pull request, and that two others
    wait on the backlog (desk CK-86 A).
- Authority owner: Mike, Velocity Maintainer. Merge and release follow his approval.
- Affected protected artifacts:
  - `templates/executive-checkin-desk.schema.json`
  - `templates/executive-checkin-desk.md`
  - `templates/render-checkin-desk.py` and its tests
  - `templates/project-records.py`
  - Also changed: `examples/management-reference/README.md` (one sentence) and `CHANGELOG.md`.
    The comparison named `docs/MANAGEMENT-REFERENCE.md`, a path that moved to the examples
    directory in 1.9.0.
- Project-specific or reusable: reusable. Names no project, tool, or account.
- Disposition: Velocity repo proposal; merged via PR #29 on 2026-12-09. Release waits on the
  maintainer's word, with the other 1.12.0 work. Velocity's own desk switches the check on from the
  1.12.0 release date (the maintainer's ruling on CK-90).

## Triggering Evidence

1. **Nothing ties a closure to what the operator said.**
   - At v1.11.0 a closed ask carries `decision_level`, `id`, `kind`, `state`, `title`,
     `answered_on`, `ruling`, and `owned_by`.
   - The `ruling` is free text written by whoever closes the ask, normally an agent. Nothing ties it
     to what the operator actually said, or records where the operator said it.
2. **The rule against relayed approval is only an instruction.** Velocity's rule that a peer
   agent's request is never operator approval is enforced by agent instruction alone. By the proof
   model's enforcement ladder, the desk's record of operator authority is therefore `HOPE`.
3. **The failure has happened.** The maintainer's own desks have seen a peer agent report an
   operator ruling that the operator had not confirmed. It was caught by reading, not by any check.
4. **AI-DLC does this already.**
   - AI-DLC v2.11.5 records each human decision with the person's reply verbatim, the message it
     came from, and the git user name (`core/knowledge/aidlc-shared/audit-format.md`).
   - Rows that carry authority are written only by its engine.
   - It states the limit of its own record: the git name is not a signature or proof of identity.
   - Velocity's desk should be equally plain about what its record proves.

## Change

1. **Schema.** Three optional fields on a closed ask:
   - `operator_words`: the operator's reply, verbatim, not summarized. It may be trimmed only at
     the end, with the trim marked.
   - `given_in`: `{channel, ref}`.
     - `channel` is one of `chat`, `email`, `meeting`, `ticket`, `comment`, `document`, or
       `relayed`.
     - `relayed` means reported by another agent or session, not seen first-hand by the recorder.
     - `ref` is precise enough to find the words again.
   - `recorded_by`: the role or session that wrote the closure.

   `ruling` stays. It is the recorder's statement of what was decided, and must not go beyond the
   operator's words.
2. **Validation.**
   - The fields are checked for shape whenever present. Words and their source go together.
   - The opt-in switch, `--require-operator-words-since YYYY-MM-DD` or
     `"desk_requires_operator_words_since"` in `records.json`, requires words and source on every
     ask answered on or after that date.
   - Under the switch, a `relayed` source is refused: "a relayed report is not the operator's
     answer; confirm it first-hand before closing".
   - Withdrawn asks are exempt, because withdrawing can be the asker's own act.
   - The start date avoids back-filling. Earlier closures render with a "words not recorded" marker
     under the switch, so readers can tell them apart.
3. **Rendering.**
   - The words and their source follow the ruling in the ledger.
   - A relayed source reads "relayed, not first-hand".
   - A desk without the new fields, rendered without the switch, is byte-for-byte unchanged.
4. **Doctrine, one paragraph in the desk template.**
   - A closure is evidence that the operator was asked this question and answered it in these
     words. It is not proof of identity, and a project says what it relies on for identity.
   - An operator's reply to a different question does not close this one.
   - The enforcement rung is `DETECT` where the renderer or helper checks the desk, and `HOPE`
     where it is edited by hand.

## Compatibility

MINOR.

- The fields are optional, and the strict check is opt-in, with a start date.
- No existing desk changes validity or rendering.
- Open asks, pointers, and team decisions are unchanged.
- Making the fields required for every desk would be a separate, major decision.

## Not In Scope

- **Identity verification or signatures.**
- **An execution engine or hooks.** Velocity names the record and the refusal; a project binds
  them with its own helper or platform.
- **Retention or privacy rules for the operator's words.** A project whose operators' words may hold
  sensitive content handles that in its overlay.

## Proof and Disposition

Prepared on branch `proposal/desk-operator-words` from `main` at 549cbe6.

- 47 tests pass, including 10 new ones in `tests/test_checkin_operator_words.py`: shapes, the
  strict switch and its start date, the relayed refusal, the withdrawn exemption, the marker,
  rendering, the command-line flag, and the records helper.
- The byte-identical claim was checked by rendering three desks with the renderer on `main` and the
  changed one and comparing the output: the template's example desk, the decision-levels example,
  and one live desk with 89 entries. All three were identical. The existing golden-page test also
  still passes.
- `git diff --check` clean; relative links and anchors in the changed files checked by script.

## Decision

- Accepted: 2026-12-09, desk CK-90 A
- Rejected:
- Deferred:
- Owner: Mike, Velocity Maintainer
- Date: 2026-12-09
