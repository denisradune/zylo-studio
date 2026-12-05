"""Writes series.json + metadata.json for the tips Short "Gift for someone who has everything? Ask AI this".
Third in the gift run (12-02 gift-finder and 12-03 Secret Santa were HITs). Honest technique: owned list, ban more stuff,
upgrade-a-habit or time together, "what would they never buy themselves". No product endorsements.
Run: python3 episodes/2026-12-05-tips-has-everything/build_series.py"""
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
P = "Gift for my dad, 60. He has everything. Here's what he already owns: [list]. Budget $50. Don't add more stuff. Suggest 3 gifts that upgrade something he does every day, or an experience we can do together."

lines = [
 L("hero", "Bit, my dad has *everything*. What do I even get him?", CLOSE, [face("sad", "phone")], sfx=[{"type": "riser"}]),
 L("bit", "Here's the trick. Tell AI what he already *has*.", **W({"kind": "title", "text": "HE HAS EVERYTHING", "sub": "so tell AI what"}, "smug", "sad"), sfx=DING),
 L("hero", "Wait. Why list what he *has*?", CLOSE, [face("neutral", "shrug")]),
 L("bit", "So AI stops suggesting stuff he'll *never use*.", **W({"kind": "compare", "bad": "Gift for a dad who has everything", "good": "Here's what he owns. Skip all of it."}, "neutral", "neutral"), sfx=DING),
 L("bit", "Step one. Five minutes. Walk around and *list* it.", **W({"kind": "list", "title": "DAD OWNS", "items": ["Good coffee maker", "Too many ties", "Every gadget"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Step two. Ban *more stuff*.", **W({"kind": "step", "n": 2, "text": "Don't add more stuff."}, "smug"), sfx=POP),
 L("bit", "Step three. Ask for gifts that upgrade his *day*. Or time together.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("hero", "It said: a coffee tasting. For the *two* of us.", CLOSE, [face("happy", "point")]),
 L("bit", "Now ask it one more thing. What would he never buy *himself*?", **W({"kind": "chat", "from": "hero", "text": "What would he never buy himself?", "reply": "A pro photo scan of his old family albums."}, "neutral"), sfx=POP),
 L("hero", "Oh no. That one's *perfect*.", CLOSE, [face("shocked", "idle")], sfx=[{"type": "hit"}]),
 L("bit", "Owned list. No stuff. Upgrade or *together*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "lines", "label": "OWNS"}, {"icon": "cross", "label": "NO STUFF"}, {"icon": "star", "label": "TOGETHER"}]}, "happy")),
 L("hero", "Dad cried. At a photo *album*. My dad!", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 L("bit", "Told you. Now. Things *I* don't have. Long list.", **W({"kind": "title", "text": "BIT OWNS", "sub": "nothing. hint hint."}, "smug", "grin"), sfx=DING),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Gift for Someone Who Has Everything",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8310, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Has Everything", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Gift for Someone Who Has Everything? Ask AI This #shorts", "short": True,
    "description": "Gift ideas for someone who has everything: tell AI what they already own, ban more stuff, ask for gifts that upgrade their day or time together, then ask what they'd never buy themselves.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #giftideas #giftsfordad #shorts",
    "tags": ["ai tips", "chatgpt tips", "gift ideas", "gift for someone who has everything", "gifts for dad", "christmas gift ideas", "shorts"],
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
