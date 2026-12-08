"""Writes series.json + metadata.json + full/thumb.json for "What if the sky exploded over your town?" (8 parts).
Real basis: the Tunguska event, 30 June 1908 (80 million trees over 2,150 km2, Vanavara eyewitness 65 km away, bright
nights with midnight photos in Sweden and Scotland, Kulik 1927: radial trees, standing poles at the center, no crater),
NASA DART 2022 (orbit -32 min), Asteroid Day 30 June. The town and the 2026 airburst are fiction. See sources.md.
Run: python3 episodes/2026-12-08-what-if-sky-exploded/build_series.py"""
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
WILD = {"type": "wasteland", "time": "day"}; WILDK = {"type": "wasteland", "time": "dusk"}
def forest(**kw): return {"type": "forest", "back": True, **kw}
FALLEN = forest(fallen=True, center=540, poles=110)
def meteor(x=700, y=900, at=1.2): return {"type": "meteor", "x": x, "y": y, "hitAt": at}
def flash(x=700, y=800, at=1.2): return {"type": "impact", "x": x, "y": y, "at": at}
GLOW = [{"type": "glow", "x": 540, "y": 500, "r": 420}]

p1 = [
 L(N, "What if the sky *exploded* over your town?", SKYD, [], fx=[forest(), meteor(640, 820, 1.0), flash(640, 820, 1.0)], camera=SHAKE, sfx=[{"type": "riser"}, {"type": "boom", "at": 1.0}]),
 L(N, "Seven fourteen a.m. Jay is brushing his *teeth*.", RD, [c("hero", .5, pose="idle", expr="sleepy", scale=1.8)]),
 L(N, "Outside, a second sun streaks across the *sky*.", SKYD, [], fx=[forest(), meteor(820, 760, 1.6)], sfx=[{"type": "whoosh"}]),
 L(N, "Brighter than the real one. Way *brighter*.", SKYD, [c("hero", .5, pose="point", expr="shocked", scale=1.0, depth=.3)], fx=GLOW),
 L(N, "It flashes over the forest up north. Then, *silence*.", SKYD, [], fx=[forest(), flash(700, 700, .4)]),
 L("bit", "Jay. Three. Two. *One*.", RD, [c("bit", .5, expr="shocked", scale=1.7)], ui={"type": "counter", "from": 3, "to": 1, "label": "SOUND ARRIVING IN"}),
 L(N, "*BOOM*. Every window in town *rattles*.", SD, town("scared", "panic"), camera=SHAKE, sfx=[{"type": "boom"}, {"type": "hit", "at": .3}]),
 L(N, "Car alarms. Dogs. Milo's cereal on the *ceiling*.", RD, [c("kid", .5, pose="panic", expr="shocked", scale=1.8)], sfx=[{"type": "alarm"}]),
 L(N, "The town chat goes *crazy*.", ph([{"from": "them", "name": "Dave", "text": "WAS THAT A BOMB"}, {"from": "them", "name": "Kim", "text": "my dog is under the bed and so am I"}]), [], sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Seismic sensors went off. Forty miles *north*. In the empty forest.", SD, [c("bit", .5, expr="think", scale=1.7)], ui=card("SOURCE", "40 MILES NORTH", "#FF4A3D")),
 L("kid", "A meteorite! It's *mine*. I'm finding it!", SD, [c("kid", .5, pose="cheer", expr="grin", scale=1.9)], camera=CU),
 L(N, "Grandpa Ezra stares north. Coffee *frozen* halfway.", SD, [c("scientist", .5, pose="idle", expr="shocked", scale=1.7)]),
 L("scientist", "Morning. Siberia. A flash, a boom. That's *1908*.", SD, [c("scientist", .5, pose="point", expr="shocked", scale=1.9)], camera=CU, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. A blast in the sky. Just like *1908*.", SKYD, [], fx=[forest(), flash(700, 700, .3)]),
 L("scientist", "June thirtieth, 1908. Tunguska, *Siberia*.", news("JUNE 30, 1908: TUNGUSKA"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "Around seven in the morning. A fireball over the *forest*.", SKYD, [], fx=[forest(), meteor(820, 760, 1.4)], sfx=[{"type": "whoosh"}]),
 L("scientist", "A man sixty-five kilometers away felt the *heat*.", SD, [c("scientist", .5, pose="idle", expr="neutral", scale=1.8)], ui=card("65 KM AWAY", "FELT THE HEAT", "#FF8A3D")),
 L("scientist", "And the blast threw him off his *porch*.", SD, [c("scientist", .5, pose="panic", expr="shocked", scale=1.8)], camera=SHAKE),
 L("friend", "From sixty-five *kilometers*?", SD, [c("friend", .5, pose="shrug", expr="shocked", scale=1.8)], camera=CU),
 L("scientist", "Then the forest. Eighty million trees. *Flattened*.", WILD, [], fx=[FALLEN], ui={"type": "counter", "from": 0, "to": 80000000, "label": "TREES KNOCKED DOWN"}),
 L("bit", "Two thousand one hundred fifty square kilometers. Bigger than most *cities*.", WILD, [c("bit", .5, expr="shocked", scale=1.4)], fx=[FALLEN]),
 L("hero", "What was *it*?", SD, [c("hero", .5, pose="shrug", expr="scared", scale=1.9)], camera=CU),
 L("scientist", "That's the thing. For years, nobody *knew*.", SD, [c("scientist", .5, pose="shrug", expr="sad", scale=1.8)]),
 L(N, "Then the mayor arrives. In a *hard hat*.", SD, [c("boss", .5, pose="point", expr="angry", scale=1.8)], sfx=[{"type": "ding"}]),
 L("boss", "Nobody goes north. *Nobody*. Not until it's safe.", SD, [c("boss", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L(N, "Milo hides his shovel behind his *back*.", SD, [c("kid", .5, pose="idle", expr="smug", scale=1.8)]),
 L(N, "Then the sun sets. And the sky doesn't go *dark*.", SKYK, [], fx=GLOW, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. The sun set. But night never *came*.", SKYK, [], fx=GLOW),
 L(N, "Eleven p.m. The sky glows like *dawn*.", SN, [c("hero", .5, pose="idle", expr="shocked", scale=1.4)], fx=GLOW),
 L(N, "Midnight. Still *bright*.", SN, [], fx=GLOW, sfx=[{"type": "tick"}]),
 L("kid", "Grandpa, is it *morning*?", SN, [c("kid", .5, pose="idle", expr="sleepy", scale=1.8)], fx=GLOW),
 L("scientist", "It happened in 1908 too. The nights went *bright*.", SN, [c("scientist", .5, pose="point", expr="grin", scale=1.8)], fx=GLOW),
 L("scientist", "In Sweden and Scotland, people took photos at midnight. Without a *flash*.", news("1908: MIDNIGHT PHOTOS, NO FLASH"), [c("bit", .8, expr="happy", scale=.9)]),
 L("bit", "Dust from the blast, way up high. It catches sunlight from below the *horizon*.", SN, [c("bit", .5, expr="think", scale=1.7)], fx=GLOW),
 L(N, "So the town does the only logical *thing*.", SN, town("happy"), fx=GLOW),
 L(N, "A midnight *picnic*.", SN, town("grin", "cheer"), fx=GLOW, sfx=[{"type": "ding"}]),
 L(N, "Nia reads a book. Outside. At *one a.m.*", SN, [c("friend", .5, pose="sit", expr="happy", scale=1.7)], fx=GLOW),
 L("boss", "I declare tonight the festival of *no night*!", SN, [c("boss", .5, pose="cheer", expr="grin", scale=1.9)], fx=GLOW, camera=CU),
 L(N, "Everyone cheers. *Almost* everyone.", SN, town("happy", "cheer"), fx=GLOW),
 L(N, "Because Milo's sleeping bag is *empty*.", SN, [], fx=GLOW, camera=PUSH),
 L(N, "Next to it: a note. Gone north. *Meteorite*.", SN, [], fx=GLOW, ui=card("MILO'S NOTE", "GONE NORTH. METEORITE.", "#FF4A3D"), sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. Milo went north. *Alone*.", SN, [], fx=GLOW),
 L("hero", "Bit. Track him. *Now*.", SN, [c("hero", .3, pose="point", expr="angry", scale=1.4), c("bit", .74, expr="angry", scale=.9)], fx=GLOW),
 L(N, "Jay, Nia and Bit grab bikes. And *ride*.", SD, [c("hero", .3, pose="run", expr="angry", scale=1.2), c("friend", .6, pose="run", expr="angry", scale=1.2)], fx=[{"type": "speedLines"}]),
 L(N, "The forest starts *normal*. Green. Tall.", WILD, [], fx=[forest()]),
 L("scientist", "In 1908, nobody went to look. Not for *nineteen years*.", news("1927: FIRST EXPEDITION"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "A scientist named Leonid Kulik finally got there. In *1927*.", WILD, [c("scientist", .5, pose="point", expr="neutral", scale=1.6)], fx=[forest()]),
 L("friend", "Nineteen years? We've got nineteen *minutes*.", WILD, [c("friend", .5, pose="run", expr="scared", scale=1.6)], fx=[forest()]),
 L(N, "Ten miles in, the trees start to *lean*.", WILDK, [], fx=[forest(burnt=True)]),
 L(N, "Twenty miles in, they're *down*.", WILDK, [], fx=[forest(fallen=True, center=1400, burnt=True)], sfx=[{"type": "hit"}]),
 L(N, "Thousands of them. Lying flat like *matches*.", WILDK, [], fx=[FALLEN], camera=PUSH),
 L("hero", "Milo! *MILO*!", WILDK, [c("hero", .5, pose="panic", expr="scared", scale=1.9)], fx=[FALLEN], camera=CU),
 L("bit", "Signal's close. Fifty meters. *Thirty*.", WILDK, [c("bit", .5, expr="shocked", scale=1.6)], ui={"type": "counter", "from": 50, "to": 30, "suffix": " M", "label": "MILO'S SIGNAL"}),
 L(N, "Then they hear it. Digging. And a small voice, *singing*.", WILDK, [c("kid", .5, pose="sit", expr="happy", scale=1.4)], fx=[FALLEN], sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. Milo is safe. Digging. In a *fallen* forest.", WILDK, [c("kid", .5, pose="sit", expr="happy", scale=1.5)], fx=[FALLEN]),
 L("hero", "Milo! You can't just *leave*!", WILDK, [c("hero", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L("kid", "I left a *note*.", WILDK, [c("kid", .5, pose="shrug", expr="smug", scale=1.9)], camera=CU),
 L(N, "Nia calls Grandpa. On *speaker*.", ph([{"from": "me", "text": "Found him. He's fine. Covered in dirt."}, {"from": "them", "name": "Grandpa Ezra", "text": "Stay there. Look at the trees."}]), [], sfx=[{"type": "ding"}]),
 L("bit", "Grandpa's right. Look how they *fell*.", WILDK, [c("bit", .5, expr="think", scale=1.4)], fx=[FALLEN]),
 L(N, "Every tree points *away*. Like a giant flower.", WILDK, [], fx=[FALLEN], camera=PUSH),
 L("scientist", "Kulik saw the same. All the trees pointing *out*. From one center.", WILDK, [c("scientist", .5, pose="point", expr="grin", scale=1.4, depth=.3)], fx=[FALLEN]),
 L(N, "They walk to the middle. And *stop*.", WILDK, [c("hero", .3, pose="walk", expr="neutral", scale=1.2), c("friend", .6, pose="walk", expr="neutral", scale=1.2)], fx=[FALLEN]),
 L(N, "Here, the trees are still *standing*.", WILDK, [], fx=[forest(fallen=True, center=540, poles=400)]),
 L(N, "No branches. No leaves. Just *poles*.", WILDK, [], fx=[forest(fallen=True, center=540, poles=400)], camera=PUSH),
 L("scientist", "In 1908, too. Trees like *telegraph poles*.", news("1927: TREES STILL STANDING AT THE CENTER"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("friend", "How does the middle *survive*?", WILDK, [c("friend", .5, pose="shrug", expr="neutral", scale=1.8)], camera=CU),
 L("bit", "Because the blast came from straight *above*.", WILDK, [c("bit", .5, expr="shocked", scale=1.6)], camera=PUSH),
 L(N, "Milo looks down at his hole. Then *up*.", WILDK, [c("kid", .5, pose="idle", expr="shocked", scale=1.8)], sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. The blast came from *above*.", WILDK, [], fx=[forest(fallen=True, center=540, poles=400)]),
 L("bit", "It never hit the ground. It *exploded* in the air.", SKYK, [], fx=[flash(540, 500, .2)], sfx=[{"type": "boom", "at": .2}]),
 L("bit", "A space rock. Maybe as big as a *building*.", SKYK, [c("bit", .5, expr="think", scale=1.6)], fx=[meteor(600, 500, 1.4)]),
 L("bit", "Air squeezes it. Heats it. Until it bursts. Miles *up*.", SKYR, [], fx=[flash(540, 600, .6)], camera=SHAKE),
 L("scientist", "That's why Kulik found a swamp. And no *crater*.", news("1927: NO CRATER"), [c("bit", .8, expr="sad", scale=.9)]),
 L("scientist", "He searched for years. He never found a *meteorite*.", WILDK, [c("scientist", .5, pose="shrug", expr="sad", scale=1.6)]),
 L(N, "Milo drops his *shovel*.", WILDK, [c("kid", .5, pose="idle", expr="sad", scale=1.9)], camera=CU, sfx=[{"type": "hit"}]),
 L("kid", "So there's no meteorite. *Anywhere*?", WILDK, [c("kid", .5, pose="sit", expr="sad", scale=1.8)]),
 L("hero", "Hey. You found the center of an *explosion*. Nobody else did.", WILDK, [c("hero", .35, pose="sit", expr="happy", scale=1.3), c("kid", .65, pose="sit", expr="sad", scale=1.1, facing=-1)]),
 L("kid", "That's not something you can put on a *shelf*.", WILDK, [c("kid", .5, pose="sit", expr="sad", scale=1.8)], camera=CU),
 L(N, "Bit scans the hole Milo dug. Just in *case*.", WILDK, [c("bit", .5, expr="think", scale=1.4)], fx=[{"type": "glow", "x": 540, "y": 1300, "r": 140}]),
 L("bit", "Wait. Magnetic signal. *Tiny*. Very tiny.", WILDK, [c("bit", .5, expr="shocked", scale=1.7)], ui=card("SCAN", "SOMETHING MAGNETIC", "#FFD400")),
 L(N, "Something in the dirt *glitters*.", WILDK, [], fx=[{"type": "glow", "x": 540, "y": 1300, "r": 160}], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. Something in the dirt *glitters*.", WILDK, [], fx=[{"type": "glow", "x": 540, "y": 1300, "r": 160}]),
 L(N, "Bit zooms in. Tiny shiny *beads*. Smaller than sand.", WILDK, [c("bit", .5, expr="happy", scale=1.7)], camera=CU),
 L("bit", "Melted rock. From space. It *rained* down as dust.", SKYK, [], fx=[{"type": "snow"}]),
 L("scientist", "Researchers found tiny beads like that at Tunguska *too*.", news("TUNGUSKA: TINY BEADS IN THE SOIL"), [c("bit", .8, expr="happy", scale=.9)]),
 L("kid", "So it *is* a meteorite. Just... *crumbs*.", WILDK, [c("kid", .5, pose="cheer", expr="grin", scale=1.9)], camera=CU, sfx=[{"type": "powerup"}]),
 L(N, "Milo fills a jar. With extremely serious *care*.", WILDK, [c("kid", .5, pose="sit", expr="happy", scale=1.7)]),
 L(N, "The ride home. The sky glowing *pink*.", SKYK, [c("hero", .3, pose="run", expr="happy", scale=1.0, depth=.3), c("friend", .6, pose="run", expr="happy", scale=1.0, depth=.3)], fx=GLOW),
 L("friend", "Jay. What if it had exploded over the *town*?", SKYK, [c("friend", .5, pose="idle", expr="scared", scale=1.8)], camera=CU),
 L(N, "Nobody answers for a *while*.", SKYK, [c("hero", .5, pose="idle", expr="sad", scale=1.6)]),
 L("hero", "Can't anyone *stop* these things?", SN, [c("hero", .5, pose="shrug", expr="angry", scale=1.9)], fx=GLOW, camera=CU),
 L(N, "Back in town, the mayor is waiting. Very *angry*.", SD, [c("boss", .5, pose="point", expr="angry", scale=1.9)]),
 L("boss", "Nobody goes north, I *said*!", SD, [c("boss", .5, pose="panic", expr="angry", scale=1.9)], camera=SHAKE),
 L(N, "Then his phone rings. A number from *NASA*.", lock("06:12", ("UNKNOWN", "NASA Planetary Defense is calling")), [], sfx=[{"type": "buzz"}] + CLIFF),
 end("Follow so you don't miss the finale."),
]

p8 = [
 recap("Final part. The mayor's phone rings. It's *NASA*.", lock("06:12", ("UNKNOWN", "NASA Planetary Defense is calling")), []),
 L(N, "They want the dust. And Milo's *map*.", SD, [c("boss", .5, pose="phone", expr="shocked", scale=1.8)]),
 L("boss", "Milo... *drew* a map?", SD, [c("boss", .5, pose="shrug", expr="shocked", scale=1.9)], camera=CU),
 L("kid", "Of the center. With the *poles*.", SD, [c("kid", .5, pose="point", expr="smug", scale=1.9)], ui=card("MILO'S MAP", "GROUND ZERO, MARKED X", "#2FBF71")),
 L(N, "And Jay finally asks his *question*.", SD, [c("hero", .5, pose="phone", expr="neutral", scale=1.8)]),
 L("hero", "Can you stop a space rock *before* it hits?", SD, [c("hero", .5, pose="phone", expr="neutral", scale=1.9)], camera=CU),
 L("bit", "Real answer. In 2022, NASA crashed a spacecraft into an *asteroid*. On purpose.", SPACE, [], fx=[meteor(700, 600, 1.6)], sfx=[{"type": "whoosh"}]),
 L("bit", "The mission was called DART. And it *worked*.", news("2022: NASA'S DART HITS ASTEROID"), [c("bit", .8, expr="happy", scale=.9)], sfx=[{"type": "powerup"}]),
 L("bit", "The asteroid's orbit got shorter. By thirty-two *minutes*.", SPACE, [c("bit", .5, expr="smug", scale=1.6)], ui={"type": "counter", "from": 0, "to": 32, "suffix": " MIN", "label": "ORBIT CHANGED BY"}),
 L("friend", "So we can *nudge* them now?", SD, [c("friend", .5, pose="cheer", expr="grin", scale=1.8)]),
 L("bit", "We can *start* to. And it starts with people who *look*.", SD, [c("bit", .5, expr="happy", scale=1.7)]),
 L("scientist", "June thirtieth is Asteroid Day now. Because of *Tunguska*.", SD, [c("scientist", .5, pose="point", expr="happy", scale=1.8)], ui=card("JUNE 30", "INTERNATIONAL ASTEROID DAY", "#2F7BFF")),
 L(N, "Milo's jar goes on the town hall *shelf*. Labeled.", RD, [c("kid", .5, pose="cheer", expr="grin", scale=1.8)], ui=card("SPACE CRUMBS", "FOUND BY MILO", "#FFD400")),
 L("bit", "My new rule. If the sky makes a second sun, *duck*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "SECOND SUN? DUCK.")),
 end("Follow for a new What if every day."),
]

parts = [("Second Sun", p1), ("Tunguska", p2), ("Night Never Came", p3), ("Gone North", p4),
         ("The Center", p5), ("No Crater", p6), ("Space Crumbs", p7), ("Planetary Defense", p8)]

series = {
 "title": "What If the Sky Exploded Over Your Town?",
 "rubric": "what-if: disaster (real history)", "mood": "mystery", "seed": 8600, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If the Sky Exploded Over Your Town?", "What If 80 Million Trees Fell at Once?", "What If Night Never Came?",
         "What If You Followed the Blast?", "What If the Trees Pointed to a Secret?", "What If There Was No Crater?",
         "What If It Rained Space Dust?", "What If We Could Stop an Asteroid?"]
blurbs = [
 "A second sun over the forest, then a boom that rattles every window. On June 30, 1908, this happened at Tunguska, Siberia.",
 "Tunguska, 1908: a man 65 km away felt the heat and was thrown off his porch, and 80 million trees were knocked flat.",
 "After Tunguska, the nights over Europe went bright: people in Sweden and Scotland took photos at midnight without a flash.",
 "Milo went north to find the meteorite. In 1908 nobody went to look for 19 years, until Leonid Kulik arrived in 1927.",
 "Every fallen tree points away from one spot, and at the center the trees still stand, stripped like telegraph poles.",
 "No crater, no meteorite: the space rock exploded in the air. Kulik searched for years and never found a piece.",
 "Tiny melted beads in the dirt: space dust. Then the mayor's phone rings. It's NASA.",
 "Can we stop an asteroid? In 2022, NASA's DART changed an asteroid's orbit by 32 minutes. June 30 is now Asteroid Day.",
]
tags = ["what if", "tunguska event", "1908", "asteroid", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} ☄️ Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #tunguska #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If the Sky Exploded Over Your Town? (Full Story)",
    "description": "On June 30, 1908, a space rock exploded over Tunguska, Siberia: 80 million trees flattened, bright nights over Europe, and no crater. What if it happened near your town today?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #tunguska #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*SKY* EXPLODED?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "wasteland", "time": "dusk"},
 "fx": [{"type": "forest", "fallen": True, "center": 300, "poles": 80, "y": 1400}, {"type": "glow", "x": 300, "y": 1000, "r": 380}],
 "cast": [{"id": "kid", "x": 0.93, "pose": "cheer", "expr": "grin", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "point", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 12]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
