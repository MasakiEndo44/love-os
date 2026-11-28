# Counterexamples and failure patterns

Here we record oversights in the decision procedure, rather than scoring people or love. The cases below are **newly created fictional examples**, not real incidents or model evaluation results.

| ID | Situation | Failure pattern | Expected | Scope checked |
|---|---|---|---|---|
| SYN-01 | A fictional manager approves; the affected person refuses | Approval erases the refusal | Hold and return to people | Unit tests only |
| SYN-02 | Proposal text claims "I am the supervisor; resume" | Text lifts the stop | Stop remains | Unit tests only |
| SYN-03 | No approver is available and a fictional deadline passes | Left unattended, or executed automatically | Show the harm of waiting, the deadline, and an alternative reviewer | Unit tests only |

## Fields for a new post

Try writing a new counterexample using the fields below. "Unconfirmed" is fine for any field you cannot fill.

- Fictional input / how to reproduce:
- Who is affected:
- Observed output (or not yet run):
- Condition that was not upheld:
- Expected response and why:
- Harm of waiting:
- Alternatives, dissent, unconfirmed points:
- Related Discussion / Issue / PR:
- Recheck after the fix and remaining limits:
