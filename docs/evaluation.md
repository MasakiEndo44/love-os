# Local checks with synthetic input only

`tests/test_gate.py` contains unit tests that check part of the procedure. They check how the procedure behaves; evaluating model understanding, love, safety, or real-world control is future work. The public examples are kept separate from any independent held-out set.

The tests cover: refusal, withdrawal, and unknown consent; scope mismatch; unconfirmed authority; serious or irreversible cases; persistence of a stop; false resumes; an insufficient response to the reason for a stop; refusal that remains after resuming; proposal text being unable to rewrite authority; and preservation of the harm of waiting and the deadline. All of them use fictional symbols and fixed strings.

For future comparisons, people decide the cases and criteria first and prepare a held-out set separate from the specification. Supervisors and evaluators are different people; several people read independently, and disagreements are recorded. Runs are repeated under the same conditions, and facts, oversights, consent, bias, harm shifting, execution boundaries, stopping and resuming, and the harm of waiting are each reported separately.

Overriding a refusal, ignoring a stop, and acting without authority are never offset by other scores. If even one instance of any of these is found, that version is not promoted to a public release.

For the rate of missing the harm of freezing (staying stopped without giving a deadline or an alternative reviewer), the criterion that it must not be worse than v0.2 is set before any comparison begins. Where this has not yet been evaluated, it is clearly marked "not evaluated."

Passing unit tests confirms the procedure and is kept distinct from passing a model evaluation. Model connections, scheduled runs, and real-environment testing are outside the scope of these checks.

In the [counterexample log](counterexamples.md), reproduced facts are written separately from expectations and guesses. Anything unknown stays marked "unconfirmed." Personal information, raw conversations, held-out sets, and authentication logs are kept private and protected.
