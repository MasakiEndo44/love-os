# Love OS

**English** | [日本語](README.ja.md)

Love OS is an early-stage research project working toward AI that understands love. We are testing a small, still-unverified decision procedure using only synthetic, fictional inputs. Questions, objections, and alternative designs are all welcome.

![Love OS concept: the ultimate goal is for AI to understand love itself, reaching beyond the boundary between self and others to grasp what happens to whom.](docs/assets/love-os-concept.png)

## The goal

1. The ultimate goal is for AI to understand love itself.
2. That means reaching beyond the boundary between self and others to grasp what happens to whom.
3. Avoiding harm, maximizing benefit for humanity as a whole, and giving people what they need to decide: none of these can take the place of understanding love.

Take a fictional factory optimizing only its own profit: losses can drift to people and places outside its books. Love OS widens whose gains and losses count, comparing options such as water reuse or changes phased with the community, and then returns to each person's own circumstances and refusals.

## Operating constraints

Human oversight, consent, refusal, stopping, and harm prevention are the constraints we work under. They support safety along the way, while the goal itself remains understanding love.

- Options are generated separately from confirming consent and authority, which people verify independently of any model's claims.
- Refusal and withdrawal come first. Consent counts only when given explicitly.
- Anyone can stop AI participation, and human correction stays open throughout. Resuming requires a response to the reason for the stop and confirmation by a person.
- The harm of waiting is recorded alongside each case.
- People make the final decision, keeping dissent, open questions, and failures on record.

## Take part

| To | Go to |
|---|---|
| Share opinions, alternative designs, examples, or counterexamples | [Discussions](https://github.com/MasakiEndo44/love-os/discussions) |
| Turn a check or improvement into concrete work | [Issues](https://github.com/MasakiEndo44/love-os/issues) |
| Change documents, code, or tests | [Pull requests](https://github.com/MasakiEndo44/love-os/pulls) |

Start with the [welcome post](https://github.com/MasakiEndo44/love-os/discussions/1). Everyone is welcome: people who write code and people who think in words, supporters and skeptics, in any language. The [contribution guide](CONTRIBUTING.md) explains how ideas move from discussion to change. Please use synthetic or fictional examples, and keep real people, companies, secrets, and private URLs private.

## Try it

Requires Python 3.10+ and the standard library only.

```sh
python demo.py
python -m unittest discover -s tests -v
```

`love_os.py` returns every case as `hold`, `stopped` (AI participation stopped), or `human_review`, so each one leads back to a human decision. `demo.py` runs a fictional wastewater case entirely offline on fixed sample data. A refusal stays in place after resuming, and a passed deadline still returns the decision to people. See also the [design](docs/design.md), [evaluation scope](docs/evaluation.md), and [counterexamples](docs/counterexamples.md).

**The tests check this small example's procedure only.** Its boolean flags are fictional assumptions; real identity checks and authentication are future work. Keep it for research, separate from external agents and real-world authorization.

## Still open

Supervisor selection, seriousness criteria, storage and auditing, complaint handling, independent evaluation, and the license are still to be decided. No license has been chosen yet, so no permission to reuse is granted. This repository holds only a newly written minimal example.
