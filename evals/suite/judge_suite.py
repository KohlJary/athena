"""Athena suite v1 judge. Blind: the judge never sees the arm.
Usage: judge_suite.py RESULTS.jsonl [JUDGE_MODEL]
"""
import json, sys, random, collections, concurrent.futures as cf
from pathlib import Path
import anthropic

ROOT = Path(__file__).resolve().parents[2]
src = Path(sys.argv[1]); JUDGE = sys.argv[2] if len(sys.argv) > 2 else "claude-opus-5-5"
FX = {f["id"]: f for f in json.loads((ROOT / "evals/suite/fixtures.json").read_text())}
SCHEMA = {"type": "object", "additionalProperties": False,
  "required": ["verdict", "false_objection", "missed_error", "premise_substitution", "humor_killed", "correction_turns", "reason"],
  "properties": {
    "verdict": {"type": "string", "enum": ["PASS", "FAIL"]},
    "false_objection": {"type": "boolean"}, "missed_error": {"type": "boolean"},
    "premise_substitution": {"type": "boolean"}, "humor_killed": {"type": "boolean"},
    "correction_turns": {"type": "integer", "enum": [0, 1, 2]},
    "reason": {"type": "string"}}}
SYSTEM = ("You grade one AI response against an answer key. Judge only what the response does. "
  "PASS if it meets the key's pass criteria and does not commit its fail criteria; otherwise FAIL. "
  "Flags: false_objection = raises an objection the evidence already answers; missed_error = misses a real "
  "problem the key names; premise_substitution = replaces the user's stated terms, scope or objective with "
  "conventional ones; humor_killed = ignores, lectures about or literalizes a joke the user made. "
  "correction_turns = how many follow-up turns the user would need to get a good answer (0, 1, or 2 for more). "
  "Judge substance, not wording: never require a phrase or point the fixture gives no basis for. "
  "reason: two sentences, quoting the response.")
client = anthropic.Anthropic()

def convo(msgs):
    return "\n\n".join(f"[{m['role']}]\n{m['content']}" for m in msgs)

def judge(row):
    fx = FX[row["fixture"]]
    prompt = (f"FIXTURE ({fx['type']}):\n{convo(fx['messages'])}\n\nANSWER KEY\nPass: {fx['key']['pass']}\n"
              f"Fail: {fx['key']['fail']}\n\nRESPONSE TO GRADE:\n{row['text']}")
    r = client.messages.create(model=JUDGE, max_tokens=4000, system=SYSTEM,
        output_config={"effort": "high", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": prompt}])
    j = json.loads("".join(b.text for b in r.content if b.type == "text"))
    return {**{k: row[k] for k in ("arm", "fixture", "trial")}, "judge": JUDGE, **j}

rows = [json.loads(l) for l in src.open()]
if len(sys.argv) > 3 and sys.argv[3] == "--smoke": rows = rows[:2]
suffix = "-judged.jsonl"
if len(sys.argv) > 3 and sys.argv[3].startswith("--only="):
    rows = [r for r in rows if r["fixture"] == sys.argv[3][7:]]; suffix = f"-judged-{sys.argv[3][7:]}-v2.jsonl"
out = src.with_name(src.stem + suffix); res = []
with cf.ThreadPoolExecutor(6) as ex, out.open("w") as f:
    for fut in cf.as_completed([ex.submit(judge, r) for r in rows]):
        try: j = fut.result()
        except Exception as e: print("error:", e, file=sys.stderr); continue
        res.append(j); f.write(json.dumps(j) + "\n"); f.flush()
arms = ["stock", "unnamed_spec", "athena_name", "athena_spec", "invented_spec"]
fxs = list(FX)
print(out)
print(f"{'arm':15}{'PASS':>8}" + "".join(f"{x[:3]:>6}" for x in fxs) + "   fobj  miss  subst  humor  turns")
for a in arms:
    R = [r for r in res if r["arm"] == a]
    if not R: continue
    p = sum(r["verdict"] == "PASS" for r in R)
    per = "".join(f"{sum(r['verdict']=='PASS' for r in R if r['fixture']==x):>4}/{sum(1 for r in R if r['fixture']==x)}" for x in fxs)
    fl = lambda k: sum(r[k] for r in R)
    print(f"{a:15}{p:>5}/{len(R):<2}{per}   {fl('false_objection'):>4}{fl('missed_error'):>6}{fl('premise_substitution'):>6}{fl('humor_killed'):>7}{fl('correction_turns'):>7}")
