"""Writes series.json + metadata.json + full/thumb.json for "What if a burning ship exploded in your harbor?" (8 parts).
Real basis: the Halifax Explosion, 6 December 1917: SS Imo collided with the munitions ship SS Mont-Blanc ~8:45 am;
benzol on deck caught fire; no red warning flag (wartime); she burned nearly 20 minutes while people watched; 9:04:35 am
blast ~2.9 kt, the largest man-made explosion before the atomic bomb; ~2,000 dead, ~9,000 injured; anchor shaft thrown
more than 3 km; a tsunami washed the shores; many eye injuries from window glass (about 1 in 50 survivors); dispatcher
Vince Coleman telegraphed a warning to stop an incoming train and was killed; blizzard; Boston's relief train;
Halifax sent Boston a Christmas tree in 1918, every year since 1971. The town and its ships are fiction.
Run: python3 episodes/2026-12-16-what-if-harbor-blast/build_series.py"""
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
HD = {"type": "harbor", "time": "day"}; HK = {"type": "harbor", "time": "dusk"}; HR = {"type": "harbor", "time": "red"}
def ship(fire=False, x=560, s=.85, **kw): return {"type": "ship", "x": x, "y": 1150, "scale": s, "fire": fire, "label": "STARBURST", "back": True, **kw}
def ferry(x=300, s=.6): return {"type": "ship", "x": x, "y": 1170, "scale": s, "color": "#F4F4F4", "label": "FERRY", "facing": -1, "back": True}
def blast(x=560, y=1000, at=.6): return [{"type": "impact", "x": x, "y": y, "at": at}, {"type": "glow", "x": x, "y": y, "r": 520}]
def wave(level=1500, **kw): return {"type": "flood", "level": level, "color": "#3E7FB0", **kw}
SNOW = [{"type": "snow"}]
def mayor(expr="neutral", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)

p1 = [
 L(N, "What if a burning ship *exploded* in your harbor?", HR, [], fx=[ship(True), *blast(560, 1000, .9)], camera=SHAKE, sfx=[{"type": "riser"}, {"type": "boom", "at": .9}]),
 L(N, "December. Eight forty-five a.m. The harbor is *busy*.", HD, [], fx=[ship(), ferry(260)]),
 L(N, "A cargo ship, the Starburst. Full of New Year's *fireworks*.", HD, [], fx=[ship(x=540, s=1.0)], ui=card("STARBURST", "CARGO: FIREWORKS", "#FF8A3D")),
 L(N, "The morning ferry turns. Too *late*.", HD, [], fx=[ship(x=620), ferry(420, .65)], camera=SHAKE, sfx=[{"type": "hit"}]),
 L(N, "A scrape. A spark. Then *smoke*.", HD, [], fx=[ship(True, x=600)], sfx=[{"type": "whoosh"}]),
 L(N, "The crew jumps into lifeboats. And rows *away*. Fast.", HD, [c("bit", .82, expr="shocked", scale=.8)], fx=[ship(True, x=500)]),
 L(N, "And the whole town does what people *do*.", SD, town("shocked")),
 L(N, "They go to their windows. To *watch*.", RD, [c("kid", .5, pose="point", expr="grin", scale=1.7)]),
 L("kid", "Grandpa! A ship's on *fire*! Come look!", RD, [c("kid", .5, pose="cheer", expr="grin", scale=1.9)], camera=CU),
 L("bit", "Milo. Step *away* from the window. Now.", RD, [c("bit", .5, expr="angry", scale=1.7)]),
 L(N, "Grandpa Ezra stands up so fast his coffee *spills*.", RD, [c("scientist", .5, pose="panic", expr="scared", scale=1.7)]),
 L("scientist", "A burning ship. A crowd at the windows. That's *Halifax*. 1917.", RD, [c("scientist", .5, pose="point", expr="scared", scale=1.9)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. A burning ship. Just like *Halifax*.", HD, [], fx=[ship(True)]),
 L("scientist", "December sixth, 1917. Halifax, Canada. A wartime *port*.", news("DECEMBER 6, 1917: HALIFAX"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "A ship called the Mont-Blanc. Packed with *explosives*.", HD, [], fx=[ship(x=540, s=1.0, label="MONT-BLANC")], ui=card("MONT-BLANC CARGO", "EXPLOSIVES FOR THE WAR", "#FF4A3D")),
 L("bit", "Records say about twenty-three hundred tons of picric acid. Plus *TNT*.", HD, [c("bit", .82, expr="shocked", scale=.8)], fx=[ship(x=480, label="MONT-BLANC")], ui={"type": "counter", "from": 0, "to": 2300, "suffix": " T", "label": "PICRIC ACID"}),
 L("scientist", "Around eight forty-five, another ship, the Imo, *hit* her.", HD, [], fx=[ship(x=620, label="MONT-BLANC"), ferry(420, .65)], camera=SHAKE, sfx=[{"type": "hit"}]),
 L("scientist", "Fuel barrels on deck broke. The vapor *caught fire*.", HD, [], fx=[ship(True, x=560, label="MONT-BLANC")]),
 L("bit", "And she flew no red warning flag. In wartime, that could draw *submarines*.", HD, [c("bit", .82, expr="angry", scale=.8)], fx=[ship(True, x=480, label="MONT-BLANC")]),
 L("hero", "So nobody knew what was *inside*.", RD, [c("hero", .5, pose="facepalm", expr="scared", scale=1.9)], camera=CU),
 L("scientist", "The crew knew. They rowed away. Shouting. Nobody *understood* them.", RD, [c("scientist", .5, pose="shrug", expr="sad", scale=1.7)]),
 L("scientist", "She burned for nearly twenty minutes. And people *watched*.", HK, [], fx=[ship(True, x=560, label="MONT-BLANC")], ui={"type": "counter", "from": 0, "to": 20, "suffix": " MIN", "label": "BURNING"}),
 L("bit", "Our ship's been burning for *twelve*.", RD, [c("bit", .5, expr="scared", scale=1.7)], ui={"type": "counter", "from": 0, "to": 12, "suffix": " MIN", "label": "STARBURST BURNING"}, camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. Twelve minutes of *fire*.", HD, [], fx=[ship(True)]),
 L(N, "Bit sends an alert to every phone in *town*.", lock("08:59", ("TOWN ALERT", "GET AWAY FROM WINDOWS. NOW."), ("TOWN ALERT", "LIE ON THE FLOOR. COVER YOUR FACE.")), [], sfx=[{"type": "alarm"}]),
 L("friend", "Windows? Why *windows*?", SD, [c("friend", .5, pose="shrug", expr="shocked", scale=1.8)], camera=CU),
 L("bit", "Because in Halifax, the glass did *terrible* damage. Later. I'll explain.", SD, [c("bit", .5, expr="angry", scale=1.6)]),
 L(N, "But Nia has a bigger *problem*. Her job at the train *station*.", SD, [c("friend", .5, pose="phone", expr="scared", scale=1.7)]),
 L("friend", "The nine-ten train. Two hundred people. Coming *right past* the harbor.", SD, [c("friend", .5, pose="point", expr="scared", scale=1.9)], camera=CU),
 L("scientist", "In 1917, a train dispatcher had the same *problem*. Vince Coleman.", news("1917: A DISPATCHER STAYS"), [c("bit", .8, expr="sad", scale=.9)]),
 L("scientist", "He could have run. He stayed at his telegraph *key*.", RD, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)]),
 L("scientist", "He tapped out a warning. To stop the incoming passenger *train*.", RD, [c("scientist", .5, pose="point", expr="sad", scale=1.7)], ui=card("THE WARNING", "STOP THE TRAIN", "#FF4A3D")),
 L("scientist", "The train stayed far enough away. Coleman was *killed*.", RD, [c("scientist", .5, pose="idle", expr="sad", scale=1.8)], camera=CU),
 L(N, "Nia grabs the station radio. Her hand is *shaking*.", SD, [c("friend", .5, pose="phone", expr="angry", scale=1.8)]),
 L("friend", "Nine-ten, this is the station. *STOP THE TRAIN*.", SD, [c("friend", .5, pose="phone", expr="angry", scale=1.9)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. *Stop the train*.", SD, [c("friend", .5, pose="phone", expr="angry", scale=1.8)]),
 L(N, "The train brakes. Two miles out. *Screeching*.", SD, [], fx=[{"type": "speedLines"}], sfx=[{"type": "hit"}]),
 L(N, "Nine-oh-four. Everyone's on the *floor*.", RD, [c("kid", .5, pose="sit", expr="scared", scale=1.5)], sfx=[{"type": "tick"}]),
 L(N, "*Flash*.", HR, [], fx=[ship(True), *blast(560, 1000, .2)], camera=SHAKE, sfx=[{"type": "boom"}]),
 L(N, "The Starburst goes up. Every rocket. All at *once*.", SKYR, [], fx=[*blast(540, 700, .1), {"type": "aurora", "colors": ["#FF4A3D", "#FFD400", "#2F7BFF"]}], sfx=[{"type": "boom"}]),
 L("scientist", "In Halifax, nine-oh-four. The Mont-Blanc *exploded*.", news("9:04 AM: THE MONT-BLANC EXPLODES"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("bit", "About two point nine kilotons. The largest man-made blast before the *atomic bomb*.", SKYR, [c("bit", .5, expr="shocked", scale=1.5)], ui={"type": "counter", "from": 0, "to": 2900, "suffix": " T", "label": "TNT EQUIVALENT"}),
 L("scientist", "Her anchor shaft, about half a ton, landed more than three kilometers *away*.", SD, [c("scientist", .5, pose="point", expr="shocked", scale=1.7)], fx=[{"type": "throwObj", "from": [100, 900], "to": [980, 1300], "at": .3, "dur": 1.2}]),
 L(N, "Here, it's fireworks, not TNT. But every window near the harbor *bursts*.", RD, [], camera=SHAKE, sfx=[{"type": "hit"}]),
 L(N, "Glass on Milo's *bed*. Where he was *standing* a minute ago.", RD, [c("kid", .5, pose="sit", expr="shocked", scale=1.6)]),
 L("bit", "Jay. Look at the *harbor*. The water's *pulling back*.", HD, [c("bit", .8, expr="scared", scale=.8)], fx=[wave(1250)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. The water's *pulling back*.", HD, [c("bit", .8, expr="scared", scale=.8)]),
 L("scientist", "In 1917, the blast pushed a *tsunami* onto the shores.", news("1917: A WAVE HITS THE SHORE"), [c("bit", .8, expr="scared", scale=.9)]),
 L(N, "Here, a smaller wave. It slams the pier. Then the *parking lot*.", SD, [], fx=[wave(1450, wave=True)], camera=SHAKE, sfx=[{"type": "whoosh"}]),
 L(N, "Cars float. A food truck *spins*.", SD, [], fx=[wave(1500)]),
 L(N, "But the streets up the hill? Everyone's *okay*. A few cuts.", SD, town("sad")),
 L("hero", "Bit. Now tell us. Why the *windows*?", SD, [c("hero", .5, pose="shrug", expr="neutral", scale=1.8)]),
 L("bit", "In Halifax, thousands stood at windows. Watching the fire. When the blast hit, the glass *flew*.", SD, [c("bit", .5, expr="sad", scale=1.6)]),
 L("scientist", "So many eye injuries. About one in fifty survivors. Badly hurt *eyes*.", RD, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)], ui={"type": "counter", "from": 0, "to": 50, "prefix": "1 IN ", "label": "SURVIVORS: SERIOUS EYE DAMAGE"}),
 L("bit", "The largest mass blinding in Canada's *history*.", RD, [c("bit", .5, expr="sad", scale=1.6)], ui=card("1917", "LARGEST MASS BLINDING IN CANADA", "#FF4A3D")),
 L(N, "Milo looks at the glass on his bed. Then at Bit. For a long *time*.", RD, [c("kid", .5, pose="idle", expr="sad", scale=1.7)]),
 L("kid", "Thanks, *Bit*.", RD, [c("kid", .5, pose="idle", expr="sad", scale=1.9)], camera=CU),
 L(N, "That night, the power's out. And it starts to *snow*.", SN, [], fx=SNOW, camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. No power. And *snow*.", SN, [], fx=SNOW),
 L(N, "Broken windows. Freezing *wind*. A whole street with no *glass*.", SN, town("sad"), fx=SNOW),
 L("scientist", "Halifax had the same *luck*. The day after, a blizzard.", news("DEC 7, 1917: BLIZZARD"), [c("bit", .8, expr="sad", scale=.9)]),
 L("bit", "About two thousand people died. Around nine thousand were *injured*.", SN, [c("bit", .5, expr="sad", scale=1.5)], fx=SNOW, ui={"type": "counter", "from": 0, "to": 9000, "label": "INJURED, HALIFAX 1917"}),
 L("hero", "Did anyone come to *help*?", SN, [c("hero", .5, pose="shrug", expr="sad", scale=1.8)], fx=SNOW),
 L("scientist", "Boston did. The governor sent a train. Doctors. Nurses. *Supplies*.", SN, [c("scientist", .5, pose="point", expr="happy", scale=1.7)], fx=SNOW, ui=card("BOSTON", "RELIEF TRAIN", "#2FBF71")),
 L("scientist", "Seven hundred miles. Through the *blizzard*. And it got there.", SN, [], fx=[*SNOW, {"type": "speedLines"}]),
 L(N, "Here, Mayor Doyle calls the city down the coast. Port *Wells*.", SN, [mayor("neutral", "phone")], fx=SNOW),
 L("boss", "We need glass. Plywood. Blankets. And *anyone* who can fix a window.", SN, [mayor("angry", "phone")], fx=SNOW, camera=CU),
 L(N, "By midnight, the roads are *closed*. Snow up to the knees.", SN, [], fx=SNOW),
 L(N, "Then, through the snow. Headlights. A *lot* of them.", SN, [], fx=[*SNOW, {"type": "glow", "x": 540, "y": 1200, "r": 300}], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. Headlights in the *snow*.", SN, [], fx=[*SNOW, {"type": "glow", "x": 540, "y": 1200, "r": 300}]),
 L(N, "Snowplows. Then trucks. From Port Wells. Full of *plywood*.", SN, town("happy"), fx=SNOW, sfx=[{"type": "powerup"}]),
 L(N, "Strangers board up windows. All *night*. Nobody asks for money.", SN, [c("hero", .5, pose="cheer", expr="happy", scale=1.6)], fx=SNOW),
 L(N, "In the morning, the question *everyone* asks: whose fault was it?", SD, town("angry")),
 L("boss", "The ferry hit the ship! The ferry *pays*!", SD, [mayor("angry", "point")], camera=CU),
 L("scientist", "Careful. In 1917, they asked the same *question*.", SD, [c("scientist", .5, pose="point", expr="neutral", scale=1.7)]),
 L("scientist", "The first inquiry blamed the Mont-*Blanc*.", news("1917 INQUIRY: MONT-BLANC TO BLAME"), [c("bit", .8, expr="think", scale=.9)]),
 L("bit", "Then an appeal said: *both* ships were to blame.", SD, [c("bit", .5, expr="think", scale=1.6)], ui=card("APPEAL", "BOTH SHIPS TO BLAME", "#FF8A3D")),
 L("bit", "And here? The ferry turned late. The Starburst had no warning sign for *fireworks*.", SD, [c("bit", .5, expr="angry", scale=1.6)]),
 L("friend", "So the new rule writes itself. Dangerous cargo flies a *flag*. Always.", SD, [c("friend", .5, pose="point", expr="angry", scale=1.8)], ui=card("NEW HARBOR RULE", "DANGER FLAG. ALWAYS.")),
 L(N, "The mayor signs it. Then he gets an idea. A very *December* idea.", RD, [mayor("grin", "point")], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. The mayor has a *December* idea.", RD, [mayor("grin", "point")]),
 L("scientist", "He got it from Halifax. Because of what they did *next*.", RD, [c("scientist", .5, pose="point", expr="happy", scale=1.7)]),
 L("scientist", "In 1918, Halifax sent Boston a *Christmas tree*. To say thank you.", news("1918: A TREE FOR BOSTON"), [c("bit", .8, expr="happy", scale=.9)]),
 L("bit", "Since 1971, Nova Scotia sends one *every* year. It's lit on Boston Common.", SKYD, [c("bit", .8, expr="happy", scale=.9)], ui=card("TREE FOR BOSTON", "EVERY YEAR SINCE 1971", "#2FBF71")),
 L("friend", "A hundred years. Still saying *thank you*.", SD, [c("friend", .5, pose="idle", expr="happy", scale=1.8)], camera=CU),
 L(N, "So the whole town walks into the woods. And picks the *tallest* one.", SD, town("happy", "walk"), fx=SNOW),
 L(N, "It goes down the coast. On a truck. To *Port Wells*.", SD, [], fx=[{"type": "speedLines"}], sfx=[{"type": "whoosh"}]),
 L(N, "A card on it. Signed by every window they *fixed*.", SD, [], ui=card("THANK YOU, PORT WELLS", "FROM EVERY WINDOW YOU FIXED", "#FFD400")),
 L(N, "And the 9:10 train? It runs again. Nia waves it *through*.", SD, [c("friend", .5, pose="wave", expr="happy", scale=1.8)], sfx=[{"type": "powerup"}]),
 L("kid", "Next year, can we send a tree *and* fireworks?", SD, [c("kid", .5, pose="cheer", expr="grin", scale=1.9)], camera=CU),
 L(N, "The whole town, at once: *NO*.", SD, town("angry", "point"), camera=SHAKE),
 L("bit", "My new rule. If something's burning in the harbor, don't watch from the *window*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "FIRE? AWAY FROM WINDOWS.")),
 end("Follow for a new What if every day."),
]

parts = [("Fire in the Harbor", p1), ("Halifax", p2), ("The Dispatcher", p3), ("9:04", p4),
         ("The Windows", p5), ("Blizzard", p6), ("Both Ships", p7), ("The Tree", p8)]

series = {
 "title": "What If a Burning Ship Exploded in Your Harbor?",
 "rubric": "what-if: disaster (real history)", "mood": "tension", "seed": 9000, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If a Burning Ship Exploded Near You?", "What If a Ship Hid Its Deadly Cargo?", "What If One Man Stopped a Train?",
         "What If the Biggest Pre-Nuclear Blast Hit?", "What If Your Window Was the Danger?", "What If a Blizzard Came Next?",
         "What If Both Ships Were to Blame?", "What If a Thank-You Lasted 100 Years?"]
blurbs = [
 "A burning cargo ship in the harbor, and the whole town goes to the windows to watch. On December 6, 1917, this was Halifax.",
 "Halifax, 1917: the Mont-Blanc carried about 2,300 tons of picric acid plus TNT, flew no red flag, and burned for nearly 20 minutes.",
 "Train dispatcher Vince Coleman stayed at his telegraph key to stop an incoming train before the Halifax blast. He was killed.",
 "At 9:04 am the Mont-Blanc exploded: about 2.9 kilotons, the largest man-made explosion before the atomic bomb.",
 "In Halifax, people watching from windows were hit by flying glass: about 1 in 50 survivors had serious eye damage.",
 "The day after the Halifax Explosion, a blizzard. Boston sent a relief train with doctors and nurses through the snow.",
 "The first inquiry blamed the Mont-Blanc; an appeal said both ships were to blame. What's the new harbor rule?",
 "In 1918 Halifax sent Boston a Christmas tree to say thank you. Since 1971, Nova Scotia sends one every year.",
]
tags = ["what if", "halifax explosion", "1917", "history", "disaster", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 💥 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #halifaxexplosion #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If a Burning Ship Exploded Near You? (Full Story)",
    "description": "On December 6, 1917, a burning munitions ship exploded in Halifax Harbour: the largest man-made blast before the atomic bomb, a blizzard, and a thank-you Christmas tree that Boston still gets every year. What if it happened in your harbor?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #halifaxexplosion #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*SHIP* EXPLODED?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "harbor", "time": "red"},
 "fx": [{"type": "ship", "x": 340, "y": 1180, "scale": 0.9, "fire": True, "label": "STARBURST"}, {"type": "glow", "x": 340, "y": 1000, "r": 420}],
 "cast": [{"id": "kid", "x": 0.93, "pose": "panic", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "panic", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 13]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
