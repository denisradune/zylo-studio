"""Writes series.json + metadata.json for the tips Short "Job interview tomorrow? Practice with AI tonight".
Tips format. Common, honest technique: AI as mock interviewer, one question at a time, feedback after each answer.
No statistics, no promises of getting hired.
Run: python3 episodes/2026-11-30-tips-interview-practice/build_series.py"""
import json, re
from pathlib import Path
D = Path(__file__).resolve().parent

def L(sp, say, set_, cast=(), **kw):
    shot = {"set": set_, "cast": list(cast)}
    shot.update(kw)
    return {"speaker": sp, "say": say, "shot": shot}
WIDE = {"type": "desk"}; CLOSE = {"type": "desk", "view": "close"}
def bit(expr="neutral", s=1.65): return {"id": "bit", "x": .5, "expr": expr, "scale": s, "lift": -int(1330 + 280 * s - 1480)}
def jay(expr="neutral", pose="sit"): return {"id": "hero", "x": .12, "pose": pose, "expr": expr, "scale": 1.45}
def face(expr="neutral", pose="idle"): return {"id": "hero", "x": .5, "pose": pose, "expr": expr, "scale": 3.4, "lift": -950}
def W(screen, expr="neutral", jexpr=None, **kw):
    cast = ([jay(jexpr)] if jexpr else []) + [bit(expr)]
    return dict(set_=WIDE, cast=cast, screen=screen, **kw)
POP = [{"type": "pop"}]; DING = [{"type": "ding"}]; TICK = [{"type": "tick"}]
ASK = "Write a birthday speech for my dad."
ASK2 = "Before you write, ask me 5 questions about him. One at a time."
P = "You're the interviewer for a junior barista job. Ask me 5 questions, one at a time. After each answer, give me one tip."

lines = [
 L("hero", "Bit, I have a job interview *tomorrow*. I'm freaking out.", CLOSE, [face("scared", "phone")], sfx=[{"type": "riser"}]),
 L("bit", "Then let's do the interview *tonight*. With AI.", **W({"kind": "title", "text": "PRACTICE TONIGHT", "sub": "not tomorrow"}, "smug", "scared"), sfx=DING),
 L("bit", "Step one. Tell it the *job*. Make it the interviewer.", **W({"kind": "chat", "from": "hero", "text": P}, "neutral"), sfx=TICK),
 L("hero", "Why one question at a *time*?", CLOSE, [face("neutral", "think")]),
 L("bit", "Because real interviews don't hand you a *list*.", **W({"kind": "compare", "bad": "Give me 20 interview questions", "good": "Be the interviewer. One at a time."}, "smug", "neutral"), sfx=DING),
 L("bit", "Step two. Answer out loud. Then *type* it.", **W({"kind": "chat", "from": "bit", "text": "Tell me about a time you handled a stressful moment.", "reply": "Tip: give one real example, what you did, how it ended."}, "think"), sfx=POP),
 L("hero", "I said: I'm good under *pressure*.", CLOSE, [face("grin", "point")]),
 L("bit", "Everyone says that. Give a real *story*.", **W({"kind": "list", "title": "STRONG ANSWER", "items": ["The moment", "What you did", "How it ended"]}, "smug"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Step three. Ask it for the *hardest* question.", **W({"kind": "step", "n": 3, "text": "Now ask me the hardest question you can."}, "neutral"), sfx=POP),
 L("bit", "So tomorrow nothing *surprises* you.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "chat", "label": "ROLE"}, {"icon": "question", "label": "ONE BY ONE"}, {"icon": "bolt", "label": "HARDEST"}]}, "happy")),
 L("hero", "Next day. They asked *exactly* that question!", CLOSE, [face("happy", "cheer")], sfx=[{"type": "powerup"}]),
 L("bit", "And you had a story ready. Now go make me a *latte*.", **W({"kind": "title", "text": "HIRED?", "sub": "first latte for Bit"}, "smug", "grin"), sfx=[{"type": "ding"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Job Interview Tomorrow? Practice With AI Tonight",
 "rubric": "tips: AI (everyday life)", "mood": "tech", "seed": 7900, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Interview Practice", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Job Interview Tomorrow? Practice With AI Tonight #shorts", "short": True,
    "description": "Make AI your interviewer: tell it the job, ask for one question at a time with a tip after each answer, answer with a real story, then ask for the hardest question.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #jobinterview #careertips #shorts",
    "tags": ["ai tips", "chatgpt tips", "job interview", "interview practice", "mock interview", "career tips", "shorts"],
    "categoryId": "27", "privacy": "public", "madeForKids": False, "syntheticMedia": False}}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

spoken = [l for l in lines if not l.get("end")]
w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
print(f"{len(lines)} lines, {w} words")
print(len(meta["part1"]["title"]), meta["part1"]["title"])
