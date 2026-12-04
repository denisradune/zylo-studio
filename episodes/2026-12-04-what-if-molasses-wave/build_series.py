"""Writes series.json + metadata.json + full/thumb.json for "What if a wave of syrup hit your street?" (8 parts).
Real basis: the Great Molasses Flood, Boston, 15 Jan 1919 (2.3M gallons, wave up to 25 ft at 35 mph, tank painted
brown to hide leaks, cold made it thicker - Sharp et al. 2016, cleanup with fireboat seawater and sand, engineers sign
and seal plans afterwards). The town, its tank and the 2026 flood are fiction; nobody is hurt. See sources.md.
Run: python3 episodes/2026-12-04-what-if-molasses-wave/build_series.py"""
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
HD = {"type": "harbor", "time": "day"}; HK = {"type": "harbor", "time": "dusk"}; HN = {"type": "harbor", "time": "night"}
def tank(**kw): return {"type": "tank", "x": kw.pop("x", 760), "scale": kw.pop("scale", .8), "label": "SWEETWATER", "back": True, **kw}
def flood(level=1500, **kw): return {"type": "flood", "level": level, **kw}
def stress(a, b): return {"type": "counter", "from": a, "to": b, "suffix": "%", "label": "TANK STRESS"}
def mayor(expr="happy", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)
GOO = [{"type": "riser"}, {"type": "boom", "at": .8}]

p1 = [
 L(N, "What if a *wave of syrup* hit your street?", SD, [c("hero", .3, pose="point", expr="shocked", scale=1.3)], fx=[tank(x=760), flood(1560, wave=True)], camera=PUSH, sfx=[{"type": "riser"}, {"type": "whoosh", "at": .5}]),
 L(N, "January. Last night was *freezing*.", SN, [c("hero", .5, pose="idle", expr="sleepy", scale=1.4)], fx=[{"type": "snow"}]),
 L(N, "Today? Weirdly warm. Everyone's in *T-shirts*.", SD, town("happy", "cheer")),
 L("bit", "Fifty degrees in January. My sensors are *confused*.", SD, [c("bit", .5, expr="think", scale=1.7)], ui=card("TODAY", "+50°F IN JANUARY", "#FF8A3D")),
 L(N, "Down by the harbor stands the old Sweetwater *tank*.", HD, [c("hero", .25, pose="walk", expr="neutral", scale=1.1)], fx=[tank(x=700, scale=.9)]),
 L(N, "Five stories tall. Full of *syrup*.", HD, [], fx=[tank(x=540, scale=1.1)], ui=card("SWEETWATER TANK", "2 MILLION GALLONS", "#2F7BFF")),
 L("hero", "Bit. Why is the tank... *sweating*?", HD, [c("hero", .22, pose="point", expr="neutral", scale=1.3), c("bit", .4, expr="think", scale=.8)], fx=[tank(x=740, streaks=True)]),
 L("bit", "That's not sweat. That's *leaking*.", HD, [c("bit", .3, expr="shocked", scale=1.2)], fx=[tank(x=740, streaks=True)], camera=CU),
 L(N, "Brown streaks. Running down every *seam*.", HD, [], fx=[tank(x=540, scale=1.1, streaks=True)], camera=PUSH, sfx=[{"type": "tick"}]),
 L(N, "Then Mayor Doyle walks by. Eating a *pancake*.", HD, [mayor("happy", "walk", .3, 1.3)], fx=[tank(x=780, streaks=True)]),
 L("boss", "Relax, kids. It's just *syrup*.", HD, [mayor("smug", "point", .5, 1.8)], camera=CU),
 L(N, "Grandpa Ezra stops. And goes *pale*.", HD, [c("scientist", .5, pose="idle", expr="shocked", scale=1.8)], camera=CU),
 L("scientist", "Just syrup? Boston said that. In *1919*.", HD, [c("scientist", .3, pose="point", expr="scared", scale=1.4)], fx=[tank(x=780, streaks=True)]),
 L(N, "And from inside the tank comes a long, low *groan*.", HD, [c("bit", .3, expr="shocked", scale=1.0)], fx=[tank(x=740, streaks=True, bulge=.4)], ui=stress(58, 64), camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. A leaking tank. A groan from *inside*.", HD, [], fx=[tank(x=540, scale=1.1, streaks=True, bulge=.4)]),
 L("scientist", "January fifteenth, 1919. Boston's North *End*.", news("BOSTON, JAN 15, 1919"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "A tank fifty feet tall. Ninety feet *wide*.", HD, [c("scientist", .25, pose="point", expr="neutral", scale=1.2)], fx=[tank(x=700, scale=1.0)]),
 L("scientist", "Two point three million gallons of *molasses*.", HD, [], fx=[tank(x=540, scale=1.1)], ui={"type": "counter", "from": 0, "to": 2300000, "label": "GALLONS OF MOLASSES"}),
 L("kid", "Molasses? Like the stuff in *cookies*?", HD, [c("kid", .5, pose="point", expr="happy", scale=1.8)]),
 L("scientist", "Same stuff, Milo. And that tank *leaked*, too.", HD, [c("scientist", .5, pose="idle", expr="sad", scale=1.8)], camera=CU),
 L("scientist", "So the owners painted it brown. To *hide* the leaks.", HD, [], fx=[tank(x=540, scale=1.1, painted=True)], ui=card("THE \"FIX\"", "PAINT IT BROWN", "#FF4A3D")),
 L("friend", "They *painted* over it? That's not a fix!", HD, [c("friend", .5, pose="shrug", expr="angry", scale=1.8)], camera=CU),
 L("scientist", "Then came a warm day in *January*.", SD, [c("scientist", .5, pose="idle", expr="neutral", scale=1.6)], ui=card("BOSTON 1919", "WARM DAY IN JANUARY", "#FF8A3D")),
 L(N, "Just like *today*.", SD, town("scared"), camera=PUSH, sfx=[{"type": "hit"}]),
 L("bit", "Tank stress rising. Seventy-one *percent*.", HD, [c("bit", .3, expr="shocked", scale=1.0)], fx=[tank(x=760, streaks=True, bulge=.5)], ui=stress(64, 71)),
 L("boss", "Kids. It's *syrup*. What's it gonna do?", HD, [mayor("smug", "shrug", .5, 1.8)]),
 L("scientist", "Mayor. That day, the tank *burst*.", HD, [c("scientist", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L("scientist", "Twenty-one people never came home.", SN, [c("scientist", .5, pose="idle", expr="sad", scale=1.6)], fx=DARK),
 L(N, "Nobody says a word.", HD, town("sad")),
 L(N, "Then, with a crack like a *gunshot*, a rivet flies off.", HD, [], fx=[tank(x=540, scale=1.1, streaks=True, bulge=.8)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. A rivet just shot off the *tank*.", HD, [], fx=[tank(x=540, scale=1.1, streaks=True, bulge=.8)], camera=SHAKE),
 L("hero", "Everybody *back*! Away from the harbor!", HD, [c("hero", .5, pose="panic", expr="scared", scale=1.9)], camera=CU, sfx=[{"type": "alarm"}]),
 L(N, "Half the street *laughs*.", SD, town("grin", "cheer")),
 L(N, "The town chat laughs *harder*.", ph([{"from": "them", "name": "Dave", "text": "run from the PANCAKE TOPPING lol"}, {"from": "them", "name": "Kim", "text": "i'll bring a spoon"}]), [], sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "Let me do the math. Boston's wave moved at thirty-five *miles an hour*.", SD, [c("bit", .5, expr="angry", scale=1.7)], ui={"type": "counter", "from": 0, "to": 35, "suffix": " MPH", "label": "MOLASSES WAVE, 1919"}),
 L("bit", "Faster than you can *run*.", SD, [c("bit", .5, expr="smug", scale=1.7)], camera=CU),
 L("scientist", "And up to twenty-five feet *tall*.", SD, [c("scientist", .5, pose="point", expr="neutral", scale=1.8)], ui=card("25 FEET TALL", "TALLER THAN A HOUSE", "#FF4A3D")),
 L(N, "The street stops *laughing*.", SD, town("scared")),
 L("friend", "Mayor. You have to clear the *street*.", HD, [c("friend", .3, pose="point", expr="angry", scale=1.4), mayor("neutral", "idle", .72, 1.4)]),
 L(N, "The mayor looks at the tank. At his pancake. At the *tank*.", HD, [mayor("neutral", "think", .3, 1.4)], fx=[tank(x=760, streaks=True, bulge=.8)]),
 L("boss", "Fine! Everybody uphill. *Now*!", HD, [mayor("scared", "panic", .5, 1.9)], camera=CU, sfx=[{"type": "alarm"}]),
 L(N, "Phones buzz. *Everyone* moves.", lock("12:31", ("CITY ALERT", "Harbor area: go uphill NOW"), ("TOWN CHAT", "ok this is not funny")), [], sfx=[{"type": "buzz"}]),
 L(N, "Cafés empty. Shops lock. The street runs *uphill*.", SD, [c("friend", .3, pose="run", expr="scared", scale=1.2), c("kid", .6, pose="run", expr="scared", scale=1.0)], fx=[{"type": "speedLines"}]),
 L("bit", "Stress: ninety-*eight*.", HD, [c("bit", .3, expr="glitch", scale=1.0)], fx=[tank(x=760, streaks=True, bulge=1)], ui=stress(90, 98)),
 L(N, "Then the tank tears open. From top to *bottom*.", HD, [], fx=[tank(x=540, scale=1.1, bulge=1, burst=True)], camera=SHAKE, sfx=GOO + [{"type": "hit", "at": 1.1}]),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. The tank just *burst*.", HD, [], fx=[tank(x=540, scale=1.1, burst=True)], camera=SHAKE),
 L(N, "A brown wall rises over the *pier*.", HD, [], fx=[tank(x=760, burst=True), flood(1500, wave=True)], sfx=[{"type": "whoosh"}, {"type": "boom", "at": .6}]),
 L(N, "Two million gallons. All at *once*.", HD, [], fx=[flood(1150, rise=1.2)], camera=SHAKE),
 L(N, "Jay and Nia reach the hill. And turn *around*.", SD, [c("hero", .35, pose="idle", expr="shocked", scale=1.4), c("friend", .65, pose="idle", expr="shocked", scale=1.4, facing=-1)]),
 L(N, "The wave rolls down the empty *street*.", SD, [], fx=[flood(1500, wave=True)], sfx=[{"type": "whoosh"}]),
 L(N, "It flips a food truck like a *toy*.", SD, [], fx=[flood(1450), {"type": "throwObj", "from": [200, 1400], "to": [800, 1300], "at": .2, "dur": .9}], camera=SHAKE, sfx=[{"type": "hit", "at": .7}]),
 L(N, "Lamp posts *bend*. Benches *float*.", SD, [], fx=[flood(1380)], camera=SHAKE),
 L("friend", "If people were *down* there...", SD, [c("friend", .5, pose="idle", expr="scared", scale=1.9)], camera=CU),
 L("hero", "But they're not. Everyone got *out*.", SD, [c("hero", .5, pose="point", expr="happy", scale=1.9)], camera=CU),
 L("bit", "Head count says everyone's *uphill*. Everyone.", ph([{"from": "sys", "text": "Check-in: 312 / 312 safe"}]), [], sfx=[{"type": "powerup"}]),
 L(N, "The town *cheers*.", SD, town("grin", "cheer"), sfx=[{"type": "ding"}]),
 L(N, "The wave slows. A brown lake, waist *deep*.", SD, [], fx=[flood(1250)]),
 L("bit", "Wait. Three hundred eleven. Not three hundred *twelve*.", ph([{"from": "sys", "text": "Check-in: 311 / 312 safe"}]), [], sfx=[{"type": "buzz"}]),
 L("hero", "Who's *missing*?", SD, [c("hero", .5, pose="panic", expr="scared", scale=1.9)], camera=CU),
 L(N, "Down in the syrup, a car horn starts *honking*.", SD, [], fx=[flood(1250)], camera=PUSH, sfx=[{"type": "alarm"}] + CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. Everyone got out. *Almost* everyone.", SD, [], fx=[flood(1250)]),
 L(N, "A car. Stuck in the syrup. Up to its *windows*.", SD, [], fx=[flood(1250)], camera=PUSH, sfx=[{"type": "alarm"}]),
 L(N, "Inside: Mayor Doyle. Still holding his *pancake*.", SD, [mayor("scared", "panic", .5, 1.6)], fx=[flood(1350)]),
 L("boss", "I went back for my *car*!", SD, [mayor("scared", "panic", .5, 1.9)], fx=[flood(1550)], camera=CU),
 L("friend", "He went back for his car. During a *syrup tsunami*.", SD, [c("friend", .5, pose="facepalm", expr="angry", scale=1.8)]),
 L("hero", "Okay. We wade in and pull him *out*.", SD, [c("hero", .5, pose="point", expr="angry", scale=1.8)]),
 L("bit", "Sure. But look at the *sun*.", SK, [c("bit", .5, expr="think", scale=1.7)]),
 L(N, "It's setting. And the air is getting *cold*.", SK, [], fx=[{"type": "snow"}], ui=card("TONIGHT", "BELOW FREEZING", "#2F7BFF")),
 L("scientist", "That's what made Boston so *deadly*.", SK, [c("scientist", .5, pose="point", expr="scared", scale=1.8)], camera=CU),
 L("scientist", "In 2016, scientists tested it. Cold molasses gets *thicker*.", news("2016: WHY THE FLOOD WAS SO DEADLY"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("bit", "Four times thicker, or more. Like wet *cement*.", SK, [c("bit", .5, expr="shocked", scale=1.7)], ui={"type": "counter", "from": 1, "to": 4, "suffix": "x", "label": "THICKER WHEN COLD"}),
 L("scientist", "People got stuck. Rescuers got stuck *too*.", SK, [c("scientist", .5, pose="idle", expr="sad", scale=1.8)]),
 L(N, "Jay steps in. The syrup grabs his *boot*.", SK, [c("hero", .5, pose="panic", expr="scared", scale=1.6)], fx=[flood(1500)]),
 L("hero", "It's like walking through *glue*!", SK, [c("hero", .5, pose="panic", expr="shocked", scale=1.9)], fx=[flood(1650)], camera=CU),
 L(N, "The sun drops. The syrup starts to *set*.", SN, [], fx=[flood(1250)] + DARK, camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. Night falls. The syrup turns to *glue*.", SN, [], fx=[flood(1250)] + DARK),
 L(N, "Jay pulls his foot free. His boot stays *behind*.", SN, [c("hero", .5, pose="facepalm", expr="sad", scale=1.6)], fx=[flood(1550)]),
 L("bit", "We can't walk in. So we *melt* our way in.", SN, [c("bit", .5, expr="smug", scale=1.7)], camera=CU),
 L("scientist", "Boston's crews used *seawater*. From a fireboat.", news("1919: FIREBOAT HOSES SEAWATER"), [c("bit", .8, expr="happy", scale=.9)]),
 L("scientist", "Salt water washes molasses *away*.", HN, [c("scientist", .5, pose="point", expr="grin", scale=1.8)]),
 L(N, "Nia calls the harbor fire *crew*.", ph([{"from": "me", "text": "need a fireboat at the pier. NOW"}, {"from": "them", "name": "Harbor Fire", "text": "on our way"}]), [], sfx=[{"type": "ding"}, {"type": "ding", "at": .5}]),
 L(N, "A red fireboat roars into the *harbor*.", HN, [], sfx=[{"type": "whoosh"}, {"type": "alarm", "at": .4}]),
 L(N, "Hoses blast seawater down Main *Street*.", SN, [], fx=[flood(1350), {"type": "rain"}], sfx=[{"type": "whoosh"}]),
 L(N, "The brown glue turns to brown *soup*.", SN, [], fx=[flood(1450)]),
 L(N, "Bit lights the way. Jay and Nia *wade* in.", SN, [c("hero", .35, pose="walk", expr="angry", scale=1.3), c("bit", .6, expr="neutral", scale=.8)], fx=[flood(1550), {"type": "glow", "x": 650, "y": 1000, "r": 220}]),
 L(N, "They reach the car. The door won't *open*.", SN, [mayor("scared", "panic", .5, 1.6)], fx=[flood(1350)]),
 L("hero", "Mayor. Climb out the *window*.", SN, [c("hero", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L("boss", "Not without my *pancake*!", SN, [mayor("angry", "point", .5, 1.9)], camera=CU),
 L("friend", "Leave. The. *Pancake*.", SN, [c("friend", .5, pose="point", expr="angry", scale=2.0)], camera=SHAKE),
 L(N, "He drops the pancake. They pull him *free*.", SN, [c("hero", .35, pose="cheer", expr="happy", scale=1.3), mayor("happy", "cheer", .65, 1.3)], fx=[flood(1550)], sfx=[{"type": "powerup"}]),
 L(N, "Then Bit spots something in the wreck of the *tank*.", SN, [c("bit", .5, expr="shocked", scale=1.6)], fx=[{"type": "glow", "x": 540, "y": 900, "r": 200}], sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. The mayor is safe. Bit *found* something.", SN, [c("bit", .5, expr="shocked", scale=1.6)]),
 L(N, "A paint can. Brown. *Brand* new.", SN, [], ui=card("PAINT CAN", "\"SYRUP BROWN\"", "#6B4226")),
 L("hero", "Someone painted over the leaks. Just like *1919*.", SN, [c("hero", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L(N, "Next morning. A town meeting. Sticky *boots* everywhere.", RD, town("angry")),
 L("friend", "Who painted the tank?", RD, [c("friend", .5, pose="point", expr="angry", scale=1.8)]),
 L(N, "Silence. Then one hand goes *up*.", RD, [mayor("sad", "idle", .5, 1.8)], camera=PUSH),
 L("boss", "Me. Last summer. I thought the streaks looked *ugly*.", RD, [mayor("sad", "shrug", .5, 1.9)], camera=CU),
 L(N, "The room *groans*.", RD, town("angry"), sfx=[{"type": "hit"}]),
 L("boss", "I didn't know they were *leaks*! I thought it was syrup!", RD, [mayor("scared", "panic", .5, 1.9)]),
 L("scientist", "That Boston tank was never even *tested* with water first.", RD, [c("scientist", .5, pose="point", expr="neutral", scale=1.8)]),
 L("scientist", "After the flood, families sued. It went on for *years*.", news("BOSTON: YEARS OF HEARINGS"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "And afterwards, engineers had to sign and seal their *plans*.", RD, [c("scientist", .5, pose="idle", expr="happy", scale=1.8)], ui=card("THE LESSON", "AN ENGINEER SIGNS IT", "#2FBF71")),
 L("bit", "So a leak gets a *signature*. Not a paint job.", RD, [c("bit", .5, expr="smug", scale=1.7)], sfx=[{"type": "ding"}]),
 L(N, "The mayor stands up. And picks up a *pen*.", RD, [mayor("neutral", "point", .5, 1.8)]),
 L("boss", "New rule. Every tank in town gets checked. *Starting with mine*.", RD, [mayor("angry", "point", .5, 1.9)], camera=CU, sfx=CLIFF),
 end("Follow so you don't miss the finale."),
]

p8 = [
 recap("Final part. Every tank gets *checked*.", RD, [mayor("angry", "point", .5, 1.8)]),
 L(N, "But first, the town has a *very* sticky problem.", SD, [], fx=[flood(1450)]),
 L(N, "The fireboat hoses. Day and *night*.", HD, [], fx=[{"type": "rain"}], sfx=[{"type": "whoosh"}]),
 L(N, "Everyone else grabs a *shovel*.", SD, town("neutral", "throw"), fx=[flood(1650)]),
 L("scientist", "Boston threw down *sand* to soak it up.", SD, [c("scientist", .5, pose="throw", expr="grin", scale=1.8)], fx=[flood(1700)]),
 L(N, "So Milo throws *sand*. Mostly at *Jay*.", SD, [c("kid", .3, pose="throw", expr="grin", scale=1.3), c("hero", .72, pose="facepalm", expr="angry", scale=1.3, facing=-1)], sfx=[{"type": "hit", "at": .5}]),
 L(N, "The harbor turns *brown*.", HD, [], fx=[{"type": "vignette", "color": "#4A230A"}]),
 L("scientist", "Boston's harbor stayed brown until *summer*.", HD, [c("scientist", .5, pose="idle", expr="neutral", scale=1.6)], ui=card("BOSTON HARBOR, 1919", "BROWN UNTIL SUMMER", "#6B4226")),
 L("bit", "Good news. The seagulls *love* it.", HD, [c("bit", .5, expr="happy", scale=1.7)]),
 L(N, "A week later, Main Street *shines* again.", SD, town("happy", "cheer"), sfx=[{"type": "powerup"}]),
 L(N, "A new sign stands where the tank *was*.", SD, [], ui=card("SWEETWATER TANK", "CHECKED. SIGNED. EMPTY.", "#2FBF71")),
 L(N, "And Mayor Doyle throws a *pancake party*.", SD, [mayor("happy", "cheer", .5, 1.9)], camera=CU, sfx=[{"type": "ding"}]),
 L("boss", "With *one* rule. Small bottles of syrup *only*.", SD, [mayor("smug", "point", .5, 1.9)]),
 L("hero", "Bit. Want a pancake?", SD, [c("hero", .3, pose="point", expr="grin", scale=1.4), c("bit", .74, expr="smug", scale=.9)]),
 L("bit", "No thanks. I've seen enough syrup for *one* lifetime.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "IF A TANK SWEATS, CALL AN ENGINEER")),
 end("Follow for a new What if every day."),
]

parts = [("The Sweating Tank", p1), ("Boston, 1919", p2), ("Faster Than You Can Run", p3), ("The Wave", p4),
         ("The Cold Trap", p5), ("Seawater", p6), ("Who Painted It?", p7), ("Brown Until Summer", p8)]

series = {
 "title": "What If a Wave of Syrup Hit Your Street?",
 "rubric": "what-if: disaster (real history)", "mood": "tension", "seed": 8200, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If a Wave of Syrup Hit Your Street?", "What If a Tank Was Painted to Hide Leaks?", "What If Syrup Moved at 35 MPH?",
         "What If Two Million Gallons Broke Loose?", "What If the Cold Made It a Trap?", "What If a Fireboat Saved the Mayor?",
         "What If the Mayor Painted the Tank?", "What If the Harbor Stayed Brown?"]
blurbs = [
 "A weirdly warm January day, and the old syrup tank by the harbor is leaking. In Boston in 1919, a day like this ended in a wave of molasses.",
 "Grandpa Ezra tells Boston's story: a 50-foot tank, 2.3 million gallons of molasses, leaks painted brown, and a warm day in January.",
 "Boston's molasses wave moved at 35 mph and stood up to 25 feet tall. Jay has to get the whole street uphill before the tank tears open.",
 "Two million gallons of syrup roll down an empty street. Everyone got out. Almost everyone.",
 "The mayor is stuck in the syrup, and the sun is setting. In 2016 scientists showed why: cold molasses gets four times thicker or more.",
 "Boston's crews washed molasses away with seawater from a fireboat. The town tries the same to save the mayor and his pancake.",
 "A brand-new can of brown paint. Who painted over the leaks? And why engineers sign and seal their plans since the Boston flood.",
 "Seawater, sand and a lot of shovels. Boston's harbor stayed brown until summer. The town gets its street back, and a new rule.",
]
tags = ["what if", "great molasses flood", "boston 1919", "molasses flood", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 🍯 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #molassesflood #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If a Wave of Syrup Hit Your Street? (Full Story)",
    "description": "On January 15, 1919, a giant tank in Boston burst and a wave of molasses up to 25 feet tall rolled through the North End at 35 mph. What if it happened in your town today?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #molassesflood #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*SYRUP* TSUNAMI?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "street", "time": "day"},
 "fx": [{"type": "tank", "x": 380, "scale": .9, "burst": True, "label": "SWEETWATER"}, {"type": "flood", "level": 1330}],
 "cast": [{"id": "boss", "x": 0.93, "pose": "panic", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "point", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 11]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
