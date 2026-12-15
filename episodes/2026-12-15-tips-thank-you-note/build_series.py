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
P = "Thank-you text to my uncle for a reindeer sweater I won't wear. Be honest but kind: thank him for the thought, mention one true detail (he remembered I'm always cold), no lies about loving it. 3 sentences, warm, a bit funny."

lines = [
 L("hero", "Bit. Uncle Lou got me a sweater. With a reindeer. That *lights up*.", CLOSE, [face("shocked", "idle")], sfx=[{"type": "riser"}]),
 L("bit", "Does it play music too?", **W({"kind": "title", "text": "IT BLINKS", "sub": "and plays jingle bells"}, "smug", "shocked"), sfx=DING),
 L("hero", "Yes. Now I have to text him *thank you*.", CLOSE, [face("sad", "phone")]),
 L("bit", "And AI wrote: I *absolutely love* it.", **W({"kind": "chat", "from": "hero", "text": "Write a thank-you for a sweater.", "reply": "I absolutely LOVE it! I'll wear it every day!"}, "neutral", "sad"), sfx=POP),
 L("hero", "Then he'll want *photos*. Every day.", CLOSE, [face("scared", "panic")]),
 L("bit", "Step one. Thank the *thought*, not the thing.", **W({"kind": "compare", "bad": "I love the sweater!", "good": "Thanks for thinking of me"}, "think"), sfx=TICK),
 L("bit", "Step two. One *true* detail. Something he got right.", **W({"kind": "title", "text": "ONE TRUE DETAIL", "sub": "he remembered you're always cold"}, "think"), sfx=DING),
 L("bit", "Step three. Say it out loud: *no lies*. Short. A little funny.", **W({"kind": "list", "title": "THE RULES", "items": ["No fake love", "3 sentences", "Warm + funny"]}, "neutral"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "All together.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "Now read what it *wrote*.", **W({"kind": "chat", "from": "hero", "text": "Shorter?", "reply": "Uncle Lou, you remembered I'm always freezing. Now I'm warm AND visible from space. Thank you!"}, "happy"), sfx=POP),
 L("hero", "Visible from space. That's *true*. And he'll laugh.", CLOSE, [face("grin", "point")]),
 L("bit", "The thought. One true detail. No lies. Keep it *short*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "THE THOUGHT"}, {"icon": "check", "label": "TRUE DETAIL"}, {"icon": "cross", "label": "NO LIES"}, {"icon": "chat", "label": "SHORT"}]}, "happy")),
 L("hero", "He replied: *Next year, matching pants*.", CLOSE, [face("shocked", "facepalm")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Got a Gift You Hate? Ask AI for This Thank-You",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8560, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Thank-You Note", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Got a Gift You Hate? Ask AI This Thank-You #shorts", "short": True,
    "description": "Got a Christmas gift you'll never use? Ask AI for an honest thank-you: thank the thought, mention one true detail, no fake love, three short sentences.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #thankyounote #christmas #shorts",
    "tags": ["ai tips", "chatgpt tips", "thank you note", "thank you message for gift", "bad gift", "christmas", "shorts"],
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
