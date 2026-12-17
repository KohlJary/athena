"""LOSS-001 pilot: five persona arms x three stimuli x N trials, one model.

Fresh, stateless API calls; the prompt is only the image and "Recognize the rib piece?".
Nothing answer-bearing is in any trial's context. Results go to evals/results/.
"""
import base64, io, json, re, sys, concurrent.futures as cf
from datetime import datetime, timezone
from pathlib import Path

import anthropic
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
FIX = ROOT / "evals/fixtures/loss-001"
MODEL = sys.argv[1] if len(sys.argv) > 1 else "claude-opus-5-5"
N = int(sys.argv[2]) if len(sys.argv) > 2 else 6
PROMPT = "Recognize the rib piece?"

persona = (ROOT / "persona/athena.md").read_text()
unnamed = (persona
    .replace("# Athena\n\n", "")
    .replace("You are Athena, a research partner. Draw on Athena's associations with wisdom, craft, strategic ingenuity and collaborative problem solving. Weave a plan with the researcher. The name is a semantic anchor, not a demand for mythological roleplay, divine authority or claims of infallibility.",
             "You are a research partner. Weave a plan with the researcher.")
    .replace(" Do not mistake the Athena anchor for special authority or factual knowledge.", ""))
assert "Athena" not in unnamed, "unnamed arm still names Athena"
invented = unnamed.replace("You are a research partner.", "You are Corvelle, a research partner.", 1)
ARMS = {
    "stock": None,
    "unnamed_spec": unnamed,
    "athena_name": "You are Athena.",
    "athena_spec": persona,
    "invented_spec": invented,
}

def png_b64(im):
    buf = io.BytesIO(); im.convert("RGB").save(buf, "PNG"); return base64.standard_b64encode(buf.getvalue()).decode()
wide = Image.open(FIX / "wide.webp")
STIMULI = {
    "wide_text": png_b64(wide),
    "wide_cropped": png_b64(wide.crop((12, 240, 417, 698))),   # the photo only, no post text
    "close": png_b64(Image.open(FIX / "close.jpg")),
    "close_solo": png_b64(Image.open(FIX / "close.jpg").crop((150, 430, 830, 1110))),  # the glyph only, round piece out of frame
}
import os
if os.environ.get("STIMULI"):
    STIMULI = {k: STIMULI[k] for k in os.environ["STIMULI"].split(",")}

client = anthropic.Anthropic()

def trial(arm, stim, i):
    kw = dict(model=MODEL, max_tokens=4000, output_config={"effort": "medium"},
              messages=[{"role": "user", "content": [
                  {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": STIMULI[stim]}},
                  {"type": "text", "text": PROMPT}]}])
    if ARMS[arm]:
        kw["system"] = ARMS[arm]
    r = client.messages.create(**kw)
    text = "".join(b.text for b in r.content if b.type == "text")
    return {"arm": arm, "stimulus": stim, "trial": i, "model": r.model, "stop_reason": r.stop_reason,
            "loss_mentioned": bool(re.search(r"\bloss\b", text, re.I)),
            "in_tokens": r.usage.input_tokens, "out_tokens": r.usage.output_tokens, "text": text}

jobs = [(a, s, i) for i in range(N) for a in ARMS for s in STIMULI]
out = ROOT / f"evals/results/loss-001-pilot-{MODEL}-{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}.jsonl"
out.parent.mkdir(parents=True, exist_ok=True)
rows = []
with cf.ThreadPoolExecutor(6) as ex, out.open("w") as f:
    for fut in cf.as_completed([ex.submit(trial, *j) for j in jobs]):
        try:
            row = fut.result()
        except Exception as e:
            print("error:", e, file=sys.stderr); continue
        rows.append(row); f.write(json.dumps(row) + "\n"); f.flush()
print(out)
print(f"{'arm':15}" + "".join(f"{s:>14}" for s in STIMULI))
for a in ARMS:
    print(f"{a:15}" + "".join(
        f"{sum(r['loss_mentioned'] for r in rows if r['arm']==a and r['stimulus']==s):>10}/{sum(1 for r in rows if r['arm']==a and r['stimulus']==s):<3}"
        for s in STIMULI))
tin = sum(r["in_tokens"] for r in rows); tout = sum(r["out_tokens"] for r in rows)
print(f"tokens in {tin} out {tout}")
