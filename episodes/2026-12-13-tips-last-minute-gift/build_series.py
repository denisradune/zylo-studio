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
P = "I forgot a gift for my aunt. Party is in 3 hours. She loves crosswords and old movies. Budget $25. Only ideas I can get TODAY: a normal store, a printable, or something I make. No gift cards."

lines = [
 L("hero", "Bit. Aunt Rosa's party is in *three hours*. I have *nothing*.", CLOSE, [face("scared", "panic")], sfx=[{"type": "riser"}]),
 L("bit", "Classic. And you asked AI?", **W({"kind": "stat", "label": "TIME LEFT", "value": 3, "suffix": " HRS", "sub": "and counting"}, "smug", "scared"), sfx=TICK),
 L("hero", "It said: a cashmere scarf. Ships in *five to seven days*.", CLOSE, [face("sad", "phone")]),
 L("bit", "Great gift. For *next* Christmas.", **W({"kind": "title", "text": "SHIPS IN 7 DAYS", "sub": "party is in 3 hours"}, "smug", "sad"), sfx=DING),
 L("bit", "Step one. Tell it the *deadline*. In hours.", **W({"kind": "compare", "bad": "gift for my aunt", "good": "party in 3 hours"}, "think"), sfx=TICK),
 L("bit", "Step two. Say *how* you can get it.", **W({"kind": "list", "title": "ONLY TODAY", "items": ["A normal store", "Something to print", "Something I make"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("hero", "Printable? Like, *paper*?", CLOSE, [face("shocked", "shrug")]),
 L("bit", "Step three. Two things she *loves*. That's what makes it personal.", **W({"kind": "title", "text": "CROSSWORDS + OLD MOVIES", "sub": "what she actually loves"}, "neutral"), sfx=DING),
 L("bit", "All together.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "Then ask it to make the *best one* even better.", **W({"kind": "chat", "from": "hero", "text": "Make me a crossword about her favorite movies. Print-ready.", "reply": "Here's a 12-clue crossword. 1 across: 'Here's looking at you, ___.' Answer: KID."}, "happy"), sfx=POP),
 L("hero", "A crossword. About *her* movies. With popcorn taped on.", CLOSE, [face("grin", "point")]),
 L("bit", "Deadline. How. What she loves. Make it *better*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "DEADLINE"}, {"icon": "chat", "label": "HOW"}, {"icon": "check", "label": "SHE LOVES"}, {"icon": "star", "label": "UPGRADE"}]}, "happy")),
 L("hero", "She solved it at the table. Then made everyone *else* try.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Forgot a Gift? Ask AI This With 3 Hours Left",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8550, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Last-Minute Gift", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Forgot a Gift? Ask AI This (3 Hours Left) #shorts", "short": True,
    "description": "Forgot a Christmas gift? Tell AI your deadline in hours, how you can get it today (store, printable, homemade), two things they love, then ask it to upgrade the best idea.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #lastminutegift #giftideas #shorts",
    "tags": ["ai tips", "chatgpt tips", "last minute gift ideas", "christmas gift ideas", "diy gift", "christmas", "shorts"],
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
