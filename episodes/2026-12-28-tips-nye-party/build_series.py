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
P = "I'm hosting New Year's Eve for 8 friends. Budget: $50 total. Plan the food, drinks and one cheap game for midnight. Give me a shopping list with prices, and one thing I can make ahead so I'm not stuck in the kitchen at 11:59."

lines = [
 L("hero", "Bit. Eight friends. New Year's Eve. At *my* place.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "riser"}]),
 L("bit", "Budget?", **W({"kind": "stat", "label": "JAY'S BUDGET", "value": 50, "prefix": "$", "sub": "for 8 people"}, "smug", "scared"), sfx=TICK),
 L("hero", "The AI said: *catering*. Two hundred dollars. Plus a DJ.", CLOSE, [face("sad", "facepalm")]),
 L("bit", "You asked for a party. Ask for *your* party.", **W({"kind": "compare", "bad": "plan a new year's party", "good": "8 people, $50, my kitchen"}, "think"), sfx=TICK),
 L("bit", "Rule one. The real numbers. Eight people. Fifty *dollars*.", **W({"kind": "title", "text": "8 PEOPLE · $50", "sub": "the AI can't guess this"}, "neutral"), sfx=DING),
 L("bit", "Rule two. Ask for a shopping list. With *prices*.", **W({"kind": "list", "title": "ASK FOR", "items": ["Food", "Drinks", "One midnight game"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Rule three. One thing you can make *ahead*. So you're not cooking at midnight.", **W({"kind": "title", "text": "MAKE IT AHEAD", "sub": "be at the party at 11:59"}, "smug"), sfx=DING),
 L("bit", "Put it together.", **W({"kind": "chat", "from": "hero", "text": P}, "happy"), sfx=TICK),
 L("bit", "And the *answer*.", **W({"kind": "chat", "from": "hero", "text": "What's the make-ahead?", "reply": "A big tray of baked pasta, made at 6. Total list: $47. Midnight game: write next year's predictions, open them next December."}, "happy"), sfx=POP),
 L("hero", "Forty-seven dollars. And I get *three* dollars change.", CLOSE, [face("grin", "point")]),
 L("bit", "Real numbers. Prices. One game. Make it *ahead*.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "star", "label": "$50"}, {"icon": "check", "label": "PRICES"}, {"icon": "chat", "label": "1 GAME"}, {"icon": "star", "label": "AHEAD"}]}, "happy")),
 L("hero", "Midnight. Everyone's writing predictions. Mine says: *throw another one*.", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "New Year's Eve Party on $50? Ask AI This",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8800, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "NYE Party", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "New Year's Eve Party on $50? Ask AI This #shorts", "short": True,
    "description": "Hosting a New Year's Eve party on $50? Give AI the real numbers, ask for a shopping list with prices, one cheap midnight game and one dish you can make ahead.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #newyearseve #partyideas #shorts",
    "tags": ["ai tips", "chatgpt tips", "new years eve", "nye party", "party on a budget", "new year", "shorts"],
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
