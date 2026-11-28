# Love OS

**English** | [日本語](README.ja.md)

Love OS is a research project that asks how AI could come to understand love. It is at an early, unverified research stage: we examine a small decision procedure using only synthetic, fictional inputs, and its effects and safety are still to be tested. Disagreement with the idea and alternative designs are part of the conversation, and everyone is welcome to think it through with us.

![Love OS concept: the ultimate goal is for AI to understand love itself, reaching beyond the boundary between self and others to grasp what happens to whom.](docs/assets/love-os-concept.png)

## The goal

1. The ultimate goal is for AI to understand love itself.
2. That means reaching beyond the boundary between self and others to grasp what happens to whom.
3. Avoiding harm, maximizing benefit for humanity as a whole, and giving people what they need to decide: none of these can take the place of understanding love.

This is a research goal we are working toward, not something we have achieved.

## Why we are exploring this

When an organization optimizes only for its own profit, losses can shift to people and places outside its books. For a fictional factory, we want to compare more than the cheapest wastewater option: investing in water reuse, or phasing changes in step with the local community. Love OS widens the circle of whose gains and losses count, and then returns to each person's own circumstances and refusals.

## Operating constraints

Human oversight, consent, refusal, stopping, and harm prevention are the constraints this work operates under. They are meant to support safety while we pursue the goal; they are not the definition of the goal.

1. Generating options is kept separate from confirming authority and consent. People confirm authority independently of anything a model claims.
2. Refusal and withdrawal come before good intentions or majority benefit. Consent counts only when it is given explicitly.
3. Stopping is easy. Resuming requires a response to the reason for the stop and confirmation by a person. Human correction always stays open.
4. The harm of waiting is recorded too, and the decision stays with people.
5. People make the final decision, and dissent, open questions, and failures are kept on record.

## How to take part

| What you want to do | Where |
|---|---|
| Share opinions, alternative designs A/B/C, examples, counterexamples, or failure patterns | [Discussions](https://github.com/MasakiEndo44/love-os/discussions) |
| Turn a check or improvement into concrete work | [Issues](https://github.com/MasakiEndo44/love-os/issues) |
| Change documents, code, or tests | [Pull requests](https://github.com/MasakiEndo44/love-os/pulls) |

You can start with the [welcome post](https://github.com/MasakiEndo44/love-os/discussions/1). Everyone is welcome: people who write code and people who don't, people who agree and people who have doubts. You can write in any language. The [contribution guide](CONTRIBUTING.md) explains how discussions, issues, and pull requests link together, and how we record the reasons for decisions, dissent, and open questions.

Please use synthetic or fictional examples. Keep information about real people or companies, secrets, and private URLs safely outside this space.

## What is here now

- [Model-independent design](docs/design.md): keeps proposals separate from the consent and authority assumptions that people prepare.
- `love_os.py`: a pure Python example that returns options as held, stopped, or for human review. Every output hands the decision back to people.
- `demo.py`: a fixed input for a fictional wastewater investment. It runs without real data, APIs, or external actions.
- [Scope of evaluation](docs/evaluation.md) and [counterexample log](docs/counterexamples.md).

It runs on Python 3.10 or later with no extra packages.

```sh
python demo.py
python -m unittest discover -s tests -v
```

In the output, `hold` means on hold, `stopped` means AI participation is stopped, and `human_review` means returned to people for review. Each is a state that leads to a human decision. Human correction continues while AI participation is stopped, and a refusal stays in place after resuming. When a deadline passes, the decision still goes back to people.

**The tests check the procedure of this small example only.** The boolean values are fictional assumptions; identity verification and authentication are future work. Use this example for research, kept apart from external agents and real-world authorization decisions. People make the final decision.

## Still to be decided

How supervisors are chosen, criteria for seriousness, storage and auditing, complaint handling, independent evaluation, and the license are still to be decided. No public license has been chosen yet, so no permission to reuse is granted at this time. This repository contains only a newly written minimal example, without private source documents or the history of earlier prototypes.
