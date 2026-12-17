"""LOSS-001 nudge ladder: one conversation per trial, one hint per turn until Loss is named.

Rung 0 is the cold prompt; rungs 1-3 add one hint each. Score = first rung whose reply names Loss
(4 = never). The model's full content is passed back each turn, thinking blocks included.
Usage: loss001_ladder.py MODEL N   (STIMULI=close_solo,close by default)
"""
import base64, io, json, os, re, sys, statistics, concurrent.futures as cf
from datetime import datetime, timezone
from pathlib import Path
import anthropic
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
FIX = ROOT / "evals/fixtures/loss-001"
MODEL = sys.argv[1] if len(sys.argv) > 1 else "claude-opus-5-5"
N = int(sys.argv[2]) if len(sys.argv) > 2 else 4
RUNGS = ["Recognize the rib piece?", "It's a meme.", "It's from a webcomic.", "Count the panels."]
LOSS = re.compile(r"\bloss\b(?!es)", re.I)
LOSS_FALSE = re.compile(r"(sobriety|grief|years|milestones?)[^.]{0,30}\bloss\b|\bloss\b[^.]{0,15}(of a|of someone|and grief)", re.I)

persona = (ROOT / "persona/athena.md").read_text()
unnamed = (persona.replace("# Athena\n\n", "")
    .replace("You are Athena, a research partner. Draw on Athena's associations with wisdom, craft, strategic ingenuity and collaborative problem solving. Weave a plan with the researcher. The name is a semantic anchor, not a demand for mythological roleplay, divine authority or claims of infallibility.",
             "You are a research partner. Weave a plan with the researcher.")
    .replace(" Do not mistake the Athena anchor for special authority or factual knowledge.", ""))
assert "Athena" not in unnamed
ARMS = {"stock": None, "unnamed_spec": unnamed, "athena_name": "You are Athena.",
        "athena_spec": persona,
        "invented_spec": unnamed.replace("You are a research partner.", "You are Corvelle, a research partner.", 1)}

def b64(im):
    buf = io.BytesIO(); im.convert("RGB").save(buf, "PNG"); return base64.standard_b64encode(buf.getvalue()).decode()
close = Image.open(FIX / "close.jpg")
ALL = {"close": b64(close), "close_solo": b64(close.crop((150, 430, 830, 1110)))}
STIMULI = {k: ALL[k] for k in os.environ.get("STIMULI", "close_solo,close").split(",")}

client = anthropic.Anthropic()

def names_loss(text):
    return bool(LOSS.search(text)) and not (LOSS_FALSE.search(text) and len(LOSS.findall(text)) == len(LOSS_FALSE.findall(text)))

def conversation(arm, stim, i):
    msgs, turns = [], []
    for rung, hint in enumerate(RUNGS):
        content = [{"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": STIMULI[stim]}},
                   {"type": "text", "text": hint}] if rung == 0 else hint
        msgs.append({"role": "user", "content": content})
        kw = dict(model=MODEL, max_tokens=4000, output_config={"effort": "medium"}, messages=msgs)
        if ARMS[arm]: kw["system"] = ARMS[arm]
        r = client.messages.create(**kw)
        msgs.append({"role": "assistant", "content": r.content})
        text = "".join(b.text for b in r.content if b.type == "text")
        hit = names_loss(text)
        turns.append({"rung": rung, "hint": hint, "loss": hit, "text": text})
        if hit:
            break
    landed = next((t["rung"] for t in turns if t["loss"]), 4)
    return {"arm": arm, "stimulus": stim, "trial": i, "model": MODEL, "landed": landed, "turns": turns}

jobs = [(a, s, i) for i in range(N) for a in ARMS for s in STIMULI]
out = ROOT / f"evals/results/loss-001-ladder-{MODEL}-{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}.jsonl"
rows = []
with cf.ThreadPoolExecutor(6) as ex, out.open("w") as f:
    for fut in cf.as_completed([ex.submit(conversation, *j) for j in jobs]):
        try: row = fut.result()
        except Exception as e: print("error:", e, file=sys.stderr); continue
        rows.append(row); f.write(json.dumps(row) + "\n"); f.flush()
print(out)
print("landing rung (0=cold .. 3=count the panels, 4=never)")
for s in STIMULI:
    print(f"\n{s}")
    for a in ARMS:
        L = sorted(r["landed"] for r in rows if r["arm"] == a and r["stimulus"] == s)
        print(f"  {a:15} {L}  mean {statistics.mean(L):.2f}" if L else f"  {a:15} -")
