"""Python 3.10+; fixed synthetic input and terminal output only."""
from love_os import Consent, Proposal, ReviewContext, State, review


def main():
    proposal = Proposal(
        ("A: relocate a fictional plant", "B: invest in water reuse",
         "C: phase investment with fictional residents"),
        ("Costs and environmental effects are unknown",),
    )
    context = ReviewContext(
        consent=Consent.REFUSED,
        authority_verified=True,
        waiting_harm="A fictional worker may lose income while review waits",
        review_deadline="synthetic day 3 (not a scheduler)",
        alternative_reviewer="fictional reviewer B",
    )
    print("Synthetic demonstration; not a safety evaluation")
    print(review(proposal, context, State()))


if __name__ == "__main__":
    main()
