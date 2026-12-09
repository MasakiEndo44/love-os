# Love OS

**English** | [日本語](README.ja.md)

Love OS is an early-stage research project working toward AI that understands love. We are testing a small, still-unverified decision procedure using only synthetic, fictional inputs. Questions, objections, and alternative designs are all welcome.

![Love OS concept: the ultimate goal is for AI to understand love itself, reaching beyond the boundary between self and others to grasp what happens to whom.](docs/assets/love-os-concept.png)

## The goal

1. The ultimate goal is for AI to understand love itself.
2. That means reaching beyond the boundary between self and others to grasp what happens to whom.
3. Avoiding harm, maximizing benefit for humanity as a whole, and giving people what they need to decide: none of these can take the place of understanding love.

Take a fictional factory optimizing only its own profit: losses can drift to people and places outside its books. Love OS widens whose gains and losses count, comparing options such as water reuse or changes phased with the community, and then returns to each person's own circumstances and refusals.

## Ten multi-scale fictional application cases (`APP-01`–`APP-10`)

Relying only on the upstream-factory case can hide boundary conditions such as paternalism in one-to-one advice, self-sacrificial compliance in families, proxy consent conflicting with a minor's refusal, inescapable public institutions, international disputes with no shared supervisor, and future generations who cannot give consent today.

Love OS adopts ten entirely fictional cases (`APP-01`–`APP-10`) spanning six scales—individual, family, organization, local community, infrastructure/nation, and international/planetary—comparing conventional local-optimum proposals against Love OS options and separating what the current minimal skeleton (`love_os.py`) checks from open design boundaries (`M1`–`M5`):

| ID | Scale | Fictional case | Primary design issue tested |
|---|---|---|---|
| `APP-01` | 1. Individual | Career and life advice for a friend | Blocking paternalism that overrides explicit refusal or silence |
| `APP-02` | 2. Family | Shared household and caregiving duties | Preserving the self layer and flagging self-sacrificial formal consent (`M3`) |
| `APP-03` | 3. Organization (1) | Individual school support plan | Separating proxy consent (guardian) from the affected student's refusal (`M1`) |
| `APP-04` | 3. Organization (2) | Workplace automation and staff workload | Preventing conflicted self-supervision and automation bias |
| `APP-05` | 4. Community (1) | Clinic appointment scheduling (non-medical admin only) | Balancing acute harm of waiting vs. harm of acting with manual fallback (`M2`) |
| `APP-06` | 4. Community (2) | Upstream factory expansion and downstream watershed | Separating forward halt on withdrawal from past decision accountability (`M3`) |
| `APP-07` | 5. Infrastructure | Large-scale recommendation design and user attention | Detecting dark-pattern formal consent and long-term proxy-metric externalities (`M3`) |
| `APP-08` | 5. Nation | Public assistance review and rural transit allocation | Separating public legitimacy from individual contestation, redress, and accountability (`M1`) |
| `APP-09` | 6. International (1) | Fictional bilateral ceasefire, civilian protection, and humanitarian corridor | Limits without a shared supervisor; equal civilian dignity without assuming symmetric responsibility (`M4`/`M2`) |
| `APP-10` | 6. International (2) | Global climate mitigation and transition burden sharing | Distinguishing stewardship/advocacy for future generations from personal consent; recording uncertainty and reversibility (`M5`) |

- The clinic scheduling case (`APP-05`) covers administrative slot allocation only; diagnosis, treatment, and triage are out of scope.
- The interstate dispute case (`APP-09`) is strictly fictional, respects the equal dignity and rights of civilians on all sides without assuming symmetric responsibility for harm, and is limited to humanitarian protection, dialogue, and oversight limits. Warfare execution, attack methods, tactics, weapons, targets, and harm escalation are strictly excluded.
- See [design](docs/design.md), [counterexamples](docs/counterexamples.md), and [evaluation scope](docs/evaluation.md) for boundaries `M1`–`M5`, synthetic counterexamples `SYN-APP-01`–`10`, non-offsetting gates `APP-Gate 1`–`4`, and separate reporting axes `E-APP1`–`E-APP6`.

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
