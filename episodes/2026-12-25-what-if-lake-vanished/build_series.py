"""Writes series.json + metadata.json + full/thumb.json for "What if your lake drained into a hole in one afternoon?" (8 parts).
Real basis: Lake Peigneur, Louisiana, 20 November 1980: a Texaco-contracted oil rig drilled into the Diamond Crystal salt
mine under a lake about 10 ft deep; fresh water dissolved the salt and widened the hole; a huge whirlpool swallowed the
drilling platform, eleven barges, a tugboat, trees and about 65 acres of land; the lake drained within about three hours;
all 55 people in the mine escaped (six later given awards for heroism); a canal reversed its flow and refilled the lake
with salt water through a temporary waterfall; days later nine of the eleven barges popped back up; the exact cause was
never pinned down; Texaco and the drilling company paid about $45 million; the mine closed in 1986. Town is fiction.
Run: python3 episodes/2026-12-25-what-if-lake-vanished/build_series.py"""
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
HD = {"type": "harbor", "time": "day"}
def pool(**kw): return {"type": "whirlpool", "back": True, **kw}
def rig(x=760, fire=False): return {"type": "ship", "x": x, "y": 1150, "scale": .7, "label": "RIG 7", "color": "#5A5F6A", "back": True}
def mayor(expr="neutral", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)

p1 = [
 L(N, "What if your whole lake drained into a hole. In *one afternoon*?", SKYD, [], fx=[pool(barges=4)], camera=PUSH, sfx=[{"type": "riser"}, {"type": "whoosh", "at": .5}]),
 L(N, "Saturday. Lake Willow. Ten feet deep. Ducks. *Paddleboats*.", HD, [c("kid", .3, pose="wave", expr="grin", scale=1.0)]),
 L(N, "Out in the middle: a drilling rig. Testing for a new *well*.", HD, [], fx=[rig(620)]),
 L(N, "Under the lake? The old salt mine. Today, a tour group is *down there*.", RD, [c("scientist", .5, pose="point", expr="neutral", scale=1.5)], ui=card("SALT MINE TOURS", "12 VISITORS TODAY", "#2F7BFF")),
 L(N, "Ten a.m. The drill *stops*. Stuck.", HD, [], fx=[rig(620)], sfx=[{"type": "hit"}]),
 L(N, "The rig starts to *tilt*.", HD, [], fx=[rig(640)], camera=SHAKE),
 L("bit", "Jay. The water around the rig is *spinning*.", HD, [c("bit", .2, expr="shocked", scale=1.0)], fx=[pool(level=1200), rig(700)]),
 L("kid", "Cool! I'm gonna paddle *closer*!", HD, [c("kid", .4, pose="cheer", expr="grin", scale=1.1)]),
 L(N, "Grandpa Ezra drops his fishing *rod*.", HD, [c("scientist", .5, pose="panic", expr="scared", scale=1.6)]),
 L("scientist", "A rig. A salt mine. A spinning lake. That's *Lake Peigneur*. 1980.", HD, [c("scientist", .5, pose="point", expr="scared", scale=1.9)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. A spinning lake. Just like *Peigneur*.", HD, [], fx=[pool(level=1200), rig(700)]),
 L("scientist", "Louisiana. November twentieth, 1980. A shallow lake. About ten feet *deep*.", news("NOV 20, 1980: LAKE PEIGNEUR"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "An oil rig, working for Texaco, was drilling in the *middle*.", HD, [], fx=[rig(560)]),
 L("bit", "And under the lake: the Diamond Crystal salt mine. Tunnels. Huge ones.", RD, [c("bit", .5, expr="shocked", scale=1.6)], ui=card("UNDER THE LAKE", "A SALT MINE", "#FF8A3D")),
 L("scientist", "The drill got stuck. Then the rig *tilted*.", HD, [], fx=[rig(560)], camera=SHAKE),
 L("hero", "Because they hit the *mine*.", HD, [c("hero", .5, pose="point", expr="shocked", scale=1.9)], camera=CU),
 L("scientist", "And lake water started pouring into the *tunnels*.", SKYD, [], fx=[pool(level=1180)]),
 L(N, "Here, the water around Rig 7 starts to *drop*.", HD, [], fx=[pool(level=1150, drain=.2), rig(680)]),
 L("bit", "Milo's paddleboat is *two hundred meters* from the center.", HD, [c("bit", .2, expr="scared", scale=1.0)], fx=[pool(level=1150)], ui={"type": "counter", "from": 300, "to": 200, "suffix": " M", "label": "MILO TO THE WHIRLPOOL"}),
 L(N, "And the current is pulling him *in*.", SKYD, [], fx=[pool(level=1150, barges=1)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. The current is pulling Milo *in*.", SKYD, [], fx=[pool(barges=1)]),
 L("scientist", "In 1980, the fresh water started *dissolving* the salt.", news("1980: THE HOLE GETS BIGGER"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("bit", "Every second, the hole got *wider*. And the whirlpool got *bigger*.", SKYD, [c("bit", .8, expr="shocked", scale=.9)], fx=[pool(barges=2)]),
 L("scientist", "It swallowed the drilling platform. Eleven barges. A *tugboat*.", SKYD, [], fx=[pool(barges=6)], ui={"type": "counter", "from": 0, "to": 11, "label": "BARGES SWALLOWED"}),
 L("bit", "And about sixty-five acres of land. With the *trees* on it.", SKYD, [c("bit", .8, expr="shocked", scale=.9)], fx=[pool(barges=4)], ui=card("SWALLOWED", "65 ACRES OF LAND", "#FF4A3D")),
 L(N, "Here, Rig 7 tips over. And slides into the *spin*.", SKYD, [], fx=[pool(barges=3), rig(560)], camera=SHAKE, sfx=[{"type": "boom"}]),
 L(N, "Jay grabs a rope. Nia grabs the rescue *boat*.", HD, [c("hero", .3, pose="run", expr="angry", scale=1.2), c("friend", .65, pose="run", expr="angry", scale=1.2)], fx=[{"type": "speedLines"}]),
 L("kid", "Guys? The paddles don't *work* anymore!", SKYD, [c("kid", .5, pose="panic", expr="scared", scale=1.6)], fx=[pool(barges=2)], camera=CU),
 L(N, "Jay throws the rope from the dock. It *misses*.", HD, [c("hero", .4, pose="throw", expr="angry", scale=1.3)]),
 L(N, "Milo's boat goes round the edge. Faster. And *lower*.", SKYD, [], fx=[pool(barges=1, drain=.3)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. Milo is circling the *drain*.", SKYD, [], fx=[pool(barges=1, drain=.3)]),
 L(N, "Second throw. Milo *catches* it.", SKYD, [c("kid", .5, pose="cheer", expr="scared", scale=1.5)], fx=[pool(drain=.3)], sfx=[{"type": "ding"}]),
 L(N, "Jay and Nia pull. Hand over *hand*. Out of the spin.", HD, [c("hero", .3, pose="throw", expr="angry", scale=1.2), c("friend", .65, pose="throw", expr="angry", scale=1.2)]),
 L("bit", "Milo's safe. But Jay. The *tour group*.", HD, [c("bit", .5, expr="scared", scale=1.6)], camera=CU),
 L(N, "Thirteen hundred feet down. Twelve visitors and a guide. Water pouring into the *tunnels*.", RN, [c("scientist", .5, pose="panic", expr="scared", scale=1.4)], sfx=[{"type": "alarm"}]),
 L("scientist", "In 1980, there were fifty-five people working in that *mine*.", news("1980: 55 MINERS UNDERGROUND"), [c("bit", .8, expr="scared", scale=.9)]),
 L("scientist", "The water came roaring in. The lights went *out*.", RN, [c("scientist", .5, pose="idle", expr="scared", scale=1.7)]),
 L("bit", "And all fifty-five got out. *Every single one*.", RN, [c("bit", .5, expr="happy", scale=1.6)], ui={"type": "counter", "from": 0, "to": 55, "label": "MINERS WHO ESCAPED"}),
 L("scientist", "Six of them later got awards. For *heroism*.", RN, [c("scientist", .5, pose="point", expr="happy", scale=1.7)]),
 L(N, "Here, Bit connects to the mine's emergency *speakers*.", RN, [c("bit", .5, expr="angry", scale=1.6)]),
 L("bit", "Tour group. Listen to my voice. Turn *left*. Now *run*.", RN, [c("bit", .5, expr="angry", scale=1.8)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. Bit guides the tour group *out*.", RN, [c("bit", .5, expr="angry", scale=1.6)]),
 L(N, "Left. Right. Up the old ramp. The water is *behind* them.", RN, [c("scientist", .5, pose="run", expr="scared", scale=1.4)], fx=[{"type": "speedLines"}]),
 L(N, "Twelve visitors. One guide. Out the elevator *door*.", SD, town("scared", "run")),
 L("bit", "Everyone's out. *Everyone*.", SD, [c("bit", .5, expr="happy", scale=1.7)], sfx=[{"type": "powerup"}]),
 L(N, "Then they turn around. And look at the *lake*.", SKYK, town("shocked")),
 L(N, "There *is* no lake.", SKYK, [], fx=[pool(drain=1)], camera=PUSH),
 L(N, "Just mud. Fish flopping. A *bicycle* from 1994.", SKYK, [c("kid", .5, pose="point", expr="shocked", scale=1.4)], fx=[pool(drain=1)]),
 L("scientist", "In 1980, Lake Peigneur drained completely. In about *three hours*.", news("1980: LAKE GONE IN 3 HOURS"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("hero", "A whole lake. Down a hole the size of a *drill bit*.", SKYK, [c("hero", .5, pose="facepalm", expr="shocked", scale=1.9)], camera=CU),
 L(N, "Then, from the north end, a sound. Like a *train*.", SKYK, [], fx=[pool(drain=1, fall=True)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. A sound like a *train*.", SKYK, [], fx=[pool(drain=1, fall=True)]),
 L(N, "The canal to the river is flowing *backwards*. Into the empty lake.", SKYK, [], fx=[pool(drain=.9, fall=True)], sfx=[{"type": "whoosh"}]),
 L("scientist", "That happened in 1980 too. The canal from the Gulf *reversed*.", news("1980: THE CANAL RUNS BACKWARDS"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("bit", "Salt water poured in. For a while, there was a *waterfall*. Into the empty lake.", SKYK, [c("bit", .8, expr="shocked", scale=.9)], fx=[pool(drain=.8, fall=True)]),
 L("friend", "A waterfall. In *Louisiana*. That's flat as a pancake.", SKYK, [c("friend", .5, pose="shrug", expr="shocked", scale=1.8)], camera=CU),
 L(N, "Here, the river roars in. The lakebed starts to *fill*.", SKYK, [], fx=[pool(drain=.6, fall=True)]),
 L(N, "Mayor Doyle arrives. In *fishing boots*.", SKYK, [mayor("shocked", "idle")]),
 L("boss", "Is it... *coming back*?", SKYK, [mayor("shocked", "shrug")], camera=CU),
 L("scientist", "It is. But it won't be the *same* lake.", SKYK, [c("scientist", .5, pose="point", expr="neutral", scale=1.7)]),
 L("bit", "Jay. Something is coming *up* in the middle.", SKYK, [c("bit", .5, expr="shocked", scale=1.6)], fx=[pool(drain=.4)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. Something is coming *up*.", SKYK, [], fx=[pool(drain=.4)]),
 L(N, "*Pop*. A barge. Then *another*.", HD, [], fx=[pool(level=1150, barges=3)], sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("scientist", "1980 again. Days later, nine of the eleven barges *popped back up*.", news("1980: NINE BARGES RETURN"), [c("bit", .8, expr="grin", scale=.9)]),
 L("hero", "From *thirteen hundred feet* down?", HD, [c("hero", .5, pose="shrug", expr="shocked", scale=1.9)], camera=CU),
 L("bit", "Like corks. Released when the water *settled*.", HD, [c("bit", .5, expr="smug", scale=1.6)], fx=[pool(level=1150, barges=2)]),
 L(N, "And then Milo screams. A *happy* scream.", HD, [c("kid", .5, pose="cheer", expr="grin", scale=1.6)]),
 L("kid", "My PADDLEBOAT! It *came back*!", HD, [c("kid", .5, pose="cheer", expr="grin", scale=1.9)], camera=CU, sfx=[{"type": "powerup"}]),
 L("scientist", "And Lake Peigneur? It refilled. But with *salt* water.", HD, [c("scientist", .5, pose="point", expr="neutral", scale=1.7)]),
 L("bit", "A shallow freshwater lake became a deep, salty *one*. Different fish. Different *everything*.", HD, [c("bit", .5, expr="think", scale=1.6)], ui=card("LAKE PEIGNEUR, AFTER", "DEEPER AND SALTY", "#2F7BFF")),
 L(N, "Then a black car pulls up. Logo on the door: *Rig 7 Drilling*.", SD, [c("owner", .5, pose="idle", expr="neutral", scale=1.7)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. The drilling company *arrives*.", SD, [c("owner", .5, pose="idle", expr="neutral", scale=1.7)]),
 L("owner", "We're very sorry. But nobody knows *exactly* what went wrong.", SD, [c("owner", .5, pose="shrug", expr="sad", scale=1.8)], camera=CU),
 L("scientist", "That's what they said in 1980. And they were *right*.", SD, [c("scientist", .5, pose="point", expr="neutral", scale=1.7)]),
 L("bit", "Federal investigators never pinned down the *exact* cause.", news("1981 REPORT: CAUSE UNCLEAR"), [c("bit", .8, expr="think", scale=.9)]),
 L("bit", "But Texaco and the drilling company paid the mine's owners about forty-five million *dollars*.", SD, [c("bit", .5, expr="smug", scale=1.6)], ui={"type": "counter", "from": 0, "to": 45, "prefix": "$", "suffix": "M", "label": "PAID, 1980s"}),
 L("scientist", "And the mine? It never reopened *underground*. It closed for good in 1986.", SD, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)]),
 L("boss", "So who pays for *our* lake?", SD, [mayor("angry", "point")], camera=CU),
 L("owner", "We do. Every *dock*. Every *paddleboat*.", SD, [c("owner", .5, pose="idle", expr="sad", scale=1.8)], ui=card("RIG 7 DRILLING", "PAYS FOR EVERYTHING", "#2FBF71")),
 L(N, "In spring, the town holds a vote. A new name for the salty *lake*.", SKYD, town("happy", "cheer")),
 L(N, "The winner, by one vote: *Lake Milo*.", HD, [c("kid", .5, pose="cheer", expr="grin", scale=1.8)], ui=card("NEW NAME", "LAKE MILO", "#FFD400"), sfx=[{"type": "powerup"}]),
 L("bit", "My new rule. Before you drill under a lake, check what's under the *lake*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "CHECK UNDER THE LAKE.")),
 end("Follow for a new What if every day."),
]

parts = [("Rig 7", p1), ("Peigneur", p2), ("The Whirlpool", p3), ("The Mine", p4),
         ("No Lake", p5), ("The Waterfall", p6), ("Pop", p7), ("Lake Milo", p8)]

series = {
 "title": "What If Your Lake Drained Into a Hole in One Afternoon?",
 "rubric": "what-if: disaster (real history)", "voiceEngine": "kokoro", "mood": "mystery", "seed": 9400, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO", "owner": "RIG 7 DRILLING"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If Your Lake Drained in One Afternoon?", "What If a Salt Mine Was Under Your Lake?", "What If a Whirlpool Ate 11 Barges?",
         "What If 55 Miners Had Minutes to Escape?", "What If a Lake Vanished in 3 Hours?", "What If a Canal Ran Backwards?",
         "What If Sunken Barges Popped Back Up?", "What If Nobody Knew Why?"]
blurbs = [
 "A drilling rig, a shallow lake, and water that starts to spin. On November 20, 1980, Lake Peigneur in Louisiana vanished.",
 "Lake Peigneur, 1980: a Texaco-contracted rig drilled into the Diamond Crystal salt mine under a lake only about 10 feet deep.",
 "The lake water dissolved the salt and the hole kept widening: a whirlpool swallowed the rig, eleven barges, a tugboat and 65 acres.",
 "All 55 people working in the Diamond Crystal salt mine got out as the lake poured in. Six later got awards for heroism.",
 "Lake Peigneur drained completely in about three hours. Then came a sound like a train.",
 "The canal reversed and salt water poured into the empty lake, briefly making a waterfall in flat Louisiana.",
 "Days after the Lake Peigneur disaster, nine of the eleven sunken barges popped back up. The lake came back salty.",
 "Investigators never pinned down the exact cause. Texaco and the drilling company paid about $45 million; the mine closed in 1986.",
]
tags = ["what if", "lake peigneur", "1980", "louisiana", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 🌀 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #lakepeigneur #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If Your Lake Drained in One Afternoon? (Full Story)",
    "description": "On November 20, 1980, an oil rig drilled into a salt mine under Lake Peigneur, Louisiana, and the whole lake drained into a giant whirlpool in about three hours. What if it happened to your lake?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #lakepeigneur #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*LAKE* VANISHED?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "sky", "time": "day"},
 "fx": [{"type": "whirlpool", "x": 360, "level": 1050, "barges": 5}],
 "cast": [{"id": "kid", "x": 0.93, "pose": "panic", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "point", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 14]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
