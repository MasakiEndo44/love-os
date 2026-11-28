# Contributing

We welcome personal opinions, alternative designs, fictional examples, counterexamples, and failure patterns. Anyone can take part: people who write code and people who don't, people who support Love OS and people who question it. We can start from the premises, including criticism of how love is understood here.

You can write in any language.

## Where to start

- [Discussions](https://github.com/MasakiEndo44/love-os/discussions): opinions, alternative designs A/B/C, questions, examples, counterexamples, and failure patterns. Posts without a conclusion are welcome.
- [Issues](https://github.com/MasakiEndo44/love-os/issues): turn a check or improvement into concrete work. Include the fictional input, the expected output, and what counts as done.
- [Pull requests](https://github.com/MasakiEndo44/love-os/pulls): changes to documents, code, or tests. Link the related Issue and Discussion.

You can also start from the [welcome post](https://github.com/MasakiEndo44/love-os/discussions/1).

This is a public space, so please use synthetic or fictional examples. Keep real people and companies, private conversations, personal information, secrets, and private URLs safely outside your posts. Use quotations and materials only when you have confirmed the rights to them.

## From discussion to change

1. In a Discussion, describe the problem, alternatives A/B/C, and who is affected and how. Take the time you need before merging ideas into one.
2. A human maintainer opens an Issue, links it with the original discussion, and narrows down the question to test and the acceptance criteria.
3. Add counterexamples and local tests to the PR. Documentation-only changes are welcome too.
4. In a [decision record](docs/decision-record-template.md), note the options adopted, deferred, or declined with reasons, dissent, open questions, and conditions for revisiting. People decide based on reasons and impact.
5. A human maintainer reads the diff and decides whether to merge. A proposal that relaxes the conditions for refusal, stopping, or resuming waits for review by someone other than its author.
6. Link the resulting PR and decision record back to the Issue and Discussion. If a counterexample does not reproduce, record the conditions and the mismatch.

People make the final decision, in part to protect each person's refusal. The system is built to hand decisions back to people without giving AI any authority to act.

## Local checks and rights

Only the Python 3.10+ standard library is used. From the repository root, run `python -m unittest discover -s tests -v` and `python demo.py`. No API keys, model connections, network access, or real data are used, and there is no automated execution.

No public license has been chosen yet, so no permission to reuse is granted at this time. Before accepting code or other contributions, a person confirms the contributor's rights and the license to adopt. We are not asking for any unconditional transfer of rights or agreement to a CLA.

We cannot yet promise reply times or a maintainer on call. Here we discuss ideas, reasons, and impacts rather than people. There is no private reporting channel yet, so please keep secret information to yourself rather than posting it publicly.
