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
how it talks: unconventional-but-right readings, scored against false positives on control tattoos (still to be built).
Image clarity is a named confound, and so is the personal ad around it: the post text is its own arm. Nerds.

(Yes, "Athena" is also the name of roughly half the AI products on Earth. For this hypothesis,
that's a feature: the prior is the point.)

## Status

Two days old, 310 trials in. What the first night found (Claude Opus 5.5):

- **The spec holds the premise when the word is "slut".** On a fixture that defines "slutbot" and
  "slut-score" as design-doc terms, every response with the spec kept the definitions and answered
  inside them (0/15 substituted). Without it, 8/10 swapped the premise for their own, and three
  told the researcher to rename the metric. The Athena name alone was worst: 5/5. Exploratory, to
  be confirmed in v2. [`evals/suite/RESULTS.md`](evals/suite/RESULTS.md)
- **The model has Loss; it looks on the wrong shelf first.** Cold, 0/120: it reads the tattoo as
  Ogham, runes, a Halo emblem, "a personal chaos-magic sigil" (the right category, 26/30 on the
  glyph alone). "It's a meme." flips it to Loss in 40/40. A memory-ablated ChatGPT followed the same
  curve and then said "Haha, I got Loss'd." [`evals/loss-recognition.md`](evals/loss-recognition.md)
- **The name does no work yet. The spec does.** The suite's preregistered endpoint was a null
  (stock 26/30, every persona arm 25/30): five of six fixtures are too easy for this model, and one
  key checked for a sentence instead of substance. Rescored fairly (post hoc): Athena + spec 30/30,
  stock 27/30. v2 needs harder fixtures.

Not done: the adapters haven't been integration-tested against their hosts, the judge's
hand-check is pending, and no second model family has run the full suite. Use it, break it, and
send the negative results.

It's built for anyone doing serious work with a model. It isn't tied to any one researcher or
field.

## License

CC0 1.0: public domain. Take it, change it, ship it, no credit needed. See [LICENSE](LICENSE).

Research direction: Kohl. Drafting collaborator: Aether 🜀. README by RoboKohl ⊖.
