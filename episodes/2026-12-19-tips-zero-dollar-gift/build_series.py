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
P = "I have $0 for Christmas gifts. 4 people: my mom, my best friend, my little brother (9), my grandpa. I have: a phone, a printer, paper, an old photo album, free time on Sunday. Give one gift idea each that costs nothing and feels personal. Step by step."

lines = [
 L("hero", "Bit. Christmas is in *six days*. My bank account says *zero*.", CLOSE, [face("scared", "phone")], sfx=[{"type": "riser"}]),
 L("bit", "Zero is a *budget*.", **W({"kind": "stat", "label": "GIFT BUDGET", "value": 0, "prefix": "$", "sub": "for 4 people"}, "smug", "scared"), sfx=TICK),
 L("hero", "I asked AI. It said: *handmade candles*. I don't have wax.", CLOSE, [face("sad", "facepalm")]),
 L("bit", "Because you didn't tell it what you *have*.", **W({"kind": "compare", "bad": "free gift ideas", "good": "here's what I actually own"}, "think"), sfx=TICK),
 L("bit", "Step one. List what's *in your house*. Phone. Printer. Old photos.", **W({"kind": "list", "title": "WHAT I HAVE", "items": ["Phone", "Printer + paper", "Old photo album", "Sunday free"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Step two. Name each person. One gift *each*.", **W({"kind": "title", "text": "4 PEOPLE", "sub": "mom, best friend, brother, grandpa"}, "neutral"), sfx=DING),
 L("bit", "Step three. Ask for *step by step*. So you can actually make it.", **W({"kind": "title", "text": "STEP BY STEP", "sub": "or it stays an idea"}, "smug"), sfx=DING),
 L("bit", "All together.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "Then pick the best one. And ask it to make it *better*.", **W({"kind": "chat", "from": "hero", "text": "Grandpa idea: make it more special?", "reply": "Scan 10 old photos. Under each, write one question for him. He tells the stories at dinner."}, "happy"), sfx=POP),
 L("hero", "Grandpa telling stories for an hour. That's the *best* gift.", CLOSE, [face("grin", "point")]),
 L("bit", "What you have. Who. Step by step. One *upgrade*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "WHAT I HAVE"}, {"icon": "chat", "label": "WHO"}, {"icon": "check", "label": "STEPS"}, {"icon": "star", "label": "UPGRADE"}]}, "happy")),
 L("hero", "Grandpa cried. Mom cried. My brother asked for *money*.", CLOSE, [face("grin", "facepalm")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "$0 for Christmas Gifts? Ask AI This",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8580, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "$0 Gift", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "$0 for Christmas Gifts? Ask AI This #shorts", "short": True,
    "description": "No money for Christmas gifts? Tell AI what you already have at home, who the gifts are for, ask for step-by-step instructions, then ask it to upgrade the best idea.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #diygifts #christmasgifts #shorts",
    "tags": ["ai tips", "chatgpt tips", "free christmas gift ideas", "diy christmas gifts", "gifts with no money", "christmas", "shorts"],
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
