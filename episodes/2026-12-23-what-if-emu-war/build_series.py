"""Writes series.json + metadata.json + full/thumb.json for "What if your town declared war on birds and lost?" (8 parts).
Real basis: the Emu War, Western Australia, Nov-Dec 1932: about 20,000 emus in the wheat fields around Campion and
Walgoolan; farmers (many ex-soldiers) asked for help; Major G.P.W. Meredith with two soldiers, two Lewis guns and 10,000
rounds; emus scattered into small groups; about 10 rounds per emu; by 8 Nov 2,500 rounds for as few as ~50 birds (some
reports); a truck-mounted gun could not keep up on rough ground; a gun jammed in an ambush on ~1,000 birds; Meredith:
emus "could face machine guns with the invulnerability of tanks"; ridiculed in Parliament; a second round followed and
Meredith estimated nearly 1,000 killed by 10 December. The town, its emu farm and the drones are fiction (no birds hurt).
Run: python3 episodes/2026-12-23-what-if-emu-war/build_series.py"""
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
WILD = {"type": "sky", "time": "day"}; WILDK = {"type": "sky", "time": "dusk"}
def emus(n=9, d=1, sp=9, s=1.0): return {"type": "emus", "count": n, "dir": d, "speed": sp, "scale": s}
def mayor(expr="neutral", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)
DRONES = [{"type": "drone", "x": 260, "y": 380}, {"type": "drone", "x": 800, "y": 300, "scale": .8}, {"type": "drone", "x": 540, "y": 520, "scale": .9}]

p1 = [
 L(N, "What if your town declared war on birds. And *lost*?", SD, [mayor("shocked", "panic", .5, 1.2)], fx=[emus(12, 1, 11)], camera=PUSH, sfx=[{"type": "riser"}]),
 L(N, "Friday night. A storm knocks down the fence at the old emu *farm*.", SN, [], fx=[{"type": "rain"}]),
 L(N, "Saturday morning. Three hundred emus walk into town. For *breakfast*.", SD, [], fx=[emus(10, 1, 5)]),
 L(N, "They eat Mrs. Troy's garden. The school's *pumpkins*. A whole *pizza*.", SD, [c("kid", .2, pose="point", expr="shocked", scale=1.1)], fx=[emus(6, -1, 6)]),
 L("kid", "Grandpa! There's a giant *chicken* in our pool!", RD, [c("kid", .5, pose="panic", expr="grin", scale=1.9)], camera=CU),
 L("bit", "It's an emu. Almost two meters tall. Runs about as fast as a *car* in town.", SD, [c("bit", .25, expr="shocked", scale=1.2)], fx=[emus(4, 1, 14)]),
 L(N, "Mayor Doyle holds an emergency *meeting*.", SD, [mayor("angry", "point")]),
 L("boss", "This is *our* town. Not theirs. We are going to *war*.", SD, [mayor("angry", "point", s=1.9)], camera=CU),
 L(N, "Grandpa Ezra starts *laughing*. And can't stop.", RD, [c("scientist", .5, pose="facepalm", expr="grin", scale=1.7)]),
 L("scientist", "War? On emus? Australia *tried* that. In 1932. The emus *won*.", RD, [c("scientist", .5, pose="point", expr="grin", scale=1.9)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. A war on emus. And the emus *won*.", SD, [], fx=[emus(8, 1, 9)]),
 L("scientist", "Western Australia, 1932. After World War One, many soldiers became *farmers*.", news("1932: WESTERN AUSTRALIA"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "They grew wheat. Lots of *wheat*.", WILD, [], fx=[{"type": "forest", "back": True}]),
 L("bit", "Then about twenty thousand emus arrived. And found an all-you-can-eat *buffet*.", WILD, [c("bit", .8, expr="shocked", scale=.9)], fx=[emus(14, -1, 7)], ui={"type": "counter", "from": 0, "to": 20000, "label": "EMUS, 1932"}),
 L("hero", "Twenty *thousand*?", RD, [c("hero", .5, pose="shrug", expr="shocked", scale=1.9)], camera=CU),
 L("scientist", "They ate the crops. Trampled the fences. Let *rabbits* in.", WILD, [c("scientist", .5, pose="shrug", expr="sad", scale=1.6)], fx=[emus(6, 1, 8)]),
 L("scientist", "So the farmers asked the government for help. They asked for *machine guns*.", news("FARMERS ASK FOR MACHINE GUNS"), [c("bit", .8, expr="shocked", scale=.9)]),
 L(N, "Here, the emus find the *bakery*.", SD, [], fx=[emus(5, -1, 4)], sfx=[{"type": "hit"}]),
 L(N, "Then the *Christmas market*.", SD, town("shocked", "panic"), fx=[emus(9, 1, 10)], camera=SHAKE),
 L("boss", "That's it. I'm calling in the *professionals*.", SD, [mayor("angry", "phone")], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. The mayor calls the *professionals*.", SD, [mayor("angry", "phone")]),
 L("scientist", "In 1932, the government sent the *army*.", news("NOV 1932: THE ARMY ARRIVES"), [c("bit", .8, expr="think", scale=.9)]),
 L("bit", "Major Meredith. Two soldiers. Two machine guns. Ten thousand *rounds*.", WILD, [c("bit", .8, expr="neutral", scale=.9)], ui=card("THE ARMY, 1932", "3 MEN, 2 GUNS, 10,000 ROUNDS", "#FF4A3D")),
 L("hero", "Against twenty thousand *birds*.", RD, [c("hero", .5, pose="facepalm", expr="neutral", scale=1.9)], camera=CU),
 L(N, "Here, a van pulls up. Sky Patrol. *Drone* experts.", SD, [c("owner", .5, pose="point", expr="smug", scale=1.7)], ui=card("SKY PATROL", "PEST BIRD SOLUTIONS", "#2F7BFF")),
 L("owner", "Twelve drones. Loud speakers. Bright lights. Birds *hate* it.", SD, [c("owner", .5, pose="cheer", expr="grin", scale=1.9)], camera=CU),
 L("boss", "We'll herd them right back to the farm. By *lunch*.", SD, [mayor("smug", "point")]),
 L("bit", "Jay. Historically speaking, this is going to be *hilarious*.", SD, [c("bit", .5, expr="smug", scale=1.6)]),
 L(N, "The drones lift off. The emus look *up*.", SD, [], fx=[*DRONES, emus(6, 1, 2)], sfx=[{"type": "whoosh"}]),
 L(N, "And then the emus do something nobody *expected*.", SD, [], fx=[*DRONES, emus(10, -1, 14)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. The emus do something nobody *expected*.", SD, [], fx=[*DRONES, emus(10, -1, 14)]),
 L(N, "They *split up*. Every direction. All at once.", SD, [], fx=[*DRONES, emus(8, 1, 15), emus(8, -1, 15)], sfx=[{"type": "whoosh"}]),
 L("scientist", "That's *exactly* what happened in 1932.", RD, [c("scientist", .5, pose="point", expr="grin", scale=1.8)]),
 L("scientist", "The army aimed at a big flock. The flock broke into tiny groups. And *ran*.", WILD, [], fx=[emus(6, 1, 15), emus(6, -1, 15)]),
 L("bit", "Meredith found it took about ten bullets for every *emu*.", WILD, [c("bit", .8, expr="shocked", scale=.9)], ui={"type": "counter", "from": 0, "to": 10, "label": "ROUNDS PER EMU"}),
 L("bit", "Some reports say: by November eighth, two and a half thousand rounds. About fifty *birds*.", news("2,500 ROUNDS. ~50 BIRDS."), [c("bit", .8, expr="smug", scale=.9)]),
 L("hero", "Fifty out of *twenty thousand*.", RD, [c("hero", .5, pose="facepalm", expr="grin", scale=1.9)], camera=CU),
 L(N, "Here, the drones chase one group. The other *forty* walk into the mall.", SD, town("shocked"), fx=[*DRONES, emus(7, -1, 6)]),
 L(N, "An emu rides the *escalator*. Another one buys *nothing* at the shoe store.", SD, [c("kid", .8, pose="point", expr="grin", scale=1.0)], fx=[emus(3, 1, 3, 1.2)], sfx=[{"type": "ding"}]),
 L("owner", "Okay. Plan B. The *truck*.", SD, [c("owner", .5, pose="point", expr="angry", scale=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. Plan B: the *truck*.", SD, [c("owner", .5, pose="point", expr="angry", scale=1.8)]),
 L(N, "A truck. A drone launcher on the back. Full *speed*.", SD, [], fx=[{"type": "speedLines"}, emus(6, 1, 16)], sfx=[{"type": "whoosh"}]),
 L("scientist", "1932 again. The army mounted a gun on a *truck*.", news("1932: A GUN ON A TRUCK"), [c("bit", .8, expr="grin", scale=.9)]),
 L("bit", "The ground was so rough nobody could aim. And the truck couldn't *keep up*.", WILD, [c("bit", .8, expr="smug", scale=.9)], fx=[emus(7, 1, 18)]),
 L(N, "Here, the truck hits a pothole. The drones fly into a *tree*.", SD, [], camera=SHAKE, sfx=[{"type": "hit"}]),
 L("scientist", "And once, the army set up an ambush. A thousand emus walking right at *them*.", WILD, [], fx=[emus(14, -1, 5)]),
 L("scientist", "Perfect shot. And the gun... *jammed*.", WILD, [c("scientist", .5, pose="facepalm", expr="grin", scale=1.7)], sfx=[{"type": "hit"}]),
 L(N, "Here, Sky Patrol's last drone runs out of battery. Lands on an emu's *back*.", SD, [], fx=[emus(1, 1, 4, 1.4)]),
 L(N, "The emu wears it like a *hat*. And walks away.", SD, [c("kid", .3, pose="cheer", expr="grin", scale=1.1)], fx=[emus(1, -1, 3, 1.3)]),
 L(N, "And someone is *filming* all of it.", SD, [c("friend", .5, pose="phone", expr="grin", scale=1.8)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. Someone is *filming* all of it.", SD, [c("friend", .5, pose="phone", expr="grin", scale=1.8)]),
 L(N, "By Monday, the town is *famous*. For the wrong reason.", news("EMUS 1, TOWN 0"), [c("bit", .8, expr="smug", scale=.9)], sfx=[{"type": "ding"}]),
 L("boss", "They're calling it the Great Emu *Defeat*.", SD, [mayor("sad", "phone")], camera=CU),
 L("scientist", "Oh, 1932 was worse. Major Meredith praised the *enemy*.", RD, [c("scientist", .5, pose="point", expr="grin", scale=1.7)]),
 L("bit", "He said emus could face machine guns with the invulnerability of *tanks*.", WILD, [c("bit", .8, expr="smug", scale=.9)], fx=[emus(5, 1, 6, 1.2)], ui=card("MAJOR MEREDITH", "\"THE INVULNERABILITY OF TANKS\"", "#2F7BFF")),
 L("scientist", "And in Parliament, politicians *mocked* the whole thing.", news("1932: PARLIAMENT LAUGHS"), [c("bit", .8, expr="grin", scale=.9)]),
 L("bit", "One joke going around: the emus should get the *medals*.", SD, [c("bit", .5, expr="smug", scale=1.6)], ui=card("MEDAL FOR BRAVERY", "THE EMUS", "#FFD400")),
 L("hero", "Mayor. Maybe it's time to *stop fighting*.", SD, [c("hero", .5, pose="shrug", expr="neutral", scale=1.8)], camera=CU),
 L("boss", "Stop? *Never*. I'm calling Sky Patrol for round *two*.", SD, [mayor("angry", "point", s=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. The mayor wants round *two*.", SD, [mayor("angry", "point")]),
 L("scientist", "The army had a round two as well. Later that *month*.", news("NOV 1932: ROUND TWO"), [c("bit", .8, expr="think", scale=.9)]),
 L("bit", "By December tenth, Meredith estimated nearly a thousand emus *down*.", WILDK, [c("bit", .8, expr="sad", scale=.9)], ui={"type": "counter", "from": 0, "to": 986, "label": "EMUS, BY DEC 10"}),
 L("bit", "Out of about twenty thousand. The wheat was still getting *eaten*.", WILDK, [c("bit", .8, expr="sad", scale=.9)], fx=[emus(12, -1, 6)]),
 L("friend", "So even when they *won*, they lost.", SD, [c("friend", .5, pose="shrug", expr="sad", scale=1.8)], camera=CU),
 L(N, "Nia finds the emu farmer. Mr. *Lewis*. Eighty years old. Holding a *bucket*.", SD, [c("gambler", .5, pose="idle", expr="sad", scale=1.7)]),
 L("gambler", "They're not soldiers. They're *hungry*. And scared of the storm.", SD, [c("gambler", .5, pose="shrug", expr="sad", scale=1.8)], camera=CU),
 L(N, "Milo looks at the bucket. Then at the *emus*.", SD, [c("kid", .5, pose="think", expr="neutral", scale=1.7)]),
 L("kid", "I have an *idea*. But I need all the *corn* in town.", SD, [c("kid", .5, pose="point", expr="grin", scale=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. Milo needs all the *corn* in town.", SD, [c("kid", .5, pose="point", expr="grin", scale=1.8)]),
 L(N, "Every store. Every pantry. *Corn*.", SD, town("happy", "walk")),
 L(N, "A trail of corn. From the mall. To the *farm*.", SD, [], fx=[emus(8, 1, 3)]),
 L(N, "And the emus *follow it*. Single file. Like a *parade*.", SD, [c("kid", .2, pose="walk", expr="grin", scale=1.0)], fx=[emus(9, 1, 3)], sfx=[{"type": "powerup"}]),
 L(N, "By sunset, every emu is home. And the fence is *back up*.", WILDK, [c("gambler", .5, pose="cheer", expr="happy", scale=1.6)]),
 L("bit", "Total cost: forty bags of corn. Zero drones. Zero *emus* hurt.", SD, [c("bit", .5, expr="happy", scale=1.6)], ui=card("THE FINAL SCORE", "CORN 1, DRONES 0", "#2FBF71")),
 L("boss", "Sky Patrol cost twelve thousand dollars.", SD, [mayor("sad", "facepalm")], camera=CU),
 L("scientist", "And that's the real lesson of 1932. You don't win against nature with *guns*.", SD, [c("scientist", .5, pose="point", expr="happy", scale=1.7)]),
 L(N, "The town gives Milo a *medal*. He gives it to an emu.", SD, [c("kid", .5, pose="cheer", expr="grin", scale=1.8)], ui=card("MEDAL FOR BRAVERY", "MILO (AND AN EMU)", "#FFD400")),
 L(N, "The emu wears it. *Proudly*.", SD, [], fx=[emus(1, 1, 1, 1.6)]),
 L("bit", "My new rule. If the birds are winning, stop fighting. And *fix the fence*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "LOSING TO BIRDS? FIX THE FENCE.")),
 end("Follow for a new What if every day."),
]

parts = [("The Storm", p1), ("1932", p2), ("The Professionals", p3), ("Scatter", p4),
         ("The Truck", p5), ("Like Tanks", p6), ("Round Two", p7), ("Corn", p8)]

series = {
 "title": "What If Your Town Declared War on Birds and Lost?",
 "rubric": "what-if: disaster (real history)", "voiceEngine": "kokoro", "mood": "warm", "seed": 9300, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO", "owner": "SKY PATROL", "gambler": "FARMER LEWIS"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If Your Town Declared War on Birds?", "What If 20,000 Emus Ate Your Farm?", "What If the Army Fought Emus?",
         "What If It Took 10 Bullets per Bird?", "What If the Gun Jammed at the Worst Time?", "What If Birds Were Like Tanks?",
         "What If Winning Still Meant Losing?", "What If Corn Beat the Army?"]
blurbs = [
 "Three hundred emus loose in town, and the mayor declares war. In 1932, Australia actually tried this, and the emus won.",
 "Western Australia, 1932: about 20,000 emus moved into the wheat fields, and farmers asked for machine guns.",
 "In November 1932 the army sent Major Meredith, two soldiers, two Lewis guns and 10,000 rounds after the emus.",
 "The emus split into small groups. Meredith found it took about ten rounds per emu; some reports say 2,500 rounds for ~50 birds.",
 "In the Emu War a gun mounted on a truck couldn't keep up on rough ground, and a gun jammed in an ambush on ~1,000 birds.",
 "Major Meredith said the emus could face machine guns with the invulnerability of tanks. Parliament laughed.",
 "A second round followed. By December 10, 1932, Meredith estimated nearly 1,000 emus killed, out of about 20,000.",
 "The lesson of the Emu War: you don't win against nature with guns. Here, a trail of corn does what the drones couldn't.",
]
tags = ["what if", "emu war", "1932", "australia", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 🐦 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #emuwar #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If Your Town Declared War on Birds? (Full Story)",
    "description": "In 1932, Australia sent soldiers with machine guns against 20,000 emus, and the emus won. What if your town tried the same thing today?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #emuwar #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*EMUS* WON?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "street", "time": "day"},
 "fx": [{"type": "emus", "count": 7, "dir": 1, "speed": 0, "scale": 1.3, "y": 1480}],
 "cast": [{"id": "boss", "x": 0.93, "pose": "panic", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "point", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 14]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
