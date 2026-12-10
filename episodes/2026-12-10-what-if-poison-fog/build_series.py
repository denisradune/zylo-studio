"""Writes series.json + metadata.json + full/thumb.json for "What if a poison fog sat on your town?" (8 parts).
Real basis: the Great Smog of London, 5-9 December 1952 (Met Office: anticyclone + inversion trapped coal smoke,
1,000 t smoke particles/day; visibility ~5 yards; inspector leading a bus with a flare; La Traviata at Sadler's Wells
abandoned; Smithfield Show cattle ~160 needing a vet, 12 slaughtered; undertakers out of coffins, florists out of
flowers; official ~4,000 deaths, later research ~12,000; 370 t SO2 -> 800 t sulphuric acid; PNAS 2016 mechanism;
Clean Air Act 1956 smoke control areas; WHO 2022: 99% breathe air above guideline limits). The town is fiction.
Run: python3 episodes/2026-12-10-what-if-poison-fog/build_series.py"""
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
SKYD = {"type": "sky", "time": "day"}; SKYR = {"type": "sky", "time": "red"}
def SMOG(d=.5, lamps=None, thicken=None, back=False):
    s = {"type": "smog", "density": d}
    if lamps: s["lamps"] = lamps
    if thicken: s["thicken"] = thicken
    if back: s["back"] = True
    return [s]
LAMPS = [[180, 560], [900, 520]]
FLARE = [[540, 900]]
COUGH = [{"type": "hit"}]
OLD = "#C9A227"

p1 = [
 L(N, "What if a *poison fog* sat on your town? For five days?", SD, [], fx=SMOG(.75, LAMPS, thicken=2.5), sfx=[{"type": "riser"}]),
 L(N, "Friday morning. Jay opens the door. It's *yellow*.", SD, [c("hero", .5, pose="idle", expr="shocked", scale=1.6)], fx=SMOG(.45)),
 L("hero", "It smells like *rotten eggs*. And chimneys.", SD, [c("hero", .5, pose="facepalm", expr="sad", scale=1.9)], fx=SMOG(.4), camera=CU),
 L(N, "He holds out his hand. He can barely see his *fingers*.", SD, [c("hero", .5, pose="wave", expr="scared", scale=1.8)], fx=SMOG(.7)),
 L("bit", "Visibility: four meters. And *dropping*.", SD, [c("bit", .5, expr="shocked", scale=1.6)], fx=SMOG(.5), ui={"type": "counter", "from": 40, "to": 4, "suffix": " M", "label": "YOU CAN SEE"}),
 L(N, "The school bus crawls in. A man walks in front with a *flare*.", SN, [], fx=SMOG(.7, FLARE), sfx=[{"type": "whoosh"}]),
 L("friend", "Is this a *movie*? Is someone filming?", SD, [c("friend", .5, pose="shrug", expr="shocked", scale=1.8)], fx=SMOG(.4)),
 L(N, "The town chat is just *coughing*.", ph([{"from": "them", "name": "Dave", "text": "cant see my own car"}, {"from": "them", "name": "Kim", "text": "my white cat is grey now"}]), [], sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("boss", "Folks, it's *fog*. Schools stay open!", SD, [c("boss", .5, pose="point", expr="smug", scale=1.8)], fx=SMOG(.35)),
 L(N, "But Grandpa Ezra doesn't move from the *window*.", RK, [c("scientist", .5, pose="idle", expr="scared", scale=1.7)], fx=SMOG(.3)),
 L("hero", "Grandpa? You okay?", RK, [c("hero", .5, pose="idle", expr="neutral", scale=1.8)], fx=SMOG(.3)),
 L("scientist", "I've seen this fog before. London. 1952. I was *seven*.", RK, [c("scientist", .5, pose="idle", expr="sad", scale=1.9)], camera=CU, fx=SMOG(.3), sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. Grandpa Ezra saw this fog. In *1952*.", RK, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)], fx=SMOG(.3)),
 L("scientist", "December fifth, 1952. London was *freezing*.", news("DECEMBER 5, 1952: LONDON"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "So every home burned more *coal*. Millions of chimneys.", SK, [], fx=SMOG(.45, LAMPS)),
 L("scientist", "And the air just *stopped*. No wind. Nothing.", SK, [c("scientist", .5, pose="shrug", expr="neutral", scale=1.7)], fx=SMOG(.5)),
 L("bit", "The Met Office says: a thousand tonnes of smoke *a day*.", SD, [c("bit", .5, expr="shocked", scale=1.6)], fx=SMOG(.4), ui={"type": "counter", "from": 0, "to": 1000, "suffix": " T", "label": "SMOKE PER DAY"}),
 L("scientist", "In places, you couldn't see five *yards*.", SN, [], fx=SMOG(.85, [[540, 700]])),
 L("scientist", "My mum held my hand. I couldn't see *her*.", SN, [c("scientist", .5, pose="idle", expr="sad", scale=1.8)], fx=SMOG(.55), camera=CU),
 L("scientist", "Buses crept along behind men holding *flares*.", news("1952: BUS LED BY A FLARE"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("kid", "Why didn't they just take the *subway*?", SD, [c("kid", .5, pose="shrug", expr="neutral", scale=1.8)], fx=SMOG(.35)),
 L("scientist", "Some did. The Underground kept *running*.", SD, [c("scientist", .5, pose="point", expr="happy", scale=1.8)], fx=SMOG(.35)),
 L("boss", "Ezra, with respect. That was *London*. This is us.", SD, [c("boss", .5, pose="point", expr="angry", scale=1.8)], fx=SMOG(.35)),
 L(N, "Bit runs an air test. The number goes *red*.", SD, [c("bit", .5, expr="glitch", scale=1.6)], fx=SMOG(.4), ui=card("AIR QUALITY", "OFF THE CHART", "#FF4A3D"), sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. The air test went *red*.", SD, [c("bit", .5, expr="glitch", scale=1.6)], fx=SMOG(.4)),
 L("hero", "Bit. Why won't it just blow *away*?", SD, [c("hero", .5, pose="shrug", expr="angry", scale=1.8)], fx=SMOG(.4)),
 L("bit", "Because there's a *lid*.", SKYD, [c("bit", .5, expr="think", scale=1.4)], fx=SMOG(.45)),
 L("bit", "Warm air on top. Cold air *trapped* underneath.", SKYD, [], fx=SMOG(.5), ui=card("THE LID", "WARM AIR ON TOP", "#FF8A3D")),
 L("bit", "Scientists call it an *inversion*. Smoke goes up, hits the lid, comes *back down*.", SKYD, [c("bit", .5, expr="neutral", scale=1.4)], fx=SMOG(.55)),
 L("friend", "So it's a *pot*. And we're the soup.", SD, [c("friend", .5, pose="facepalm", expr="sad", scale=1.8)], fx=SMOG(.4), camera=CU),
 L("bit", "And every chimney in town is still *going*.", SK, [], fx=SMOG(.6, LAMPS)),
 L(N, "Friday night. Movie night at the town *cinema*.", RN, town("happy"), fx=SMOG(.25)),
 L(N, "Twenty minutes in, nobody can see the *screen*.", RN, town("shocked"), fx=SMOG(.7)),
 L("scientist", "Same in 1952. At an opera, the smog got *inside*.", news("1952: OPERA STOPPED, SMOG IN THEATRE"), [c("bit", .8, expr="sad", scale=.9)]),
 L("scientist", "They stopped *La Traviata*. The audience couldn't see the stage.", RN, [c("scientist", .5, pose="shrug", expr="sad", scale=1.7)], fx=SMOG(.55)),
 L("kid", "The fog went *inside*? Through the *walls*?", RN, [c("kid", .5, pose="panic", expr="scared", scale=1.9)], fx=SMOG(.5), camera=CU),
 L(N, "Then, from the back row, a cough. And *another*.", RN, [], fx=SMOG(.7), sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. Even inside, the fog *got in*.", RN, [], fx=SMOG(.6)),
 L(N, "Saturday. The town's winter fair goes ahead. *Of course*.", SD, town("neutral"), fx=SMOG(.45, LAMPS)),
 L("boss", "Best goat wins a *trophy*!", SD, [c("boss", .5, pose="cheer", expr="grin", scale=1.8)], fx=SMOG(.4)),
 L(N, "But the animals don't want to *eat*. They're *wheezing*.", SD, [c("kid", .5, pose="idle", expr="sad", scale=1.6)], fx=SMOG(.5)),
 L("scientist", "1952 again. London's big cattle show. Same *week*.", news("1952: CATTLE SHOW IN THE SMOG"), [c("bit", .8, expr="sad", scale=.9)]),
 L("bit", "About a hundred and sixty animals needed a *vet*.", SD, [c("bit", .5, expr="sad", scale=1.6)], fx=SMOG(.45), ui={"type": "counter", "from": 0, "to": 160, "label": "NEEDED A VET"}),
 L("kid", "Then my goat is going *home*. Right now.", SD, [c("kid", .5, pose="point", expr="angry", scale=1.9)], fx=SMOG(.4), camera=CU),
 L(N, "Milo walks his goat home. With a scarf over its *nose*.", SD, [c("kid", .5, pose="walk", expr="smug", scale=1.5)], fx=SMOG(.45)),
 L("friend", "Jay. Look at the *snow*.", SD, [c("friend", .5, pose="point", expr="shocked", scale=1.8)], fx=SMOG(.4)),
 L(N, "It's not white. It's *grey*. Like ash.", SD, [], fx=[{"type": "snow"}, *SMOG(.5)]),
 L("bit", "Soot. It's falling *out* of the air. And into *lungs*.", SD, [c("bit", .5, expr="angry", scale=1.6)], fx=[{"type": "snow"}, *SMOG(.45)]),
 L("hero", "We need to go to the *mayor*.", SD, [c("hero", .5, pose="point", expr="angry", scale=1.9)], fx=SMOG(.4), camera=CU),
 L(N, "But Grandpa Ezra is sitting down. And he can't stop *coughing*.", RK, [c("scientist", .5, pose="sit", expr="sad", scale=1.6)], fx=SMOG(.35), sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. Grandpa Ezra can't stop *coughing*.", RK, [c("scientist", .5, pose="sit", expr="sad", scale=1.6)], fx=SMOG(.35)),
 L("hero", "Grandpa. Doctor. *Now*.", RK, [c("hero", .5, pose="panic", expr="scared", scale=1.9)], fx=SMOG(.3), camera=CU),
 L(N, "The clinic is *full*. Old people. Babies. All *coughing*.", SD, town("sad"), fx=SMOG(.45, LAMPS)),
 L("scientist", "I'm fine. It's just like *last time*. Nobody believed it.", SD, [c("scientist", .5, pose="sit", expr="neutral", scale=1.6)], fx=SMOG(.35)),
 L("scientist", "In 1952, fog was *normal*. So the government shrugged.", news("1952: 'JUST ANOTHER FOG'"), [c("bit", .8, expr="angry", scale=.9)]),
 L("friend", "Then how did anyone *notice*?", SD, [c("friend", .5, pose="shrug", expr="scared", scale=1.8)], fx=SMOG(.35)),
 L("scientist", "The undertakers ran out of *coffins*.", SN, [c("scientist", .5, pose="idle", expr="sad", scale=1.8)], fx=SMOG(.55), camera=CU),
 L("scientist", "And the florists ran out of *flowers*.", SN, [], fx=SMOG(.6, [[540, 760]])),
 L(N, "Nobody in the waiting room says a *word*.", SD, town("sad"), fx=SMOG(.45)),
 L("bit", "The official count back then: about four *thousand* people.", SD, [c("bit", .5, expr="sad", scale=1.6)], fx=SMOG(.4), ui={"type": "counter", "from": 0, "to": 4000, "label": "OFFICIAL COUNT, 1952"}),
 L("hero", "Four thousand. From *fog*.", SD, [c("hero", .5, pose="idle", expr="shocked", scale=1.9)], fx=SMOG(.35), camera=CU),
 L("bit", "Jay. That was the *official* number. It's *wrong*.", SD, [c("bit", .5, expr="shocked", scale=1.7)], fx=SMOG(.4), camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. The official number was *wrong*.", SD, [c("bit", .5, expr="shocked", scale=1.7)], fx=SMOG(.4)),
 L("bit", "Later researchers went back through the *records*.", LAB, [c("bit", .5, expr="think", scale=1.4)]),
 L("bit", "Their estimate: around twelve *thousand*.", LAB, [c("bit", .5, expr="sad", scale=1.4)], ui={"type": "counter", "from": 4000, "to": 12000, "label": "LATER ESTIMATE"}),
 L("friend", "Three times *more*?", LAB, [c("friend", .5, pose="idle", expr="shocked", scale=1.8)], camera=CU),
 L("hero", "But fog is just *water*. Why was it so *deadly*?", LAB, [c("hero", .5, pose="shrug", expr="angry", scale=1.8)]),
 L("bit", "Coal smoke has *sulphur* in it. Mixed with fog, it turns to *acid*.", LAB, [c("bit", .5, expr="think", scale=1.5)], ui=card("SMOKE + FOG", "= ACID", "#FF4A3D")),
 L("bit", "Reports say: three hundred seventy tonnes of sulphur dioxide. Into eight hundred tonnes of *acid*.", news("370 T SULPHUR DIOXIDE -> 800 T ACID"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("kid", "So London was breathing *acid fog*?", LAB, [c("kid", .5, pose="panic", expr="scared", scale=1.9)], camera=CU),
 L("bit", "And how exactly it formed? Scientists only cracked that in *2016*.", news("2016: SMOG MYSTERY SOLVED"), [c("bit", .8, expr="happy", scale=.9)]),
 L("hero", "Bit. How many chimneys are burning in our town. *Right now*?", SD, [c("hero", .5, pose="point", expr="angry", scale=1.8)], fx=SMOG(.4)),
 L("bit", "Mapping. Every home stove. And one very old *power plant*.", SK, [c("bit", .5, expr="think", scale=1.5)], fx=SMOG(.55, LAMPS), ui=card("BIGGEST SOURCE", "THE OLD COAL PLANT", "#FF4A3D")),
 L(N, "Jay prints the map. And they walk into the fog. To *town hall*.", SN, [c("hero", .3, pose="walk", expr="angry", scale=1.2), c("friend", .6, pose="walk", expr="angry", scale=1.2)], fx=SMOG(.55, LAMPS), sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. Jay has a map. And a *mayor* to convince.", SN, [c("hero", .5, pose="walk", expr="angry", scale=1.4)], fx=SMOG(.55, LAMPS)),
 L(N, "Town hall. The fog is *inside* here too.", RD, [c("boss", .5, pose="idle", expr="neutral", scale=1.6)], fx=SMOG(.45)),
 L("boss", "Kids, I'm busy. I can't even find my *desk*.", RD, [c("boss", .5, pose="facepalm", expr="angry", scale=1.8)], fx=SMOG(.5)),
 L("hero", "Mayor. The fog isn't *weather*. It's *us*. Look.", RD, [c("hero", .5, pose="point", expr="angry", scale=1.9)], fx=SMOG(.4), camera=CU),
 L(N, "The map. Every chimney. And the plant, glowing *red*.", RD, [], fx=SMOG(.35), ui=card("THE MAP", "SHUT THE PLANT FOR A WEEK", "#FF4A3D")),
 L("boss", "Shut the plant? The whole town will freeze. *Who* says this works?", RD, [c("boss", .5, pose="shrug", expr="angry", scale=1.8)], fx=SMOG(.4)),
 L(N, "The door opens. Grandpa Ezra. Out of breath. In a *scarf*.", RD, [c("scientist", .5, pose="idle", expr="angry", scale=1.7)], fx=SMOG(.4), sfx=[{"type": "ding"}]),
 L("scientist", "London says. After 1952, they passed the *Clean Air Act*.", news("1956: CLEAN AIR ACT"), [c("bit", .8, expr="happy", scale=.9)]),
 L("scientist", "Smoke control zones. Only *smokeless* fuel allowed.", RD, [c("scientist", .5, pose="point", expr="angry", scale=1.8)], fx=SMOG(.35), ui=card("SMOKE CONTROL ZONE", "SMOKELESS FUEL ONLY", "#2FBF71")),
 L("scientist", "It took them *four years*. You've got *one night*.", RD, [c("scientist", .5, pose="point", expr="angry", scale=1.9)], fx=SMOG(.35), camera=CU),
 L(N, "The mayor looks at the map. Then out the window. At *nothing*.", RD, [c("boss", .5, pose="idle", expr="sad", scale=1.7)], fx=SMOG(.45)),
 L("boss", "Bit. Get me the power plant. And the *radio*.", RD, [c("boss", .5, pose="phone", expr="angry", scale=1.9)], fx=SMOG(.4), camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. The mayor grabs the *radio*.", RD, [c("boss", .5, pose="phone", expr="angry", scale=1.8)], fx=SMOG(.4)),
 L("boss", "Plant off. Stoves off. Heaters on. *Everyone*, tonight.", news("MAYOR: SMOKE-FREE TONIGHT"), [c("bit", .8, expr="happy", scale=.9)]),
 L(N, "One by one, the chimneys go *quiet*.", SN, [], fx=SMOG(.55, LAMPS)),
 L(N, "Sunday. Monday. The fog *stays*. Everyone's waiting.", SN, town("sad"), fx=SMOG(.5, LAMPS)),
 L("scientist", "In 1952, it ended on day five. When the wind *came back*.", news("DECEMBER 9, 1952: THE WIND RETURNS"), [c("bit", .8, expr="think", scale=.9)]),
 L(N, "Tuesday morning. A breeze. Then a *wind*.", SD, [], fx=SMOG(.5, thicken=None), sfx=[{"type": "whoosh"}]),
 L(N, "And for the first time in five days, the town sees the *sun*.", SKYD, town("happy", "cheer"), sfx=[{"type": "powerup"}]),
 L("scientist", "In 1952, I couldn't see my mum's hand. Today I can see *all of you*.", SD, [c("scientist", .5, pose="wave", expr="happy", scale=1.8)], camera=CU),
 L("hero", "Bit. Is this just an *old* problem?", SD, [c("hero", .5, pose="shrug", expr="neutral", scale=1.8)]),
 L("bit", "No. In 2022, the World Health Organization checked the whole *planet*.", SD, [c("bit", .5, expr="think", scale=1.6)]),
 L("bit", "Ninety-nine percent of people breathe air worse than its *guidelines*.", SD, [c("bit", .5, expr="sad", scale=1.6)], ui={"type": "counter", "from": 0, "to": 99, "suffix": "%", "label": "BREATHE AIR ABOVE WHO LIMITS"}),
 L(N, "The mayor signs it. Our town's first smoke control *zone*.", RD, [c("boss", .5, pose="cheer", expr="grin", scale=1.8)], ui=card("SMOKE CONTROL ZONE", "SIGNED", "#2FBF71")),
 L("kid", "And my goat gets a *trophy*. For surviving.", SD, [c("kid", .5, pose="cheer", expr="grin", scale=1.8)], ui=card("BEST GOAT", "SURVIVED THE FOG", "#FFD400")),
 L("bit", "My new rule. If the fog smells like eggs, it's not *fog*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "EGG FOG? NOT FOG.")),
 end("Follow for a new What if every day."),
]

parts = [("Yellow Morning", p1), ("London 1952", p2), ("The Lid", p3), ("Grey Snow", p4),
         ("Out of Flowers", p5), ("Acid Fog", p6), ("The Map", p7), ("The Wind", p8)]

series = {
 "title": "What If a Poison Fog Sat on Your Town?",
 "rubric": "what-if: disaster (real history)", "mood": "tension", "seed": 8700, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If a Poison Fog Sat on Your Town?", "What If You Couldn't See Your Own Hand?", "What If the Sky Had a Lid?",
         "What If the Snow Fell Grey?", "What If a Town Ran Out of Flowers?", "What If Fog Turned to Acid?",
         "What If the Mayor Had One Night?", "What If the Wind Never Came?"]
blurbs = [
 "A yellow fog that smells like rotten eggs, and it won't leave. In December 1952, this happened to London for five days.",
 "London, December 5, 1952: a cold snap, millions of coal fires and no wind. Buses crept along behind men with flares.",
 "Why didn't the smog blow away? A temperature inversion put a lid on the city. In 1952 it even stopped an opera.",
 "At London's big cattle show in the 1952 smog, about 160 animals needed a vet. Now the snow is falling grey.",
 "In 1952, fog was normal, so few noticed, until undertakers ran out of coffins and florists ran out of flowers.",
 "The official count was about 4,000. Later research says around 12,000. Coal smoke plus fog made acid.",
 "After 1952, London passed the Clean Air Act of 1956: smoke control areas, smokeless fuel only. The mayor has one night.",
 "In 1952 the wind finally came on day five. In 2022, WHO said 99% of people breathe air above its guideline limits.",
]
tags = ["what if", "great smog of london", "1952", "air pollution", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 🌫️ Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #greatsmog #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If a Poison Fog Sat on Your Town? (Full Story)",
    "description": "In December 1952, a yellow coal smog sat on London for five days: buses led by flares, an opera stopped, and thousands dead. What if it happened to your town today?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #greatsmog #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*POISON* FOG?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "street", "time": "dusk"},
 "fx": [{"type": "smog", "density": 0.55, "lamps": [[300, 1050], [760, 1000]], "back": True}],
 "cast": [{"id": "scientist", "x": 0.93, "pose": "idle", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "facepalm", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "glitch", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 12]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
