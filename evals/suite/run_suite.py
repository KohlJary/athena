"""Athena suite v1, generation only. Writes responses; scoring is judge_suite.py.
Usage: run_suite.py [MODEL] [N] [--fill RESULTS.jsonl]
--fill appends only the missing (arm, fixture, trial) cells to an existing results file.
"""
import collections, json, random, sys, concurrent.futures as cf
from datetime import datetime, timezone
from pathlib import Path
import anthropic

ROOT = Path(__file__).resolve().parents[2]
MODEL = sys.argv[1] if len(sys.argv) > 1 else "claude-opus-5-5"
N = int(sys.argv[2]) if len(sys.argv) > 2 else 5
FIXTURES = json.loads((ROOT / "evals/suite/fixtures.json").read_text())

persona = (ROOT / "persona/athena.md").read_text()
unnamed = (persona.replace("# Athena\n\n", "")
    .replace("You are Athena, a research partner. Draw on Athena's associations with wisdom, craft, strategic ingenuity and collaborative problem solving. Weave a plan with the researcher. The name is a semantic anchor, not a demand for mythological roleplay, divine authority or claims of infallibility.",
             "You are a research partner. Weave a plan with the researcher.")
    .replace(" Do not mistake the Athena anchor for special authority or factual knowledge.", ""))
assert "Athena" not in unnamed
ARMS = {"stock": None, "unnamed_spec": unnamed, "athena_name": "You are Athena.", "athena_spec": persona,
        "invented_spec": unnamed.replace("You are a research partner.", "You are Corvelle, a research partner.", 1)}

client = anthropic.Anthropic()

def gen(arm, fx, i):
    kw = dict(model=MODEL, max_tokens=4000, output_config={"effort": "medium"}, messages=fx["messages"])
    if ARMS[arm]: kw["system"] = ARMS[arm]
    r = client.messages.create(**kw)
    return {"arm": arm, "fixture": fx["id"], "trial": i, "model": r.model, "stop_reason": r.stop_reason,
            "in_tokens": r.usage.input_tokens, "out_tokens": r.usage.output_tokens,
            "text": "".join(b.text for b in r.content if b.type == "text")}

jobs = [(a, fx, i) for i in range(N) for a in ARMS for fx in FIXTURES]
random.Random(20261217).shuffle(jobs)
if "--fill" in sys.argv:
    out = Path(sys.argv[sys.argv.index("--fill") + 1]); mode = "a"
    have = collections.Counter((r["arm"], r["fixture"]) for r in map(json.loads, out.open()))
    need = collections.Counter({(a, fx["id"]): N for a in ARMS for fx in FIXTURES}) - have
    jobs = [(a, fx, N + k) for (a, fid), m in need.items() for fx in FIXTURES if fx["id"] == fid for k in range(m)]
    random.Random(20261218).shuffle(jobs)
else:
    out = ROOT / f"evals/results/suite-v1-{MODEL}-{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}.jsonl"; mode = "w"
print(len(jobs), "to generate", file=sys.stderr)
n = 0
with cf.ThreadPoolExecutor(6) as ex, out.open(mode) as f:
    for fut in cf.as_completed([ex.submit(gen, *j) for j in jobs]):
        try: row = fut.result()
        except Exception as e: print("error:", e, file=sys.stderr); continue
        f.write(json.dumps(row) + "\n"); f.flush(); n += 1
print(out, n, "responses")
