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
P = "My New Year's resolution: get fit. Turn it into one tiny habit I can do in 2 minutes a day, tied to something I already do every morning. Add a rule for when I miss a day, and a 10-second check-in every Sunday. No apps, no gym."

lines = [
 L("hero", "Bit. New Year's resolution. Get *fit*. This time for real.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "riser"}]),
 L("bit", "You said that last year. And the year before.", **W({"kind": "stat", "label": "DAYS IT LASTED", "value": 9, "suffix": " DAYS", "sub": "Jay, last January"}, "smug", "sad"), sfx=TICK),
 L("hero", "The AI gave me a *six-day* gym plan. Five a.m. starts.", CLOSE, [face("scared", "facepalm")]),
 L("bit", "Big plans die by Friday. Tiny ones *survive*.", **W({"kind": "compare", "bad": "make me a workout plan", "good": "one 2-minute habit"}, "think"), sfx=TICK),
 L("bit", "Step one. Shrink it. Two *minutes* a day.", **W({"kind": "title", "text": "2 MINUTES", "sub": "so small you can't say no"}, "neutral"), sfx=DING),
 L("bit", "Step two. Glue it to something you *already* do.", **W({"kind": "list", "title": "GLUE IT TO", "items": ["Morning coffee", "Brushing teeth", "Phone alarm"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Step three. A rule for the day you *miss*. Because you will.", **W({"kind": "title", "text": "MISSED A DAY?", "sub": "never miss twice"}, "smug"), sfx=DING),
 L("bit", "And a ten-second check-in every *Sunday*.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "Here's what it *says*.", **W({"kind": "chat", "from": "hero", "text": "What's my habit?", "reply": "While the coffee brews: 10 squats and a 1-minute plank. Missed a day? Do it tomorrow. Never miss twice."}, "happy"), sfx=POP),
 L("hero", "Ten squats while the coffee brews? Okay. I can do *that*.", CLOSE, [face("grin", "point")]),
 L("bit", "Shrink it. Glue it. Plan the miss. Check in on *Sunday*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "2 MIN"}, {"icon": "check", "label": "GLUE IT"}, {"icon": "chat", "label": "MISS RULE"}, {"icon": "star", "label": "SUNDAY"}]}, "happy")),
 L("hero", "Day *thirty*. Still squatting. The coffee machine is proud of me.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "New Year's Resolution That Sticks? Ask AI This",
 "rubric": "tips: AI (prompting)", "mood": "wonder", "seed": 8700, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Resolution", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "New Year's Resolution That Sticks? Ask AI This #shorts", "short": True,
    "description": "New Year's resolution that actually sticks? Ask AI to shrink it to a 2-minute habit, glue it to something you already do, add a rule for missed days and a Sunday check-in.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #newyearsresolution #habits #shorts",
    "tags": ["ai tips", "chatgpt tips", "new years resolution", "habits", "tiny habits", "new year", "shorts"],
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
