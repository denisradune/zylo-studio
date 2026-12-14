"""Writes series.json + metadata.json + full/thumb.json for "What if a rich club's dam broke above your town?" (8 parts).
Real basis: the Johnstown Flood, 31 May 1889 (NPS + Wikipedia): the South Fork Fishing and Hunting Club of wealthy
Pittsburgh industrialists lowered the dam by up to 3 ft for a carriage road, put a fish screen in the spillway, never
replaced the relief pipes (sold for scrap); at least three telegraph warnings; breach 2:50-2:55 pm; 14.55 million m3;
wave 30-60 ft averaging ~40 mph, 14 miles in about an hour, city destroyed in ~10 minutes; 2,209 dead (official list);
Stone Bridge debris fire (at least 80 died, burned 3 days, 30 acres); club never held legally responsible, no legal
compensation, defended as an act of God; Clara Barton arrived June 5, stayed over five months, first major Red Cross
disaster relief. The town, the Summit Club and the 2026 flood are fiction.
Run: python3 episodes/2026-12-14-what-if-dam-broke/build_series.py"""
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
SKYD = {"type": "sky", "time": "day"}; SKYK = {"type": "sky", "time": "dusk"}; SKYR = {"type": "sky", "time": "red"}
def club(expr="smug", pose="idle", x=.5, s=1.8): return c("owner", x, pose=pose, expr=expr, scale=s)
WATER = "#3E7FB0"
RAIN = [{"type": "rain"}]
def dam(**kw): return {"type": "dam", "lowered": True, "screen": True, "back": True, **kw}
def flood(level=1500, **kw): return {"type": "flood", "level": level, "color": WATER, **kw}
def mayor(expr="neutral", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)
CLUB = "#2F7BFF"

p1 = [
 L(N, "What if a rich club's dam *broke* above your town?", SKYK, [], fx=[dam(breach=True)], camera=SHAKE, sfx=[{"type": "riser"}, {"type": "boom", "at": .6}]),
 L(N, "It's been raining for *three days*. Hard.", SK, town("sad"), fx=RAIN),
 L(N, "Up the valley sits Lake Bellmore. It belongs to the *Summit Club*.", SKYD, [], fx=[dam(level=1180)], ui=card("SUMMIT CLUB", "MEMBERS ONLY", CLUB)),
 L("friend", "Rich people. Sailboats. A *private* lake. Above *our* houses.", SK, [c("friend", .5, pose="point", expr="angry", scale=1.8)], fx=RAIN),
 L(N, "Jay and Bit hike up to look at the *dam*.", SKYK, [c("hero", .78, pose="walk", expr="neutral", scale=.9)], fx=[dam(level=1150), *RAIN]),
 L("bit", "The top was flattened. For a road. For their *cars*.", SKYK, [c("bit", .8, expr="think", scale=.9)], fx=[dam(level=1150)], ui=card("THE DAM TOP", "LOWERED FOR A ROAD", "#FF8A3D")),
 L("hero", "And what's that *grate*? In the overflow?", SKYK, [c("hero", .8, pose="point", expr="shocked", scale=1.0)], fx=[dam(level=1140), *RAIN], camera=PUSH),
 L(N, "A man in a club jacket smiles. And *explains*.", SD, [club("smug", "point")], fx=RAIN),
 L("owner", "A fish screen. Keeps the trout *in*. Members love the trout.", SD, [club("grin", "shrug")], fx=RAIN, camera=CU),
 L("bit", "Jay. It's full of branches. The water can't get *out*.", SKYK, [c("bit", .8, expr="shocked", scale=.9)], fx=[dam(level=1120), *RAIN]),
 L(N, "Back home, Grandpa Ezra sees the photos. And goes *pale*.", RK, [c("scientist", .5, pose="phone", expr="scared", scale=1.7)], fx=RAIN),
 L("scientist", "A club lake. A lowered dam. A fish screen. That's *Johnstown*. 1889.", RK, [c("scientist", .5, pose="idle", expr="scared", scale=1.9)], camera=CU, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. A club dam. Just like *Johnstown*.", SKYK, [], fx=[dam(level=1120), *RAIN]),
 L("scientist", "Pennsylvania, 1889. Above the town of Johnstown: a lake. And an old *dam*.", news("1889: JOHNSTOWN, PENNSYLVANIA"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "It belonged to a private club. Rich steel men from *Pittsburgh*.", RK, [c("scientist", .5, pose="point", expr="neutral", scale=1.7)], ui=card("SOUTH FORK CLUB", "FISHING AND HUNTING", CLUB)),
 L("bit", "They lowered the dam by up to three feet. To fit a *carriage road*.", SKYD, [c("bit", .8, expr="angry", scale=.9)], fx=[dam(level=1200)], ui={"type": "counter", "from": 0, "to": 3, "suffix": " FT", "label": "DAM LOWERED BY"}),
 L("bit", "They put a fish screen in the spillway. To keep their fish *in*.", SKYD, [c("bit", .8, expr="angry", scale=.9)], fx=[dam(level=1200)]),
 L("scientist", "And the pipes to drain the lake? Sold off for *scrap*. Never replaced.", RK, [c("scientist", .5, pose="shrug", expr="angry", scale=1.7)], ui=card("RELIEF PIPES", "SOLD FOR SCRAP", "#FF4A3D")),
 L("hero", "So when it rains, the water has *nowhere* to go.", RK, [c("hero", .5, pose="facepalm", expr="scared", scale=1.9)], camera=CU),
 L("scientist", "Then came May 1889. The biggest rain anyone *remembered*.", SK, [], fx=RAIN),
 L(N, "Here, the rain gets *worse*.", SK, town("scared"), fx=RAIN, sfx=[{"type": "whoosh"}]),
 L("bit", "Lake level: rising. Two inches an *hour*.", SKYK, [c("bit", .8, expr="shocked", scale=.9)], fx=[dam(level=1020), *RAIN], ui={"type": "counter", "from": 90, "to": 98, "suffix": "%", "label": "LAKE FULL"}),
 L(N, "By midnight, the water is touching the *road*.", SKYK, [], fx=[dam(overflow=True), *RAIN], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. The water is touching the *road*.", SKYK, [], fx=[dam(overflow=True), *RAIN]),
 L("scientist", "In 1889, workers dug. They tried to unclog the *spillway*.", news("MAY 31, 1889: CREWS DIG AT THE DAM"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("scientist", "The grate and a broken fish trap were jammed with *debris*.", SKYK, [c("scientist", .8, pose="shrug", expr="sad", scale=.9)], fx=[dam(overflow=True), *RAIN]),
 L("scientist", "A rider galloped to the telegraph office. To warn Johnstown.", SK, [c("scientist", .5, pose="point", expr="scared", scale=1.7)], fx=RAIN),
 L("bit", "At least *three* warnings were sent that day. The last one around *three p.m.*", SD, [c("bit", .5, expr="think", scale=1.6)], fx=RAIN, ui={"type": "counter", "from": 0, "to": 3, "label": "TELEGRAPH WARNINGS"}),
 L(N, "Here, Bit doesn't need a horse. It sends an alert to *every phone*.", lock("06:41", ("TOWN ALERT", "DAM MAY FAIL. GO UPHILL NOW."), ("TOWN ALERT", "THIS IS NOT A DRILL.")), [], sfx=[{"type": "alarm"}]),
 L(N, "And the town chat answers. *Sort of*.", ph([{"from": "them", "name": "Dave", "text": "bit cried wolf last week about the snow"}, {"from": "them", "name": "Kim", "text": "my basement is fine lol"}]), [], sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L(N, "The mayor is on the phone. With the *club*.", SD, [mayor("neutral", "phone")], fx=RAIN),
 L("boss", "They say the dam is *fine*. Let's not cause a *panic*.", SD, [mayor("smug", "phone")], fx=RAIN, camera=CU),
 L("hero", "Mayor. The water is going *over the top*.", SD, [c("hero", .5, pose="point", expr="angry", scale=1.9)], fx=RAIN, camera=CU),
 L(N, "Then Bit's sensor at the dam goes *silent*.", SKYK, [c("bit", .8, expr="glitch", scale=.9)], fx=[dam(overflow=True), *RAIN], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. Bit's sensor at the dam went *silent*.", SKYK, [c("bit", .8, expr="glitch", scale=.9)], fx=[dam(overflow=True), *RAIN]),
 L("scientist", "1889. Between two fifty and two fifty-five p.m. The dam *broke*.", news("2:50 PM: THE DAM BREAKS"), [c("bit", .8, expr="shocked", scale=.9)]),
 L(N, "Here, it goes the same way. The middle just *washes out*.", SKYK, [], fx=[dam(breach=True), *RAIN], camera=SHAKE, sfx=[{"type": "boom"}]),
 L("bit", "In 1889: fourteen and a half million cubic meters of water. *Let go*.", SKYK, [c("bit", .85, expr="shocked", scale=.8)], fx=[dam(breach=True)], ui={"type": "counter", "from": 0, "to": 14550000, "suffix": " M³", "label": "WATER RELEASED"}),
 L("bit", "For a while, it flowed like the *Mississippi River*.", SKYK, [], fx=[dam(breach=True)], ui=card("FLOW RATE", "LIKE THE MISSISSIPPI", "#FF4A3D")),
 L("scientist", "A wave thirty to sixty feet high. Full of trees. Houses. *Trains*.", SD, [], fx=[flood(1500, wave=True)], sfx=[{"type": "whoosh"}]),
 L("hero", "Bit. How long until it gets *here*?", SD, [c("hero", .5, pose="panic", expr="scared", scale=1.9)], fx=RAIN, camera=CU),
 L("bit", "Johnstown was fourteen miles away. The water took about an *hour*.", SD, [c("bit", .5, expr="think", scale=1.6)], ui={"type": "counter", "from": 60, "to": 0, "suffix": " MIN", "label": "TO JOHNSTOWN, 1889"}),
 L("bit", "We're nine miles away. So: maybe *forty minutes*.", SD, [c("bit", .5, expr="scared", scale=1.6)], ui={"type": "counter", "from": 40, "to": 39, "suffix": " MIN", "label": "TO US"}),
 L(N, "Jay grabs the mayor's megaphone. Out of his *hand*.", SD, [c("hero", .3, pose="point", expr="angry", scale=1.3), mayor("shocked", "panic", .7, 1.3)], fx=RAIN),
 L("hero", "EVERYONE. UPHILL. *NOW*.", SD, [c("hero", .5, pose="point", expr="angry", scale=1.9)], fx=RAIN, camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. Forty minutes. Everyone *uphill*.", SD, [c("hero", .5, pose="point", expr="angry", scale=1.7)], fx=RAIN),
 L(N, "The whole town runs. Kids. Dogs. A man carrying a *TV*.", SD, town("scared", "run"), fx=[*RAIN, {"type": "speedLines"}]),
 L(N, "Grandpa Ezra is slow. Jay puts him on his *back*.", SD, [c("hero", .5, pose="run", expr="angry", scale=1.6)], fx=RAIN),
 L("scientist", "In Johnstown, it took the water about *ten minutes*. To destroy the city.", news("1889: CITY DESTROYED IN 10 MINUTES"), [c("bit", .8, expr="sad", scale=.9)]),
 L("scientist", "The official count: two thousand two hundred nine people. *Gone*.", SK, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)], fx=RAIN, ui={"type": "counter", "from": 0, "to": 2209, "label": "OFFICIAL DEATH TOLL, 1889"}),
 L(N, "Thirty-eight minutes. The last car makes it up the *hill*.", SD, town("scared"), fx=RAIN),
 L(N, "Then they hear it. Not water. A *roar*. Like a train.", SK, [c("hero", .5, pose="idle", expr="scared", scale=1.8)], fx=RAIN, camera=PUSH),
 L(N, "The wave comes round the bend. *Brown*. Full of trees.", SD, [], fx=[flood(1450, wave=True, color="#6B5A3A")], camera=SHAKE, sfx=[{"type": "boom"}]),
 L(N, "It takes the gas station. The school bus. Main *Street*.", SD, [], fx=[flood(1350, rise=1.2, color="#6B5A3A")]),
 L(N, "But not one person. *Everyone* is on the hill.", SD, town("sad", "idle")),
 L("bit", "Jay. The old stone bridge. Everything is piling up *against it*.", SD, [c("bit", .5, expr="shocked", scale=1.6)], fx=[flood(1500, color="#6B5A3A")], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. Everything is piling up at the *bridge*.", SD, [], fx=[flood(1500, color="#6B5A3A")]),
 L("scientist", "In 1889, Johnstown had a stone bridge too. It *held*.", news("1889: THE STONE BRIDGE HOLDS"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "Houses, trees, train cars. All jammed against it. People *on top*.", SK, [c("scientist", .5, pose="idle", expr="sad", scale=1.7)]),
 L("scientist", "Then the pile caught *fire*.", SKYR, [], fx=[{"type": "glow", "x": 540, "y": 900, "r": 420}], sfx=[{"type": "hit"}]),
 L("bit", "At least eighty people died there. The fire burned for *three days*.", SKYR, [c("bit", .5, expr="sad", scale=1.5)], ui={"type": "counter", "from": 0, "to": 3, "suffix": " DAYS", "label": "THE FIRE BURNED"}),
 L("bit", "When the water left, the debris covered thirty *acres*.", SD, [c("bit", .5, expr="sad", scale=1.5)], ui=card("THE DEBRIS", "30 ACRES", "#FF4A3D")),
 L("hero", "Our bridge has a gas station *next to it*.", SD, [c("hero", .5, pose="point", expr="scared", scale=1.9)], camera=CU),
 L(N, "Nia is already on the phone. With the fire *chief*.", SD, [c("friend", .5, pose="phone", expr="angry", scale=1.8)]),
 L(N, "Foam trucks. Up on the ridge. Hoses on the *pile*.", SD, [], fx=[flood(1550, color="#6B5A3A")], sfx=[{"type": "whoosh"}]),
 L(N, "A spark. Then *foam*. Then nothing.", SD, [], fx=[flood(1550, color="#6B5A3A", foam=True)]),
 L(N, "By morning, the water's gone. The town is *mud*.", SD, town("sad")),
 L(N, "And a shiny car drives in. With a *Summit Club* flag.", SD, [club("smug", "idle")], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]


p7 = [
 recap("Part seven. The *Summit Club* drives into town.", SD, [club("smug", "idle")]),
 L(N, "A lawyer steps out. Clean shoes. In all this *mud*.", SD, [club("smug", "point")]),
 L("owner", "The club is very sad. But this was an *act of God*.", SD, [club("smug", "shrug")], camera=CU),
 L("friend", "An act of *God*? You built a *road* on the dam.", SD, [c("friend", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L("scientist", "That's what they said in 1889. Word for *word*.", SD, [c("scientist", .5, pose="idle", expr="angry", scale=1.7)]),
 L("scientist", "The club's lawyers argued it was a natural disaster. An act of *God*.", news("1889: CLUB CALLS IT 'ACT OF GOD'"), [c("bit", .8, expr="angry", scale=.9)]),
 L("bit", "Neither the club nor its members were ever held legally *responsible*.", SD, [c("bit", .5, expr="angry", scale=1.6)]),
 L("bit", "And the survivors? No legal compensation. *Ever*.", SD, [c("bit", .5, expr="sad", scale=1.6)], ui=card("COMPENSATION PAID", "$0", "#FF4A3D")),
 L(N, "Jay pulls out his phone. The photos from part *one*.", SD, [c("hero", .5, pose="phone", expr="angry", scale=1.8)]),
 L(N, "The flattened top. The fish screen. Full of *branches*.", SKYK, [], fx=[dam(level=1120)], camera=PUSH),
 L("hero", "God didn't put in a *fish screen*.", SD, [c("hero", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L(N, "The lawyer stops smiling. And reaches for his *phone*.", SD, [club("shocked", "phone")], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. God didn't put in a *fish screen*.", SD, [c("hero", .5, pose="point", expr="angry", scale=1.8)]),
 L(N, "The photos go *everywhere*. News. TV. A hundred million views.", news("CLUB DAM PHOTOS GO VIRAL"), [c("bit", .8, expr="smug", scale=.9)]),
 L(N, "By Friday, the club agrees to pay. For *every* house.", SD, town("happy"), ui=card("SUMMIT CLUB", "PAYS FOR EVERY HOUSE", "#2FBF71")),
 L("hero", "Grandpa. Did *anyone* help Johnstown?", SD, [c("hero", .5, pose="shrug", expr="sad", scale=1.8)]),
 L("scientist", "Yes. Clara Barton. And her new American *Red Cross*.", news("JUNE 5, 1889: THE RED CROSS ARRIVES"), [c("bit", .8, expr="happy", scale=.9)]),
 L("scientist", "It was their first major disaster relief. She stayed more than *five months*.", SD, [c("scientist", .5, pose="point", expr="happy", scale=1.7)], ui={"type": "counter", "from": 0, "to": 5, "suffix": "+ MONTHS", "label": "CLARA BARTON STAYED"}),
 L(N, "And here, the volunteers come too. Shovels. Soup. *Dry socks*.", SD, town("happy", "cheer"), sfx=[{"type": "powerup"}]),
 L(N, "Nia brings a clipboard. Every basement gets a *name*.", SD, [c("friend", .5, pose="point", expr="happy", scale=1.8)]),
 L("bit", "Today the club's lake bed is part of a national memorial. Run by the *Park Service*.", SKYD, [c("bit", .8, expr="happy", scale=.9)], fx=[{"type": "dam", "level": 1500, "back": True}]),
 L(N, "And Lake Bellmore? Drained. *Inspected*. No more fish screen.", SKYD, [], fx=[{"type": "dam", "level": 1500, "back": True}]),
 L("kid", "Can the trout come to *my* house?", SD, [c("kid", .5, pose="shrug", expr="grin", scale=1.9)], camera=CU),
 L("bit", "My new rule. If a rich club owns the dam above you, *check the dam*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "CHECK THE DAM.")),
 end("Follow for a new What if every day."),
]

parts = [("The Club Lake", p1), ("Johnstown", p2), ("Three Warnings", p3), ("The Breach", p4),
         ("Uphill", p5), ("The Stone Bridge", p6), ("Act of God", p7), ("The Red Cross", p8)]

series = {
 "title": "What If a Rich Club's Dam Broke Above Your Town?",
 "rubric": "what-if: disaster (real history)", "mood": "tension", "seed": 8900, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO", "owner": "SUMMIT CLUB"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If a Rich Club's Dam Broke Above You?", "What If a Dam Was Lowered for a Road?", "What If the Warning Came Too Late?",
         "What If a Lake Ran Like the Mississippi?", "What If You Had 40 Minutes to Run?", "What If a Bridge Caught Fire in a Flood?",
         "What If They Called It an Act of God?", "What If Help Stayed for Five Months?"]
blurbs = [
 "Three days of rain, a private club lake above town, and a fish screen full of branches. In 1889, this was Johnstown.",
 "Johnstown, 1889: a rich club lowered the old dam by up to 3 feet for a carriage road. Its drain pipes had been sold for scrap.",
 "In 1889, at least three telegraph warnings were sent to Johnstown. Here, Bit sends an alert to every phone.",
 "Between 2:50 and 2:55 pm on May 31, 1889, the South Fork Dam broke: 14.5 million cubic meters of water let go.",
 "The 1889 wave took about an hour to travel 14 miles, then about 10 minutes to destroy Johnstown. Official toll: 2,209.",
 "In Johnstown, debris jammed against the Stone Bridge and caught fire. At least 80 died there; it burned for three days.",
 "The club's lawyers called the Johnstown Flood an act of God. No legal compensation was ever paid to survivors.",
 "Clara Barton and the American Red Cross arrived on June 5, 1889, their first major disaster relief. She stayed over five months.",
]
tags = ["what if", "johnstown flood", "1889", "dam failure", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 🌊 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #johnstownflood #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If a Rich Club's Dam Broke Above You? (Full Story)",
    "description": "On May 31, 1889, a rich club's dam above Johnstown, Pennsylvania failed: a 30 to 60 foot wave, more than 2,200 dead, and nobody held responsible. What if it happened above your town today?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #johnstownflood #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*DAM* BROKE?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "sky", "time": "dusk"},
 "fx": [{"type": "dam", "x": 360, "lowered": True, "breach": True}, {"type": "rain"}],
 "cast": [{"id": "scientist", "x": 0.93, "pose": "panic", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "panic", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 13]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
