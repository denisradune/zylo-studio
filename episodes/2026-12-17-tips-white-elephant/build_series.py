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
P = "White elephant gift, $25 max, office party of 15 people, ages 22 to 60. I want the gift everyone tries to steal. Useful AND funny. No joke gifts that end up in the trash. Give 5 ideas and say why people would steal each one."

lines = [
 L("hero", "Bit. White elephant at work. Twenty-five dollars. I *always* lose.", CLOSE, [face("sad", "idle")], sfx=[{"type": "riser"}]),
 L("bit", "Lose how?", **W({"kind": "title", "text": "NOBODY STEALS IT", "sub": "three years in a row"}, "smug", "sad"), sfx=DING),
 L("hero", "Last year I brought a talking fish. Nobody even *opened* it twice.", CLOSE, [face("sad", "facepalm")]),
 L("bit", "Here's the trick. Don't ask AI for a *gift*. Ask for the one people *steal*.", **W({"kind": "compare", "bad": "a funny gift for $25", "good": "the gift everyone steals"}, "think"), sfx=TICK),
 L("bit", "Step one. The crowd. How many, what *ages*.", **W({"kind": "stat", "label": "PEOPLE", "value": 15, "sub": "ages 22 to 60"}, "neutral"), sfx=TICK),
 L("bit", "Step two. Useful *and* funny. No trash gifts.", **W({"kind": "list", "title": "THE RULES", "items": ["Max $25", "Useful + funny", "No trash"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Step three. Make it explain *why* people would steal each one.", **W({"kind": "title", "text": "WHY STEAL IT?", "sub": "the reason sells the gift"}, "smug"), sfx=DING),
 L("bit", "All together.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "Then pick one. And ask for the *wrapping* joke.", **W({"kind": "chat", "from": "hero", "text": "Heated blanket. How do I wrap it so it's funny?", "reply": "Box it inside a box labeled 'SPREADSHEETS, DO NOT OPEN'."}, "happy"), sfx=POP),
 L("hero", "Spreadsheets. Nobody would *ever* steal that. Until they *open* it.", CLOSE, [face("grin", "point")]),
 L("bit", "Crowd. Rules. Why steal it. Funny *wrap*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "CROWD"}, {"icon": "cross", "label": "RULES"}, {"icon": "check", "label": "WHY STEAL"}, {"icon": "chat", "label": "WRAP"}]}, "happy")),
 L("hero", "Stolen *three* times. By my *boss*. Twice.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "White Elephant Gift Everyone Steals? Ask AI This",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8570, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "White Elephant", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "White Elephant Gift Under $25? Ask AI This #shorts", "short": True,
    "description": "White elephant gift under $25 that everyone tries to steal: tell AI the crowd, the rules (useful + funny, no trash), make it explain why people would steal each idea, then ask for a funny wrap.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #whiteelephant #giftideas #shorts",
    "tags": ["ai tips", "chatgpt tips", "white elephant gift ideas", "white elephant gift under 25", "office gift exchange", "christmas", "shorts"],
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
