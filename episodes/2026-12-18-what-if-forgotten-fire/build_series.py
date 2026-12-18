"""Writes series.json + metadata.json + full/thumb.json for "What if your town burned and nobody noticed?" (8 parts).
Real basis: the Peshtigo fire, 8 October 1871, Wisconsin: driest summer/fall on record, railroad crews and settlers
burning slash; a firestorm with fire whirls that witnesses said threw rail cars and houses into the air; people
sheltered in the Peshtigo River all night (some drowned or died of cold; a girl held a cow's horn); a swath ~10 x 40
miles burned in about two hours (NWS); ~1.2 million acres; 1,200-2,500 dead (records destroyed); the same night as the
Great Chicago Fire, which got the headlines; Father Pernin, temporarily blinded, helped survivors; WWII planners studied
it to create firestorms; "Peshtigo paradigm"; Fire Cemetery on the National Register. Town and 2026 fire are fiction.
Run: python3 episodes/2026-12-18-what-if-forgotten-fire/build_series.py"""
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
WILD = {"type": "wasteland", "time": "day"}; WILDK = {"type": "wasteland", "time": "dusk"}; WILDR = {"type": "wasteland", "time": "red"}
def forest(**kw): return {"type": "forest", "back": True, **kw}
def fire(h=320, front=1.0, **kw): return {"type": "wildfire", "h": h, "front": front, **kw}
def river(level=1450): return {"type": "flood", "level": level, "color": "#2E5E86"}
SMOKE = [{"type": "smog", "density": .35, "color": "#8A7A66"}]
def mayor(expr="neutral", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)

p1 = [
 L(N, "What if your town burned down. And *nobody* noticed?", WILDR, [], fx=[forest(burnt=True), fire(420, whirl=760)], camera=SHAKE, sfx=[{"type": "riser"}, {"type": "whoosh", "at": .5}]),
 L(N, "It hasn't rained in *ten weeks*. The grass crunches.", SD, [c("hero", .5, pose="walk", expr="neutral", scale=1.6)], fx=SMOKE),
 L(N, "Out by the new rail line, crews are burning brush *piles*.", WILDK, [], fx=[forest(), fire(140, front=.3, embers=False)]),
 L("friend", "Is it just me, or has it smelled like a campfire for a *month*?", SD, [c("friend", .5, pose="shrug", expr="neutral", scale=1.8)], fx=SMOKE),
 L("boss", "That's just the season, folks. Smoke's *normal*.", SD, [mayor("smug", "point")], fx=SMOKE, camera=CU),
 L(N, "Bit isn't so *sure*.", SD, [c("bit", .5, expr="think", scale=1.6)], fx=SMOKE),
 L("bit", "Humidity: eleven percent. And a cold front is coming. With *wind*.", SKYD, [c("bit", .5, expr="shocked", scale=1.4)], ui={"type": "counter", "from": 40, "to": 11, "suffix": "%", "label": "HUMIDITY"}),
 L(N, "Meanwhile, the TV only talks about one thing. A huge fire in the *big city*.", news("BIG CITY FIRE: LIVE COVERAGE"), [c("bit", .8, expr="neutral", scale=.9)]),
 L(N, "Grandpa Ezra turns off the TV. And looks out at the *forest*.", RK, [c("scientist", .5, pose="idle", expr="scared", scale=1.7)], fx=SMOKE),
 L("scientist", "Dry woods. Brush fires. A big fire on the news somewhere *else*.", RK, [c("scientist", .5, pose="point", expr="scared", scale=1.8)]),
 L("scientist", "That's *Peshtigo*. 1871.", RK, [c("scientist", .5, pose="idle", expr="scared", scale=1.9)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. Dry woods. Just like *Peshtigo*.", WILDK, [], fx=[forest(), fire(140, front=.3, embers=False)]),
 L("hero", "Pesh-*what*? I've never heard of it.", RK, [c("hero", .5, pose="shrug", expr="neutral", scale=1.8)], camera=CU),
 L("scientist", "Nobody has. That's the *story*.", RK, [c("scientist", .5, pose="point", expr="sad", scale=1.7)]),
 L("scientist", "Peshtigo, Wisconsin. A lumber town. Surrounded by *forest*.", news("1871: PESHTIGO, WISCONSIN"), [c("bit", .8, expr="think", scale=.9)]),
 L("bit", "That summer and fall were the driest on record in eastern *Wisconsin*.", WILD, [c("bit", .8, expr="think", scale=.9)], fx=[forest()]),
 L("scientist", "Railroad crews and farmers were clearing land. Burning the *slash*.", WILDK, [], fx=[forest(), fire(130, front=.35, embers=False)]),
 L("scientist", "Small fires smoldered for weeks. People got *used* to the smoke.", SK, town("neutral"), fx=SMOKE),
 L("friend", "Like *us*.", SD, [c("friend", .5, pose="idle", expr="scared", scale=1.9)], fx=SMOKE, camera=CU),
 L("scientist", "Then, October eighth. A cold front. And the wind came *howling*.", SKYR, [], fx=[fire(200, front=.5)], sfx=[{"type": "whoosh"}]),
 L(N, "Here, the leaves start to *move*.", SD, [], fx=SMOKE, sfx=[{"type": "whoosh"}]),
 L(N, "Then the trees. Then the *whole sky*.", WILDR, [], fx=[forest(), fire(260, front=.6)], camera=SHAKE),
 L("bit", "Jay. The brush fires just *jumped the line*.", WILDR, [c("bit", .8, expr="shocked", scale=.9)], fx=[forest(burnt=True), fire(340)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. The fire *jumped the line*.", WILDR, [], fx=[forest(burnt=True), fire(340)]),
 L(N, "It doesn't move like a fire. It moves like a *wave*.", WILDR, [], fx=[fire(420)], camera=SHAKE, sfx=[{"type": "whoosh"}]),
 L("scientist", "In 1871, it became a *firestorm*. A fire that makes its own *wind*.", news("OCT 8, 1871: FIRESTORM"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("scientist", "Survivors said it made fire *tornadoes*.", SKYR, [], fx=[fire(300, whirl=540)], sfx=[{"type": "whoosh"}]),
 L("bit", "Witnesses said it threw rail cars. And houses. Into the *air*.", SKYR, [c("bit", .8, expr="shocked", scale=.9)], fx=[fire(300, whirl=700)], ui=card("WITNESSES", "RAIL CARS IN THE AIR", "#FF4A3D")),
 L("hero", "How do you *outrun* that?", SD, [c("hero", .5, pose="panic", expr="scared", scale=1.9)], fx=SMOKE, camera=CU),
 L("scientist", "You don't. You find *water*.", SD, [c("scientist", .5, pose="point", expr="angry", scale=1.8)], fx=SMOKE),
 L(N, "Bit sends the alert. Everyone to the *river*. Now.", lock("21:12", ("TOWN ALERT", "FIRESTORM. GO TO THE RIVER NOW."), ("TOWN ALERT", "WET BLANKETS. LEAVE EVERYTHING ELSE.")), [], sfx=[{"type": "alarm"}]),
 L(N, "The mayor's phone is still playing the big city *news*.", SD, [mayor("shocked", "phone")], fx=SMOKE),
 L("boss", "Is this a *drill*?", SD, [mayor("scared", "shrug")], fx=SMOKE, camera=CU),
 L(N, "Behind him, the trees on the hill go up like *matches*.", WILDR, [], fx=[forest(burnt=True), fire(460, whirl=860)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. Everyone to the *river*.", WILDR, [], fx=[forest(burnt=True), fire(460)]),
 L(N, "The whole town wades in. Up to their *chests*. Holding wet blankets.", SN, town("scared"), fx=[river(1300)]),
 L("scientist", "In 1871, Peshtigo did the same. Hundreds stood in the river. All *night*.", news("1871: A NIGHT IN THE RIVER"), [c("bit", .8, expr="sad", scale=.9)]),
 L("scientist", "The air above was on fire. They kept ducking *under*.", SKYR, [], fx=[fire(300), river(1350)]),
 L("bit", "Some drowned. Some died of *cold*. The water was freezing.", SN, [c("bit", .5, expr="sad", scale=1.5)], fx=[river(1400)]),
 L("scientist", "One girl survived by holding onto a cow's *horn*. All night.", SN, [c("scientist", .5, pose="idle", expr="sad", scale=1.6)], fx=[river(1450)], ui=card("ONE SURVIVOR", "HELD A COW'S HORN ALL NIGHT", "#2F7BFF")),
 L("kid", "A *cow*?", SN, [c("kid", .5, pose="idle", expr="shocked", scale=1.6)], fx=[river(1350)], camera=CU),
 L("scientist", "The cow saved her. Cows can float. *She* couldn't.", SN, [c("scientist", .5, pose="point", expr="neutral", scale=1.6)], fx=[river(1400)]),
 L(N, "Here, Jay holds Grandpa. Nia holds Milo. Bit hovers over them. A *lamp*.", SN, [c("hero", .3, pose="idle", expr="scared", scale=1.1), c("bit", .6, expr="sad", scale=.8)], fx=[river(1300)]),
 L(N, "Embers rain down. Hiss on the *water*.", SKYR, [], fx=[fire(260), river(1350)], sfx=[{"type": "tick"}]),
 L("bit", "Body temperature dropping. Everyone. Two more *hours*.", SN, [c("bit", .5, expr="scared", scale=1.5)], fx=[river(1400)], ui={"type": "counter", "from": 37, "to": 35, "suffix": "°C", "label": "MILO'S TEMPERATURE"}, camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. Two more hours in the *river*.", SN, [], fx=[river(1400)]),
 L(N, "Bit does the only thing it can. It *heats up*. As hot as it's allowed.", SN, [c("bit", .5, expr="angry", scale=1.6)], fx=[{"type": "glow", "x": 540, "y": 900, "r": 300}, river(1400)]),
 L(N, "Milo hugs it like a *hot water bottle*.", SN, [c("kid", .5, pose="idle", expr="sad", scale=1.6)], fx=[river(1350)]),
 L(N, "Dawn. The fire has moved on. The town comes out of the *water*.", WILDK, town("sad"), fx=[forest(fallen=True, burnt=True, center=540, poles=0)]),
 L(N, "Black trees. Black ground. The church is *gone*.", WILDK, [], fx=[forest(fallen=True, burnt=True, center=540, poles=0)]),
 L("scientist", "In 1871, the fire burned a strip ten miles wide and forty long. In about *two hours*.", news("1871: 10 MILES x 40 MILES IN 2 HOURS"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("bit", "In total, about one point two million *acres*.", WILD, [c("bit", .8, expr="sad", scale=.9)], ui={"type": "counter", "from": 0, "to": 1200000, "label": "ACRES BURNED, 1871"}),
 L("scientist", "And the people. Somewhere between twelve hundred and twenty-five *hundred*.", WILDK, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)]),
 L("hero", "*Between*? Nobody knows?", WILDK, [c("hero", .5, pose="shrug", expr="shocked", scale=1.9)], camera=CU),
 L("bit", "The records burned too. Whole families. With nobody left to *count* them.", WILDK, [c("bit", .5, expr="sad", scale=1.6)]),
 L(N, "Jay checks his phone. Every app. Every *channel*.", SD, [c("hero", .5, pose="phone", expr="shocked", scale=1.8)], fx=SMOKE),
 L(N, "Not *one word* about their town.", SD, [c("hero", .5, pose="phone", expr="angry", scale=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. Not one word about their *town*.", SD, [c("hero", .5, pose="phone", expr="angry", scale=1.8)]),
 L(N, "Every channel: the big city fire. *Live*. All day.", news("BIG CITY FIRE: DAY 2"), [c("bit", .8, expr="angry", scale=.9)]),
 L("scientist", "That's exactly what happened in 1871. Same *night*.", RK, [c("scientist", .5, pose="point", expr="angry", scale=1.7)]),
 L("scientist", "October eighth, 1871. The Great Chicago Fire *started*.", news("OCT 8, 1871: CHICAGO BURNS"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("bit", "Chicago got the headlines. The *legend*. The cow and the lantern.", SD, [c("bit", .5, expr="angry", scale=1.6)]),
 L("bit", "But Peshtigo killed at least *five times* as many people.", SD, [c("bit", .5, expr="shocked", scale=1.6)], ui=card("PESHTIGO VS CHICAGO", "AT LEAST 5X THE DEATHS", "#FF4A3D")),
 L("friend", "The deadliest wildfire in American history. And I never *heard* of it?", SD, [c("friend", .5, pose="facepalm", expr="angry", scale=1.8)], camera=CU),
 L("hero", "Then we don't wait for the news. We *are* the news.", SD, [c("hero", .5, pose="point", expr="angry", scale=1.9)]),
 L(N, "Jay goes live. From the black hill. Nia behind the *camera*.", WILDK, [c("hero", .5, pose="point", expr="angry", scale=1.6)], fx=[forest(fallen=True, burnt=True, center=540, poles=0)]),
 L("hero", "Our town burned last night. Everyone made it. We need *help*.", WILDK, [c("hero", .5, pose="idle", expr="sad", scale=1.9)], camera=CU),
 L(N, "Twelve viewers. Then two hundred. Then a *number* Bit has to read twice.", SD, [c("bit", .5, expr="shocked", scale=1.6)], ui={"type": "counter", "from": 12, "to": 418000, "label": "WATCHING LIVE"}, camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. The whole world is *watching*.", SD, [c("bit", .5, expr="shocked", scale=1.6)]),
 L(N, "Trucks arrive. Water. Tents. Strangers with *shovels*.", SD, town("happy"), sfx=[{"type": "powerup"}]),
 L(N, "But Grandpa Ezra can barely *see*. The smoke hurt his eyes.", RK, [c("scientist", .5, pose="sit", expr="sad", scale=1.6)]),
 L("scientist", "Don't worry about me. Peshtigo's priest had it *worse*.", RK, [c("scientist", .5, pose="sit", expr="neutral", scale=1.6)]),
 L("scientist", "Father Peter Pernin. He survived in the river. Both his churches *burned*.", news("1871: FATHER PERNIN"), [c("bit", .8, expr="sad", scale=.9)]),
 L("bit", "He was blinded for a while. And still helped the other *survivors*.", RK, [c("bit", .5, expr="sad", scale=1.6)]),
 L("scientist", "He later wrote it all down. That's partly why we *know* any of this.", RK, [c("scientist", .5, pose="point", expr="happy", scale=1.7)]),
 L(N, "So Milo starts a notebook. Every family. Every *name*.", RK, [c("kid", .5, pose="sit", expr="neutral", scale=1.6)], ui=card("MILO'S NOTEBOOK", "EVERY NAME. EVERYONE COUNTED.", "#2FBF71")),
 L("kid", "Nobody's going to say *between* about us.", RK, [c("kid", .5, pose="idle", expr="angry", scale=1.9)], camera=CU),
 L(N, "Then a man in a fire service jacket finds Grandpa Ezra. With a *question*.", SD, [c("owner", .5, pose="idle", expr="neutral", scale=1.7)]),
 L("owner", "Sir. You knew it would be a firestorm. *Before* it happened. How?", SD, [c("owner", .5, pose="point", expr="shocked", scale=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. How did Grandpa *know*?", SD, [c("owner", .5, pose="point", expr="shocked", scale=1.8)]),
 L("scientist", "Because people have studied Peshtigo for a hundred and fifty *years*.", SD, [c("scientist", .5, pose="point", expr="neutral", scale=1.7)]),
 L("bit", "Some of it is dark. In World War Two, military planners studied it. To *create* firestorms.", news("WWII: PLANNERS STUDY PESHTIGO"), [c("bit", .8, expr="sad", scale=.9)]),
 L("scientist", "And some of it saves lives. Fire scientists call it the Peshtigo *paradigm*.", SD, [c("scientist", .5, pose="point", expr="happy", scale=1.7)], ui=card("THE PESHTIGO PARADIGM", "WIND + DRY FUEL + SPARKS", "#FF8A3D")),
 L("bit", "Dry fuel. Strong wind. Sparks where towns meet forest. That's the *recipe*.", WILDK, [c("bit", .8, expr="think", scale=.9)], fx=[forest(), fire(120, front=.3, embers=False)]),
 L(N, "Three new rules. No burning in a drought. Firebreaks. Sirens that *work*.", SD, [mayor("neutral", "point")], ui=card("NEW TOWN RULES", "NO BURNS IN A DROUGHT")),
 L("scientist", "In Peshtigo, there's a Fire Cemetery now. On the national *register*.", SKYD, [], ui=card("PESHTIGO FIRE CEMETERY", "NATIONAL REGISTER OF HISTORIC PLACES", "#2F7BFF")),
 L(N, "And here? Milo's notebook goes in the town hall. Every *name*. Every one *alive*.", RD, [c("kid", .5, pose="cheer", expr="grin", scale=1.8)]),
 L(N, "Spring. The black hill turns *green*.", SKYD, town("happy", "cheer"), fx=[forest()], sfx=[{"type": "powerup"}]),
 L("kid", "Can we get a *cow*? You know. Just in case.", SD, [c("kid", .5, pose="shrug", expr="grin", scale=1.9)], camera=CU),
 L("bit", "My new rule. If everyone says the smoke is normal, *check the wind*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "SMOKE IS NORMAL? CHECK THE WIND.")),
 end("Follow for a new What if every day."),
]

parts = [("Dry Season", p1), ("Peshtigo", p2), ("Firestorm", p3), ("The River", p4),
         ("Two Hours", p5), ("The Same Night", p6), ("Every Name", p7), ("The Recipe", p8)]

series = {
 "title": "What If Your Town Burned and Nobody Noticed?",
 "rubric": "what-if: disaster (real history)", "mood": "tension", "seed": 9100, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO", "owner": "FIRE SERVICE"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If Your Town Burned and Nobody Noticed?", "What If the Deadliest Fire Was Forgotten?", "What If a Fire Made Its Own Tornado?",
         "What If You Hid in a River All Night?", "What If 40 Miles Burned in 2 Hours?", "What If Chicago Stole Your Headlines?",
         "What If Nobody Could Count the Dead?", "What If a Fire Became a Weapon?"]
blurbs = [
 "Ten weeks without rain, brush fires everyone ignores, and a big fire on the news somewhere else. This was Peshtigo, 1871.",
 "Peshtigo, Wisconsin, 1871: the driest summer and fall on record, railroad crews burning slash, smoke people got used to.",
 "On October 8, 1871, the Peshtigo fire became a firestorm. Witnesses said fire whirls threw rail cars and houses into the air.",
 "In 1871, Peshtigo survivors stood in the river all night. One girl survived by holding onto a cow's horn.",
 "The Peshtigo fire burned a strip 10 miles wide and 40 long in about two hours: 1.2 million acres, 1,200 to 2,500 dead.",
 "The Peshtigo fire started the same night as the Great Chicago Fire, which got the headlines, yet killed at least five times as many.",
 "Father Peter Pernin survived the Peshtigo fire in the river, was blinded for a while, and still helped survivors.",
 "In World War II, planners studied the Peshtigo fire to create firestorms. Today fire scientists call it the Peshtigo paradigm.",
]
tags = ["what if", "peshtigo fire", "1871", "wildfire", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 🔥 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #peshtigofire #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If Your Town Burned and Nobody Noticed? (Full Story)",
    "description": "On October 8, 1871, the deadliest wildfire in American history destroyed Peshtigo, Wisconsin, the same night as the Great Chicago Fire, and almost nobody remembers it. What if it happened to your town?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #peshtigofire #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*FORGOTTEN* FIRE?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "wasteland", "time": "red"},
 "fx": [{"type": "forest", "burnt": True, "y": 1400}, {"type": "wildfire", "h": 460, "whirl": 360, "y": 1420}],
 "cast": [{"id": "scientist", "x": 0.93, "pose": "panic", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "panic", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 14]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
