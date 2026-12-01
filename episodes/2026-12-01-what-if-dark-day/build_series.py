"""Writes series.json + metadata.json + full/thumb.json for "What if the sky went dark at noon today?" (8 parts).
Real basis: New England's Dark Day, 19 May 1780 (candles at noon, Maine to New Jersey, Abraham Davenport's
"bring candles"), solved in 2007 by tree rings: smoke from a 1780 wildfire in Algonquin, Ontario (McMurry et al.,
Int. J. Wildland Fire 16:266-270). The town and its 2026 fire are fiction; nobody is hurt. See sources.md.
Run: python3 episodes/2026-12-01-what-if-dark-day/build_series.py"""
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

SKYR = {"type": "sky", "time": "red"}; SR = {"type": "street", "time": "red"}
DARK = [{"type": "vignette", "color": "#000000"}]
def candles(*xs): return [{"type": "glow", "x": x, "y": 1250, "r": 90} for x in xs]

p1 = [
 L(N, "What if the sky went *dark* at noon today?", SN, [c("hero", .5, pose="point", expr="shocked", scale=1.3)], fx=DARK, camera=PUSH, sfx=[{"type": "riser"}]),
 L(N, "Tuesday. Ten a.m. A normal, sunny *morning*.", SD, town("happy")),
 L(N, "Jay walks Bit outside. Bit runs on *sunlight*.", SD, [c("hero", .35, pose="walk", expr="happy", scale=1.3), c("bit", .7, expr="happy", scale=.8)]),
 L("bit", "Solar battery: one hundred percent. I feel *amazing*.", SD, [c("bit", .5, expr="happy", scale=1.7)], ui={"type": "counter", "from": 97, "to": 100, "suffix": "%", "label": "BIT'S BATTERY"}),
 L(N, "Then the sky turns a strange *yellow*.", SR, [c("hero", .5, pose="idle", expr="neutral", scale=1.4)], sfx=[{"type": "whoosh"}]),
 L(N, "Eleven a.m. The yellow turns *brown*.", SKYR, [], fx=[{"type": "vignette", "color": "#3A1A00"}]),
 L("hero", "Bit, is that a storm?", SR, [c("hero", .3, pose="point", expr="neutral", scale=1.4), c("bit", .74, expr="think", scale=.9)]),
 L("bit", "No clouds on radar. No storm. *Nothing*.", ph([{"from": "sys", "text": "Weather: clear skies"}]), [], sfx=[{"type": "tick"}]),
 L(N, "Twelve noon. The sun is gone.", SN, town("scared"), fx=DARK, camera=SHAKE, sfx=[{"type": "boom"}]),
 L(N, "Streetlights switch on. At *lunchtime*.", SN, [], fx=DARK, sfx=[{"type": "ding"}]),
 L(N, "Every phone in town lights *up*.", lock("12:01", ("TOWN CHAT", "WHY IS IT NIGHT??"), ("NEWS", "Sky goes dark across the region")), [], sfx=[{"type": "buzz"}, {"type": "ding", "at": .3}]),
 L("hero", "Is it an *eclipse*?", SN, [c("hero", .5, pose="shrug", expr="scared", scale=1.9)], camera=CU),
 L("bit", "Checked. No eclipse today. Or this *year*.", SN, [c("bit", .5, expr="shocked", scale=1.7)], ui=card("ECLIPSE TODAY?", "NONE", "#FF4A3D")),
 L(N, "The birds stop singing. Then the night birds *start*.", SN, [], fx=DARK, sfx=[{"type": "tick"}]),
 L("kid", "Grandpa, why is it *night*?", SN, [c("kid", .3, pose="point", expr="scared", scale=1.4), c("scientist", .72, pose="think", expr="neutral", scale=1.4, facing=-1)]),
 L("scientist", "Milo... I've read about this. Once. From *1780*.", SN, [c("scientist", .5, pose="think", expr="shocked", scale=1.8)], camera=CU),
 L(N, "And Bit's battery starts to *drop*.", SN, [c("bit", .5, expr="sad", scale=1.6)], ui={"type": "counter", "from": 100, "to": 92, "suffix": "%", "label": "BIT'S BATTERY"}, sfx=CLIFF),
 L("bit", "Jay? No sun means no *Bit*.", SN, [c("bit", .5, expr="dim", scale=1.7)], camera=PUSH),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. At noon, the sky went *black*.", SN, town("scared"), fx=DARK),
 L(N, "Twelve fifteen. It's darker than a cloudy *midnight*.", SN, [c("hero", .5, pose="idle", expr="scared", scale=1.4)], fx=DARK),
 L(N, "Flowers in the park fold their *petals*.", SN, [], fx=DARK, sfx=[{"type": "tick"}]),
 L(N, "A rooster crows. At *noon*.", SN, [c("kid", .5, pose="point", expr="shocked", scale=1.5)], sfx=[{"type": "alarm"}]),
 L(N, "The town chat goes *wild*.", ph([{"from": "them", "name": "Dave", "text": "END OF THE WORLD"}, {"from": "them", "name": "Kim", "text": "aliens. 100% aliens"}, {"from": "them", "name": "Ray", "text": "selling my flashlight $500"}]), [], sfx=[{"type": "ding"}, {"type": "ding", "at": .3}, {"type": "ding", "at": .6}]),
 L("friend", "Five hundred dollars for a *flashlight*?", SN, [c("friend", .5, pose="phone", expr="angry", scale=1.8)], camera=CU),
 L(N, "The store sells out of candles in ten *minutes*.", STORE, [c("hero", .5, pose="shrug", expr="sad", scale=1.4)], ui=card("CANDLES", "SOLD OUT", "#FF4A3D")),
 L("bit", "Battery: eighty-one percent. I'm *fine*. Mostly.", SN, [c("bit", .5, expr="dim", scale=1.6)], ui={"type": "counter", "from": 88, "to": 81, "suffix": "%", "label": "BIT'S BATTERY"}),
 L("hero", "Bit, save power. Stop *talking*.", SN, [c("hero", .3, pose="point", expr="neutral", scale=1.4), c("bit", .74, expr="sad", scale=.9)]),
 L("bit", "I can't stop talking. It's my *best* feature.", SN, [c("bit", .5, expr="smug", scale=1.7)]),
 L(N, "Grandpa Ezra digs out an old history *book*.", SN, [c("scientist", .5, pose="sit", expr="neutral", scale=1.6)], fx=candles(540)),
 L("scientist", "May nineteenth, 1780. New England went dark at *noon*.", news("MAY 19, 1780: DARK DAY"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("scientist", "From Maine to New Jersey. Candles at *lunch*.", SN, [c("scientist", .5, pose="point", expr="neutral", scale=1.8)], fx=candles(300, 780), camera=CU),
 L("kid", "Did they find out *why*?", SN, [c("kid", .5, pose="idle", expr="scared", scale=1.8)]),
 L("scientist", "Not for two hundred twenty-seven *years*.", SN, [c("scientist", .5, pose="shrug", expr="sad", scale=1.8)], ui={"type": "counter", "from": 0, "to": 227, "label": "YEARS TO SOLVE IT"}),
 L(N, "Then the mayor calls an emergency *meeting*.", lock("12:40", ("CITY HALL", "Emergency meeting. 1 p.m. Everyone.")), [], sfx=[{"type": "alarm"}]),
 L(N, "And Mayor Doyle walks in wearing *this*.", SN, [masked(.5, 1.9)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. Darkness at noon. An emergency *meeting*.", SN, [masked(.5, 1.6)]),
 L(N, "City hall. Candles. Fifty scared *people*.", SN, town("scared"), fx=candles(200, 540, 880)),
 L("boss", "The gas mask is for *safety*. Nobody laugh.", SN, [masked(.5, 1.8, pose="point")], camera=CU),
 L(N, "Nobody laughs. Milo laughs. Then *everyone* laughs.", SN, town("grin", "cheer"), sfx=[{"type": "ding"}]),
 L("boss", "We cancel everything. Schools. Shops. Everyone goes *home*.", SN, [masked(.5, 1.7, pose="panic")], ui=card("PLAN A", "EVERYBODY HIDE", "#FF4A3D")),
 L(N, "Grandpa Ezra stands up. Slowly.", SN, [c("scientist", .5, pose="idle", expr="neutral", scale=1.7)], fx=candles(540)),
 L("scientist", "In 1780, Connecticut's lawmakers wanted to *adjourn*.", news("CONNECTICUT, 1780"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "They thought it was the *end* of the world.", SN, [c("scientist", .5, pose="shrug", expr="sad", scale=1.8)], camera=CU),
 L("scientist", "One man, Abraham Davenport, said: bring in *candles*.", SN, [c("scientist", .5, pose="point", expr="grin", scale=1.8)], fx=candles(300, 780)),
 L("scientist", "If it's the end, let me do my *duty*.", SN, [c("scientist", .5, pose="idle", expr="happy", scale=1.8)], ui=card("\"BRING IN CANDLES\"", "ABRAHAM DAVENPORT, 1780")),
 L(N, "The room goes *quiet*.", SN, town("neutral"), fx=candles(200, 540, 880)),
 L("friend", "So we keep going. Just with *candles*.", SN, [c("friend", .5, pose="point", expr="happy", scale=1.8)]),
 L(N, "Mask off. The mayor thinks. Mask *back on*.", SN, [masked(.5, 1.8, pose="think")], sfx=[{"type": "ding"}]),
 L("boss", "Fine. Plan B. Candles. Everything stays *open*.", SN, [masked(.5, 1.7, pose="cheer")], ui=card("PLAN B", "CANDLES. STAY OPEN.", "#2FBF71")),
 L(N, "The town claps. The candles *flicker*.", SN, town("happy", "cheer"), fx=candles(200, 540, 880), sfx=[{"type": "powerup"}]),
 L("bit", "Battery: sixty-five. Nobody clap for *me*?", SN, [c("bit", .5, expr="dim", scale=1.6)], ui={"type": "counter", "from": 72, "to": 65, "suffix": "%", "label": "BIT'S BATTERY"}),
 L(N, "Then every light in city hall goes *out*.", SN, [], fx=DARK + [{"type": "glitch"}], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. City hall candles. Then the power *died*.", SN, [], fx=DARK),
 L(N, "Only the candles are left. And Bit's *eyes*.", SN, [c("bit", .5, expr="neutral", scale=1.6)], fx=candles(250, 830)),
 L("bit", "Good news. I'm a *flashlight* now.", SN, [c("bit", .5, expr="happy", scale=1.7)], sfx=[{"type": "powerup"}]),
 L("bit", "Bad news. A flashlight that runs out at *zero*.", SN, [c("bit", .5, expr="dim", scale=1.6)], ui={"type": "counter", "from": 60, "to": 54, "suffix": "%", "label": "BIT'S BATTERY"}),
 L(N, "Jay steps outside. And *sniffs*.", SN, [c("hero", .5, pose="idle", expr="neutral", scale=1.8)], camera=CU),
 L("hero", "Bit... does it smell like a *campfire*?", SN, [c("hero", .3, pose="think", expr="neutral", scale=1.4), c("bit", .74, expr="think", scale=.9)]),
 L("bit", "Air sensor says: smoke. Tiny *ash* particles.", SN, [c("bit", .5, expr="shocked", scale=1.7)], ui=card("AIR CHECK", "SMOKE DETECTED", "#FF8A3D")),
 L("friend", "Smoke? But nothing is burning *here*.", SN, [c("friend", .5, pose="shrug", expr="neutral", scale=1.8)]),
 L(N, "Grandpa Ezra turns the page of his *book*.", SN, [c("scientist", .5, pose="sit", expr="neutral", scale=1.6)], fx=candles(540)),
 L("scientist", "In 2007, scientists finally solved 1780. With *tree rings*.", news("2007: MYSTERY SOLVED"), [c("bit", .8, expr="happy", scale=.9)]),
 L("scientist", "Old trees in Ontario had fire *scars* from 1780.", SN, [c("scientist", .5, pose="point", expr="grin", scale=1.8)], camera=CU),
 L("scientist", "A huge wildfire. Hundreds of miles *away*.", SKYR, [], fx=[{"type": "vignette", "color": "#3A1A00"}]),
 L("scientist", "Its smoke, plus fog and clouds, blocked the *sun*.", SKYR, [c("scientist", .5, pose="idle", expr="neutral", scale=1.0, depth=.3)], fx=DARK),
 L("hero", "So somewhere, a forest is burning. *Right now*.", SN, [c("hero", .5, pose="point", expr="shocked", scale=1.9)], camera=PUSH),
 L("kid", "Is it coming *here*?", SN, [c("kid", .5, pose="idle", expr="scared", scale=1.9)], camera=CU),
 L(N, "Nobody answers. Because nobody *knows*.", SN, town("scared"), fx=candles(540)),
 L("bit", "Battery: nine percent. Jay... I can't *fly*.", SN, [c("bit", .5, expr="dim", scale=1.6, lift=0)], ui={"type": "counter", "from": 19, "to": 9, "suffix": "%", "label": "BIT'S BATTERY"}, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. The darkness is smoke. From *somewhere*.", SKYR, [], fx=DARK),
 L(N, "Bit can't fly. So Jay *carries* him.", SN, [c("hero", .5, pose="walk", expr="neutral", scale=1.4), c("bit", .62, expr="dim", scale=.6, lift=280)]),
 L("bit", "This is humiliating. Also *comfy*.", SN, [c("bit", .5, expr="smug", scale=1.7)]),
 L(N, "Nia opens a wind map. On her last *bar*.", ph([{"from": "sys", "text": "Wind: from the north, 25 mph"}]), [], sfx=[{"type": "ding"}]),
 L("friend", "The wind comes from the north. All *day*.", SN, [c("friend", .5, pose="phone", expr="neutral", scale=1.8)]),
 L(N, "They follow the line north. Five hundred *miles*.", {"type": "space"}, [], ui=card("500 MILES NORTH", "A FOREST FIRE")),
 L(N, "A forest fire. Deep in empty *woods*.", SKYR, [], fx=[{"type": "vignette", "color": "#3A1A00"}], sfx=[{"type": "whoosh"}]),
 L("hero", "Is anybody *there*?", SN, [c("hero", .5, pose="idle", expr="scared", scale=1.9)], camera=CU),
 L(N, "Nia finds the news. Fire crews are *on it*.", news("FIRE: CREWS ON SCENE"), [c("bit", .8, expr="happy", scale=.9)]),
 L(N, "The area is empty. Nobody is *hurt*.", news("NO ONE HURT"), [c("bit", .8, expr="happy", scale=.9)], sfx=[{"type": "powerup"}]),
 L("friend", "So it's not coming here. It's just the *smoke*.", SN, [c("friend", .5, pose="cheer", expr="happy", scale=1.8)]),
 L("hero", "And smoke goes when the wind *turns*.", SN, [c("hero", .5, pose="point", expr="happy", scale=1.8)]),
 L(N, "Jay runs back to tell Grandpa. And *stops*.", SN, [c("hero", .5, pose="run", expr="neutral", scale=1.4)], fx=[{"type": "speedLines"}]),
 L(N, "Grandpa Ezra is alone. Shouting one *name*.", SN, [c("scientist", .5, pose="panic", expr="scared", scale=1.8)], camera=SHAKE),
 L("scientist", "Milo! *MILO*!", SN, [c("scientist", .5, pose="panic", expr="scared", scale=2.0)], camera=SHAKE, sfx=[{"type": "alarm"}]),
 L(N, "In the dark, Milo is *gone*.", SN, [], fx=DARK, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. In the smoke and dark, Milo *disappeared*.", SN, [], fx=DARK),
 L(N, "The whole town grabs candles. And *searches*.", SN, town("scared"), fx=candles(150, 400, 650, 900)),
 L("hero", "Bit. Brightest eyes. *Please*.", SN, [c("hero", .3, pose="point", expr="scared", scale=1.4), c("bit", .74, expr="dim", scale=.9)]),
 L("bit", "Brightest eyes means five minutes. Then *nothing*.", SN, [c("bit", .5, expr="sad", scale=1.6)], ui={"type": "counter", "from": 8, "to": 3, "suffix": "%", "label": "BIT'S BATTERY"}),
 L("hero", "Then make them count.", SN, [c("hero", .5, pose="idle", expr="angry", scale=1.9)], camera=CU),
 L(N, "Bit shines. The park. The school. The old *bridge*.", SN, [c("bit", .5, expr="neutral", scale=1.4)], fx=[{"type": "glow", "x": 540, "y": 900, "r": 260}]),
 L("scientist", "The oak. He loves the old *oak tree*.", SN, [c("scientist", .5, pose="point", expr="scared", scale=1.8)], camera=CU),
 L(N, "Under the oak, a small voice. *Crying*.", SN, [c("kid", .5, pose="sit", expr="sad", scale=1.6)], fx=candles(540)),
 L("kid", "I wanted to see the tree's *rings*.", SN, [c("kid", .5, pose="sit", expr="sad", scale=1.8)], camera=CU),
 L("kid", "So it remembers *today*.", SN, [c("kid", .5, pose="sit", expr="neutral", scale=1.8)]),
 L(N, "Grandpa Ezra sits down. Right in the *dirt*.", SN, [c("scientist", .35, pose="sit", expr="sad", scale=1.4), c("kid", .65, pose="sit", expr="sad", scale=1.2, facing=-1)]),
 L("scientist", "My father planted this tree. When I was *born*.", SN, [c("scientist", .5, pose="sit", expr="happy", scale=1.8)], camera=CU),
 L("scientist", "One day, it'll remember today. And *you*.", SN, [c("scientist", .35, pose="sit", expr="happy", scale=1.4), c("kid", .65, pose="sit", expr="happy", scale=1.2, facing=-1)], sfx=[{"type": "powerup"}]),
 L(N, "Milo takes his hand. They walk *home*.", SN, [c("scientist", .4, pose="walk", expr="happy", scale=1.3), c("kid", .58, pose="walk", expr="happy", scale=1.0)], fx=candles(540)),
 L("bit", "Found him. Battery: one *percent*.", SN, [c("bit", .5, expr="dim", scale=1.6)], ui={"type": "counter", "from": 3, "to": 1, "suffix": "%", "label": "BIT'S BATTERY"}),
 L(N, "Then Bit's eyes go *out*.", SN, [c("bit", .5, expr="off", scale=1.6)], fx=DARK, sfx=[{"type": "powerdown"}, {"type": "hit", "at": .6}]),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. Milo is safe. But Bit went *dark*.", SN, [c("bit", .5, expr="off", scale=1.6)], fx=DARK),
 L(N, "Jay holds Bit. Heavy. Cold. *Silent*.", SN, [c("hero", .5, pose="sit", expr="sad", scale=1.6)], fx=candles(540)),
 L("hero", "He'll wake up. When the sun comes *back*.", SN, [c("hero", .5, pose="sit", expr="sad", scale=1.8)], camera=CU),
 L("friend", "And if the sun doesn't come back *tomorrow*?", SN, [c("friend", .5, pose="idle", expr="scared", scale=1.8)]),
 L(N, "Jay doesn't answer. He looks at the *candles*.", SN, [c("hero", .5, pose="idle", expr="neutral", scale=1.6)], fx=candles(250, 540, 830)),
 L("hero", "Bring in candles. Do your *duty*.", SN, [c("hero", .5, pose="point", expr="angry", scale=1.9)], camera=PUSH),
 L(N, "So the town does what 1780 *did*.", SN, town("neutral"), fx=candles(150, 400, 650, 900)),
 L(N, "The bakery bakes. By *candlelight*.", STORE, [c("friend", .5, pose="cheer", expr="happy", scale=1.4)], fx=candles(300, 780)),
 L(N, "The school holds class. In the *gym*.", SN, [c("kid", .3, pose="sit", expr="happy", scale=1.2), c("scientist", .7, pose="point", expr="grin", scale=1.3, facing=-1)], fx=candles(540)),
 L(N, "Grandpa Ezra teaches the Dark Day of *1780*.", news("CLASS: DARK DAY 1780"), [c("bit", .8, expr="off", scale=.9)]),
 L(N, "The mayor directs traffic. In his gas *mask*.", SN, [masked(.5, 1.7, pose="point")], sfx=[{"type": "ding"}]),
 L("boss", "Slow down! It's *night*. At three p.m.!", SN, [masked(.5, 1.8, pose="panic")], camera=CU),
 L(N, "Main Street glows. A thousand little *flames*.", SN, town("happy"), fx=candles(100, 300, 500, 700, 900)),
 L(N, "Jay sits on the curb. Bit in his *lap*.", SN, [c("hero", .5, pose="sit", expr="sad", scale=1.6)], fx=candles(540)),
 L(N, "Eleven p.m. Nia runs up. *Phone* in hand.", SN, [c("friend", .5, pose="run", expr="shocked", scale=1.6)], fx=[{"type": "speedLines"}]),
 L("friend", "Jay! The wind. The wind just *changed*.", SN, [c("friend", .5, pose="point", expr="grin", scale=1.9)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss the finale."),
]

p8 = [
 recap("Final part. Bit is dark. But the wind *changed*.", SN, [c("friend", .5, pose="point", expr="grin", scale=1.8)]),
 L(N, "All night, the wind blows the smoke *away*.", SKYK, [], sfx=[{"type": "whoosh"}]),
 L(N, "Five a.m. The sky turns *gray*.", SKYK, [c("hero", .5, pose="idle", expr="neutral", scale=1.0, depth=.3)]),
 L(N, "Six a.m. The first *sunbeam*.", SD, [], fx=[{"type": "glow", "x": 540, "y": 700, "r": 300}], sfx=[{"type": "powerup"}]),
 L(N, "It lands on Bit's solar *panel*.", SD, [c("bit", .5, expr="off", scale=1.6)], fx=[{"type": "glow", "x": 540, "y": 1000, "r": 200}]),
 L(N, "One percent. Two. *Five*.", SD, [c("bit", .5, expr="dim", scale=1.6)], ui={"type": "counter", "from": 0, "to": 5, "suffix": "%", "label": "BIT'S BATTERY"}, sfx=[{"type": "ding"}]),
 L("bit", "Jay? Why are you *crying*?", SD, [c("bit", .5, expr="happy", scale=1.7)], camera=CU),
 L("hero", "I'm not crying. It's the *smoke*.", SD, [c("hero", .5, pose="cheer", expr="grin", scale=1.9)], sfx=[{"type": "powerup"}]),
 L("bit", "The smoke is gone, Jay. I *checked*.", SD, [c("bit", .5, expr="smug", scale=1.7)]),
 L(N, "The fire up north is out. *Nobody* was hurt.", news("FIRE OUT. ALL SAFE."), [c("bit", .8, expr="happy", scale=.9)]),
 L(N, "The town cheers. In daylight. *Finally*.", SD, town("grin", "cheer"), sfx=[{"type": "ding"}]),
 L(N, "Mayor Doyle takes off the mask. For *good*.", SD, [c("boss", .5, pose="cheer", expr="happy", scale=1.9)], camera=CU),
 L(N, "Then he hands Grandpa one *candle*.", SD, [c("boss", .3, pose="idle", expr="happy", scale=1.4), c("scientist", .72, pose="idle", expr="grin", scale=1.4, facing=-1)]),
 L(N, "Under the old oak, Milo plants a new *tree*.", SD, [c("kid", .5, pose="sit", expr="happy", scale=1.6)]),
 L("kid", "In two hundred years, it'll remember *today*.", SD, [c("kid", .5, pose="point", expr="grin", scale=1.9)], camera=CU),
 L("bit", "And I'll remember to carry a *power bank*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "ALWAYS CARRY A POWER BANK")),
 end("Follow for a new What if every day."),
]

parts = [("Noon Night", p1), ("Not an Eclipse", p2), ("Bring In Candles", p3), ("The Smell", p4),
         ("500 Miles North", p5), ("Milo", p6), ("A Thousand Candles", p7), ("Sunrise", p8)]

series = {
 "title": "What If the Sky Went Dark at Noon Today?",
 "rubric": "what-if: disaster (real history)", "mood": "wonder", "seed": 8000, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If the Sky Went Dark at Noon?", "What If It Was Night at Lunchtime?", "What If Your Town Had to Use Candles?",
         "What If the Darkness Was Smoke?", "What If a Fire 500 Miles Away Hid the Sun?", "What If a Kid Got Lost in the Dark?",
         "What If a Whole Town Lit Candles?", "What If the Sun Came Back?"]
blurbs = [
 "At noon on a sunny Tuesday the sky turns yellow, then brown, then black. No storm. No eclipse. On May 19, 1780, this really happened in New England.",
 "Roosters crow at noon and candles sell out. Grandpa Ezra finds the Dark Day of 1780: candles at lunch from Maine to New Jersey.",
 "In 1780, Connecticut lawmakers wanted to stop. Abraham Davenport said: bring in candles. The town decides what to do.",
 "Bit smells smoke. In 2007, tree rings solved the 1780 Dark Day: smoke from a huge wildfire in Ontario hid the sun.",
 "The wind blows from the north. Five hundred miles away, a forest fire burns where nobody lives. Then Milo goes missing.",
 "The town searches with candles. Bit spends his last battery to find Milo under Grandpa's old oak tree.",
 "Bit is dark. So the town does what 1780 did: bakery, school and traffic by candlelight. Then the wind changes.",
 "The smoke blows away, the sun comes back and Bit wakes up. Milo plants a tree that will remember the day.",
]
tags = ["what if", "dark day 1780", "new england dark day", "wildfire smoke", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 🌑 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #darkday #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If the Sky Went Dark at Noon Today? (Full Story)",
    "description": "On May 19, 1780, New England went dark at noon. People lit candles at lunch, and the mystery was solved only in 2007, with tree rings: smoke from a huge wildfire. What if it happened today?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #darkday #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "NIGHT AT *NOON*?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "street", "time": "night"},
 "cast": [{"id": "bossMask", "x": 0.93, "pose": "panic", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "point", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 9]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
