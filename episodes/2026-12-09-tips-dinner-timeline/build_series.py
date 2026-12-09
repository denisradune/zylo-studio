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
P = "I'm hosting Christmas dinner. Serve at 6 pm. Turkey 5 kg, roast potatoes, stuffing, gravy, pie. ONE oven. Build a backwards timeline from 6 pm and flag any oven clashes."

lines = [
 L("hero", "Bit. Six people. One turkey. *One oven*. Dinner's at six.", CLOSE, [face("scared", "panic")], sfx=[{"type": "riser"}]),
 L("bit", "And your plan is?", **W({"kind": "title", "text": "\"WING IT\"", "sub": "classic last words"}, "smug", "scared"), sfx=DING),
 L("hero", "I asked AI for a recipe list. It gave me *twelve* tabs.", CLOSE, [face("sad", "phone")]),
 L("bit", "Don't ask for recipes. Ask for a *timeline*. Backwards.", **W({"kind": "compare", "bad": "give me recipes", "good": "plan back from 6 pm"}, "think"), sfx=TICK),
 L("bit", "Step one. The *serve* time. Everything counts back from it.", **W({"kind": "stat", "label": "SERVE AT", "value": 6, "suffix": " PM", "sub": "the finish line"}, "neutral"), sfx=TICK),
 L("bit", "Step two. Every dish. And your *gear*.", **W({"kind": "list", "title": "THE MENU", "items": ["Turkey, 5 kg", "Potatoes", "Stuffing", "Gravy + pie"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("hero", "Why does it care about my *oven*?", CLOSE, [face("shocked", "shrug")]),
 L("bit", "Because pie and potatoes can't share it at *the same time*. Make it flag clashes.", **W({"kind": "title", "text": "1 OVEN", "sub": "flag every clash"}, "smug"), sfx=DING),
 L("bit", "All together.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "Then the trick. Ask what can be done *today*.", **W({"kind": "chat", "from": "hero", "text": "What can I make the day before?", "reply": "Pie and stuffing. Bake both tonight, reheat while the turkey rests."}, "happy"), sfx=POP),
 L("hero", "The turkey *rests*? I was gonna carve it straight out.", CLOSE, [face("shocked", "point")]),
 L("bit", "Serve time. Menu. Oven. Day-before *list*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "SERVE TIME"}, {"icon": "chat", "label": "MENU"}, {"icon": "cross", "label": "1 OVEN"}, {"icon": "check", "label": "DAY BEFORE"}]}, "happy")),
 L("hero", "Six on the dot. Mom asked who *catered* it.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Hosting Christmas Dinner? Make AI Plan It Backwards",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8530, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Dinner Timeline", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Hosting Christmas Dinner? Ask AI This #shorts", "short": True,
    "description": "Hosting Christmas dinner with one oven? Ask AI for a backwards timeline from your serve time, list every dish, make it flag oven clashes, then ask what to cook the day before.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #christmasdinner #cookingtips #shorts",
    "tags": ["ai tips", "chatgpt tips", "christmas dinner", "christmas dinner timeline", "hosting christmas", "cooking tips", "shorts"],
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
