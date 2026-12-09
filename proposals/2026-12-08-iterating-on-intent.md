# Process Change Proposal — Iterating On Intent As The Goal-Setting Paradigm

- Proposal:
  - Make iterating on intent Velocity's paradigm for goal setting.
  - Adopt "intent" and "stated intent" as defined terms, and carry them through the canon.
  - Record the nuances and gaps the change exposes rather than smoothing them over.
- Status: Accepted 2026-12-08 (desk CK-89 A).
- Date: 2026-12-08
- Authority owner: Mike, Velocity Maintainer
- Mode: Process evolution
- Source:
  - The maintainer noted on 2026-12-08 that newer methods use "intent" where Velocity uses
    "requirements". He said that "iterating on intent as the primary driver of goal setting" is
    incredibly useful, and asked how Velocity should take it in.
  - He approved a direction proposal (desk CK-88 A) and raised its rank in the same ruling: "I
    would elevate 'iterating on intent' as a goal setting paradigm so that idea should percolate
    through the changes; agree it is mostly terminology, but it likely has deeper nuance in
    places, and may expose gaps (in a good way of our own iterating on intent!)"
- Proposed version: 1.12.0 (minor), with the other held 1.12.0 work.
- Disposition: Velocity repo proposal; merged via PR #28 on 2026-12-08. Release waits on the
  maintainer's word, with the other 1.12.0 work.
- Affected protected artifacts:
  - `docs/LIFECYCLE-MODEL.md`
  - `docs/ARTIFACT-AUTHORITY-BOUNDARIES.md`
  - `docs/PROOF-MODEL.md`
  - `docs/ROLE-AUTHORITY.md`
  - `templates/tranche-template.md`
  - `templates/review-pack-template.md`
  - `templates/handoff-packet.md`
  - `templates/issue-record-template.md`
  - `templates/decision-records.md`
  - `templates/decision-levels.md`
  - `templates/AGENTS.fragment.md`
  - Not protected policy, but changed: `examples/management-reference/README.md`, `MANIFESTO.md`, `LINEAGE-AND-ADJACENT-WORK.md`,
    `CHANGELOG.md`, and the goal-setting charter (a dated amendment).
- Project-specific or reusable: reusable. Names no project, tool, or organization.

## Evidence

All observed in the repository at `main` 300d155 unless marked.

- **Velocity already protects intent under an older name.**
  - The operator sentence is the operator's need in their own words.
  - It is a protected artifact: "silent rewrite to match implementation" is forbidden.
  - It heads the tranche closeout, the review pack, the handoff packet, and the proof mapping.
  - Released canon is used by consuming projects. One consuming project's records mention it in 19
    files (observed 2026-12-08).
- **The word fits what is already there.**
  - The first product-lifecycle stage was defined as recording "the operator need, defect,
    ambiguity, or goal": intent capture in all but name.
  - The automation-pilot template already measures elapsed time from "accepted intent" to
    acceptance.
  - The manifesto's proof-as-spec direction says to "preserve the operator's intent and its change
    authority".
- **Newer methods use the word.**
  - AWS's AI-DLC workflows, release v2.11.5, keep records under `intents/<intent-record>/`.
  - GitHub's Spec Kit calls its approach "intent-driven development" and names "the gap between
    intent and implementation" (observed 2026-12-08).
  - Both treat intent as the source of truth. Neither says much about who may change it.
- **Velocity treats intent as fixed.**
  - Its protections aim at drift: the work rewriting the intent.
  - It has no named loop for revising intent on evidence, and no name for the opposite failure.
- **One collision.** The goal-setting charter's question 9 used "intent" for a party's claim about
  its own aims.

## Change

1. **Manifesto, new section "Iterating On Intent"**, placed before the operating-model layer. It:
   - defines intent and the stated intent;
   - makes iterating on intent the goal-setting paradigm, with a goal as the current revision of an
     intent committed for a period with measures;
   - names the two failures that bracket it, drifting intent and frozen intent;
   - says what separated write authority adds: anyone may propose a revision with evidence, only the
     owner revises in their own words, and revisions are identifiable;
   - separates intent, goal, requirement, and acceptance criterion in one table;
   - lists the gaps below and runs the five tests for the core.

   Two small connections are made elsewhere in the manifesto: "what are we trying to do" is marked
   as the intent, and the operating-model layer's learning loop is named as iterating on intent at
   an organization's scale.
2. **Terminology carried through the canon.** The words change in each file below; there is no new
   obligation except where noted.
   - **Lifecycle model.**
     - `Requirement capture` becomes `Intent capture`, with the old name noted.
     - A paragraph says any later stage may send a finding back to the intent's owner.
     - L0 Mission reads "business intent and goals".
     - The task frame's `Goal` quotes or links the stated intent it serves.
   - **Artifact authority boundaries.**
     - The core rule names stated intent beside requirements.
     - The protected-artifact row reads "stated intent (operator sentence)".
     - The Tester line covers the stated intent.
     - The closeout line asks, only if the owner revised the intent during the work, for the
       revision the work was accepted against and who revised it. This is a new conditional
       closeout line.
   - **Proof model.**
     - The V-model's top row reads "stated intent (operator sentence)".
     - The proof-mapping example uses the new name.
     - *Proof And Acceptance Cover A Revision* gains one bullet: criteria derived from a stated
       intent serve one revision of it, and are revisited when the owner revises it.
   - **Role authority.** The Tester may not rewrite "the requirement or the stated intent".
   - **Templates.**
     - The tranche template's `Goal` quotes or links the stated intent.
     - The tranche closeout gains an `Intent finding:` line for evidence that the intent itself
       should change, sent to its owner.
     - The review pack, handoff packet, and issue record use the new name.
     - The initiative record names the stated intent and its revision.
     - The decision-levels profile adds stated intent to the strategy record and to the authority
       extension. Its revalidation rule also fires when a stated intent changes.
   - **Agent entry fragment.**
     - A short *Intent* section: quote or link the stated intent, never paraphrase it into the goal
       of your work.
     - Propose a change to the intent's owner with evidence, rather than moving your own target.
3. **Goal-setting charter, dated amendment.**
   - Research question 14 asks whether iterating on intent drives goal setting, and how to measure
     frozen intent.
   - Question 9 says "aims" instead of "intent".
4. **Management reference (example).** The standing method's *Frame* step reads the stated intent
   and its revision. Its *Decide and adjust* step sends a finding about the intent to its owner. The
   stale line calling goal setting future work points to the charter and the paradigm.
5. **Lineage.** Credits mission command's commander's intent and Bungay's *The Art of Action* as
   parallels. It names AI-DLC's and Spec Kit's use of the word, and states Velocity's addition: who
   may revise an intent.

## Gaps And Nuances Register

The maintainer asked that the gaps this exposes be recorded as findings. Each has a disposition.

| # | Gap or nuance | Disposition |
|---|---|---|
| 1 | **Owner versus keeper.** The authority table gives the stated intent to the Coordinator "with operator evidence". Under the paradigm, the intent belongs to the person whose intent it is. The Coordinator keeps the record. Today a Coordinator could revise the record on evidence of what the operator wanted, without the operator's own words. | **Open: a maintainer decision.** It changes authority, so it is not applied here. Candidate rule: the owner revises; the Coordinator records and may correct only a transcription error. |
| 2 | **Revision identity.** An intent has no revision marker, so "derived from an earlier revision" cannot be checked. Seeds exist: the decision-levels profile's `current record revision`, and the initiative record's parent goals "and revisions". | **Partly settled.** The proof model says derived criteria serve one revision, and the initiative record names the revision. A work-level revision field waits for a project to pilot one. |
| 3 | **Commitments mid-period.** When an intent is revised mid-period, the key results and commitments derived from it are neither clearly kept nor clearly released. | **Open.** Goal-setting charter question 14, with the existing questions 12 (what forces closure) and 13 (who must be told). |
| 4 | **Paraphrase drift.** Agents restate intent in task frames, tranche goals, pull request descriptions, and decision summaries, and drift enters there unseen. This project's own decision log once restated a proposal's effect more strongly than the proposal did; it was corrected. | **Settled here.** "A paraphrase is not the intent": the task frame and tranche `Goal` quote or link it, and the agent fragment says so. A separate pending proposal, to record the operator's own words when a decision is closed, is the same discipline. |
| 5 | **Frozen intent goes unnoticed.** Nothing routes a finding that the intent is wrong back to its owner at work level, or measures how long one waits. | **Partly settled.** The lifecycle-model paragraph and the tranche `Intent finding:` line route it. The wait is measured under charter question 14. At organization level, the operating-model layer's planned drift check is the place. |
| 6 | **Intent written by agents.** When an agent breaks a larger intent into pieces of work, the work-level goal is the agent's own text, not an owner's statement. | **Open.** Candidate: derived intent is a proposal until the owner of that level accepts it, unless it falls inside delegated authority. It goes into the decision-levels profile after a pilot. |
| 7 | **The goal-setting charter's question 9** used "intent" for a party's claim about itself. | **Settled here.** It now reads "aims". |
| 8 | **"Architecture intent only"** in the minimum-proof table. | **No change.** It already means a claim about what is intended, not yet built, which agrees with the new term. |
| 9 | **"Requirement" is kept.** A wholesale rename would blur intent with its checkable form and churn every consumer's records. | **Settled here.** "Requirement" stays for checkable statements. Only two labels change, and each keeps its old name beside it. |
| 10 | **The review loop never revised the top.** The standing method released in 1.9.0 (from the 2.0 experimental line, which aimed at goal-driven management) iterates plans and allocations at every level. Its *Frame* step reads the accepted purpose as given, and its *Decide and adjust* step continues, changes, holds, or stops work beneath that purpose. Goal setting was left as "a separate future design effort". | **Settled here.** *Frame* reads the stated intent and its revision. *Decide and adjust* sends a finding about the intent to its owner. The reference points to the charter and the paradigm, because the line saying goal setting was future work had been stale since the charter. This is the closest link between the paradigm and the earlier 2.0 work. |

## Compatibility

MINOR by the changelog's rule. Each change is one of these kinds:

- **A renamed label with the old name kept beside it.** A record that says "operator sentence"
  still conforms.
- **A defined term** in the direction.
- **"Should" doctrine.**
- **A new template line:** `Intent finding:`.
- **One conditional closeout line.** It applies only when the intent's owner revised it during the
  work. Work that conformed before does not stop conforming.

No role gains or loses authority: gap 1 is left open for that reason.

## Not In Scope

- Changing who owns or may revise a stated intent (gap 1).
- A work-level revision field (gap 2), rules for derived intent (gap 6), and a goal-setting method.
  The method stays behind the charter's review gate.
- Any tool, engine, or vendor.

## Proof and Disposition

Prepared on branch `proposal/iterating-on-intent` from `main` at 300d155.

- `git diff --check` clean.
- Relative links and anchors in the changed files checked by script, including the new
  `#iterating-on-intent` anchor.
- The changed files were searched for consuming organizations' names.
- 37 renderer tests pass (no code change).

Approved by Mike as Velocity Maintainer on 2026-12-08 (desk CK-89 A) and merged via PR #28 by the
CPO session under Delegated Mechanics. Under the same ruling, the open gaps go on the maintainer's
work list. The owner-versus-keeper rule (gap 1) comes back as its own proposal after one consuming
project has tried it. The release stamp waits for the maintainer's word, with the other 1.12.0 work.

## Decision

- Accepted: 2026-12-08, desk CK-89 A
- Rejected:
- Deferred:
- Owner: Mike, Velocity Maintainer
- Date: 2026-12-08
