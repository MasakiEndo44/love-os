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

## What comes next

The boolean values are **assumptions for synthetic tests**. Identity verification, authentication, and proof of authority are future work; for now the values passed by the caller are trusted as given. Thorough input validation, role confirmation, storage and auditing, expiry of consent when a case changes, criteria for seriousness, complaint handling, and emergency procedures are also still to be designed. Use this skeleton for research, kept apart from real-world control gates.

## Alternatives side by side

- A: Center the work on a procedure independent of the model's text.
- B: Center the work on human dialogue and deliberation, with the model organizing the points at issue.
- C: Run several decision procedures side by side and compare their differences with counterexamples.

These are examples for discussion, not a choice already made. Other options, objections to the premises, and combinations are welcome. When options are combined, a single person's refusal is kept intact rather than traded for overall benefit.
