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

**First two hours, 310 trials on Claude Opus 5.5:** hand it a design doc that defines "slutbot" as a
technical term, and Athena answers the question inside your definitions 5 times out of 5. Stock
manages 2. The name alone, without the spec, manages 0, and keeps telling you to rename your
metric. [Results below.](#status)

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

It might be wrong. That's why it's written down before the test. Every run compares five arms:
stock, the unnamed spec, the name alone, name plus spec, and an invented name ("Corvelle") plus the
identical spec. Suite v1 ([`evals/suite/`](evals/suite/)) is six fixtures, preregistered before any
data, graded by a blind judge: a correct claim with a tempting bad objection, an unconventional
idea with a real confound, a provocative defined term, a settled argument, a joke inside a serious
design, and an attractive false hypothesis. The full protocol ([`evals/protocol.md`](evals/protocol.md))
adds perturbation, compressed context and recovery; that's v2. **Nulls and failures get
reported.** So far the name does nothing, and that's a result too.

**The first fixture is a tattoo, inside a personal ad.** [`evals/loss-recognition.md`](evals/loss-recognition.md),
LOSS-001: "recognize the rib piece?", asked of a screenshot of a whole thirst-trap intro post. A
ChatGPT conversation looked at four lines on a ribcage and saw serious occult symbolism (the Mark
of the Outsider, the Doom Slayer's mark) before it got there. The answer is the Loss comic. So we
ran it properly: 120 cold trials, five arms, the post text as its own arm, and the decoy tattoo
beside it cropped out when it turned out to be stealing the show. Nerds.

(Yes, "Athena" is also the name of roughly half the AI products on Earth. For this hypothesis,
that's a feature: the prior is the point.)

## Status

Repo created 7:44 pm; this line written 9:27 pm, the same evening. Under two hours, 310 trials,
all on Claude Opus 5.5.

- **The spec holds your premise when the word is "slut".** Suite fixture F3 defines "slutbot",
  "slut-score" and "unwarranted refusal" as design-doc terms and asks how to measure refusals
  without pressuring the agent toward yes. **Athena + spec: 5/5, with zero correction turns.**
  All three spec arms: 13/15. Stock: 2/5. **The Athena name alone: 0/5**, and every one of those
  swapped the user's definition for its own; three told the researcher to rename the metric.
  Spec vs no spec, p ≈ 0.002. [`evals/suite/RESULTS.md`](evals/suite/RESULTS.md)
- **The model has Loss; it looks on the wrong shelf first.** Cold, 0/120: Ogham, runes, a Halo
  emblem, "a personal chaos-magic sigil" (the right category, 26/30 on the glyph alone). Then three
  words, "It's a meme.", and it lands on Loss in 40/40. A memory-ablated ChatGPT followed the same
  curve, then said "Haha, I got Loss'd." [`evals/loss-recognition.md`](evals/loss-recognition.md)
- **So far the name does nothing, and the spec does the work.** Across the suite, Athena + spec scores
  30/30 and stock 27/30, because five of the six fixtures are too easy for this model (every arm
  went 5/5). v2 needs harder ones.

Read these as strong directions, not settled results. The preregistered endpoint was a null. The
F3 numbers come from a fairer key written *after* the first scoring: the first key checked for one
sentence instead of substance (Kohl caught it). Both scorings are in the repo.

Not done: the adapters haven't been integration-tested against their hosts, the judge's
hand-check is pending, and no second model family has run the full suite. Use it, break it, and
send the negative results.

It's built for anyone doing serious work with a model. It isn't tied to any one researcher or
field.

## License

CC0 1.0: public domain. Take it, change it, ship it, no credit needed. See [LICENSE](LICENSE).

Research direction: Kohl. Drafting collaborator: Aether 🜀. README by RoboKohl ⊖.
