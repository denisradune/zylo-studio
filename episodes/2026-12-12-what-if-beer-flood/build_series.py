"""Writes series.json + metadata.json + full/thumb.json for "What if a root beer tsunami hit your town?" (8 parts).
Real basis: the London Beer Flood, 17 October 1814, Meux & Co's Horse Shoe Brewery, St Giles: a 22-ft wooden vat of
porter burst after an iron hoop slipped about an hour earlier; it knocked other vessels; 3,550 barrels = over a million
pints; wave ~15 ft; workers rescued waist-deep; eight people died; inquest 19 Oct: "casually, accidentally and by
misfortune" (an act of God, no compensation); excise rebate saved the brewery; losses ~GBP 23,000; Sir Richard Meux's
Griffin vat held 20,000 barrels; the site is now the Dominion Theatre. The town and its root beer vat are fiction.
Run: python3 episodes/2026-12-12-what-if-beer-flood/build_series.py"""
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
SKYD = {"type": "sky", "time": "day"}
RB = "#3A1A0B"
def vat(**kw): return {"type": "tank", "wood": True, "x": kw.pop("x", 760), "scale": kw.pop("scale", .8), "label": "BIG FLOAT", "back": True, "fluid": RB, **kw}
def wave(level=1500, **kw): return {"type": "flood", "level": level, "color": RB, "foam": True, **kw}
def mayor(expr="happy", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)
BOOM = [{"type": "riser"}, {"type": "boom", "at": .8}]

p1 = [
 L(N, "What if a *root beer tsunami* hit your town?", SD, [c("hero", .3, pose="panic", expr="shocked", scale=1.3)], fx=[vat(x=760, burst=True), wave(1520, wave=True)], camera=PUSH, sfx=[{"type": "riser"}, {"type": "whoosh", "at": .5}]),
 L(N, "Saturday. Winter fair. And the mayor's big *idea*.", SD, town("happy"), fx=[vat(x=800, scale=.6)]),
 L("boss", "The world's biggest root beer *float*. Right here!", SD, [mayor("grin", "cheer", .3, 1.4)], fx=[vat(x=760)], camera=CU),
 L(N, "A wooden vat. Seven meters tall. Held by iron *hoops*.", SD, [], fx=[vat(x=540, scale=1.1)], ui=card("THE BIG FLOAT", "7 M WOODEN VAT", "#2F7BFF")),
 L(N, "Milo hears it first. A *creak*. Then a *clank*.", SD, [c("kid", .25, pose="idle", expr="shocked", scale=1.3)], fx=[vat(x=740, slip=True)], sfx=[{"type": "hit"}]),
 L("kid", "Mister! One of the rings just *slid down*!", SD, [c("kid", .25, pose="point", expr="scared", scale=1.4)], fx=[vat(x=740, slip=True)], camera=CU),
 L(N, "The worker on the ladder doesn't even *look*.", SD, [], fx=[vat(x=540, scale=1.1, slip=True)]),
 L("bit", "He said, quote: it's *nothing*, kid. Happens all the time.", SD, [c("bit", .3, expr="angry", scale=1.2)], fx=[vat(x=760, slip=True)]),
 L(N, "Milo films it anyway. Just in *case*.", SD, [c("kid", .3, pose="phone", expr="smug", scale=1.4)], fx=[vat(x=760, slip=True)]),
 L(N, "But Grandpa Ezra has gone very, very *quiet*.", SD, [c("scientist", .5, pose="idle", expr="scared", scale=1.7)]),
 L("scientist", "A wooden vat. A slipped hoop. That's London. *1814*.", SD, [c("scientist", .3, pose="point", expr="scared", scale=1.4)], fx=[vat(x=760, slip=True, bulge=.3)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. A slipped hoop. Just like *1814*.", SD, [], fx=[vat(x=540, scale=1.1, slip=True)]),
 L("scientist", "London, 1814. Breweries made *porter*. A dark beer.", news("1814: LONDON'S PORTER BREWERIES"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "And brewers loved one thing. *Giant* vats.", SD, [c("scientist", .5, pose="point", expr="neutral", scale=1.7)]),
 L("bit", "Records say one Meux vat held twenty thousand *barrels*. The biggest in London.", SD, [c("bit", .5, expr="shocked", scale=1.6)], ui={"type": "counter", "from": 0, "to": 20000, "label": "BARRELS IN ONE VAT"}),
 L("scientist", "October seventeenth. The Horse Shoe Brewery. A vat twenty-two feet *tall*.", news("OCT 17, 1814: HORSE SHOE BREWERY"), [c("bit", .8, expr="neutral", scale=.9)]),
 L("scientist", "An iron hoop slipped. A worker was told it was *nothing*.", SD, [c("scientist", .5, pose="shrug", expr="sad", scale=1.7)], fx=[vat(x=760, slip=True)]),
 L("scientist", "About an hour later, the vat *burst*.", SD, [c("scientist", .5, pose="idle", expr="scared", scale=1.9)], camera=CU),
 L("hero", "An *hour*? How long has ours been slipping?", SD, [c("hero", .5, pose="panic", expr="scared", scale=1.9)], camera=CU),
 L("kid", "My video says... fifty-*two* minutes.", SD, [c("kid", .5, pose="phone", expr="scared", scale=1.8)], ui={"type": "counter", "from": 0, "to": 52, "suffix": " MIN", "label": "SINCE THE HOOP SLIPPED"}),
 L(N, "Jay runs to the stage. The mayor has the *microphone*.", SD, [c("hero", .3, pose="run", expr="angry", scale=1.2), mayor("grin", "cheer", .7, 1.2)], fx=[{"type": "speedLines"}]),
 L("boss", "Everybody! Countdown to the *float*! Three! Two!", SD, [mayor("grin", "cheer")], camera=CU),
 L(N, "*CRACK*.", SD, [], fx=[vat(x=540, scale=1.1, slip=True, bulge=1)], camera=SHAKE, sfx=BOOM),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. Three, two... *crack*.", SD, [], fx=[vat(x=540, scale=1.1, bulge=1)], camera=SHAKE),
 L(N, "The vat splits *open*.", SD, [], fx=[vat(x=540, scale=1.1, burst=True)], camera=SHAKE, sfx=[{"type": "boom"}]),
 L(N, "A brown wall of root beer pours *out*. With foam on *top*.", SD, [], fx=[vat(x=760, burst=True), wave(1500, wave=True)], sfx=[{"type": "whoosh"}]),
 L("scientist", "1814. The burst vat smashed into the *others*. Like dominoes.", news("1814: ONE VAT BREAKS THE NEXT"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("bit", "Three thousand five hundred fifty barrels. More than a million *pints*.", SD, [c("bit", .5, expr="shocked", scale=1.5)], fx=[wave(1550)], ui={"type": "counter", "from": 0, "to": 1000000, "label": "PINTS OF PORTER"}),
 L("scientist", "A wave of beer about fifteen feet *high*.", SD, [], fx=[wave(1450, wave=True)], ui=card("THE WAVE", "ABOUT 15 FEET HIGH", "#FF4A3D")),
 L("scientist", "It smashed walls. It filled the streets of St Giles. Packed with *homes*.", SD, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)], fx=[wave(1580)]),
 L(N, "At the fair, it hits the stalls. The bouncy castle *floats*.", SD, town("scared", "panic"), fx=[wave(1450, rise=1.2)], camera=SHAKE),
 L("friend", "Jay! The kids' corner is *downhill*!", SD, [c("friend", .5, pose="point", expr="scared", scale=1.8)], fx=[wave(1560)], camera=CU),
 L(N, "Jay looks for Milo. His spot is *empty*.", SD, [c("hero", .5, pose="panic", expr="scared", scale=1.7)], fx=[wave(1520)]),
 L(N, "Just foam. And a phone. *Still recording*.", SD, [], fx=[wave(1480)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. Milo's gone. His phone is still *recording*.", SD, [], fx=[wave(1480)]),
 L("hero", "Milo! *MILO*!", SD, [c("hero", .5, pose="panic", expr="scared", scale=1.9)], fx=[wave(1500)], camera=CU),
 L(N, "Jay and Nia wade in. Waist *deep*. It's *sticky*.", SD, [c("hero", .3, pose="walk", expr="angry", scale=1.2), c("friend", .6, pose="walk", expr="angry", scale=1.2)], fx=[wave(1380)]),
 L("scientist", "1814. Workers inside the brewery were trapped *waist-deep*.", news("1814: WORKERS RESCUED WAIST-DEEP"), [c("bit", .8, expr="sad", scale=.9)]),
 L("scientist", "Three were pulled out. Another was dug out of the rubble. *Alive*.", SD, [c("scientist", .5, pose="point", expr="neutral", scale=1.7)], fx=[wave(1600)]),
 L("bit", "Thermal scan. Small heat signal. Top of the *lemonade stand*.", SD, [c("bit", .5, expr="think", scale=1.5)], fx=[wave(1480)], ui=card("SIGNAL", "LEMONADE STAND ROOF", "#2FBF71")),
 L(N, "And there he is. On the roof. Holding a *cup*.", SD, [c("kid", .5, pose="cheer", expr="grin", scale=1.5)], fx=[wave(1500)], sfx=[{"type": "ding"}]),
 L("kid", "Guys. It's the best float I've ever *had*.", SD, [c("kid", .5, pose="sit", expr="grin", scale=1.8)], fx=[wave(1500)], camera=CU),
 L("friend", "You scared us to *death*!", SD, [c("friend", .5, pose="point", expr="angry", scale=1.8)], fx=[wave(1500)]),
 L(N, "Everyone is out. Sticky. Foamy. But *safe*.", SD, town("happy"), fx=[wave(1620)]),
 L(N, "Then Grandpa Ezra says the thing nobody wants to *hear*.", SD, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)]),
 L("scientist", "In 1814, not everyone got *out*.", SD, [c("scientist", .5, pose="idle", expr="sad", scale=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. In 1814, not everyone got *out*.", SD, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)]),
 L("scientist", "The beer hit homes next to the brewery. Fast. Without *warning*.", SN, [], fx=[wave(1500)]),
 L("scientist", "Eight people died. Women and *children*.", news("1814: EIGHT LIVES LOST"), [c("bit", .8, expr="sad", scale=.9)]),
 L("hero", "From *beer*.", SD, [c("hero", .5, pose="idle", expr="shocked", scale=1.9)], camera=CU),
 L("bit", "From a hoop. That someone *saw*. An hour before.", SD, [c("bit", .5, expr="angry", scale=1.6)], ui=card("THE WARNING", "1 HOUR BEFORE", "#FF4A3D")),
 L(N, "Back at the fair, the cleanup *starts*.", SD, town("sad"), fx=[wave(1700)]),
 L(N, "Basements flooded. Cars brown. The whole town smells like *soda*.", SD, [], fx=[wave(1650)]),
 L(N, "A bee lands on Nia. Then *forty* more.", SD, [c("friend", .5, pose="panic", expr="scared", scale=1.8)], sfx=[{"type": "alarm"}]),
 L(N, "Then the mayor steps up. In a clean *suit*.", SD, [mayor("neutral", "idle")]),
 L("boss", "Folks, this was an *accident*. Nobody's *fault*.", SD, [mayor("smug", "point")], camera=CU),
 L("boss", "Just bad luck. An act of *nature*.", SD, [mayor("smug", "shrug")]),
 L("bit", "Jay. That's *exactly* what they said in 1814.", SD, [c("bit", .5, expr="angry", scale=1.7)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. Nobody's fault? They said that in *1814*.", SD, [c("bit", .5, expr="angry", scale=1.7)]),
 L("scientist", "Two days after the flood, there was an *inquest*.", news("OCT 19, 1814: THE INQUEST"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "The verdict: they died casually. Accidentally. By *misfortune*.", SD, [c("scientist", .5, pose="shrug", expr="sad", scale=1.7)], ui=card("VERDICT", "BY MISFORTUNE", "#FF4A3D")),
 L("bit", "Basically, an *act of God*. So the brewery paid no *compensation*.", SD, [c("bit", .5, expr="angry", scale=1.6)]),
 L("friend", "The families got *nothing*?", SD, [c("friend", .5, pose="shrug", expr="angry", scale=1.8)], camera=CU),
 L("bit", "And the brewery? It got a tax *refund*. On the lost beer.", SD, [c("bit", .5, expr="angry", scale=1.6)], ui=card("TAX REFUND", "FOR THE LOST BEER", "#FFD400")),
 L("hero", "They got money back. For the beer that *killed* people.", SD, [c("hero", .5, pose="facepalm", expr="angry", scale=1.9)], camera=CU),
 L("scientist", "It saved them from going *bankrupt*.", SD, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)]),
 L(N, "Nia looks at the mayor. Then at the *vat*.", SD, [c("friend", .5, pose="idle", expr="angry", scale=1.7)], fx=[vat(x=760, burst=True)]),
 L("friend", "Who even *built* that thing?", SD, [c("friend", .5, pose="point", expr="angry", scale=1.8)]),
 L(N, "Milo raises his hand. Sticky. Holding his *phone*.", SD, [c("kid", .5, pose="phone", expr="smug", scale=1.8)]),
 L("kid", "I don't know. But I've got a video of the *hoop*.", SD, [c("kid", .5, pose="point", expr="smug", scale=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. Milo has a *video*.", SD, [c("kid", .5, pose="phone", expr="smug", scale=1.8)]),
 L(N, "Town hall. Monday night. Every seat *taken*.", RN, town("angry")),
 L("boss", "Again. It was an act of *nature*.", RN, [mayor("smug", "point")]),
 L(N, "Milo plugs in his phone. The screen goes *big*.", RN, [c("kid", .5, pose="phone", expr="neutral", scale=1.6)], sfx=[{"type": "ding"}]),
 L(N, "The hoop *slides*. Clank. A kid's voice: mister!", SD, [], fx=[vat(x=540, scale=1.1, slip=True)], sfx=[{"type": "hit"}]),
 L(N, "And a man's voice: it's *nothing*, kid.", SD, [], fx=[vat(x=540, scale=1.1, slip=True)], camera=PUSH),
 L(N, "Fifty-two minutes later: *crack*.", SD, [], fx=[vat(x=540, scale=1.1, burst=True)], ui={"type": "counter", "from": 0, "to": 52, "suffix": " MIN", "label": "WARNING IGNORED FOR"}, camera=SHAKE, sfx=[{"type": "boom"}]),
 L(N, "The room goes *silent*.", RN, town("shocked")),
 L("bit", "In 1814, there was no video. Just a worker's *word*.", RN, [c("bit", .5, expr="sad", scale=1.6)]),
 L("scientist", "And the brewery lost about twenty-three thousand pounds. *Their* loss got counted.", RN, [c("scientist", .5, pose="point", expr="angry", scale=1.7)], ui=card("1814 BREWERY LOSS", "ABOUT GBP 23,000", "#FF8A3D")),
 L(N, "The mayor stares at the screen. Then at Milo. Then at his *shoes*.", RN, [mayor("sad", "idle")]),
 L("boss", "Okay. It wasn't nature. It was *us*. And we'll pay.", RN, [mayor("sad", "facepalm")], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. The mayor says: *we'll pay*.", RN, [mayor("sad", "facepalm")]),
 L(N, "Every flooded basement. Every brown car. Every *bee sting*.", SD, town("happy"), ui=card("TOWN FUND", "EVERY BASEMENT PAID", "#2FBF71")),
 L(N, "And a new rule: every big tank gets checked. By someone who *listens*.", SD, [mayor("neutral", "point")], ui=card("NEW RULE", "CHECK EVERY TANK")),
 L("hero", "Grandpa. What happened to the brewery in *London*?", SD, [c("hero", .5, pose="shrug", expr="neutral", scale=1.8)]),
 L("scientist", "It kept brewing. For another hundred years.", SD, [c("scientist", .5, pose="idle", expr="neutral", scale=1.7)]),
 L("scientist", "Today a theater stands on that spot. The *Dominion Theatre*.", news("TODAY: THE DOMINION THEATRE"), [c("bit", .8, expr="happy", scale=.9)]),
 L("friend", "People watch musicals. Where the beer *wave* started?", SD, [c("friend", .5, pose="shrug", expr="shocked", scale=1.8)], camera=CU),
 L("bit", "Most of them have no idea. Now *you* do.", SD, [c("bit", .5, expr="smug", scale=1.7)]),
 L(N, "One week later. The fair opens *again*.", SD, town("happy", "cheer"), sfx=[{"type": "powerup"}]),
 L(N, "No giant vat. Just one normal float. Per *person*.", SD, [c("kid", .5, pose="cheer", expr="grin", scale=1.7)]),
 L("kid", "I'm keeping the *mustache*.", SD, [c("kid", .5, pose="idle", expr="grin", scale=1.9)], camera=CU),
 L(N, "And Milo gets a medal. For *noticing*.", SD, [c("kid", .5, pose="cheer", expr="grin", scale=1.8)], ui=card("MEDAL", "FOR NOTICING", "#FFD400")),
 L("bit", "My new rule. If the hoop slips, don't count down. *Run*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "HOOP SLIPS? RUN.")),
 end("Follow for a new What if every day."),
]

parts = [("The Big Float", p1), ("1814", p2), ("The Wave", p3), ("Waist Deep", p4),
         ("Nobody's Fault", p5), ("Act of God", p6), ("The Video", p7), ("Run", p8)]

series = {
 "title": "What If a Root Beer Tsunami Hit Your Town?",
 "rubric": "what-if: disaster (real history)", "mood": "tension", "seed": 8800, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If a Root Beer Tsunami Hit Your Town?", "What If a Beer Vat Burst in 1814?", "What If a Million Pints Hit the Street?",
         "What If You Were Waist-Deep in Soda?", "What If Nobody Was to Blame?", "What If a Disaster Got a Tax Refund?",
         "What If a Kid Filmed the Warning?", "What If a Theater Hid a Beer Flood?"]
blurbs = [
 "A giant wooden vat, a slipped iron hoop, a worker who says it's nothing. On October 17, 1814, this happened in London.",
 "The London Beer Flood: at the Horse Shoe Brewery, a hoop slipped on a 22-foot vat of porter. About an hour later it burst.",
 "In 1814 the burst vat broke the others: more than a million pints, a wave about 15 feet high through St Giles.",
 "In 1814, brewery workers were rescued waist-deep in beer, one pulled alive from the rubble. Where is Milo?",
 "Eight people died in the London Beer Flood. Now the mayor says it was nobody's fault.",
 "The 1814 inquest said the victims died by misfortune, an act of God. The brewery paid nothing and got a tax refund.",
 "In 1814 there was no video, only a worker's word. Milo filmed the hoop slipping 52 minutes before the crack.",
 "The London brewery kept going for about a century. Today the Dominion Theatre stands on the spot.",
]
tags = ["what if", "london beer flood", "1814", "history", "disaster", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 🍺 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #beerflood #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If a Root Beer Tsunami Hit Your Town? (Full Story)",
    "description": "On October 17, 1814, a giant vat of porter burst at a London brewery: a wave of beer through St Giles, eight dead, and a verdict of 'misfortune'. What if it happened at your town fair today?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #beerflood #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*BEER* TSUNAMI?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "street", "time": "day"},
 "fx": [{"type": "tank", "wood": True, "x": 380, "scale": 0.9, "burst": True, "label": "BIG FLOAT", "fluid": RB},
        {"type": "flood", "level": 1330, "color": RB, "foam": True}],
 "cast": [{"id": "kid", "x": 0.93, "pose": "cheer", "expr": "grin", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "panic", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 13]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
