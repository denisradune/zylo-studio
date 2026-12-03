"""Writes series.json + metadata.json for the tips Short "Secret Santa for a coworker you barely know? Ask AI".
Follow-up to the 2026-12-02 gift-finder HIT. Honest technique: observed clues + rules + "least awkward" check. No product endorsements.
Run: python3 episodes/2026-12-03-tips-secret-santa/build_series.py"""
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
POP = [{"type": "pop"}]; DING = [{"type": "ding"}]; TICK = [{"type": "tick"}]
def W(screen, expr="neutral", jexpr=None, **kw):
    cast = ([jay(jexpr)] if jexpr else []) + [bit(expr)]
    return dict(set_=WIDE, cast=cast, screen=screen, **kw)
P = "Secret Santa for a coworker I barely know. $20. I noticed: plant on her desk, always cold, oat milk lattes. Give me 3 safe, useful ideas. Nothing personal or jokey."

lines = [
 L("hero", "Bit, I got Secret Santa. For a coworker I've talked to *twice*.", CLOSE, [face("scared", "phone")], sfx=[{"type": "riser"}]),
 L("bit", "Then you're not buying a gift. You're running an *investigation*.", **W({"kind": "title", "text": "SECRET SANTA", "sub": "coworker · $20 · zero clues?"}, "smug", "scared"), sfx=DING),
 L("bit", "Step one. Three things you've *noticed* about her.", **W({"kind": "list", "title": "CLUES", "items": ["Plant on her desk", "Always cold", "Oat milk lattes"]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("hero", "That's it. That's *all* I've got.", CLOSE, [face("sad", "shrug")]),
 L("bit", "That's *plenty*. Desks don't lie.", **W({"kind": "stat", "label": "LIMIT", "value": 20, "prefix": "$", "sub": "safe + useful"}, "smug", "sad"), sfx=TICK),
 L("bit", "Step two. Tell AI the rules. Safe. Useful. Nothing *personal*.", **W({"kind": "chat", "from": "hero", "text": P}, "neutral"), sfx=TICK),
 L("bit", "Step three. Ask which one is *least* awkward to open in front of everyone.", **W({"kind": "chat", "from": "hero", "text": "Which one is least awkward to open in front of the whole office?", "reply": "The desk heat pad. Useful, not personal, fits $20."}, "happy"), sfx=POP),
 L("hero", "Wait. Why does *awkward* matter?", CLOSE, [face("neutral", "think")]),
 L("bit", "Because everyone *watches* Secret Santa get opened.", **W({"kind": "compare", "bad": "Funny prank gift for a coworker", "good": "Safe, useful, fits what I noticed"}, "smug", "neutral"), sfx=DING),
 L("bit", "Clues. Rules. Then the *awkward* test.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "search", "label": "CLUES"}, {"icon": "check", "label": "RULES"}, {"icon": "star", "label": "AWKWARD?"}]}, "happy")),
 L("hero", "She opened it and said, how did you know I'm *always* cold?", CLOSE, [face("grin", "cheer")], sfx=[{"type": "powerup"}]),
 L("bit", "Because you *looked*. Next year, look at *me*.", **W({"kind": "title", "text": "BIT'S CLUES", "sub": "battery low · loves updates"}, "smug", "grin"), sfx=DING),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Secret Santa for Someone You Barely Know",
 "rubric": "tips: AI (prompting)", "mood": "tech", "seed": 8130, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Secret Santa", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Secret Santa for a Coworker You Barely Know? Ask AI #shorts", "short": True,
    "description": "Secret Santa gift ideas with AI: give three things you've noticed about your coworker, set the rules (budget, safe, useful, nothing personal), then ask which idea is least awkward to open in front of everyone.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #chatgpt #secretsanta #giftideas #shorts",
    "tags": ["ai tips", "chatgpt tips", "secret santa", "secret santa gift ideas", "gift for coworker", "christmas gift ideas", "shorts"],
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
