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
P = "Christmas dinner toast, 30 seconds max, 12 people. Mention: Grandma's first Christmas in her new apartment, my cousin's new baby, and that we all survived the year. Warm, one small joke, no cheesy rhymes. End with a line everyone can repeat."

lines = [
 L("hero", "Bit. Grandma just said: Jay, say a *toast*. In ten minutes.", CLOSE, [face("scared", "panic")], sfx=[{"type": "riser"}]),
 L("bit", "And the AI wrote?", **W({"kind": "stat", "label": "TIME TO TOAST", "value": 10, "suffix": " MIN", "sub": "12 people listening"}, "smug", "scared"), sfx=TICK),
 L("hero", "*Twas the night before Christmas*. Forty lines. It *rhymes*.", CLOSE, [face("sad", "facepalm")]),
 L("bit", "Nobody wants a poem. They want to hear their *names*.", **W({"kind": "compare", "bad": "write a christmas toast", "good": "here are 3 real moments"}, "think"), sfx=TICK),
 L("bit", "Step one. A time limit. Thirty *seconds*.", **W({"kind": "title", "text": "30 SECONDS", "sub": "before the food gets cold"}, "neutral"), sfx=DING),
 L("bit", "Step two. Three real *moments* from this year.", **W({"kind": "list", "title": "THIS YEAR", "items": ["Grandma's new apartment", "Cousin's new baby", "We all survived"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Step three. One small joke. No rhymes. And a line everyone can *repeat*.", **W({"kind": "title", "text": "A LINE TO REPEAT", "sub": "so the whole table joins in"}, "smug"), sfx=DING),
 L("bit", "All together.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "And here's how it *ends*.", **W({"kind": "chat", "from": "hero", "text": "Show me the last two lines.", "reply": "To Grandma's new place, the newest baby, and all of us still here. To this table!"}, "happy"), sfx=POP),
 L("hero", "To this table. Even *I* would raise a glass to that.", CLOSE, [face("grin", "point")]),
 L("bit", "Time limit. Real moments. One joke. A line to *repeat*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "30 SEC"}, {"icon": "check", "label": "MOMENTS"}, {"icon": "chat", "label": "1 JOKE"}, {"icon": "star", "label": "REPEAT"}]}, "happy")),
 L("hero", "Twelve people said *to this table*. Grandma *cried*. In a good way.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Asked to Give a Christmas Toast? Ask AI This",
 "rubric": "tips: AI (prompting)", "mood": "warm", "seed": 8600, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Christmas Toast", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Asked to Give a Christmas Toast? Ask AI This #shorts", "short": True,
    "description": "Asked to give a toast at Christmas dinner? Give AI a 30-second limit, three real moments from the year, one small joke and no rhymes, and ask for a closing line everyone can repeat.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #christmastoast #christmas #shorts",
    "tags": ["ai tips", "chatgpt tips", "christmas toast", "christmas dinner toast", "toast ideas", "christmas", "shorts"],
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
