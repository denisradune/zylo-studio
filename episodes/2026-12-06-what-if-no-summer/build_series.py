"""Writes series.json + metadata.json + full/thumb.json for "What if summer never came?" (8 parts).
Real basis: 1816, the Year Without a Summer, after the April 1815 Tambora eruption (snow June 6 in New York and Maine,
crop failures, Frankenstein at Lake Geneva, Drais 1817 running machine "may have" been helped by oat prices).
The town, Mount Kela and the cold year are fiction; nobody is hurt. See sources.md.
Run: python3 episodes/2026-12-06-what-if-no-summer/build_series.py"""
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
SKYR = {"type": "sky", "time": "red"}; HD = {"type": "harbor", "time": "day"}
def candles(*xs): return [{"type": "glow", "x": x, "y": 1250, "r": 90} for x in xs]
SNOW = [{"type": "snow"}]; RAIN = [{"type": "rain"}]
COLD = [{"type": "snow"}, {"type": "vignette", "color": "#1E3A6B"}]
SKYD = {"type": "sky", "time": "day"}
def temp(a, b, label="JUNE 6, NOON"): return {"type": "counter", "from": a, "to": b, "suffix": "°F", "label": label}
def mayor(expr="happy", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)

p1 = [
 L(N, "What if summer just... never *came*?", SD, [c("hero", .5, pose="shrug", expr="shocked", scale=1.4)], fx=SNOW, camera=PUSH, sfx=[{"type": "riser"}]),
 L(N, "June sixth. School's out. Beach day *tomorrow*.", SD, town("happy", "cheer")),
 L("bit", "Forecast says sunny. Eighty degrees. Pack the *sunscreen*.", SD, [c("bit", .5, expr="happy", scale=1.7)], ui=temp(70, 80, "FORECAST")),
 L(N, "Jay wakes up the next morning. And *freezes*.", RD, [c("hero", .5, pose="idle", expr="shocked", scale=1.8)], camera=CU),
 L(N, "Snow. In *June*.", SD, [], fx=SNOW, sfx=[{"type": "hit"}]),
 L("hero", "Bit. Is this a *prank*?", SD, [c("hero", .3, pose="point", expr="shocked", scale=1.4), c("bit", .74, expr="shocked", scale=.9)], fx=SNOW),
 L("bit", "Thirty-four degrees. No storm. No *reason*.", SD, [c("bit", .5, expr="glitch", scale=1.7)], fx=SNOW, ui=temp(80, 34, "JUNE 7, 8 A.M.")),
 L(N, "The town chat *explodes*.", ph([{"from": "them", "name": "Dave", "text": "SNOW?? IN JUNE??"}, {"from": "them", "name": "Kim", "text": "my roses are wearing hats"}]), [], sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L(N, "Mayor Doyle posts *one* message.", ph([{"from": "them", "name": "Mayor Doyle", "text": "Beach festival is NOT cancelled."}]), [], sfx=[{"type": "ding"}]),
 L("friend", "He's going to the beach. In the *snow*.", SD, [c("friend", .5, pose="facepalm", expr="angry", scale=1.8)], fx=SNOW, camera=CU),
 L(N, "Grandpa Ezra looks out the window. Very *quiet*.", RN, [c("scientist", .5, pose="idle", expr="neutral", scale=1.7)], fx=SNOW),
 L("scientist", "Snow on June sixth. That's happened *before*.", RN, [c("scientist", .5, pose="point", expr="shocked", scale=1.9)], camera=CU),
 L("kid", "When, Grandpa?", RN, [c("kid", .5, pose="idle", expr="scared", scale=1.8)]),
 L("scientist", "Eighteen sixteen. The year without a *summer*.", SKYK, [], fx=COLD, ui=card("1816", "THE YEAR WITHOUT A SUMMER", "#2F7BFF"), sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. Snow in June. Just like *1816*.", SD, [], fx=SNOW),
 L("scientist", "June sixth, 1816. Snow in New York. Snow in *Maine*.", news("JUNE 6, 1816: SNOW"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("scientist", "Quebec got almost a foot of *it*.", SD, [c("scientist", .5, pose="shrug", expr="neutral", scale=1.8)], fx=SNOW, ui=card("QUEBEC, JUNE 1816", "ALMOST A FOOT OF SNOW", "#2F7BFF")),
 L("scientist", "People called it eighteen hundred and froze to *death*.", RN, [c("scientist", .5, pose="idle", expr="sad", scale=1.8)], camera=CU),
 L("kid", "But *why*?", RN, [c("kid", .5, pose="shrug", expr="scared", scale=1.9)]),
 L("bit", "Searching. Found it. A volcano. A year *earlier*.", RN, [c("bit", .5, expr="think", scale=1.7)], sfx=[{"type": "tick"}]),
 L("scientist", "Mount Tambora, Indonesia. April 1815.", news("APRIL 1815: TAMBORA ERUPTS"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("scientist", "The biggest eruption in recorded *history*.", SKYR, [], fx=[{"type": "vignette", "color": "#3A1A00"}], sfx=[{"type": "boom"}]),
 L("bit", "People heard it twenty-six hundred kilometers *away*.", SKYR, [c("bit", .5, expr="shocked", scale=1.6)], ui={"type": "counter", "from": 0, "to": 2600, "suffix": " KM", "label": "HEARD THIS FAR AWAY"}),
 L("scientist", "Tens of thousands of people on those islands *died*.", SN, [c("scientist", .5, pose="idle", expr="sad", scale=1.6)], fx=DARK),
 L(N, "The room is *quiet*.", RN, town("sad")),
 L("hero", "But Bit. There was no volcano *this* year.", RN, [c("hero", .5, pose="shrug", expr="neutral", scale=1.8)]),
 L("bit", "No. But there was one *last* year.", RN, [c("bit", .5, expr="smug", scale=1.7)], camera=CU),
 L(N, "Bit pulls up a headline everyone *forgot*.", news("LAST YEAR: EMPTY ISLAND VOLCANO ERUPTS"), [c("bit", .8, expr="think", scale=.9)], sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. A volcano last year. Snow *this* June.", SD, [], fx=SNOW),
 L(N, "Mount Kela. An empty island. Nobody lives *there*.", SKYR, [], fx=[{"type": "vignette", "color": "#3A1A00"}]),
 L(N, "It erupted last summer. It made the news for one *day*.", news("MOUNT KELA ERUPTS. NO ONE HURT."), [c("bit", .8, expr="neutral", scale=.9)]),
 L("hero", "One volcano. And the *whole* sky changes?", SD, [c("hero", .5, pose="shrug", expr="shocked", scale=1.8)], fx=SNOW, camera=CU),
 L("bit", "It's not the blast. It's the *gas*.", SKYK, [c("bit", .5, expr="think", scale=1.6)], fx=[{"type": "clouds", "y": 500, "color": "#8A8FA8"}]),
 L("bit", "A cloud rises way up high. Above the *weather*.", SKYK, [], fx=[{"type": "clouds", "y": 420, "color": "#9AA0B8"}], sfx=[{"type": "whoosh"}]),
 L("bit", "It spreads around the world. Like a thin *sunshade*.", SKYD, [], fx=[{"type": "clouds", "y": 380, "color": "#B8BCCB"}]),
 L("scientist", "In 1816, the whole world cooled less than one *degree*.", SD, [c("scientist", .5, pose="point", expr="neutral", scale=1.8)], ui=card("1816", "WORLD: UNDER 1°C COOLER", "#2F7BFF")),
 L("friend", "Less than one degree? That's *nothing*.", SD, [c("friend", .5, pose="shrug", expr="neutral", scale=1.8)]),
 L("scientist", "One degree, on average. But some nights *froze*. Right when crops grow.", SD, [c("scientist", .5, pose="idle", expr="sad", scale=1.8)], fx=SNOW),
 L(N, "Meanwhile, at the beach, Mayor Doyle opens the *festival*.", SD, [mayor("happy", "cheer", .5, 1.7)], fx=SNOW, sfx=[{"type": "ding"}]),
 L(N, "Swimsuit. Over a *parka*.", SD, [mayor("smug", "point", .5, 1.9)], fx=SNOW, ui=card("MAYOR'S OUTFIT", "SWIMSUIT + PARKA", "#FF8A3D"), camera=CU),
 L("boss", "See? Summer is a *state of mind*!", SD, [mayor("grin", "cheer", .5, 1.9)], fx=SNOW),
 L(N, "Then Nia gets a call. From her mom. On the *farm*.", ph([{"from": "them", "name": "Mom", "text": "Come home. The corn."}]), [], sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. A call from the farm. *The corn*.", SD, [], fx=SNOW),
 L(N, "Nia's family farm. Rows of baby *corn*.", SD, [c("friend", .5, pose="run", expr="scared", scale=1.4)], fx=[{"type": "speedLines"}]),
 L(N, "Every leaf is black. *Frozen* overnight.", SD, [], fx=COLD, sfx=[{"type": "hit"}]),
 L("friend", "We planted these in *May*.", SD, [c("friend", .5, pose="sit", expr="sad", scale=1.8)], camera=CU),
 L("scientist", "That's what 1816 really *was*. Not the snow. The *food*.", SD, [c("scientist", .5, pose="idle", expr="sad", scale=1.8)]),
 L("scientist", "Crops failed. Food got *expensive*. People went hungry.", news("1816: CROPS FAIL"), [c("bit", .8, expr="sad", scale=.9)]),
 L(N, "A week later, the grocery store looks like *this*.", STORE, [c("hero", .5, pose="shrug", expr="sad", scale=1.4)], ui=card("PRODUCE", "SOLD OUT", "#FF4A3D")),
 L("bit", "Tomatoes cost six dollars. *Each*.", STORE, [c("bit", .5, expr="shocked", scale=1.7)], ui={"type": "counter", "from": 1, "to": 6, "prefix": "$", "label": "ONE TOMATO"}),
 L("hero", "Then we grow food where it's *warm*. Inside.", STORE, [c("hero", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L("bit", "A greenhouse. For a whole *town*?", RD, [c("bit", .5, expr="think", scale=1.7)]),
 L("hero", "The old gym has a glass *roof*.", RD, [c("hero", .5, pose="point", expr="grin", scale=1.8)]),
 L(N, "Grandpa Ezra opens an old metal box. *Seeds*.", RD, [c("scientist", .5, pose="sit", expr="happy", scale=1.6)]),
 L("scientist", "My father kept these. For a bad *year*.", RD, [c("scientist", .5, pose="idle", expr="happy", scale=1.8)], camera=CU),
 L(N, "Then the town's gas pumps go *dry*.", SD, [], fx=SNOW, ui=card("GAS STATION", "EMPTY", "#FF4A3D"), sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. No crops. No gas. A box of *seeds*.", SD, [], fx=SNOW),
 L(N, "No gas means no trucks. No trucks means no *glass*.", SD, [c("hero", .5, pose="facepalm", expr="sad", scale=1.6)], fx=SNOW),
 L("scientist", "1816 had the same problem. With *horses*.", news("1816: OATS TOO EXPENSIVE"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "Oats got so expensive, people couldn't feed their *horses*.", SD, [c("scientist", .5, pose="shrug", expr="sad", scale=1.8)]),
 L("scientist", "In 1817, a German inventor, Karl Drais, built a machine with no *horse*.", SD, [c("scientist", .5, pose="point", expr="grin", scale=1.8)], camera=CU),
 L("kid", "What was *it*?", SD, [c("kid", .5, pose="point", expr="happy", scale=1.8)]),
 L("scientist", "Two wheels. No pedals. You pushed with your *feet*.", SD, [c("scientist", .5, pose="run", expr="grin", scale=1.6)], ui=card("1817", "THE FIRST BICYCLE", "#2FBF71")),
 L("bit", "Some historians think the cold year may have *helped* invent it.", SD, [c("bit", .5, expr="happy", scale=1.7)]),
 L("hero", "Then we use *bikes*.", SD, [c("hero", .5, pose="cheer", expr="grin", scale=1.9)], sfx=[{"type": "powerup"}]),
 L(N, "The whole town hauls glass. By *bike*.", SD, [c("hero", .3, pose="run", expr="happy", scale=1.2), c("friend", .6, pose="run", expr="happy", scale=1.2)], fx=SNOW + [{"type": "speedLines"}]),
 L(N, "Mayor Doyle joins. On a *tricycle*.", SD, [mayor("grin", "run", .5, 1.7)], fx=SNOW, sfx=[{"type": "ding"}]),
 L("boss", "It's very *stable*.", SD, [mayor("smug", "point", .5, 1.9)], camera=CU),
 L(N, "Then the sky goes dark. And it starts to *pour*.", SN, [], fx=RAIN + DARK, camera=SHAKE, sfx=[{"type": "boom"}] + CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. A cold storm. Everyone *stuck* inside.", SN, [], fx=RAIN + DARK),
 L(N, "Three days of rain. Nobody can work on the *greenhouse*.", RN, town("sad"), fx=RAIN),
 L("kid", "This is the most *boring* summer ever.", RN, [c("kid", .5, pose="sit", expr="sad", scale=1.8)], camera=CU),
 L("scientist", "Funny. That's exactly what some *writers* said. In 1816.", RN, [c("scientist", .5, pose="sit", expr="grin", scale=1.6)]),
 L("scientist", "Mary Shelley. Stuck in a house on Lake *Geneva*.", news("1816: LAKE GENEVA"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "Cold. Rainy. So Lord Byron said: let's write ghost *stories*.", RN, [c("scientist", .5, pose="point", expr="grin", scale=1.8)], fx=candles(540)),
 L("scientist", "Mary's story became *Frankenstein*.", RN, [c("scientist", .5, pose="idle", expr="happy", scale=1.8)], ui=card("1816", "FRANKENSTEIN IS BORN", "#2FBF71"), camera=CU),
 L("kid", "A *monster* story? Because of a volcano?", RN, [c("kid", .5, pose="point", expr="shocked", scale=1.9)]),
 L("hero", "Okay. Ghost story contest. *Now*.", RN, [c("hero", .5, pose="point", expr="grin", scale=1.8)], fx=candles(540), sfx=[{"type": "ding"}]),
 L(N, "Nia's story has a *haunted* tractor.", RN, [c("friend", .5, pose="point", expr="grin", scale=1.7)], fx=candles(540)),
 L(N, "The mayor's story is about a beach. In *snow*.", RN, [mayor("happy", "shrug", .5, 1.7)], fx=candles(540)),
 L(N, "Milo's story is about a robot that *feels* cold.", RN, [c("kid", .35, pose="point", expr="neutral", scale=1.3), c("bit", .7, expr="sad", scale=.9)], fx=candles(540)),
 L("bit", "That's... actually about *me*.", RN, [c("bit", .5, expr="sad", scale=1.7)], camera=CU),
 L(N, "Then a crash. From the gym. The glass *roof*.", SN, [], fx=RAIN + DARK + [{"type": "glitch"}], camera=SHAKE, sfx=[{"type": "hit"}] + CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. A crash. In the *greenhouse*.", SN, [], fx=RAIN + DARK),
 L(N, "A branch. Through the glass. Freezing air pours *in*.", LAB, [], fx=COLD, camera=SHAKE),
 L("friend", "The seedlings! If they freeze tonight, it's *over*.", LAB, [c("friend", .5, pose="panic", expr="scared", scale=1.9)], camera=CU),
 L("bit", "Inside: forty degrees. Dropping.", LAB, [c("bit", .5, expr="shocked", scale=1.7)], ui=temp(40, 35, "GREENHOUSE")),
 L(N, "The whole town runs to the *gym*.", SN, town("scared", "run"), fx=RAIN + [{"type": "speedLines"}]),
 L(N, "Jackets. Blankets. Anything that keeps out the *wind*.", LAB, town("neutral"), fx=COLD),
 L(N, "Mayor Doyle pulls off his parka. Over the *hole*.", LAB, [mayor("angry", "throw", .5, 1.8)], sfx=[{"type": "whoosh"}]),
 L("boss", "Summer is a state of mind. I'll be *fine*.", LAB, [mayor("grin", "cheer", .5, 1.9)], camera=CU),
 L(N, "He is *not* fine. He is in a swimsuit.", LAB, [mayor("scared", "panic", .5, 1.9)], fx=COLD, sfx=[{"type": "ding"}]),
 L("hero", "Bit. Can you make *heat*?", LAB, [c("hero", .3, pose="point", expr="scared", scale=1.4), c("bit", .74, expr="think", scale=.9)]),
 L("bit", "Every chip at full power. I'll run *hot*.", LAB, [c("bit", .5, expr="angry", scale=1.7)], fx=[{"type": "glow", "x": 540, "y": 900, "r": 300}], sfx=[{"type": "powerup"}]),
 L(N, "All night, Bit hums. Like a tiny *heater*.", LAB, [c("bit", .5, expr="dim", scale=1.4)], fx=[{"type": "glow", "x": 540, "y": 1000, "r": 260}]),
 L("bit", "Thirty-six. Thirty-five. *Holding*.", LAB, [c("bit", .5, expr="dim", scale=1.6)], ui=temp(35, 36, "GREENHOUSE")),
 L(N, "At dawn, Bit's eyes flicker. And go *dark*.", LAB, [c("bit", .5, expr="off", scale=1.6)], fx=DARK, sfx=[{"type": "powerdown"}, {"type": "hit", "at": .6}]),
 end("Follow so you don't miss the finale."),
]

p8 = [
 recap("Final part. The seedlings lived. But Bit went *dark*.", LAB, [c("bit", .5, expr="off", scale=1.6)]),
 L("hero", "Bit? *Bit*!", LAB, [c("hero", .5, pose="panic", expr="scared", scale=1.9)], camera=CU),
 L(N, "Milo puts the robot by the window. In the first *sun* in weeks.", LAB, [c("kid", .5, pose="idle", expr="sad", scale=1.6)], fx=[{"type": "glow", "x": 540, "y": 700, "r": 300}]),
 L(N, "A beep. Then *two*.", LAB, [c("bit", .5, expr="dim", scale=1.6)], sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L("bit", "I was just *resting*. Overheating is hard work.", LAB, [c("bit", .5, expr="smug", scale=1.7)], sfx=[{"type": "powerup"}]),
 L(N, "Every seedling *survived*.", LAB, town("grin", "cheer"), sfx=[{"type": "ding"}]),
 L(N, "All summer, the gym grows tomatoes. Beans. *Corn*.", LAB, [c("friend", .5, pose="cheer", expr="happy", scale=1.7)]),
 L("scientist", "1816 ended. 1817 got better. And so will *we*.", SD, [c("scientist", .5, pose="idle", expr="happy", scale=1.8)]),
 L(N, "And one year later, the sky is *clear*.", SKYD, [], fx=[{"type": "glow", "x": 760, "y": 300, "r": 260}], sfx=[{"type": "powerup"}]),
 L(N, "Eighty-five degrees. A *real* June.", SD, town("grin", "cheer"), ui=temp(60, 85, "JUNE 6, NEXT YEAR")),
 L(N, "The beach festival. With actual *sun*.", HD, [c("hero", .3, pose="cheer", expr="grin", scale=1.3), c("friend", .6, pose="cheer", expr="happy", scale=1.3)]),
 L(N, "Mayor Doyle arrives. Swimsuit. And... a *parka*.", HD, [mayor("smug", "wave", .5, 1.8)], camera=CU, sfx=[{"type": "ding"}]),
 L("boss", "Just in *case*.", HD, [mayor("grin", "point", .5, 1.9)]),
 L("bit", "My new rule. When a volcano makes the news, *buy seeds*.", HD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "VOLCANO IN THE NEWS? BUY SEEDS.")),
 end("Follow for a new What if every day."),
]

parts = [("Snow in June", p1), ("1816", p2), ("The Sunshade", p3), ("The Corn", p4),
         ("No Horses", p5), ("Ghost Stories", p6), ("The Coldest Night", p7), ("A Real June", p8)]

series = {
 "title": "What If Summer Never Came?",
 "rubric": "what-if: disaster (real history)", "mood": "wonder", "seed": 8400, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If It Snowed in June?", "What If a Volcano Stole Summer?", "What If One Degree Changed Everything?",
         "What If Summer Froze Your Food?", "What If a Cold Year Invented the Bike?", "What If Bad Weather Made Frankenstein?",
         "What If a Robot Heated a Greenhouse?", "What If Summer Finally Came Back?"]
blurbs = [
 "Beach day tomorrow. Then it snows. In June. On June 6, 1816, it really snowed in New York and Maine.",
 "1816 was called the year without a summer. The reason: Mount Tambora, the biggest eruption in recorded history, a year earlier.",
 "It's not the blast, it's the gas: a high cloud that shades the whole planet. In 1816 the world cooled less than one degree, and it was enough.",
 "Frozen corn and empty shelves. In 1816 crops failed and food got expensive. The town opens Grandpa's box of seeds.",
 "No gas, no trucks. In 1817, with oats too expensive for horses, Karl Drais built the first bicycle. The cold year may have helped.",
 "Stuck indoors by cold rain, just like Mary Shelley at Lake Geneva in 1816, when a ghost-story contest gave us Frankenstein.",
 "A branch smashes the greenhouse on the coldest night. Bit runs every chip at full power to keep the seedlings alive.",
 "The sun comes back, the seedlings survive and a real June returns. The mayor still brings his parka.",
]
tags = ["what if", "year without a summer", "1816", "tambora", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} ❄️ Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #1816 #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If Summer Never Came? (Full Story)",
    "description": "In 1816 it snowed in June. A year after Mount Tambora's eruption, crops froze, Frankenstein was written and the bicycle may have been born. What if it happened today?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #1816 #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*SNOW* IN JUNE?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "street", "time": "day"},
 "fx": [{"type": "snow"}],
 "cast": [{"id": "boss", "x": 0.93, "pose": "cheer", "expr": "grin", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "shrug", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 11]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
