"""Writes series.json + metadata.json + full/thumb.json for "What if your river smelled so bad the government wanted to move?" (8 parts).
Real basis: the Great Stink, London, summer 1858: heat (shade averages 93-97 F in June) + sewers and new flush toilets emptying
into the Thames. Parliament soaked its river-side curtains in lime chloride and discussed moving to Oxford or St Albans; Disraeli
with a handkerchief to his nose, "a Stygian pool". Miasma (bad air) was blamed for cholera (1848-49: 14,137 London deaths; 1853-54:
10,738), but John Snow showed it was in the water (Broad Street pump handle removed, 1854; a leaking sewer by the well). Bill
tabled 15 June, law 2 August 1858; £3 million borrowing repaid by a threepenny levy for 40 years. Bazalgette: 82 miles of main
intercepting sewers, 1,100 miles of street sewers, 318 million bricks, main outflow pipes 11 ft high; Crossness opened 1865 by
the Prince of Wales; Victoria, Chelsea, Albert Embankments. 1866: 5,596 died in the unconnected East End; cholera accepted as
water-borne. Still serves London (up to 8 million people a day, 2015). Town "Riverton" is fiction.
Run: python3 episodes/2026-12-29-what-if-great-stink/build_series.py"""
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


HD = {"type": "harbor", "time": "day"}; HK = {"type": "harbor", "time": "dusk"}
def stink(d=.35, **kw): return {"type": "smog", "density": d, "color": "#8FA14E", **kw}
def tunnels(**kw): return {"type": "underground", "back": True, "spread": 0, **kw}
def mayor(expr="neutral", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)
def ezra(expr="neutral", pose="point", x=.5, s=1.7): return c("scientist", x, pose=pose, expr=expr, scale=s)
def bitc(expr="shocked", x=.8, s=.9): return [c("bit", x, expr=expr, scale=s)]

p1 = [
 L(N, "What if your river smelled so bad, the government wanted to *move out*?", HD, [c("hero", .5, pose="facepalm", expr="shocked", scale=1.6)], fx=[stink(.45, thicken=2)], camera=PUSH, sfx=[{"type": "riser"}, {"type": "whoosh", "at": .5}]),
 L(N, "Riverton. The hottest summer anyone can *remember*.", SD, town("sad"), ui={"type": "counter", "from": 80, "to": 97, "suffix": "°F", "label": "IN THE SHADE"}),
 L(N, "Every new house has a shiny flush *toilet*.", RD, [c("kid", .5, pose="cheer", expr="grin", scale=1.4)]),
 L("bit", "And every toilet in Riverton flushes into the *river*.", HD, [c("bit", .8, expr="shocked", scale=.9)], fx=[stink(.2)], ui=card("WHERE IT GOES", "STRAIGHT INTO THE RIVER", "#8FA14E")),
 L(N, "The river gets low. The banks get brown. And the *smell*...", HD, [], fx=[stink(.5, thicken=2)], camera=SHAKE),
 L("friend", "Jay. I can *taste* it.", HD, [c("friend", .5, pose="facepalm", expr="sad", scale=1.9)], fx=[stink(.4)], camera=CU),
 L(N, "Town hall. Mayor Doyle holds a meeting. With a handkerchief over his *nose*.", RD, [mayor("sad", "facepalm")], fx=[stink(.25)]),
 L("boss", "Soak the curtains in bleach. All of them. *Now*.", RD, [mayor("angry", "point", s=1.9)], camera=CU),
 L(N, "Grandpa Ezra sniffs the air. And sits down *slowly*.", RD, [ezra("scared", "sit", s=1.5)], fx=[stink(.25)]),
 L("scientist", "Hot summer. Toilets in the river. Curtains soaked in chemicals. That's *London*. 1858.", RD, [ezra("scared", "point", s=1.9)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. Riverton smells like *London*, 1858.", HD, [], fx=[stink(.4)]),
 L("scientist", "They called it the *Great Stink*. July and August, 1858.", news("1858: THE GREAT STINK"), bitc("shocked")),
 L("bit", "That June, the shade in London averaged up to ninety-seven *degrees*.", HD, [c("bit", .8, expr="shocked", scale=.9)], fx=[stink(.3)], ui={"type": "counter", "from": 60, "to": 97, "suffix": "°F", "label": "LONDON, IN THE SHADE"}),
 L("scientist", "Old sewers. New flush toilets. All of it went into the *Thames*.", HD, [ezra("sad", "point")], fx=[stink(.35)]),
 L("bit", "Parliament sat right on the river. So they soaked their curtains in lime *chloride*.", RD, [c("bit", .5, expr="smug", scale=1.6)], ui=card("PARLIAMENT, 1858", "CHEMICAL CURTAINS", "#8FA14E")),
 L("hero", "Did it *work*?", RD, [c("hero", .5, pose="shrug", expr="neutral", scale=1.9)], camera=CU),
 L("scientist", "No. They talked about moving the government to *Oxford*.", news("1858: MOVE PARLIAMENT?"), bitc("grin")),
 L(N, "Here, Mayor Doyle has a *plan*.", RD, [mayor("happy", "point")]),
 L("boss", "We move town hall. Up the hill. Problem *solved*.", RD, [mayor("happy", "cheer", s=1.9)], camera=CU),
 L(N, "Then Nia runs in. Milo is sick. And so are *six other kids*.", RD, [c("friend", .5, pose="run", expr="scared", scale=1.7)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. Milo and six other kids are *sick*.", RD, [c("friend", .5, pose="run", expr="scared", scale=1.7)]),
 L("boss", "It's the bad air. Close your windows. Breathe through a *cloth*.", RD, [mayor("scared", "point")]),
 L("scientist", "That's what London believed too. Disease came from bad smells. *Miasma*.", news("1850s: 'IT'S THE BAD AIR'"), bitc("think")),
 L("bit", "Cholera killed over fourteen thousand Londoners in 1848 and '49. Over ten thousand more in 1853 and '54.", RD, [c("bit", .5, expr="sad", scale=1.6)], ui={"type": "counter", "from": 0, "to": 14137, "label": "LONDON CHOLERA DEATHS, 1848-49"}),
 L("scientist", "But one doctor, John Snow, mapped the sick. They all drank from *one pump*.", SD, [ezra("neutral", "point")], ui=card("BROAD STREET, 1854", "ONE WATER PUMP", "#2F7BFF")),
 L("bit", "Snow had the pump's handle *removed*. And a sewer was leaking right by the well.", SD, [c("bit", .8, expr="smug", scale=.9)]),
 L(N, "Here, Bit maps Riverton's sick kids. Every dot. *One street*.", RN, [c("bit", .5, expr="think", scale=1.5)], ui=card("BIT'S MAP", "7 KIDS · 1 STREET", "#FF4A3D")),
 L("bit", "Jay. They all drink from the old pump on *Mill Street*.", RN, [c("bit", .5, expr="scared", scale=1.7)], camera=CU),
 L(N, "Jay grabs a wrench. And walks to *Mill Street*.", SN, [c("hero", .5, pose="walk", expr="angry", scale=1.5)]),
 L(N, "A crowd is waiting. With *buckets*.", SN, town("angry"), camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. A crowd with buckets. And Jay with a *wrench*.", SN, town("angry")),
 L("boss", "That pump has the coldest water in town. Leave it *alone*.", SN, [mayor("angry", "point")], camera=CU),
 L("hero", "It's next to the old sewer. The water is making kids *sick*.", SN, [c("hero", .5, pose="point", expr="angry", scale=1.9)]),
 L(N, "Clank. The handle comes *off*.", SN, [c("hero", .5, pose="throw", expr="angry", scale=1.6)], sfx=[{"type": "hit"}]),
 L(N, "A week later: no new sick kids. *Zero*.", SD, [c("kid", .5, pose="wave", expr="grin", scale=1.5)], ui={"type": "counter", "from": 7, "to": 0, "label": "NEW CASES THIS WEEK"}, sfx=[{"type": "powerup"}]),
 L("scientist", "In 1858, the smell finally pushed Parliament. Disraeli called the Thames a *Stygian pool*.", news("1858: 'A STYGIAN POOL'"), bitc("grin")),
 L("bit", "The bill was tabled June fifteenth. It became law on August *second*.", RD, [c("bit", .5, expr="happy", scale=1.6)], ui=card("THE BILL", "JUNE 15 → AUG 2, 1858", "#2FBF71")),
 L("bit", "London could borrow three million pounds. Paid back by every household. For *forty years*.", RD, [c("bit", .8, expr="think", scale=.9)], ui={"type": "counter", "from": 0, "to": 3, "prefix": "£", "suffix": "M", "label": "TO CLEAN A CITY"}),
 L(N, "Riverton votes. A sewer tax. It *passes*.", RD, town("happy", "cheer")),
 L("boss", "Fine. But who's going to *build* it?", RD, [mayor("neutral", "shrug")], camera=CU),
 L(N, "Every head turns. *To Jay*.", RD, [c("hero", .5, pose="idle", expr="shocked", scale=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. Jay has to build a *sewer*.", RD, [c("hero", .5, pose="idle", expr="shocked", scale=1.9)]),
 L("hero", "Bit. How do you build a sewer for a whole *town*?", RN, [c("hero", .5, pose="facepalm", expr="scared", scale=1.9)], camera=CU),
 L("bit", "Copy the best one ever built. Joseph *Bazalgette*. London.", RN, [c("bit", .5, expr="smug", scale=1.7)]),
 L("scientist", "His idea: big tunnels along the river. Catch the sewage *before* it gets in.", SD, [], fx=[tunnels(y=1150)], ui=card("THE IDEA", "INTERCEPT IT", "#2F7BFF")),
 L("bit", "Eighty-two miles of main sewers. Eleven hundred miles of street *sewers*.", SD, [c("bit", .8, expr="shocked", scale=.9)], fx=[tunnels(y=1150)], ui={"type": "counter", "from": 0, "to": 1100, "suffix": " MI", "label": "STREET SEWERS"}),
 L("scientist", "Three hundred eighteen million *bricks*.", news("318,000,000 BRICKS"), bitc("shocked")),
 L("bit", "And the main pipes? Eleven feet *high*.", SD, [c("bit", .5, expr="happy", scale=1.6)], ui=card("MAIN PIPES", "11 FEET HIGH", "#FFD400")),
 L(N, "Here, Riverton digs. Jay, Nia, the Mayor. Even *Milo*.", SD, town("happy", "run"), fx=[tunnels(y=1300)]),
 L(N, "Then, one night, a storm. The new tunnel starts to *fill*.", SN, [], fx=[{"type": "rain"}, tunnels(y=1100)], camera=SHAKE, sfx=[{"type": "boom"}]),
 L("friend", "Jay! The pumps can't *keep up*!", SN, [c("friend", .5, pose="panic", expr="scared", scale=1.9)], fx=[{"type": "rain"}], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. The new tunnel is *flooding*.", SN, [], fx=[{"type": "rain"}, tunnels(y=1100)]),
 L(N, "Jay runs to the pump house. Bit takes over the *engines*.", SN, [c("hero", .5, pose="run", expr="angry", scale=1.5)], fx=[{"type": "rain"}, {"type": "speedLines"}]),
 L("bit", "Pump one. Pump two. *All* pumps. Full power.", RN, [c("bit", .5, expr="angry", scale=1.8)], sfx=[{"type": "alarm"}]),
 L(N, "By morning, the tunnel is *empty*. And it held.", SD, [c("hero", .5, pose="cheer", expr="grin", scale=1.6)], sfx=[{"type": "powerup"}]),
 L("scientist", "London needed huge pumps too. Crossness opened in 1865. The Prince of Wales *opened* it.", news("1865: CROSSNESS OPENS"), bitc("happy")),
 L("bit", "And the sewers ran inside new riverbanks. The Victoria, Chelsea and Albert *Embankments*.", HD, [c("bit", .8, expr="smug", scale=.9)], ui=card("NEW RIVERBANKS", "SEWERS INSIDE", "#2F7BFF")),
 L("scientist", "But the whole project took about ten more years to *finish*.", SD, [ezra("neutral", "idle")]),
 L(N, "Here, Riverton cuts the ribbon. The river already smells *better*.", HD, town("happy", "cheer"), sfx=[{"type": "ding"}]),
 L(N, "Then Bit gets an alert. From the *east side*.", HD, [c("bit", .5, expr="scared", scale=1.6)], sfx=[{"type": "alarm"}]),
 L("bit", "Three new sick kids. On the side of town we haven't *connected* yet.", HD, [c("bit", .5, expr="scared", scale=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. Sick kids on the *east side*.", HD, [c("bit", .5, expr="scared", scale=1.7)]),
 L("scientist", "That happened in London too. 1866. Cholera came back. Over five thousand *died*.", news("1866: CHOLERA RETURNS"), bitc("sad")),
 L("bit", "Almost all in the East End. The one part not yet connected to the *sewers*.", SD, [c("bit", .8, expr="sad", scale=.9)], ui={"type": "counter", "from": 0, "to": 5596, "label": "DEATHS, EAST END, 1866"}),
 L("scientist", "A water company's reservoir got sewage in it. Carried up on the *tide*.", HD, [ezra("sad", "point")], fx=[stink(.25)]),
 L("bit", "After that, London finally accepted it. Cholera travels in *water*. Not smell.", SD, [c("bit", .5, expr="think", scale=1.6)], ui=card("1866 LESSON", "IT'S THE WATER", "#2F7BFF")),
 L(N, "Here, Bit tests the east side tank. *Contaminated*.", RN, [c("bit", .5, expr="angry", scale=1.6)], ui=card("EAST TANK", "UNSAFE", "#FF4A3D")),
 L("hero", "Close it. Bring in clean water. And connect the east side. *This week*.", RN, [c("hero", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L(N, "Seven days. No sleep. The last pipe *clicks* in.", SD, town("happy", "run"), sfx=[{"type": "ding"}]),
 L(N, "No new cases. Not one. Milo is back on his *bike*.", SD, [c("kid", .5, pose="cheer", expr="grin", scale=1.6)], sfx=[{"type": "powerup"}]),
 L("scientist", "Good. Now ask the real question, Jay. Where does all the sewage *go*?", HK, [ezra("neutral", "point", s=1.9)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. Where does all the sewage *go*?", HK, [ezra("neutral", "point", s=1.9)]),
 L("hero", "Out of town. Down the river. *Away*.", HK, [c("hero", .5, pose="shrug", expr="happy", scale=1.9)], camera=CU),
 L("scientist", "That's exactly what London did. Downstream. Untreated. At high *tide*.", news("LONDON'S SEWAGE: DOWNSTREAM"), bitc("sad")),
 L("bit", "The cleaning plants came years later. The river needed a *second* fix.", HD, [c("bit", .8, expr="think", scale=.9)]),
 L(N, "Here, Riverton builds a treatment plant. Before the *river* complains.", SD, town("happy", "run"), fx=[tunnels(y=1300)]),
 L("bit", "And London? Bazalgette's sewers still work. Over a hundred and fifty years *later*.", HD, [c("bit", .5, expr="happy", scale=1.6)], ui=card("STILL IN USE", "UP TO 8 MILLION PEOPLE A DAY", "#2FBF71")),
 L("scientist", "The city kept growing. Now it serves over *nine million*.", SD, [ezra("happy", "point")]),
 L(N, "Summer again. The river is blue. And somebody *jumps in*.", HD, [c("kid", .5, pose="cheer", expr="grin", scale=1.5)], sfx=[{"type": "whoosh"}]),
 L(N, "Mayor Doyle. In a swimsuit. In the *river*.", HD, [mayor("happy", "cheer", s=1.9)], camera=CU, sfx=[{"type": "powerup"}]),
 L("bit", "My new rule. Never drink downstream of your own *toilet*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "CHECK WHAT'S UPSTREAM.")),
 end("Follow for a new What if every day."),
]

parts = [("The Smell", p1), ("The Great Stink", p2), ("The Pump", p3), ("The Handle", p4),
         ("1,100 Miles", p5), ("The Pumps", p6), ("East Side", p7), ("Downstream", p8)]

series = {
 "title": "What If Your River Smelled So Bad the Government Wanted to Move?",
 "rubric": "what-if: disaster (real history)", "mood": "mystery", "seed": 9600, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If Your River Smelled This Bad?", "What If Parliament Soaked Its Curtains?", "What If the Water Pump Was the Problem?",
         "What If You Took the Pump Handle Off?", "What If You Needed 318 Million Bricks?", "What If Your New Sewer Flooded?",
         "What If One Side of Town Wasn't Connected?", "What If It All Went Downstream?"]
blurbs = [
 "A heatwave, new flush toilets, and every one of them empties into the river. This happened in London in 1858: the Great Stink.",
 "Summer 1858: London's Parliament soaked its river-side curtains in lime chloride and talked about moving the government to Oxford.",
 "Londoners blamed cholera on bad smells. In 1854 Dr John Snow traced cases to one water pump on Broad Street and had its handle removed.",
 "The Great Stink finally moved Parliament: a sewer bill tabled on June 15, 1858 became law on August 2, with £3 million to borrow.",
 "Joseph Bazalgette's plan: 82 miles of main sewers, 1,100 miles of street sewers, 318 million bricks and pipes 11 feet high.",
 "Crossness pumping station opened in 1865; the sewers ran inside the new Victoria, Chelsea and Albert Embankments.",
 "1866: cholera killed 5,596 Londoners, almost all in the East End, the part not yet connected to Bazalgette's sewers.",
 "London's sewage first went downstream untreated. Today Bazalgette's sewers still serve a city of over nine million.",
]
tags = ["what if", "great stink", "london", "1858", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 🤢 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #greatstink #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If Your River Smelled This Bad? (Full Story)",
    "description": "In the summer of 1858, London's river smelled so bad that Parliament soaked its curtains in chemicals and thought about moving out. What if it happened to your town?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #greatstink #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "WORST *SMELL* EVER?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "harbor", "time": "day"},
 "fx": [{"type": "smog", "density": 0.4, "color": "#8FA14E", "back": True}],
 "cast": [{"id": "boss", "x": 0.93, "pose": "facepalm", "expr": "sad", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "facepalm", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 15]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
