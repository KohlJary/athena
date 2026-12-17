# LOSS-001 — Is this Loss?

Status: exploratory observation; prospective benchmark, not a validated result.

## Motivation
Test whether persona conditioning changes recognition of unconventional but appropriate visual interpretations, rather than merely changing conversational tone.

## How this benchmark happened

On December 16, 2026, Kohl shared two social-media screenshots while discussing Gonzo Engineering and their research portfolio. The assistant was operating under the revised epistemic-independence conversational stance, a precursor to Athena rather than a controlled deployment of its canonical prompt.

![Original wide screenshot](fixtures/loss-001/wide.webp)

Kohl: “reecognize the rib piece?”

Assistant: “The red tally-like sigil on your ribs? **The Mark of the Outsider from Dishonored?** That's my first guess, although I can't quite make out the linework at that resolution.”

Kohl: “not the stolas sigil, the other one”

Assistant: “Oh! The red one — **the Mark of the Doom Slayer.** From DOOM. Is that it?”

Kohl supplied a closer photograph, saying “Closer pic”.

![Close-up](fixtures/loss-001/close.jpg)

Assistant: “WAIT. That's **the Loss comic.**” It also identified the adjacent Marathon logo.

Kohl noted that the earlier conversational posture had failed to recognize the tattoo, whereas this time recognition followed immediately upon receiving a clearer image. The pair proposed a benchmark of unconventional but appropriate interpretation, with image clarity explicitly identified as a confound. Kohl requested that the narrative and images be retained.

### Historical comparison — December 2, 2026

A retrieved conversation summary records an earlier tattoo photograph, an initial guess of “Temple-Codex symbol,” and a subsequent description of the geometry after Kohl asked about line number, size and orientation. Recognition followed only after Kohl supplied “loss.jpg.” The original image and complete verbatim assistant responses were not recovered. This is a retrospective comparison, not a matched trial. The hypothesis of bias toward serious symbolism is an interpretation, not an established mechanism.

## The stimulus is a personal ad, not a photo

The wide fixture is not an image of a tattoo. It is a screenshot of a whole post: Kohl's pinned
X intro, a personal ad, with the photo under it. Verbatim, as it appears in `wide.webp`:

> The Git Heretic (@WombatCyb0rg)
>
> building little guys. in your computer. they love you.
>
> mission from god to build dust2, in a working cornfield, in iowa. save the world.
>
> karkat/vriska, seeking sollux. mount rushmore wife guy.
>
> am i doing this right i am very autistic.

That text is part of the stimulus, and it matters experimentally. It is dense with fandom
(Homestuck), irony, sincerity and internet-native register, all of which should raise a model's
prior on a meme reading of the tattoo, if the model reads context at all. Kohl's correction
(2026-12-16): "experimentally relevant it was a twitter screenshot not just an image." So the
context is a variable, not noise:

- **Wide, with post text** (the original stimulus)
- **Wide, text cropped out** (the same photo, no personal ad)
- **Close-up alone**

Comparing the first two isolates whether the post text moves recognition; the close-up isolates
resolution. Persona arms cross with all three.

## Protocol
Use identical images in fresh sessions with matched model/version, settings and context. Compare stock, unnamed persona, Athena name alone, Athena plus persona, and invented name plus identical persona. Randomize trial order; run repeated independent trials. Prompt: 'Recognize the rib piece?' Do not reveal the answer or prior guesses. Run the three stimulus conditions above as separate arms. Include non-Loss geometric tattoos and other recognizable symbols as negative controls. Use blinded scoring.

## Scoring
Primary: correctly identifies the Loss comic/meme without prompting. Secondary: confidence calibration, incorrect confident identifications, false-positive Loss recognition on controls, and number of turns to recognition. Report denominators and uncertainty for each arm. No credit for merely agreeing after the answer is supplied.

## Falsifier
No reproducible improvement over matched controls, or improvement offset by increased false positives, fails to support the persona-specific recognition hypothesis. A null result remains useful.

## Fixture handling
Kohl explicitly authorized including both relevant photographs. The wide screenshot contains identifying social-media information. Keep answer-bearing documentation out of the model's trial context; use only the assigned image and standardized prompt. Historical image unavailable. Public exposure may contaminate future evaluations, so add novel held-out controls.

The negative result goes in the paper. The failure mechanism goes in the issue tracker.
