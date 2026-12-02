"""Writes series.json + metadata.json for the tips Short "No idea what to gift? Let AI interview you about them".
Tips format. Honest technique: give AI facts about the person + budget + a ban list, ask for 3 options with a reason each,
then push back. No statistics, no product endorsements.
Run: python3 episodes/2026-12-02-tips-gift-finder/build_series.py"""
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
P = "Gift for my sister, 24. Loves climbing, hates clutter, drinks too much coffee. Budget $30. No mugs, no candles, no socks. Give me 3 ideas and why each one fits her."

lines = [
 L("hero", "Bit, I asked AI for a gift idea. It said... a *mug*.", CLOSE, [face("sad", "phone")], sfx=[{"type": "riser"}]),
 L("bit", "Because you told it *nothing*. Watch this.", **W({"kind": "compare", "bad": "Gift idea for my sister?", "good": "Who she is + budget + what NOT to get"}, "smug", "sad"), sfx=DING),
 L("bit", "Step one. Three *real* facts about her.", **W({"kind": "list", "title": "3 FACTS", "items": ["Loves climbing", "Hates clutter", "Too much coffee"]}, "neutral"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("hero", "Why does *clutter* matter?", CLOSE, [face("neutral", "shrug")]),
 L("bit", "It tells AI what she'll *throw away*.", **W({"kind": "title", "text": "WHAT SHE HATES", "sub": "is half the answer"}, "think", "neutral"), sfx=POP),
 L("bit", "Step two. Budget, and a *ban list*.", **W({"kind": "stat", "label": "BUDGET", "value": 30, "prefix": "$", "sub": "no mugs, candles, socks"}, "neutral"), sfx=TICK),
 L("bit", "Step three. Ask for three ideas, and *why* each fits.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("hero", "Okay, these are actually *good*.", CLOSE, [face("happy", "point")]),
 L("bit", "Now push back. Say which one is *close*, and why not.", **W({"kind": "chat", "from": "hero", "text": "#2 is close, but she already has chalk. Something like it?", "reply": "Then try a climbing gym day pass with a coffee stop nearby."}, "smug"), sfx=POP),
 L("bit", "Facts. Budget. Ban list. Then *argue*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "search", "label": "FACTS"}, {"icon": "money", "label": "BUDGET"}, {"icon": "cross", "label": "BAN LIST"}, {"icon": "chat", "label": "ARGUE"}]}, "happy")),
 L("hero", "She opened it and said, how did you *know*?", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 L("bit", "You knew. AI just *listened*. Now, my gift. No mugs.", **W({"kind": "title", "text": "BIT'S LIST", "sub": "no mugs. please."}, "smug", "grin"), sfx=DING),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "No Idea What to Gift? Make AI Ask the Right Things",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8020, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Gift Finder", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "AI Gave You a Mug Idea? Ask It This Instead #shorts", "short": True,
    "description": "Better AI gift ideas: give three real facts about the person, a budget and a ban list, ask for 3 ideas with a reason each, then push back on the closest one.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #giftideas #christmasgifts #shorts",
    "tags": ["ai tips", "chatgpt tips", "gift ideas", "christmas gift ideas", "ai prompts", "gift for sister", "shorts"],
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
