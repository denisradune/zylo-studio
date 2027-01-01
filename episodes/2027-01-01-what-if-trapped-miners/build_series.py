"""Writes series.json + metadata.json + full/thumb.json for "What if you were trapped half a mile underground?" (8 parts).
Real basis: the 2010 Copiapó mining accident. 5 Aug 2010: cave-in at the San José copper-gold mine, Atacama Desert, Chile;
33 men trapped 700 m (2,300 ft) down, 5 km from the entrance, in a 50 m2 shelter with two benches and supplies meant for 2-3
days, which they rationed for two weeks (average 8 kg lost); decisions by vote ("16 plus one was a majority"). 22 Aug (day
17): the eighth borehole broke through at 688 m; a note taped to the drill bit: "Estamos bien en el Refugio los 33".
Supplies came down in tubes called palomas. Officials had feared it would take until Christmas; the rescue shaft was finished
in early October. 13 Oct 2010: winched up one at a time in a capsule as wide as a miner's shoulders; Florencio Ávalos first
(about 16 minutes up), shift foreman Luis Urzúa last; all out in 22 h 37 min, 69 days after the collapse; 5.3 million watched
the live stream. Mine "Gold Hill" is fiction.
Run: python3 episodes/2027-01-01-what-if-trapped-miners/build_series.py"""
import json, re
from pathlib import Path
D = Path(__file__).resolve().parent

def L(sp, say, set_, cast=(), **kw):
    shot = {"set": set_ if isinstance(set_, dict) else {"type": set_}, "cast": list(cast)}
    shot.update(kw)
    return {"speaker": sp, "say": say, "shot": shot}
def c(id_, x=0.5, **kw): return {"id": id_, "x": x, **kw}
N = "narrator"
SD = {"type": "street", "time": "day"}; SK = {"type": "street", "time": "dusk"}; SN = {"type": "street", "time": "night"}
RD = {"type": "room", "time": "day"}; RN = {"type": "room", "time": "night"}; RK = {"type": "room", "time": "dusk"}
LAB = {"type": "lab"}; SPACE = {"type": "space"}; STORE = {"type": "store"}
SKYN = {"type": "sky", "time": "night"}; SKYK = {"type": "sky", "time": "dusk"}
def news(h): return {"type": "news", "headline": h}
def ph(msgs=None, **kw): return {"type": "phone", "time": "night", "screen": {"title": "TOWN CHAT", "sub": "312 members", "clock": "21:14", "msgs": msgs or [], **kw}}
def lock(clock, *notes): return {"type": "phone", "time": "night", "screen": {"kind": "lock", "clock": clock, "sub": "Tuesday", "notes": [{"app": a, "text": t} for a, t in notes]}}
CU = {"zoom": 1.1, "y": 0.6}
PUSH = {"zoom": 1.15, "y": .5, "push": .12}
SHAKE = {"zoom": 1.05, "y": .55, "shake": .6}
CLIFF = [{"type": "riser"}, {"type": "hit", "at": .9}]
COMET = [{"type": "comet"}]
COMET_L = [{"type": "comet", "x": 300, "y": 360, "angle": 330, "length": 760}]
INSIDE = [{"type": "comet", "inside": True}]
CLOUDS = [{"type": "clouds", "y": 330}]
def end(t): return {"speaker": N, "say": t, "end": True}
def recap(t, set_, cast, **kw):
    l = L(N, t, set_, cast, **kw); l["shortOnly"] = True; return l
def town(expr="neutral", pose="idle"):
    return [c("kid", .15, pose=pose, expr=expr, depth=.5), c("friend", .38, pose=pose, expr=expr, depth=.6),
            c("boss", .62, pose="idle", expr=expr, depth=.6), c("scientist", .85, pose=pose, expr=expr, depth=.5)]
def card(t, sub=None, color="#2F7BFF"): return {"type": "card", "text": t, **({"sub": sub} if sub else {}), "color": color}
def masked(x=.5, scale=1.6, **kw): return c("bossMask", x, pose=kw.pop("pose", "panic"), expr="scared", scale=scale, **kw)


DARK = [{"type": "vignette", "color": "#000000"}]



MINE = {"type": "room", "time": "night"}
def rock(**kw): return {"type": "underground", "back": True, "spread": 0, "y": 260, **kw}
DUST = {"type": "smog", "density": .35, "color": "#8A7A66"}
def mayor(expr="neutral", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)
def ezra(expr="neutral", pose="point", x=.5, s=1.7): return c("scientist", x, pose=pose, expr=expr, scale=s)
def bitc(expr="shocked", x=.8, s=.9): return [c("bit", x, expr=expr, scale=s)]
def crew(expr="scared", pose="idle"):
    return [c("hero", .2, pose=pose, expr=expr, depth=.6), c("friend", .42, pose=pose, expr=expr, depth=.6),
            c("gambler", .62, pose=pose, expr=expr, depth=.6), c("scientist", .84, pose=pose, expr=expr, depth=.6)]
UND = dict(fx=[rock()])

p1 = [
 L(N, "What if you were trapped half a mile underground. And nobody knew you were *alive*?", MINE, [c("hero", .5, pose="panic", expr="scared", scale=1.6)], fx=[rock(), DUST], camera=PUSH, sfx=[{"type": "riser"}, {"type": "whoosh", "at": .5}]),
 L(N, "Gold Hill mine. Jay's first day. Summer job. Hard hat, *headlamp*.", SD, [c("hero", .5, pose="wave", expr="grin", scale=1.6)]),
 L("scientist", "Stay close, Jay. Forty years I worked down here. Never lost a *man*.", MINE, [ezra("happy", "point")], **UND),
 L(N, "Nia drives the truck. Gus checks the *walls*.", MINE, crew("neutral"), **UND),
 L(N, "Deeper. And deeper. Then the walls start to *creak*.", MINE, crew("scared"), **UND, sfx=[{"type": "riser"}]),
 L("gambler", "That's not normal. That's not *normal*!", MINE, [c("gambler", .5, pose="panic", expr="scared", scale=1.9)], **UND, camera=SHAKE),
 L(N, "A roar. Dust. The whole tunnel behind them *collapses*.", MINE, [], fx=[rock(), DUST], camera=SHAKE, sfx=[{"type": "boom"}]),
 L(N, "Up top, Bit loses every signal. *All four* of them.", SD, [c("bit", .5, expr="shocked", scale=1.6)], ui=card("GOLD HILL MINE", "NO SIGNAL · 4 MISSING", "#FF4A3D"), sfx=[{"type": "alarm"}]),
 L(N, "Down below, Grandpa Ezra wipes the dust off his *headlamp*.", MINE, [ezra("scared", "idle")], fx=[rock(), DUST]),
 L("scientist", "A collapse. Half a mile down. No way out. That's *San José*. Chile. 2010.", MINE, [ezra("scared", "point", s=1.9)], **UND, camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. Trapped. Like *San José*, 2010.", MINE, [ezra("scared", "point", s=1.8)], **UND),
 L("scientist", "August fifth, 2010. A copper and gold mine in Chile's Atacama *Desert*.", news("AUG 5, 2010: SAN JOSÉ MINE"), bitc("scared")),
 L("bit", "Thirty-three men. Seven hundred meters down. Five kilometers from the *entrance*.", SD, [c("bit", .8, expr="scared", scale=.9)], ui={"type": "counter", "from": 0, "to": 700, "suffix": " M", "label": "UNDERGROUND"}),
 L("scientist", "They got to the emergency shelter. About fifty square meters. Two long *benches*.", MINE, [ezra("neutral", "point")], **UND, ui=card("THE SHELTER", "2 BENCHES", "#FF8A3D")),
 L(N, "Here, Ezra leads them to Gold Hill's shelter. A steel door. *Two benches*.", MINE, crew("scared", "walk"), **UND),
 L("hero", "Okay. Food. Water. What do we *have*?", MINE, [c("hero", .5, pose="point", expr="scared", scale=1.9)], **UND, camera=CU),
 L(N, "Nia counts. Crackers. Canned fish. Some milk. A few bottles of *water*.", MINE, [c("friend", .5, pose="think", expr="sad", scale=1.6)], **UND),
 L("scientist", "In 2010, the shelter's food was meant to last two or three *days*.", MINE, [ezra("sad", "idle")], **UND),
 L("friend", "Two or three days. For *four* of us.", MINE, [c("friend", .5, pose="idle", expr="scared", scale=1.9)], **UND, camera=CU),
 L("gambler", "And how long until they *dig* us out?", MINE, [c("gambler", .5, pose="shrug", expr="scared", scale=1.9)], **UND, camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. Food for two or three *days*.", MINE, [c("friend", .5, pose="idle", expr="scared", scale=1.8)], **UND),
 L("scientist", "Nobody knows. So we do what the thirty-three did. We *ration*.", MINE, [ezra("neutral", "point")], **UND),
 L("bit", "In 2010, they made two or three days of food last about two *weeks*.", SD, [c("bit", .8, expr="think", scale=.9)], ui={"type": "counter", "from": 3, "to": 14, "suffix": " DAYS", "label": "FOOD, STRETCHED"}),
 L("scientist", "Each man lost about eight kilos by the time they were *found*.", news("2010: 8 KG LOST, EACH"), bitc("sad")),
 L("scientist", "And every decision was a vote. Their foreman said: sixteen plus one was a *majority*.", MINE, [ezra("neutral", "point")], **UND, ui=card("RULE DOWN THERE", "EVERYTHING BY VOTE", "#2FBF71")),
 L(N, "Here, four people vote. One cracker each. Every *other* day.", MINE, crew("sad", "idle"), **UND),
 L("hero", "All in favor?", MINE, [c("hero", .5, pose="point", expr="neutral", scale=1.9)], **UND, camera=CU),
 L(N, "Four hands go up. Day three. Day *seven*. Day *ten*.", MINE, crew("sad", "sit"), **UND, ui={"type": "counter", "from": 3, "to": 10, "label": "DAY"}),
 L(N, "Then Jay puts his ear to the rock. A sound. Far above. *Grinding*.", MINE, [c("hero", .5, pose="idle", expr="shocked", scale=1.9)], **UND, camera=PUSH),
 L("hero", "That's a *drill*.", MINE, [c("hero", .5, pose="point", expr="shocked", scale=2.0)], **UND, camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. Jay hears a *drill*.", MINE, [c("hero", .5, pose="point", expr="shocked", scale=1.9)], **UND),
 L(N, "Up top: Bit, Milo and Mayor Doyle. Drilling hole after *hole*.", SD, [c("bit", .25, expr="angry", scale=1.0), c("kid", .5, pose="point", expr="scared", scale=1.2), mayor("scared", "idle", x=.78, s=1.2)]),
 L("bit", "That's what Chile did too. Narrow holes, aimed at where the shelter *might* be.", SD, [c("bit", .5, expr="think", scale=1.6)]),
 L("scientist", "In 2010, the eighth hole broke through. Six hundred eighty-eight meters down. On day *seventeen*.", news("AUG 22, 2010: DAY 17"), bitc("shocked")),
 L(N, "Here, day twelve. A steel bit bursts through the *ceiling*.", MINE, [], fx=[rock(), DUST], camera=SHAKE, sfx=[{"type": "boom"}]),
 L("gambler", "It's HERE! Bang on it! *Bang on it*!", MINE, [c("gambler", .5, pose="cheer", expr="grin", scale=1.9)], **UND, camera=CU),
 L(N, "Nia grabs a wrench. Clang. Clang. *Clang*.", MINE, [c("friend", .5, pose="throw", expr="angry", scale=1.7)], **UND, sfx=[{"type": "hit"}, {"type": "hit", "at": .4}]),
 L("hero", "Paper. Tape. We write a *note*.", MINE, [c("hero", .5, pose="point", expr="angry", scale=1.9)], **UND),
 L(N, "Jay tapes it to the drill bit. *Tight*.", MINE, [c("hero", .5, pose="idle", expr="scared", scale=1.6)], **UND),
 L(N, "The bit starts to rise. Will anyone *see* it?", MINE, [], **UND, camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. A note. Taped to a *drill bit*.", MINE, [], **UND),
 L(N, "Up top, the bit comes out. Milo sees the *tape*.", SD, [c("kid", .5, pose="point", expr="shocked", scale=1.6)]),
 L("kid", "There's a NOTE! It says: *We're okay. All four*.", SD, [c("kid", .5, pose="cheer", expr="grin", scale=1.9)], ui=card("THE NOTE", "WE'RE OKAY. ALL 4.", "#FFD400"), camera=CU, sfx=[{"type": "powerup"}]),
 L("scientist", "In 2010, the note said: *Estamos bien en el Refugio los 33*.", news("'WE ARE WELL IN THE REFUGE, THE 33'"), bitc("happy")),
 L("bit", "We are well in the refuge. The thirty-three. Chile went *wild*.", SD, [c("bit", .5, expr="happy", scale=1.7)], ui=card("DAY 17", "ALL 33 ALIVE", "#2FBF71")),
 L(N, "Mayor Doyle hugs a stranger. Then *another* stranger.", SD, [mayor("happy", "cheer")]),
 L("bit", "Then the supplies. Long blue tubes sent down the hole. They called them *palomas*.", SD, [c("bit", .8, expr="smug", scale=.9)], ui=card("PALOMAS", "'DOVES' — CARRIER PIGEONS", "#2F7BFF")),
 L(N, "Here, the first tube goes down. Water. Food. A letter from *Milo*.", MINE, crew("happy", "cheer"), **UND, sfx=[{"type": "ding"}]),
 L(N, "Then a call comes in from the rescue engineers. Bit *listens*.", SD, [c("bit", .5, expr="think", scale=1.6)]),
 L("bit", "They say the big rescue hole might take until *Christmas*.", SD, [c("bit", .5, expr="sad", scale=1.8)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. Rescue by *Christmas*?", SD, [c("bit", .5, expr="sad", scale=1.8)]),
 L("scientist", "In 2010, officials feared the same thing. *Christmas*.", news("2010: 'MAYBE BY CHRISTMAS'"), bitc("sad")),
 L("bit", "So they raced several big drills at once. Whichever got there *first*.", SD, [c("bit", .8, expr="angry", scale=.9)]),
 L("scientist", "The rescue shaft was finished in early October. Months *ahead* of the fear.", SD, [ezra("happy", "point")], ui=card("EARLY OCTOBER", "THE SHAFT IS DONE", "#2FBF71")),
 L(N, "Here, Bit runs three drills. Day and night. *Day and night*.", SN, [c("bit", .5, expr="angry", scale=1.6)], sfx=[{"type": "alarm"}]),
 L(N, "Down below, Gus does push-ups. Nia draws *maps*. Jay counts rocks.", MINE, crew("neutral", "idle"), **UND),
 L("bit", "Now the capsule. In Chile, it was as wide as a miner's *shoulders*.", SD, [c("bit", .5, expr="think", scale=1.6)], ui=card("THE CAPSULE", "SHOULDER-WIDE", "#FF8A3D")),
 L("hero", "Shoulder-wide. Half a mile. In a *tube*.", MINE, [c("hero", .5, pose="facepalm", expr="scared", scale=1.9)], **UND, camera=CU),
 L(N, "Day forty-one. Drill two breaks *through*.", MINE, [], fx=[rock(), DUST], camera=SHAKE, sfx=[{"type": "boom"}]),
 L("scientist", "The way out is open. Now. Who goes *first*?", MINE, [ezra("neutral", "point", s=1.9)], **UND, camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. Who goes *first*?", MINE, [ezra("neutral", "point", s=1.9)], **UND),
 L("scientist", "October thirteenth, 2010. Florencio Ávalos went first. Chosen because he was in the best *shape*.", news("OCT 13, 2010: THE FIRST MAN UP"), bitc("happy")),
 L("bit", "About sixteen minutes. From the shelter to the *sky*.", SD, [c("bit", .8, expr="happy", scale=.9)], ui={"type": "counter", "from": 0, "to": 16, "suffix": " MIN", "label": "FIRST RIDE UP"}),
 L(N, "Here, they vote. Gus did the push-ups. Gus goes *first*.", MINE, crew("happy", "idle"), **UND),
 L("gambler", "See you up there. Keep my *cracker*.", MINE, [c("gambler", .5, pose="wave", expr="grin", scale=1.9)], **UND, camera=CU),
 L(N, "The capsule rises. Up top, the whole town holds its *breath*.", SD, town("scared")),
 L(N, "Gus steps out. Into the *sunlight*.", SD, [c("gambler", .5, pose="cheer", expr="grin", scale=1.7)], sfx=[{"type": "powerup"}]),
 L(N, "Then Nia. Then Jay. Ezra stays *last*.", SD, [c("friend", .35, pose="cheer", expr="grin", scale=1.3), c("hero", .65, pose="cheer", expr="grin", scale=1.3)]),
 L(N, "The capsule goes down for Ezra. Comes up. Halfway... and *stops*.", SN, [c("bit", .5, expr="scared", scale=1.6)], camera=SHAKE),
 L("kid", "Bit? Why did it *stop*?", SN, [c("kid", .5, pose="panic", expr="scared", scale=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. Ezra's capsule has *stopped*.", SN, [c("kid", .5, pose="panic", expr="scared", scale=1.8)]),
 L("bit", "Safety pause. The cable is checking itself. Ten seconds. *Nine*.", SN, [c("bit", .5, expr="think", scale=1.7)], ui={"type": "counter", "from": 10, "to": 0, "label": "SAFETY PAUSE"}),
 L(N, "The winch hums again. *Up*.", SN, [], sfx=[{"type": "whoosh"}]),
 L(N, "Ezra steps out. Dusty. Thin. *Grinning*.", SN, [ezra("happy", "wave", s=1.8)], sfx=[{"type": "powerup"}]),
 L("scientist", "The foreman goes last. That's how it's *done*.", SN, [ezra("happy", "point", s=1.9)], camera=CU),
 L("bit", "In Chile, the last man up was the shift foreman. *Luis Urzúa*.", news("OCT 13, 2010: THE LAST MAN UP"), bitc("happy")),
 L("scientist", "All thirty-three came out in about twenty-two and a half hours. Sixty-nine days after the *collapse*.", SD, [ezra("happy", "point")], ui={"type": "counter", "from": 0, "to": 69, "label": "DAYS UNDERGROUND"}),
 L("bit", "About five point three million people watched it on a live *stream*.", SD, [c("bit", .8, expr="happy", scale=.9)], ui=card("ALL 33", "SAFE", "#2FBF71")),
 L(N, "The whole town throws a party. Milo hands Gus the saved *cracker*.", SD, town("happy", "cheer"), sfx=[{"type": "ding"}]),
 L("bit", "My new rule. If you're ever stuck, always send a *note*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "ALWAYS SEND A NOTE.")),
 end("Follow for a new What if every day."),
]

parts = [("First Day", p1), ("The Shelter", p2), ("Rations", p3), ("The Drill", p4),
         ("The Note", p5), ("By Christmas?", p6), ("First Up", p7), ("Last Up", p8)]

series = {
 "title": "What If You Were Trapped Half a Mile Underground?",
 "rubric": "what-if: disaster (real history)", "mood": "tension", "seed": 9700, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO", "gambler": "GUS"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If You Were Trapped Half a Mile Down?", "What If Your Food Had to Last 2 Days?", "What If Everything Was Decided by Vote?",
         "What If You Heard a Drill Above You?", "What If Your Note Saved 33 Lives?", "What If Rescue Came by Christmas?",
         "What If You Had to Go Up First?", "What If the Capsule Stopped Halfway?"]
blurbs = [
 "First day in the mine, then the tunnel collapses. This happened at Chile's San José mine on August 5, 2010.",
 "33 men were trapped 700 meters down, 5 kilometers from the entrance, in a shelter with food meant for 2-3 days.",
 "The 33 stretched 2-3 days of food to about two weeks, losing about 8 kilos each, and decided everything by vote.",
 "On day 17, the eighth borehole broke through at 688 meters, right by the shelter where the men were waiting.",
 "A note taped to the drill bit: 'Estamos bien en el Refugio los 33' — we are well in the refuge, the 33.",
 "Officials feared the rescue could take until Christmas. The rescue shaft was finished in early October.",
 "On October 13, 2010, Florencio Ávalos rode the capsule up first, about 16 minutes from the shelter to the surface.",
 "Shift foreman Luis Urzúa came up last. All 33 were out in about 22 and a half hours, 69 days after the collapse.",
]
tags = ["what if", "chilean miners", "san jose mine", "2010", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} ⛏️ Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #chileanminers #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If You Were Trapped Half a Mile Down? (Full Story)",
    "description": "In 2010, 33 miners were trapped 700 meters under Chile's Atacama Desert. For 17 days nobody knew they were alive. What if it was you?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #chileanminers #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "TRAPPED *69* DAYS", "badge": "FULL STORY", "cropY": 880, "set": {"type": "room", "time": "night"},
 "fx": [{"type": "underground", "y": 900, "spread": 0, "back": True}],
 "cast": [{"id": "scientist", "x": 0.93, "pose": "idle", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "panic", "expr": "scared", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 15]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
