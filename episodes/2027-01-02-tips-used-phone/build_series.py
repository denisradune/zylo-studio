"""Writes series.json + metadata.json for the tips Short "AI wrote a cringe Christmas card? Fix it like this".
Holiday prompting tip after the gift run. Honest technique: real memories, tone + length, banned cliche words, one change.
Run: python3 episodes/2026-12-07-tips-holiday-card/build_series.py"""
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
P = "I'm buying a used phone. Here's the listing: [paste it]. Point out every red flag in it, then give me 5 questions to ask the seller and 5 things to check in person before I pay. Keep it short."

lines = [
 L("hero", "Bit. Used phone. Half price. The seller says: *like new*.", CLOSE, [face("grin", "point")], sfx=[{"type": "riser"}]),
 L("bit", "They all say that.", **W({"kind": "stat", "label": "LISTINGS THAT SAY 'LIKE NEW'", "value": 100, "suffix": "%", "sub": "Bit's estimate"}, "smug", "scared"), sfx=TICK),
 L("hero", "I asked the AI if it's a good deal. It said: *sounds great*!", CLOSE, [face("shocked", "shrug")]),
 L("bit", "You asked for a yes. Ask for the *problems*.", **W({"kind": "compare", "bad": "is this a good deal?", "good": "find every red flag"}, "think"), sfx=TICK),
 L("bit", "Step one. Paste the whole listing. Every *word*.", **W({"kind": "title", "text": "PASTE THE LISTING", "sub": "the AI can't judge what it can't see"}, "neutral"), sfx=DING),
 L("bit", "Step two. Ask for red flags. *All* of them.", **W({"kind": "list", "title": "IT FOUND", "items": ["No photo of the back", "'Battery fine' — no number", "Cash only, today"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Step three. Questions for the seller. And a check-list for *in person*.", **W({"kind": "title", "text": "5 QUESTIONS + 5 CHECKS", "sub": "before you pay"}, "smug"), sfx=DING),
 L("bit", "The whole prompt.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "And one of its *checks*.", **W({"kind": "chat", "from": "hero", "text": "What do I check first in person?", "reply": "Battery health in settings, then call yourself and test the mic, camera and charging port. If the seller won't let you, walk away."}, "happy"), sfx=POP),
 L("hero", "Battery health: *sixty-one* percent. Like new. Sure.", CLOSE, [face("angry", "facepalm")]),
 L("bit", "Paste it. Red flags. Questions. Check in *person*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "chat", "label": "PASTE"}, {"icon": "star", "label": "RED FLAGS"}, {"icon": "check", "label": "5 Q'S"}, {"icon": "check", "label": "CHECK"}]}, "happy")),
 L("hero", "Walked away. Found one at *ninety-two* percent. Same price.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Buying a Used Phone? Ask AI This First",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 9000, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Used Phone", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Buying a Used Phone? Ask AI This First #shorts", "short": True,
    "description": "Buying a used phone? Paste the listing into AI and ask for every red flag, 5 questions for the seller and 5 things to check in person before you pay.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #usedphone #shoppingtips #shorts",
    "tags": ["ai tips", "chatgpt tips", "used phone", "buying used", "shopping tips", "ai shopping", "shorts"],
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
