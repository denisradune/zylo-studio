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
P = "Stocking stuffers, $5 max each, for 3 people: my sister (16, draws anime), my dad (coffee, fixes everything), my roommate (always cold, always late). Each must fit in a sock. Nothing they'd throw away by New Year. 3 ideas each, ranked."

lines = [
 L("hero", "Bit. Three stockings. Five dollars each. And they all have to fit in a *sock*.", CLOSE, [face("scared", "idle")], sfx=[{"type": "riser"}]),
 L("bit", "Let me guess. AI said: *candy*.", **W({"kind": "stat", "label": "PER STOCKING", "value": 5, "prefix": "$", "sub": "must fit in a sock"}, "smug", "scared"), sfx=TICK),
 L("hero", "Candy. Socks. A *keychain*. For everyone.", CLOSE, [face("sad", "facepalm")]),
 L("bit", "Because it doesn't know who's *in* the sock.", **W({"kind": "compare", "bad": "stocking stuffers under $5", "good": "who, what they love, the size"}, "think"), sfx=TICK),
 L("bit", "Step one. One line per person. What they *love*.", **W({"kind": "list", "title": "WHO", "items": ["Sister, 16: draws anime", "Dad: coffee, fixes stuff", "Roommate: cold + late"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Step two. The rules. Five dollars. Fits in a sock. Survives *New Year*.", **W({"kind": "title", "text": "SURVIVES NEW YEAR", "sub": "no trash by January 1"}, "smug"), sfx=DING),
 L("bit", "Step three. Ask for three each. *Ranked*.", **W({"kind": "title", "text": "3 EACH, RANKED", "sub": "so you pick in 10 seconds"}, "neutral"), sfx=DING),
 L("bit", "All together.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "Now look at number one for your *roommate*.", **W({"kind": "chat", "from": "hero", "text": "Roommate, number one?", "reply": "Hand warmers, plus a note: 'For the 7 minutes you're late to everything.'"}, "happy"), sfx=POP),
 L("hero", "That's *mean*. That's *perfect*.", CLOSE, [face("grin", "point")]),
 L("bit", "Who. The rules. Three ranked. Pick *one*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "WHO"}, {"icon": "cross", "label": "RULES"}, {"icon": "check", "label": "3 RANKED"}, {"icon": "chat", "label": "PICK 1"}]}, "happy")),
 L("hero", "Fifteen dollars. Three socks. My roommate was on time. *Once*.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Stocking Stuffers Under $5? Ask AI This",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8590, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Stocking Stuffers", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Stocking Stuffers Under $5? Ask AI This #shorts", "short": True,
    "description": "Stocking stuffers under $5 that aren't candy: tell AI who each one is for and what they love, give it the rules (fits in a sock, survives New Year), and ask for three ideas each, ranked.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #stockingstuffers #christmasgifts #shorts",
    "tags": ["ai tips", "chatgpt tips", "stocking stuffers", "stocking stuffers under 5", "cheap christmas gifts", "christmas", "shorts"],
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
