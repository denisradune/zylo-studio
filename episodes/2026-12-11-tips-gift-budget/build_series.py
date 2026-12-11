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
P = "Gift list: 10 people, $100 total. Mom loves gardening, Dad grills, my sister is 15 and into K-pop, 7 coworkers I barely know. Split the budget, give one idea each, nothing generic."

lines = [
 L("hero", "Ten people. *A hundred dollars*. Bit, I'm *broke*.", CLOSE, [face("scared", "panic")], sfx=[{"type": "riser"}]),
 L("bit", "That's ten dollars each. *If* you're fair.", **W({"kind": "stat", "label": "PER PERSON", "value": 10, "prefix": "$", "sub": "if it's even"}, "neutral", "scared"), sfx=TICK),
 L("hero", "I asked AI. It said *scented candles*. For everyone.", CLOSE, [face("sad", "phone")]),
 L("bit", "Ten candles. That's not a gift. That's a *fire hazard*.", **W({"kind": "title", "text": "10 CANDLES", "sub": "for 10 different people"}, "smug", "sad"), sfx=DING),
 L("bit", "Step one. Give it the *whole list*. Not one person.", **W({"kind": "list", "title": "THE LIST", "items": ["Mom: gardening", "Dad: grills", "Sister, 15: K-pop", "7 coworkers"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Step two. Let it *split* the budget. Not evenly. *Smartly*.", **W({"kind": "compare", "bad": "$10 each, every time", "good": "more for family, less for coworkers"}, "think"), sfx=TICK),
 L("hero", "Wait. It can do the *math* too?", CLOSE, [face("shocked", "idle")]),
 L("bit", "Math is the easy part. Step three: ban *generic*.", **W({"kind": "title", "text": "NOTHING GENERIC", "sub": "no candles, no mugs"}, "smug"), sfx=DING),
 L("bit", "All together.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "Then ask for a *cheaper swap* for the priciest one.", **W({"kind": "chat", "from": "hero", "text": "Dad's gift is $30. Cheaper idea, same vibe?", "reply": "A homemade spice rub in a jar, labeled 'Dad's Secret'. About $8."}, "happy"), sfx=POP),
 L("hero", "He would *never* stop talking about that.", CLOSE, [face("grin", "point")]),
 L("bit", "Whole list. Smart split. No generic. One *swap*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "WHOLE LIST"}, {"icon": "chat", "label": "SPLIT"}, {"icon": "cross", "label": "NO GENERIC"}, {"icon": "check", "label": "1 SWAP"}]}, "happy")),
 L("hero", "Ten gifts. Ninety-four dollars. And not *one* candle.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "10 People, $100 for Gifts? Make AI Split It",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8540, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Gift Budget", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "10 Gifts, $100 Total? Ask AI This #shorts", "short": True,
    "description": "Christmas gifts for 10 people on a $100 budget: give AI the whole list, let it split the budget smartly, ban generic gifts, then ask for one cheaper swap.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #giftideas #christmasgifts #shorts",
    "tags": ["ai tips", "chatgpt tips", "christmas gift ideas", "gifts on a budget", "cheap gift ideas", "christmas", "shorts"],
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
