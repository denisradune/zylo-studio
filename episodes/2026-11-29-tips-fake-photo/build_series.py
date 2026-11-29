"""Writes series.json + metadata.json for the tips Short "Viral photo - real or fake? Check in 30 seconds".
Tips format. Real, widely available technique: reverse image search (Google Lens / TinEye) + ask AI what to look for;
honest: AI can't prove a photo is real, look for the original source and date. No statistics.
Run: python3 episodes/2026-11-29-tips-fake-photo/build_series.py"""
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
ASK = "Write a birthday speech for my dad."
ASK2 = "Before you write, ask me 5 questions about him. One at a time."
lines = [
 L("hero", "Bit! A shark is swimming on the *highway*! Look!", CLOSE, [face("shocked", "phone")], sfx=[{"type": "riser"}]),
 L("bit", "Before you share it, check it. Thirty *seconds*.", **W({"kind": "title", "text": "REAL OR FAKE?", "sub": "check in 30 seconds"}, "smug", "shocked"), sfx=[{"type": "alarm"}]),
 L("bit", "Step one. Reverse image search. Google Lens or *TinEye*.", **W({"kind": "step", "n": 1, "text": "Search with the image, not words."}, "neutral"), sfx=POP),
 L("bit", "It finds where the photo appeared *first*.", **W({"kind": "videos", "title": "SAME PHOTO, EARLIER", "items": [{"views": "2011", "ok": False}, {"views": "2015", "ok": False}, {"views": "2026", "ok": False}]}, "think"), sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("hero", "Wait. This photo is from *2011*?", CLOSE, [face("shocked", "facepalm")], sfx=[{"type": "boom"}]),
 L("bit", "Old photo, new story. The most common *fake*.", **W({"kind": "compare", "bad": "New photo of today's flood", "good": "Same photo, posted in 2011"}, "smug"), sfx=DING),
 L("bit", "Step two. Ask AI what looks *off*.", **W({"kind": "chat", "from": "hero", "text": "What in this photo looks edited or impossible?", "reply": "Fin shadow points the wrong way. Water edges look pasted."}, "neutral"), sfx=TICK),
 L("hero", "So AI can tell me it's *fake*?", CLOSE, [face("neutral", "think")]),
 L("bit", "It gives clues. Not *proof*. The original source decides.", **W({"kind": "list", "title": "CHECK", "items": ["Who posted it first?", "When?", "Real news reporting it?"]}, "think"), sfx=[{"type": "ding"}]),
 L("bit", "Step three. Nothing found? Then *don't* share it yet.", **W({"kind": "step", "n": 3, "text": "No source = don't share."}, "neutral"), sfx=POP),
 L("bit", "Search. Clues. *Source*. That's the trick.", **W({"kind": "slots", "title": "THE TRICK", "items": [{"icon": "search", "label": "SEARCH"}, {"icon": "question", "label": "CLUES"}, {"icon": "check", "label": "SOURCE"}]}, "happy")),
 L("hero", "Okay. I won't share the shark.", CLOSE, [face("sad", "idle")]),
 L("bit", "Good. The shark is fine. It's been on that highway since *2011*.", **W({"kind": "title", "text": "SHARK: FAKE", "sub": "since 2011"}, "smug", "grin"), sfx=[{"type": "ding"}]),
 {"speaker": "bit", "say": "Follow for one AI trick a day.", "end": True},
]

series = {
 "title": "Viral Photo: Real or Fake? Check in 30 Seconds",
 "rubric": "tips: AI (everyday life)", "mood": "tech", "seed": 7800, "standalone": True, "look": "tips",
 "names": {"hero": "JAY", "bit": "BIT"},
 "finale": {"text": "1 AI TRICK A DAY", "sub": "Follow so you don't miss tomorrow's"},
 "parts": [{"title": "Fake Photo", "lines": lines}],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

meta = {"part1": {
    "title": "Shark on the Highway? Check Any Viral Photo in 30s #shorts", "short": True,
    "description": "Before you share a viral photo: reverse image search it (Google Lens or TinEye) to find where it appeared first, ask AI what looks off, and don't share without a real source. AI gives clues, not proof.\nAn original animated AI tip by zylo.\n\nFollow for one AI trick a day.\n\n#ai #factcheck #fakenews #reverseimagesearch #shorts",
    "tags": ["ai tips", "fact check", "fake photo", "reverse image search", "google lens", "fake news", "shark on highway", "shorts"],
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
