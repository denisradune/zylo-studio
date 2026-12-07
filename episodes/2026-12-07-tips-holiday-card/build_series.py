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
P = "Holiday card for my grandma. Memories: she taught me to make pierogi, and she cheats at cards. Warm and a little funny. Max 40 words. Don't use: magical, cherish, joy, blessed."

lines = [
 L("hero", "Bit, AI wrote my grandma's card. Listen. *Wishing you a magical season of joy*.", CLOSE, [face("sad", "phone")], sfx=[{"type": "riser"}]),
 L("bit", "That's not a card. That's a *greeting card factory*.", **W({"kind": "title", "text": "SOUNDS LIKE A ROBOT", "sub": "and I would know"}, "smug", "sad"), sfx=DING),
 L("bit", "Step one. Give it two *real* memories.", **W({"kind": "list", "title": "MEMORIES", "items": ["Taught me pierogi", "Cheats at cards"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("hero", "She *does* cheat at cards. Every Christmas.", CLOSE, [face("grin", "point")]),
 L("bit", "Step two. Pick a tone. And a *length*.", **W({"kind": "stat", "label": "MAX WORDS", "value": 40, "sub": "warm + a little funny"}, "neutral"), sfx=TICK),
 L("bit", "Step three. Ban the *cliché* words.", **W({"kind": "compare", "bad": "magical · cherish · joy · blessed", "good": "pierogi · cheating · you"}, "smug"), sfx=DING),
 L("hero", "Wait. You can *ban* words?", CLOSE, [face("shocked", "idle")]),
 L("bit", "You can. Put it all *together*.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "Now read it. And ask for one *change*.", **W({"kind": "chat", "from": "hero", "text": "Shorter. And end with a joke about the cards.", "reply": "Merry Christmas, Grandma. This year I'm watching the deck."}, "happy"), sfx=POP),
 L("hero", "Okay. That one sounds like *me*.", CLOSE, [face("happy", "cheer")]),
 L("bit", "Memories. Tone. Ban list. One *change*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "MEMORIES"}, {"icon": "chat", "label": "TONE"}, {"icon": "cross", "label": "BAN LIST"}, {"icon": "check", "label": "1 FIX"}]}, "happy")),
 L("hero", "She called me. She laughed. Then she cheated *anyway*.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "AI Wrote a Cringe Holiday Card? Fix It",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8520, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Holiday Card", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "AI Wrote a Cringe Christmas Card? Fix It Like This #shorts", "short": True,
    "description": "Make AI write a holiday card that sounds like you: give it two real memories, a tone and a word limit, ban the cliché words, then ask for one change.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #christmascard #holidaycard #shorts",
    "tags": ["ai tips", "chatgpt tips", "christmas card message", "holiday card", "ai writing", "christmas", "shorts"],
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
