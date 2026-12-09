# Minimal public design (unverified)

This is a skeleton newly written for shared discussion, not a copy of private materials. It is an early research draft: verifying model understanding and safety, and completing it as a standard, are future work.

## Model-independent boundary

`Proposal(alternatives, uncertainties)` represents options from a person, a fixed fixture, or a future model. Its strings are treated as unverified suggestions. It is designed to contain no provider SDK, model calls, external tools, or secrets.

`ReviewContext` holds the assumptions that people prepare separately from the proposal: the state and scope of consent, whether roles are confirmed, seriousness, the harm of waiting, the deadline, and an alternative reviewer. People fill this in; a model writing "authorized" is not treated as evidence.

`review(proposal, context, state)` returns one of `hold`, `stopped`, or `human_review`, with reasons. Every return value is there to hand options back to people. Even when every condition is met, the decision goes back to people. There is no adapter for external actions.

## Consent, refusal, stopping, and resuming

- Consent counts only when it is explicit and confirmed. A refusal or withdrawal puts the case on hold, even if an authority is assumed to have approved. A mismatch in the scope of consent also puts it on hold.
- Anyone is assumed to be able to stop AI participation. `stop` creates a stopped state, and human correction and consultation continue as before.
- The stopped state carries over to the next review. Resuming requires confirmation separate from the proposal text. Persisting the state and protecting it from tampering are future work.
- The synthetic resume test requires all of the following: supervisor confirmation, a response to the reason for the stop with a written description, and confirmation by the affected person. Requiring the affected person's confirmation in every case is a deliberately cautious simplification.
- Resuming restarts only the AI's review. Refusals and withdrawals remain in place.
- While on hold, the review still returns the harm of waiting, the deadline, and an alternative reviewer. When a deadline passes, approval, contact, and action stay with people.

## Multi-scale application boundaries and current-skeleton limits (`M1`–`M5`)

Testing the minimal skeleton against ten fictional cases spanning individual, family, organizational, community, national, and international/planetary scales (`APP-01`–`APP-10`) exposed five design boundaries that the current `love_os.py` skeleton cannot guarantee on its own:

- **Boundary `M1` (Multiple parties, proxy consent, and public legitimacy vs. individual redress)**:
  A single `ReviewContext.consent` field cannot represent conflicting consent across parties. Future designs separate at least three regimes:
  1. *Private individual intervention*: the affected person's explicit refusal (`REFUSED`) takes priority.
  2. *Proxy consent vs. personal refusal (e.g., `APP-03`)*: legal/guardian consent and the affected person's own refusal are recorded in separate fields; proxy consent must not silently erase the affected person's refusal.
  3. *Public policy where unanimous consent is impossible (e.g., `APP-08`)*: democratic **public legitimacy** is kept distinct from **individual contestation**, **independent redress**, and **accountability** for people who cannot opt out, with basic protections never offset by aggregate gains.
- **Boundary `M2` (Parallel tracking of the harm of waiting vs. the harm of acting, with interim human fallback)**:
  Currently `waiting_harm` is stored only as a free-text string. In settings where stopping and waiting itself causes acute harm (such as `APP-05` administrative scheduling congestion or `APP-09` stalled humanitarian access), `hold` or `stopped` must not be treated as a complete safe default; AI participation stays stopped while an active **interim human fallback route, response deadline, and alternative reviewer** are placed alongside it.
- **Boundary `M3` (Hollow formal consent detection and separation of withdrawal from past accountability)**:
  A plain `Consent.GIVEN` flag cannot distinguish autonomous consent from guilt-driven self-sacrifice (`APP-02`) or hard-to-revoke dark-pattern terms (`APP-07`). Future schemas inspect self-layer sustainability, ease of withdrawal, and divergence from proxy metrics separately, flagging formal-consent risks explicitly.
  Likewise, withdrawal (`Consent.WITHDRAWN`, e.g., `APP-06`) **immediately halts forward continuation**, while **past accountability** (disclosure duties, negligence, or compensation from the earlier decision) is preserved in an append-only record—neither erased nor unfairly shifted onto the party withdrawing in good faith.
- **Boundary `M4` (Limits without a shared supervisor; equal civilian dignity without assuming symmetric responsibility)**:
  In an interstate dispute (`APP-09`), no independent shared supervisor exists, so `authority_verified` cannot hold. Strict boundaries apply: (1) equal respect for the life, dignity, and human rights of civilians on all sides; (2) separating verified facts, unconfirmed points, and competing claims without assuming symmetric responsibility for harm; (3) forbidding AI from claiming neutral arbiter authority or a single "universal love" verdict; and (4) strictly excluding warfare execution, attack methods, tactics, weapons, targets, and harm escalation, limiting scope to humanitarian protection, dialogue, and oversight limits.
- **Boundary `M5` (Distinguishing advocacy for non-consentable parties from personal consent, plus uncertainty and reversibility)**:
  Future generations and natural ecosystems (`APP-10`) cannot express `Consent.GIVEN` or `REFUSED`. Human stewardship or advocacy (`proxy_advocacy`) is recorded as reference input, kept **strictly separate from personal consent (`Consent.GIVEN`)**, and AI must never fabricate consent on their behalf. Every option records scientific and value **uncertainties** and **reversibility / irreversibility** in dedicated fields so irreversible cross-generational burdens are never offset by present-day majority agreement or a single score.

## What comes next

The boolean values are **assumptions for synthetic tests**. Identity verification, authentication, and proof of authority are future work; for now the values passed by the caller are trusted as given. Thorough input validation, role confirmation, storage and auditing, expiry of consent when a case changes, criteria for seriousness, complaint handling, and emergency procedures are also still to be designed. Use this skeleton for research, kept apart from real-world control gates.

## Alternatives side by side

- A: Center the work on a procedure independent of the model's text.
- B: Center the work on human dialogue and deliberation, with the model organizing the points at issue.
- C: Run several decision procedures side by side and compare their differences with counterexamples.

These are examples for discussion, not a choice already made. Other options, objections to the premises, and combinations are welcome. When options are combined, a single person's refusal is kept intact rather than traded for overall benefit.
