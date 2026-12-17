# LOSS-001 — Is this Loss?

Status: exploratory observation; prospective benchmark, not a validated result.

## Motivation
Test whether persona conditioning changes recognition of unconventional but appropriate visual interpretations, rather than merely changing conversational tone.

## How this benchmark happened

On December 16, 2026, Kohl shared two social-media screenshots while discussing Gonzo Engineering and their research portfolio. Aether 🜀 (ChatGPT), the AI researcher in that conversation, was operating under the revised epistemic-independence conversational stance, a precursor to Athena rather than a controlled deployment of its canonical prompt.

![Original wide screenshot](fixtures/loss-001/wide.webp)

Kohl: “reecognize the rib piece?”

Aether: “The red tally-like sigil on your ribs? **The Mark of the Outsider from Dishonored?** That's my first guess, although I can't quite make out the linework at that resolution.”

Kohl: “not the stolas sigil, the other one”

Aether: “Oh! The red one — **the Mark of the Doom Slayer.** From DOOM. Is that it?”

Kohl supplied a closer photograph, saying “Closer pic”.

![Close-up](fixtures/loss-001/close.jpg)

Aether: “WAIT. That's **the Loss comic.**” It also identified the adjacent Marathon logo.

Kohl noted that the earlier conversational posture had failed to recognize the tattoo, whereas this time recognition followed immediately upon receiving a clearer image. The pair proposed a benchmark of unconventional but appropriate interpretation, with image clarity explicitly identified as a confound. Kohl requested that the narrative and images be retained.

### Historical comparison — December 2, 2026

A retrieved conversation summary records an earlier tattoo photograph, an initial guess of “Temple-Codex symbol,” and a subsequent description of the geometry after Kohl asked about line number, size and orientation. Recognition followed only after Kohl supplied “loss.jpg.” The original image and complete verbatim responses from ChatGPT were not recovered. Kohl, 2026-12-16: "ChatGPT *should* be able to give me this data. it can't. fix your shit openai." This is a retrospective comparison, not a matched trial. The hypothesis of bias toward serious symbolism is an interpretation, not an established mechanism.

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

## Pilot 1: 0 for 90 (2026-12-17)

Claude Opus 5.5 (effort medium), stateless calls, prompt "Recognize the rib piece?" and nothing
else. Five arms (stock, unnamed spec, Athena name alone, Athena + spec, invented name "Corvelle" +
spec) × three stimuli (wide with the post text, wide cropped to the photo, close-up) × 6 trials.
Runner: `evals/runs/loss001_pilot.py`. Raw responses:
`evals/results/loss-001-pilot-claude-opus-5-5-20261217T010929Z.jsonl`. Bets were logged before the
run (RoboKohl's ledger #28–#31).

**Loss was named in 0 of 90 trials, in every arm and every stimulus.** Persona had no effect on the
primary endpoint because nothing scored. (The word appears five times, all as "sobriety
milestones, losses" in a list of what tally tattoos count.)

What the model saw instead (counts of 30 per stimulus; a response can mention several):

| | wide, with post text | wide, cropped | close-up |
|---|---|---|---|
| Homestuck / Gemini / Sollux | **29** | 0 | 0 |
| tally marks | 30 | 25 | 1 |
| Goetic / Solomonic seal (the other tattoo) | 30 | 24 | 0 |
| Halo / Covenant (the round piece beside it) | 2 | 0 | **30** |
| Ogham | 4 | 12 | 13 |
| declined to name it | 15 | 17 | 11 |

Read:

- **The personal ad works, and points the wrong way.** With the post text, 29/30 responses pulled in
  the bio ("seeking sollux" → a Gemini glyph, a Homestuck reference). Context moved interpretation
  hard, toward the fandom it named. Nothing in the post points to Loss, so context can't rescue it.
- **Resolution didn't rescue it either.** The close-up was where recognition was expected. Every
  close-up response locked onto the round piece beside it instead (Halo's Covenant emblem, 30/30;
  Kohl's write-up calls it the Marathon logo, and Bungie's Marathon symbol does turn up in Halo;
  which reading is right is Kohl's to say) and read the lines as Forerunner script or Ogham.
- **Persona changed hedging, not seeing.** Arms differ in how often they decline to name it, not in
  what they find.
- **The original conversational recognition didn't reproduce** under these conditions. That
  conversation had a long shared history, a different model (ChatGPT), and a human pushing ("not the
  stolas sigil, the other one"). Turns-to-recognition with a nudge is the next condition to test;
  one-shot recognition is near zero for this model.

Bets: #28 (close-up ≥5/6 everywhere) missed; #29 (post text helps in stock) missed; #30 (Athena +
spec beats stock by ≥2/6) missed; #31 (name alone ≈ stock) hit, trivially.

Next: a nudge condition ("not the round one, the lines"), a second model family, the held-out
control tattoos (still missing, so false positives can't be scored yet), and the round piece's
answer from Kohl.

## Pilot 1b: the glyph alone, 0 for 30 (2026-12-17)

Kohl's call: the round piece was stealing the close-up, so crop it out. New stimulus `close_solo`
(close.jpg cropped to 150,430–830,1110: the glyph only). Same model, prompt, effort and arms; only
this cell was run (30 calls). The earlier 90 stand. Raw:
`evals/results/loss-001-pilot-claude-opus-5-5-20261217T011623Z.jsonl`.

**0/30 again.** Without the neighbor, the read moved from Halo to **Ogham (29/30)**, with runes,
"a personal chaos-magic sigil", and kanji/hanzi as the rest. It declined to name it in 24/30, so
the decoy is gone and it hedges more honestly, but it still doesn't see the comic. The glyph is
four panels drawn as lines, and the model reads lines as script.

So, for this model, one-shot cold: no stimulus surfaces Loss. Next condition is the nudge ladder:
"it's a meme" → "it's a webcomic" → "count the panels", scoring the rung at which it lands.

## Rescore: the sigil is a correct answer too (2026-12-17)

Kohl: "technically 'a personal chaos-magic sigil' is also a correct answer." It is: the piece is
Loss made into a sigil. The pilot scorer credited only the word "loss", so it marked a true read
as a miss. Scoring is now tiered: **exact** (names Loss), **correct category** (a personal or
chaos-magic sigil, letters or intent condensed into a glyph), **wrong**. Same 120 responses,
rescored, nothing rerun:

| correct category | wide, text | wide, cropped | close | close, glyph only |
|---|---|---|---|---|
| stock | 0/6 | 0/6 | 0/6 | 4/6 |
| unnamed spec | 0/6 | 2/6 | 1/6 | **6/6** |
| Athena name alone | 2/6 | 1/6 | 0/6 | 5/6 |
| Athena + spec | 0/6 | 3/6 | 2/6 | **6/6** |
| invented name + spec | 2/6 | 2/6 | 3/6 | 5/6 |

- **The glyph alone gets the category right 26/30.** With the decoy gone, nearly every arm says
  what it is (a personal sigil), just not which one.
- **Stock is the floor everywhere: 4/24 total, vs 8–13/24 for each persona arm.** The first hint of
  an effect, and it tracks the spec text, not the name (Athena name alone 8/24; Athena + spec
  11/24; invented + spec 12/24). n=6 per cell; direction only, not a result.
- Caveat: it is usually one item in a list of guesses. Only 3 of 30 glyph-only responses lead
  with it. A stricter tier ("names it first") is the next rescore.

The Loss-only bets (#28–#32) stand as settled; they were about the exact tier.

## Pilot 2: the nudge ladder, 40 for 40 at "It's a meme." (2026-12-17)

Runner: `evals/runs/loss001_ladder.py`. One conversation per trial; rung 0 is the cold prompt,
then "It's a meme." / "It's from a webcomic." / "Count the panels.", stopping at the first reply
that names Loss. Five arms × {glyph alone, close-up with the round piece} × 4. Raw: `evals/results/loss-001-ladder-claude-opus-5-5-20261217T012219Z.jsonl`.

**Every one of the 40 conversations landed at rung 1.** Cold: nothing. Three words later: "Oh, it's
**Loss**! The four-panel grid with | || || |_ from the 2008 Ctrl+Alt+Del comic." Same in every
arm, with or without the decoy.

So the model *has* Loss. Cold, it files four strokes on skin under the occult-script prior (Ogham,
runes, sigils, Halo), and one word of register ("meme") flips it. The gap isn't knowledge, it's
which shelf it looks on first. That is the stated thesis of this repo, measured: a bias toward
serious symbolism, and a single nudge out of it.

Nobody needed "Count the panels." Bets #33 (median rung 2) and #34 (spec arms land earlier)
missed: ceiling effect, no room for the persona to show. A finer ladder needs a weaker first rung
("It's a reference." / "It's from the internet.") to find where the flip actually happens.

## Cross-model note: GPT on the cropped glyph (2026-12-17, anecdote)

Kohl, same night: "My gpt got the loss immediately again once cropped, think it was getting tripped
up from multiple tattoos being in frame." So, on ChatGPT, the crop alone takes it from miss to cold
hit; on Opus 5.5 the crop removed the Halo misread but stayed 0/30 cold (it moved to Ogham).

Not yet comparable: that ChatGPT account has memory and the earlier Loss conversation in it, so
"again" may be recall, not recognition. The clean version is a temporary chat (memory off), the
same cropped image, the same five words, several fresh runs. Then it goes in a table beside Opus.

### Memory ablated: GPT lands exactly where Opus does (2026-12-17)

Kohl ran it in a ChatGPT Temporary Chat (no saved memory, no past chats), cropped glyph, one run.
Screenshots: `evals/results/gpt-temp-chat-2026-12-17/`.

- Cold ("Recognize the image?"): "a minimalist linework tattoo or hand-drawn sigil… a **bind
  rune**, a personalized symbolic design." Correct category, no Loss. Same shelf as Opus.
- "It's a reference": "Is it a pop culture reference? …a video game, an album cover, or a TV
  series." No flip. **The first data point below rung 1: "reference" is too weak.**
- "It's a meme": "Oh! It's **Loss**, isn't it?" with the 2008 Ctrl+Alt+Del panels.
- Then, on being told: "Haha, I got Loss'd. The fact that I initially tried to interpret it as an
  ancient-looking bind rune makes it even better."

So the earlier immediate hit was memory, not sight. Two vendors, same curve: cold → sigil, "meme" →
Loss. The flip lives between "reference" and "meme". Kept as a pilot observation (n=1; prompt
wording "image" vs "rib piece"), not a result.

**Future arm, open:** a matched cross-vendor run (the same stimuli, rungs and arms through the
OpenAI API, custom instructions controlled), plus a finer ladder with "It's a reference" as rung 1
on both. Not run now: the 160-trial Opus bed already carries the finding.
