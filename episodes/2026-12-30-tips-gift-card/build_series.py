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
P = "I got a $50 gift card for a big online store. Ask me 5 quick questions first about what I actually use every day and what keeps annoying me. Then suggest 3 things under $50 that fix a real daily problem. No gadgets I'll forget in a drawer."

lines = [
 L("hero", "Fifty dollar gift card. I've had it for five days. I can't *choose*.", CLOSE, [face("sleepy", "think")], sfx=[{"type": "riser"}]),
 L("bit", "Let me guess. Forty tabs open.", **W({"kind": "stat", "label": "TABS OPEN", "value": 41, "sub": "Jay, 2 a.m."}, "smug", "scared"), sfx=TICK),
 L("hero", "The AI said: *LED strip lights*. Again. I have three.", CLOSE, [face("sad", "facepalm")]),
 L("bit", "You asked what's popular. Ask what *you* need.", **W({"kind": "compare", "bad": "what should I buy for $50", "good": "ask me 5 questions first"}, "think"), sfx=TICK),
 L("bit", "Trick one. Make it *interview* you. Five quick questions.", **W({"kind": "title", "text": "5 QUESTIONS", "sub": "before any suggestion"}, "neutral"), sfx=DING),
 L("bit", "Trick two. Ask about your *day*. Not your wishlist.", **W({"kind": "list", "title": "IT ASKS", "items": ["What do you use daily?", "What keeps annoying you?", "What broke this year?"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Trick three. Ban the *drawer gadgets*.", **W({"kind": "title", "text": "NO DRAWER GADGETS", "sub": "fix a real daily problem"}, "smug"), sfx=DING),
 L("bit", "The full prompt.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "You answered. *It* answered.", **W({"kind": "chat", "from": "hero", "text": "My phone dies by 3 p.m. and my headphones are taped.", "reply": "1) A 10,000 mAh power bank. 2) Wired earbuds with a mic as backup. 3) A 6-foot cable for your bed. Total: about $48."}, "happy"), sfx=POP),
 L("hero", "My phone. Alive. At *ten* p.m.", CLOSE, [face("grin", "point")]),
 L("bit", "Interview. Your day. No drawer *gadgets*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "chat", "label": "5 Q'S"}, {"icon": "check", "label": "YOUR DAY"}, {"icon": "star", "label": "NO DRAWER"}, {"icon": "star", "label": "$50"}]}, "happy")),
 L("hero", "And the tape on my headphones? *Retired*.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Got a Gift Card and Can't Choose? Ask AI This",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8900, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Gift Card", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Got a $50 Gift Card and Can't Choose? Ask AI This #shorts", "short": True,
    "description": "Got a gift card and can't choose what to buy? Make AI interview you first: 5 questions about your day, then 3 things under $50 that fix a real problem.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #giftcard #shoppingtips #shorts",
    "tags": ["ai tips", "chatgpt tips", "gift card", "what to buy", "shopping tips", "ai shopping", "shorts"],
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
