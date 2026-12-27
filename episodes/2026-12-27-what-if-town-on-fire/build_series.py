"""Writes series.json + metadata.json + full/thumb.json for "What if the ground under your town was on fire?" (8 parts).
Real basis: Centralia, Pennsylvania. May 27, 1962: volunteer firefighters burned the town landfill in an old strip-mine pit;
an unsealed opening let the fire into the abandoned coal mines. Projects in 1962-63 ran out of money ($20,000 est., $42,420;
a $277,490 option abandoned). 1979: mayor/gas-station owner John Coddington's tank gasoline measured 172 F. Feb 14, 1981:
Todd Domboski (12) fell into a sinkhole 4 ft wide, 150 ft deep, clung to a tree root, pulled out by cousin Eric Wolfgang (14).
Congress allocated over $42 million for relocation; 1,000+ people left, 500 structures demolished. 1992 eminent domain;
1993 Route 61 closed (buckled); 2002 ZIP 17927 discontinued; Graffiti Highway buried in dirt April 2020; 2013 deal let the
last seven residents stay for life; one resident in 2024 ACS; could burn 250+ years. Town "Ashvale" is fiction.
Run: python3 episodes/2026-12-27-what-if-town-on-fire/build_series.py"""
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

SKYD = {"type": "sky", "time": "day"}; SKYK = {"type": "sky", "time": "dusk"}
def vents(**kw): return {"type": "vents", "back": True, **kw}
def under(**kw): return {"type": "underground", "back": True, **kw}
def mayor(expr="neutral", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)
def ezra(expr="neutral", pose="point", x=.5, s=1.7): return c("scientist", x, pose=pose, expr=expr, scale=s)
def bitc(expr="shocked", x=.8, s=.9): return [c("bit", x, expr=expr, scale=s)]
SMOKE = [{"type": "smog", "density": .25, "color": "#C9C2B8"}]

p1 = [
 L(N, "What if the ground under your town was on fire. For *sixty years*?", SN, [], fx=[under(y=1380, spread=1), vents(y=1380, glow=True, count=6)], camera=PUSH, sfx=[{"type": "riser"}, {"type": "whoosh", "at": .5}]),
 L(N, "Ashvale. Spring cleaning day. The town dump is *overflowing*.", SD, town("neutral")),
 L("boss", "Same as every year. Burn it. Done by *lunch*.", SD, [mayor("happy", "point")], camera=CU),
 L(N, "The dump sits in an old pit. Above the old coal *mines*.", SD, [], fx=[under(y=1250, spread=0)], ui=card("UNDER ASHVALE", "OLD COAL MINES", "#FF8A3D")),
 L(N, "Flames. Smoke. Then water. The fire is *out*.", SK, [c("friend", .5, pose="idle", expr="happy", scale=1.4)], sfx=[{"type": "whoosh"}]),
 L(N, "Two days later. Behind the school, the ground is *smoking*.", SD, [c("kid", .45, pose="point", expr="shocked", scale=1.3)], fx=[vents(count=3)]),
 L("kid", "Jay! The dirt is *warm*. Like a heater!", SD, [c("kid", .5, pose="panic", expr="grin", scale=1.7)], fx=[vents(count=2)], camera=CU),
 L("bit", "Jay. There's carbon monoxide coming out of that *crack*.", SD, [c("bit", .5, expr="scared", scale=1.6)], fx=[vents(count=3, glow=True)]),
 L(N, "Grandpa Ezra kneels. Touches the ground. And goes *pale*.", SD, [ezra("scared", "idle", s=1.6)], fx=[vents(count=3)]),
 L("scientist", "A burned dump. Old coal mines. Smoke from the ground. That's *Centralia*. 1962.", SD, [ezra("scared", "point", s=1.9)], fx=[vents(count=4)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. The ground behind the school is *smoking*.", SD, [], fx=[vents(count=4)]),
 L("scientist", "Centralia, Pennsylvania. May twenty-seventh, 1962.", news("MAY 27, 1962: CENTRALIA, PA"), bitc("think")),
 L("scientist", "Five volunteer firefighters burned the town dump. Like they had *before*.", SK, [c("friend", .5, pose="idle", expr="neutral", scale=1.3)], fx=[{"type": "wildfire", "h": 220, "front": .6, "back": True}]),
 L("bit", "But the pit had an unsealed opening. Into the abandoned coal *mines*.", SD, [c("bit", .8, expr="shocked", scale=.9)], fx=[under(y=1150, spread=.25, grow=3)]),
 L("scientist", "The fire crawled inside. And it found *coal*. Miles of it.", SD, [], fx=[under(y=1000, spread=.45, grow=4)], camera=PUSH),
 L("hero", "So you just dig it *out*. Right?", SD, [c("hero", .5, pose="shrug", expr="neutral", scale=1.9)], camera=CU),
 L("bit", "One local man offered to dig it out with a steam shovel. For a hundred and seventy-five *dollars*.", SD, [c("bit", .5, expr="smug", scale=1.6)], ui=card("THE OFFER", "$175", "#2FBF71")),
 L("scientist", "Instead, a bigger dig started. Estimated twenty thousand dollars. It ran out of money by *October*.", news("OCT 1962: MONEY RUNS OUT"), bitc("sad")),
 L(N, "Here, Mayor Doyle orders a *trench*. Today.", SD, [mayor("angry", "point")]),
 L(N, "The diggers hit the coal. And the coal is *glowing red*.", SD, [], fx=[vents(hole=540, holeW=190, glow=True)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. The coal under Ashvale is *glowing*.", SD, [], fx=[vents(hole=540, holeW=190, glow=True)]),
 L("scientist", "The second dig cost forty-two thousand dollars. The money ran out in March, *1963*.", news("MARCH 1963: SECOND DIG STOPS"), bitc("sad")),
 L("bit", "A third plan cost two hundred seventy-seven thousand. The state *abandoned* it.", SD, [c("bit", .5, expr="sad", scale=1.6)], ui={"type": "counter", "from": 0, "to": 277490, "prefix": "$", "label": "PLAN THREE, 1963"}),
 L("hero", "So they just let it *burn*?", SD, [c("hero", .5, pose="facepalm", expr="shocked", scale=1.9)], camera=CU),
 L("scientist", "For years, it burned quietly. Under the houses. Under the *roads*.", SN, [], fx=[under(y=1000, spread=.7, grow=4)]),
 L("boss", "It's deep down. It's *fine*. It'll burn itself out.", SD, [mayor("happy", "shrug")]),
 L("bit", "Coal fires can burn for centuries, Mayor. Not *weeks*.", SD, [c("bit", .5, expr="angry", scale=1.7)], camera=CU),
 L(N, "Here, Bit maps the heat. Every street. Every *house*.", RN, [c("bit", .5, expr="think", scale=1.5)], ui=card("HEAT MAP", "ASHVALE, UNDERGROUND", "#FF4A3D")),
 L(N, "A red line. Moving east. *Toward Main Street*.", SN, [], fx=[under(y=1000, spread=.95, grow=3)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. The fire is moving toward *Main Street*.", SN, [], fx=[under(y=1000, spread=.95)]),
 L(N, "Main Street. Gus's gas station. Open twenty-four *seven*.", SD, [c("gambler", .5, pose="wave", expr="happy", scale=1.6)]),
 L("gambler", "Weird thing, Jay. My gas tanks feel... *warm*.", SD, [c("gambler", .5, pose="shrug", expr="neutral", scale=1.9)], camera=CU),
 L("scientist", "That happened in Centralia too. In 1979. The gas station owner was the *mayor*.", news("1979: THE MAYOR'S GAS STATION"), bitc("shocked")),
 L("scientist", "He checked his underground tank. The gasoline inside was one hundred seventy-two *degrees*.", SD, [ezra("shocked", "point")], ui={"type": "counter", "from": 60, "to": 172, "suffix": "°F", "label": "GASOLINE IN THE TANK"}),
 L("hero", "Gasoline. At a hundred seventy-two degrees. Under a *gas station*.", SD, [c("hero", .5, pose="panic", expr="scared", scale=1.9)], camera=SHAKE),
 L("bit", "Gus. Shut the pumps. *Now*.", SD, [c("bit", .5, expr="angry", scale=1.8)], sfx=[{"type": "alarm"}]),
 L(N, "The pumps go dark. The station *empties*.", SN, [c("gambler", .5, pose="idle", expr="sad", scale=1.4)]),
 L(N, "And three streets away, Milo's backyard starts to *steam*.", SN, [c("kid", .5, pose="point", expr="scared", scale=1.4)], fx=[vents(count=5, glow=True)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. Milo's backyard is *steaming*.", SN, [], fx=[vents(count=5, glow=True)]),
 L(N, "Valentine's Day. Milo is out back. Kicking a *ball*.", SD, [c("kid", .5, pose="run", expr="grin", scale=1.5)], fx=[vents(count=3)]),
 L(N, "Then the ground under his feet just... *opens*.", SD, [c("kid", .5, pose="panic", expr="scared", scale=1.4)], fx=[vents(hole=540, holeW=200)], camera=SHAKE, sfx=[{"type": "boom"}]),
 L("scientist", "Centralia, February fourteenth, 1981. A twelve-year-old boy named Todd Domboski fell into a *sinkhole*.", news("FEB 14, 1981: BOY FALLS IN SINKHOLE"), bitc("scared")),
 L("bit", "About four feet wide. A hundred and fifty feet deep. Full of hot, poisonous *gas*.", SD, [c("bit", .8, expr="scared", scale=.9)], fx=[vents(hole=540, holeW=200, glow=True)], ui=card("THE HOLE", "150 FEET DEEP", "#FF4A3D")),
 L("scientist", "Todd grabbed a *tree root*. And held on.", SD, [ezra("scared", "idle")]),
 L("kid", "JAY! I'm holding a root! It's *slipping*!", SD, [], fx=[vents(hole=540, holeW=300, glow=True)], camera=SHAKE),
 L(N, "Jay runs. Drops flat on the grass. Reaches *down*.", SD, [c("hero", .5, pose="run", expr="angry", scale=1.4)], fx=[{"type": "speedLines"}]),
 L("hero", "Milo. Look at me. Give me your *hand*.", SD, [c("hero", .3, pose="point", expr="angry", scale=1.6)], fx=[vents(hole=780, holeW=200, glow=True)], camera=PUSH),
 L(N, "Milo lets go of the root. And the edge *crumbles*.", SD, [], fx=[vents(hole=540, holeW=240, glow=True)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. The edge *crumbles*.", SD, [], fx=[vents(hole=540, holeW=240, glow=True)]),
 L(N, "Jay's hand closes. On Milo's *sleeve*. He pulls.", SD, [c("hero", .5, pose="throw", expr="angry", scale=1.8)], camera=CU, sfx=[{"type": "hit"}]),
 L(N, "Milo rolls out onto the grass. Coughing. *Safe*.", SD, [c("kid", .4, pose="sit", expr="sad", scale=1.3), c("hero", .7, pose="idle", expr="happy", scale=1.3)], sfx=[{"type": "powerup"}]),
 L("scientist", "Todd was saved too. His fourteen-year-old cousin, Eric Wolfgang, pulled him *out*.", news("1981: COUSIN PULLS BOY OUT"), bitc("happy")),
 L("bit", "After that, America finally *noticed* Centralia.", SD, [c("bit", .5, expr="think", scale=1.6)]),
 L("scientist", "Congress set aside more than forty-two million dollars. To move the town *away*.", SD, [ezra("neutral", "point")], ui={"type": "counter", "from": 0, "to": 42, "prefix": "$", "suffix": "M", "label": "TO MOVE A TOWN"}),
 L("bit", "Over a thousand people left. Five hundred buildings were *torn down*.", SK, [c("bit", .8, expr="sad", scale=.9)], fx=[vents(count=4, dead=True)]),
 L(N, "Here, Ashvale holds a town meeting. One question: *stay or go*?", RN, town("scared")),
 L("boss", "All in favor of *leaving*?", RN, [mayor("sad", "point")], camera=CU),
 L(N, "Every hand goes up. Except *one*.", RN, [ezra("angry", "idle", s=1.8)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. Grandpa Ezra won't *leave*.", RN, [ezra("angry", "idle", s=1.8)]),
 L("scientist", "I was born on this street. I'm not leaving because of a *dump fire*.", RN, [ezra("angry", "point", s=1.9)], camera=CU),
 L("bit", "Some Centralia residents said that *too*. So the state stepped in.", SD, [c("bit", .5, expr="think", scale=1.6)]),
 L("scientist", "In 1992, the governor used eminent domain. Every building in town was *condemned*.", news("1992: THE WHOLE TOWN CONDEMNED"), bitc("shocked")),
 L("bit", "The main highway cracked and buckled. It closed in 1993. People covered it in *graffiti*.", SK, [c("bit", .8, expr="shocked", scale=.9)], fx=[vents(count=6)], ui=card("ROUTE 61", "THE GRAFFITI HIGHWAY", "#FF8A3D")),
 L("scientist", "In 2002, the Post Office took away Centralia's ZIP code. The town *vanished* from the mail.", SD, [ezra("sad", "idle")], ui=card("ZIP CODE 17927", "DISCONTINUED", "#FF4A3D")),
 L(N, "Here, the moving trucks roll. House after *house*.", SD, town("sad", "walk")),
 L(N, "Milo hugs Grandpa Ezra. Then climbs into the *truck*.", SD, [c("kid", .35, pose="wave", expr="sad", scale=1.4), ezra("sad", "wave", x=.65, s=1.4)]),
 L(N, "That night, a letter arrives. Stamped: *ADDRESS DOES NOT EXIST*.", RN, [ezra("shocked", "idle", s=1.6)], ui=card("RETURN TO SENDER", "ADDRESS DOES NOT EXIST", "#FF4A3D"), camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. Grandpa Ezra's address *doesn't exist*.", RN, [ezra("shocked", "idle", s=1.6)]),
 L("scientist", "A man with no address. On a street with no *houses*.", SN, [ezra("sad", "idle", s=1.7)], fx=[vents(count=5, glow=True, dead=True)]),
 L("bit", "In 2013, the last seven Centralia residents won a deal. They could stay for the rest of their *lives*.", news("2013: THE LAST 7 MAY STAY"), bitc("happy")),
 L("scientist", "By 2024, the count was *one* resident.", SD, [ezra("neutral", "idle")], ui={"type": "counter", "from": 1000, "to": 1, "label": "PEOPLE IN CENTRALIA"}),
 L("hero", "And the fire? Please tell me it's *out*.", SD, [c("hero", .5, pose="shrug", expr="scared", scale=1.9)], camera=CU),
 L("bit", "Still burning. At this rate, maybe for over two hundred fifty more *years*.", SK, [c("bit", .8, expr="sad", scale=.9)], fx=[under(y=1150, spread=1)], ui=card("STILL BURNING", "250+ YEARS TO GO", "#FF4A3D")),
 L(N, "Spring. Jay and Milo drive back. With a *mailbox*.", SD, [c("hero", .35, pose="walk", expr="happy", scale=1.3), c("kid", .6, pose="walk", expr="grin", scale=1.1)]),
 L("kid", "Grandpa! Now you've got an address. *Bit's Server*, number one.", SD, [c("kid", .5, pose="cheer", expr="grin", scale=1.8)], camera=CU),
 L(N, "Bit sorts his mail. Every day. Forever. Or for *two hundred fifty years*.", SD, [ezra("happy", "wave", x=.4, s=1.4), c("bit", .7, expr="happy", scale=1.0)], fx=[vents(count=3)], sfx=[{"type": "powerup"}]),
 L("bit", "My new rule. Never, ever burn trash on top of a *coal mine*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "DON'T BURN TRASH ON COAL.")),
 end("Follow for a new What if every day."),
]

parts = [("Spring Cleaning", p1), ("Centralia", p2), ("The Red Line", p3), ("172 Degrees", p4),
         ("The Hole", p5), ("Stay or Go", p6), ("No Address", p7), ("Still Burning", p8)]

series = {
 "title": "What If the Ground Under Your Town Was on Fire?",
 "rubric": "what-if: disaster (real history)", "mood": "tension", "seed": 9500, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO", "gambler": "GUS"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If Your Town Was on Fire Underground?", "What If a Dump Fire Got Into a Coal Mine?", "What If a Fire Burned Under Your Street?",
         "What If Your Gas Tank Hit 172 Degrees?", "What If Your Backyard Opened Up?", "What If Your Whole Town Had to Move?",
         "What If Your ZIP Code Disappeared?", "What If a Fire Burned for 250 Years?"]
blurbs = [
 "A town burns its dump like every year. Two days later the ground behind the school is smoking. This happened in Centralia in 1962.",
 "Centralia, May 27, 1962: firefighters burned the town dump in an old pit, and the fire slipped into the abandoned coal mines below.",
 "Centralia tried to dig the mine fire out in 1962 and 1963. The money kept running out, and the fire kept spreading.",
 "In 1979, Centralia's mayor checked his gas station's underground tank: the gasoline was 172 degrees Fahrenheit.",
 "February 14, 1981: 12-year-old Todd Domboski fell into a 150-foot-deep sinkhole in Centralia and held on to a tree root.",
 "Todd's cousin pulled him out. Congress then set aside more than $42 million to move Centralia's people away.",
 "1992: the whole town condemned. 1993: the highway closed. 2002: Centralia's ZIP code was discontinued.",
 "The last residents won the right to stay for life. The Centralia mine fire could burn for over 250 more years.",
]
tags = ["what if", "centralia", "mine fire", "pennsylvania", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 🔥 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #centralia #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If the Ground Under Your Town Was on Fire? (Full Story)",
    "description": "In 1962, a dump fire slipped into the coal mines under Centralia, Pennsylvania, and it is still burning today. What if it happened to your town?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #centralia #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "TOWN ON *FIRE*", "badge": "FULL STORY", "cropY": 880, "set": {"type": "street", "time": "night"},
 "fx": [{"type": "underground", "y": 1240, "spread": 1, "back": True}, {"type": "vents", "y": 1240, "count": 3, "glow": True, "back": True}],
 "cast": [{"id": "kid", "x": 0.92, "pose": "panic", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "point", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 14]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
