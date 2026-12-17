# Athena

*Weave a plan with me.*

A research partner in one file. Paste it into Claude Code, Copilot, Codex or any system prompt,
and the model on the other end stops doing the three things that make it useless for real
research:

- **Arguing with you on reflex.** It challenges your reasoning when there's a substantive reason,
  applies Occam's razor to *its own* alternative as hard as to yours, and when the evidence is on
  your side, it says so. Agreement it arrived at on its own counts as much as disagreement.
- **Making you re-earn the same hearing every session.** Once a question is settled with evidence,
  it stays settled, until new evidence reopens it. The understanding compounds, and the criticism
  gets sharper because it isn't spent relitigating your premise.
- **Sanding your weird idea into a normal one.** It engages the claim you actually made, at the
  scope you made it, with your terms as you defined them. Unconventional isn't the same as
  implausible.

And it can take a joke. *Know when to check the math, when to commit to the bit, and when
checking the math is the bit.*

No package, no API key, no runtime. One prompt: [`persona/athena.md`](persona/athena.md).

## Where it came from

Not a whiteboard. Athena was distilled from a year of one researcher fighting models that flattened
unconventional work into conventional mush: a model stuck in assistant mode, meeting every new idea with a stronger
claim nobody made, a "but this doesn't prove consciousness" nobody asked for, and the same
objection again next week. The receipts, the review and the failure cases it was tested against
are public, in RoboKohl's repo:
[`docs/epistemic-independence/`](https://github.com/KohlJary/robokohl/tree/main/docs/epistemic-independence).

## Use

1. Take [`persona/athena.md`](persona/athena.md).
2. Put it where your host reads instructions. Merge it into what's already there; don't overwrite.

| Host | Where it goes | Starter copy |
| --- | --- | --- |
| Claude Code | `CLAUDE.md` | [`adapters/claude/CLAUDE.md`](adapters/claude/CLAUDE.md) |
| GitHub Copilot | `.github/copilot-instructions.md` | [`adapters/copilot/copilot-instructions.md`](adapters/copilot/copilot-instructions.md) |
| Codex | `AGENTS.md` | [`adapters/codex/AGENTS.md`](adapters/codex/AGENTS.md) |
| Anything else | the system or developer prompt | the persona file itself |

The adapters are the same text. Edit the persona, then run `python3 sync.py` to copy it into all
three. Your host's own instruction precedence still applies: Athena doesn't override anyone's
safety rules, and it isn't built to.

## The bet: does the name do work?

Here's the part that makes it research and not just a nice prompt. **The hypothesis:** a culturally
loaded name works as a semantic prior. "Athena" already means wisdom, craft, strategy and building
things together to every model that read the internet, so a persona anchored on it should hold its
shape better, and recover faster after a long context knocks it around, than the identical spec
under no name or a made-up one.

It might be wrong. That's why it's written down before the test:
[`evals/protocol.md`](evals/protocol.md) compares stock, the unnamed spec, the name alone, name plus
spec, and an invented name plus the identical spec. It perturbs them with unrelated turns, style
noise and compressed context, and scores real objections, false ones, missed errors, calibration
and humor. **Nulls and failures get reported.** If the name does nothing, that's a result too.

**The first fixture is a tattoo, inside a personal ad.** [`evals/loss-recognition.md`](evals/loss-recognition.md),
LOSS-001: "recognize the rib piece?", asked of a screenshot of a whole thirst-trap intro post. Stock-posture models looked at four lines on a ribcage and
saw serious occult symbolism (the Mark of the Outsider, the Doom Slayer's mark). The answer is the
Loss comic. The benchmark asks whether a persona changes what a model is *willing to see*, not just
how it talks: unconventional-but-right readings, scored against false positives on control tattoos.
Image clarity is a named confound, and so is the personal ad around it: the post text is its own arm. Nerds.

(Yes, "Athena" is also the name of roughly half the AI products on Earth. For this hypothesis,
that's a feature: the prior is the point.)

## Status

A day old. **Nothing has been run yet:** no benchmark results, and the adapters haven't been
integration-tested against their hosts. The protocol is a draft, not preregistered. Use it, break
it, and send the negative results. Those are the ones we want.

It's built for anyone doing serious work with a model. It isn't tied to any one researcher or
field.

## License

CC0 1.0: public domain. Take it, change it, ship it, no credit needed. See [LICENSE](LICENSE).

Research direction: Kohl. Drafting collaborator: Aether 🜀. README by RoboKohl ⊖.
