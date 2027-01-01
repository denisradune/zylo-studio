"""Writes series.json + metadata.json + full/thumb.json for "What if your town couldn't stop dancing?" (8 parts).
Real basis: the dancing plague of 1518, Strasbourg: began mid-July 1518 with a woman (Frau Troffea) dancing in the
street with no music for days; estimates of 50 to 400 dancers; years of famine, sickness and cold before, an extremely
hot summer; the council cleared two guildhalls and the grain market, built a wooden stage and paid musicians and
professional dancers (believing more dancing would cure it), which made it worse; later public dancing was banned and
the worst-affected were taken to the shrine of St Vitus, after which it faded; some died of heart attack, stroke or
exhaustion (numbers disputed); historian John Waller: mass psychogenic illness. Town and 2026 events are fiction.
Run: python3 episodes/2026-12-21-what-if-dancing-plague/build_series.py"""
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
def troy(expr="neutral", pose="dance", x=.5, s=1.7): return c("mom", x, pose=pose, expr=expr, scale=s)
def dancers(expr="scared", n=4):
    ids = ["mom", "friend", "boss", "scientist", "kid"][:n]
    xs = [.15, .38, .62, .85, .5][:n]
    return [c(i, x, pose="dance", expr=expr, depth=.55) for i, x in zip(ids, xs)]
def mayor(expr="neutral", pose="idle", x=.5, s=1.8): return c("boss", x, pose=pose, expr=expr, scale=s)
MUSIC = [{"type": "speedLines"}]

p1 = [
 L(N, "What if your whole town couldn't stop *dancing*?", SD, dancers("scared"), camera=PUSH, sfx=[{"type": "riser"}]),
 L(N, "Monday. Seven a.m. Mrs. Troy from next door steps outside. And starts to *dance*.", SD, [troy("neutral")]),
 L(N, "No music. No headphones. Just... *dancing*.", SD, [troy("sad", s=1.9)], camera=CU),
 L("hero", "Morning, Mrs. Troy! Nice *moves*!", SD, [c("hero", .3, pose="wave", expr="grin", scale=1.3), troy("sad", x=.72, s=1.3)]),
 L("mom", "Jay. I can't *stop*.", SD, [troy("scared", s=1.9)], camera=CU),
 L(N, "Noon. She's still dancing. Her neighbors bring her *water*.", SK, [troy("sad"), c("friend", .2, pose="idle", expr="shocked", scale=1.1)]),
 L(N, "Midnight. Still *dancing*.", SN, [troy("sleepy")], sfx=[{"type": "tick"}]),
 L("bit", "Heart rate a hundred and forty. For seventeen *hours*.", SN, [c("bit", .5, expr="shocked", scale=1.6)], ui={"type": "counter", "from": 0, "to": 17, "suffix": " HRS", "label": "DANCING"}),
 L(N, "The video's already online. Two million *views*.", ph([{"from": "them", "name": "Dave", "text": "is this a challenge??"}, {"from": "them", "name": "Kim", "text": "my aunt is doing it too"}]), [], sfx=[{"type": "ding"}, {"type": "ding", "at": .4}]),
 L(N, "Grandpa Ezra watches it. And doesn't *laugh*.", RN, [c("scientist", .5, pose="phone", expr="scared", scale=1.7)]),
 L("scientist", "A woman dancing in the street. Alone. No music. That's Strasbourg. *1518*.", RN, [c("scientist", .5, pose="point", expr="scared", scale=1.9)], camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part two."),
]

p2 = [
 recap("Part two. A woman who can't stop *dancing*.", SN, [troy("sleepy")]),
 L("scientist", "July, 1518. Strasbourg. A woman steps into the street. And *dances*.", news("JULY 1518: STRASBOURG"), [c("bit", .8, expr="think", scale=.9)]),
 L("scientist", "Records call her Frau Troffea. She danced for *days*.", SD, [troy("sad", s=1.6)]),
 L("bit", "Within weeks, others joined. Estimates say fifty. Maybe four *hundred*.", SD, dancers("scared"), ui={"type": "counter", "from": 1, "to": 400, "label": "DANCERS, 1518"}),
 L("hero", "Four *hundred* people? Why?", RN, [c("hero", .5, pose="shrug", expr="shocked", scale=1.8)], camera=CU),
 L("scientist", "That's the mystery. But look at what they'd been *through*.", RN, [c("scientist", .5, pose="point", expr="sad", scale=1.7)]),
 L("bit", "Years of famine. Sickness. Brutal cold. Then an extremely hot *summer*.", SKYD, [c("bit", .8, expr="sad", scale=.9)], ui=card("BEFORE 1518", "FAMINE, SICKNESS, COLD", "#FF4A3D")),
 L(N, "Tuesday morning. Jay walks to school. And *counts*.", SD, [c("hero", .5, pose="walk", expr="neutral", scale=1.5)]),
 L(N, "The baker. *Dancing*. The bus driver. *Dancing*.", SD, dancers("scared", 3)),
 L(N, "And in the window of the school. His math *teacher*.", RD, [c("scientist", .5, pose="dance", expr="scared", scale=1.6)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part three."),
]

p3 = [
 recap("Part three. Now even the teachers are *dancing*.", RD, [c("scientist", .5, pose="dance", expr="scared", scale=1.6)]),
 L(N, "Mayor Doyle calls a press *conference*.", SD, [mayor("neutral", "point")]),
 L("boss", "Folks. I have a *plan*. If they need to dance, we let them *dance*.", SD, [mayor("grin", "cheer")], camera=CU),
 L(N, "A stage in the square. A DJ. *Speakers*.", SD, [], fx=MUSIC, ui=card("TOWN SQUARE", "DANCE IT OUT! FREE DJ", "#2F7BFF"), sfx=[{"type": "powerup"}]),
 L("scientist", "No. No, no, no. That's *exactly* what Strasbourg did.", SD, [c("scientist", .5, pose="panic", expr="scared", scale=1.8)], camera=CU),
 L("scientist", "In 1518, the city council thought more dancing would *cure* it.", news("1518: COUNCIL SAYS: KEEP DANCING"), [c("bit", .8, expr="shocked", scale=.9)]),
 L("bit", "They cleared two guildhalls and the grain market. And built a wooden *stage*.", SD, [c("bit", .5, expr="shocked", scale=1.6)], ui=card("1518 STRASBOURG", "A STAGE FOR THE DANCERS", "#FF8A3D")),
 L("bit", "Then they paid musicians. And professional dancers. To keep them *going*.", SD, [c("bit", .5, expr="angry", scale=1.6)]),
 L("hero", "And it *worked*?", SD, [c("hero", .5, pose="shrug", expr="neutral", scale=1.8)], camera=CU),
 L("scientist", "It made it *worse*.", SD, [c("scientist", .5, pose="idle", expr="sad", scale=1.9)]),
 L(N, "Saturday. The DJ drops the beat. And the square *fills up*.", SD, dancers("scared", 5), fx=MUSIC, camera=SHAKE, sfx=CLIFF),
 end("Follow so you don't miss part four."),
]

p4 = [
 recap("Part four. A stage. A DJ. And the square *fills up*.", SD, dancers("scared", 5), fx=MUSIC),
 L(N, "Some came to watch. Then they couldn't *leave*.", SD, dancers("scared", 4), fx=MUSIC),
 L("bit", "Thirty-one dancers. Forty. *Fifty-two*.", SD, [c("bit", .5, expr="glitch", scale=1.6)], ui={"type": "counter", "from": 12, "to": 52, "label": "DANCERS IN THE SQUARE"}),
 L(N, "Nia's mom is up there. Her *feet are bleeding*.", SD, [c("friend", .5, pose="panic", expr="scared", scale=1.8)], camera=CU),
 L("friend", "Mom! *MOM*! Stop!", SD, [c("friend", .5, pose="panic", expr="scared", scale=1.9)], camera=SHAKE),
 L("scientist", "In 1518, people danced until their bodies gave out.", news("1518: DANCERS COLLAPSE"), [c("bit", .8, expr="sad", scale=.9)]),
 L("bit", "Accounts say some died. Heart attacks. Strokes. *Exhaustion*.", SD, [c("bit", .5, expr="sad", scale=1.6)]),
 L("bit", "Historians still argue about how *many*.", SD, [c("bit", .5, expr="think", scale=1.6)]),
 L(N, "An ambulance pulls up. Then *another*.", SD, [], fx=[{"type": "alarm"}], sfx=[{"type": "alarm"}]),
 L("hero", "Bit. This isn't a virus. Is it?", SD, [c("hero", .5, pose="shrug", expr="scared", scale=1.9)], camera=CU),
 L("bit", "No. I think it's spreading through something *worse*. *Eyes*.", SD, [c("bit", .5, expr="shocked", scale=1.7)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part five."),
]

p5 = [
 recap("Part five. It spreads through *eyes*.", SD, [c("bit", .5, expr="shocked", scale=1.6)]),
 L("bit", "Historian John Waller studied Strasbourg for *years*.", news("WHAT CAUSED IT?"), [c("bit", .8, expr="think", scale=.9)]),
 L("bit", "His answer: mass psychogenic *illness*.", SD, [c("bit", .5, expr="think", scale=1.6)], ui=card("MASS PSYCHOGENIC ILLNESS", "STRESS + BELIEF, SPREAD BY SEEING", "#2F7BFF")),
 L("hero", "In normal *words*?", SD, [c("hero", .5, pose="shrug", expr="neutral", scale=1.8)], camera=CU),
 L("bit", "Real symptoms. Caused by stress and fear. Spread by *watching* others.", SD, [c("bit", .5, expr="neutral", scale=1.6)]),
 L("scientist", "And people in 1518 believed a saint could *curse* you with dancing. Saint Vitus.", RK, [c("scientist", .5, pose="point", expr="neutral", scale=1.7)]),
 L("bit", "If you truly believe you're cursed... your body can *act* like it.", SD, [c("bit", .5, expr="sad", scale=1.6)]),
 L("friend", "And what do *we* believe in?", SD, [c("friend", .5, pose="shrug", expr="angry", scale=1.8)], camera=CU),
 L(N, "Jay looks around. Everyone's holding a phone. Filming. Watching. *Posting*.", SD, town("shocked", "phone")),
 L("hero", "The stage isn't spreading it. The *cameras* are.", SD, [c("hero", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L(N, "On the big screen, the livestream counter hits ten *million*.", SD, [], ui={"type": "counter", "from": 2000000, "to": 10000000, "label": "WATCHING LIVE"}, camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part six."),
]

p6 = [
 recap("Part six. Ten million people *watching*.", SD, [], ui=card("LIVE", "10,000,000 WATCHING", "#FF4A3D")),
 L(N, "Jay runs to the mayor. Nia runs to the *DJ*.", SD, [c("hero", .3, pose="run", expr="angry", scale=1.2), c("friend", .65, pose="run", expr="angry", scale=1.2)], fx=MUSIC),
 L("hero", "Mayor. Shut it *down*. The music. The stage. The cameras.", SD, [c("hero", .5, pose="point", expr="angry", scale=1.9)], camera=CU),
 L("boss", "But the town is *famous*.", SD, [mayor("shocked", "shrug")]),
 L("scientist", "Strasbourg learned the hard way too. In the end, the council *banned* public dancing.", news("1518: PUBLIC DANCING BANNED"), [c("bit", .8, expr="think", scale=.9)]),
 L(N, "The mayor looks at the ambulances. And at Nia's mom. He takes the *mic*.", SD, [mayor("sad", "idle")]),
 L("boss", "Music off. Stage closed. And *phones down*. Please.", SD, [mayor("angry", "point")], camera=SHAKE),
 L(N, "The speakers go *silent*.", SD, dancers("sad", 4), sfx=[{"type": "hit"}]),
 L(N, "Bit cuts the livestream. One by one, the phones go *dark*.", SD, [c("bit", .5, expr="angry", scale=1.6)], fx=[{"type": "glitch"}]),
 L(N, "Some dancers slow down. A *little*.", SD, dancers("sad", 3)),
 L(N, "But Mrs. Troy? Six days now. She's still *dancing*.", SN, [troy("sleepy")], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part seven."),
]

p7 = [
 recap("Part seven. Six days. Mrs. Troy is still *dancing*.", SN, [troy("sleepy")]),
 L("scientist", "In 1518, they finally tried something *different*.", RK, [c("scientist", .5, pose="point", expr="neutral", scale=1.7)]),
 L("scientist", "They put the worst dancers in wagons. Took them out of the city. To a *shrine*.", news("1518: WAGONS TO THE SHRINE"), [c("bit", .8, expr="think", scale=.9)]),
 L("bit", "The shrine of Saint Vitus. Away from the crowds. And there, they *stopped*.", SKYD, [c("bit", .8, expr="happy", scale=.9)]),
 L("bit", "And without them, the dancing in the city slowly *faded*.", SD, [c("bit", .5, expr="happy", scale=1.6)]),
 L("hero", "So we need our own *shrine*. A quiet place.", SD, [c("hero", .5, pose="point", expr="neutral", scale=1.8)]),
 L(N, "Grandpa Ezra's cabin. By the lake. No signal. No *screens*.", SKYD, [c("scientist", .5, pose="wave", expr="happy", scale=1.6)]),
 L(N, "They drive Mrs. Troy there. Nia's mom. And three *others*.", SD, [c("hero", .5, pose="walk", expr="sad", scale=1.4)], fx=[{"type": "speedLines"}]),
 L(N, "Soup. Blankets. People who sit with them. And *listen*.", RN, [c("friend", .3, pose="sit", expr="sad", scale=1.2), troy("sad", "sit", .7, 1.2)]),
 L("mom", "I lost my job. In *March*. I didn't tell anyone.", RN, [troy("sad", "sit", s=1.8)], camera=CU),
 L(N, "And for the first time in a week, her feet go *still*.", RN, [troy("sleepy", "sit", s=1.6)], camera=PUSH, sfx=CLIFF),
 end("Follow so you don't miss part eight."),
]

p8 = [
 recap("Final part. Her feet go *still*.", RN, [troy("sleepy", "sit", s=1.6)]),
 L(N, "By Friday, the last dancer *stops*.", SD, [c("friend", .5, pose="cheer", expr="happy", scale=1.8)], sfx=[{"type": "powerup"}]),
 L(N, "Nia's mom sleeps for nineteen *hours*.", RD, [c("friend", .5, pose="sit", expr="happy", scale=1.6)]),
 L("hero", "Grandpa. Did anyone ever find out what *really* happened in 1518?", SD, [c("hero", .5, pose="shrug", expr="neutral", scale=1.8)]),
 L("scientist", "Not for sure. Historians still *argue*. Five hundred years later.", SD, [c("scientist", .5, pose="shrug", expr="neutral", scale=1.7)]),
 L("bit", "But the best guess fits what we saw. Stress. Fear. And a crowd *watching*.", SD, [c("bit", .5, expr="think", scale=1.6)]),
 L(N, "The town doesn't forget Mrs. Troy's *job*.", SD, town("happy")),
 L(N, "The bakery hires her. For the *morning shift*.", SD, [troy("happy", "wave")], ui=card("NOW HIRING", "MRS. TROY, HEAD BAKER", "#2FBF71")),
 L(N, "And the stage in the square? It stays. For one night a *year*.", SN, dancers("happy", 5), fx=MUSIC),
 L(N, "A dance. Two hours. Then *everyone goes home*.", SN, town("happy", "wave")),
 L("mom", "I'll stick to *baking*, thanks.", SD, [troy("grin", "idle", s=1.9)], camera=CU),
 L("bit", "My new rule. If everyone's dancing and there's no music, put the *cameras down*.", SD, [c("bit", .5, expr="smug", scale=1.7)], ui=card("BIT'S NEW RULE", "NO MUSIC? CAMERAS DOWN.")),
 end("Follow for a new What if every day."),
]

parts = [("No Music", p1), ("Strasbourg 1518", p2), ("The Stage", p3), ("Fifty-Two", p4),
         ("Eyes", p5), ("Phones Down", p6), ("The Shrine", p7), ("Still", p8)]

series = {
 "title": "What If Your Town Couldn't Stop Dancing?",
 "rubric": "what-if: disaster (real history)", "voiceEngine": "kokoro", "mood": "mystery", "seed": 9200, "every": 2,
 "names": {"hero": "JAY", "bit": "BIT", "friend": "NIA", "boss": "MAYOR DOYLE", "scientist": "GRANDPA EZRA", "kid": "MILO", "mom": "MRS. TROY"},
 "finale": {"text": "THE END", "sub": "Follow for a new What if every day"},
 "parts": [{"title": t, "lines": ls} for t, ls in parts],
}
(D / "series.json").write_text(json.dumps(series, indent=1, ensure_ascii=False) + "\n")

hooks = ["What If Your Town Couldn't Stop Dancing?", "What If 400 People Danced for Weeks?", "What If the Cure Was More Dancing?",
         "What If Dancing Could Kill You?", "What If It Spread Through Your Eyes?", "What If a City Banned Dancing?",
         "What If a Quiet Place Was the Cure?", "What If Nobody Knows Why?"]
blurbs = [
 "A woman starts dancing in the street with no music and can't stop. In July 1518, this really happened in Strasbourg.",
 "Strasbourg, 1518: Frau Troffea danced for days, and estimates say 50 to 400 people joined her after years of famine and cold.",
 "In 1518, Strasbourg's council thought more dancing would cure it: guildhalls, a wooden stage, paid musicians. It got worse.",
 "Accounts of the 1518 dancing plague say some dancers died of heart attacks, strokes and exhaustion. Historians argue how many.",
 "Historian John Waller's explanation of the dancing plague: mass psychogenic illness, stress and belief spread by watching.",
 "In the end, Strasbourg banned public dancing. What happens when the music stops and the phones go down?",
 "The worst-affected dancers of 1518 were taken to the shrine of St Vitus, away from the crowds. There, they stopped.",
 "Five hundred years later, historians still argue about the dancing plague of 1518. The best guess: stress, fear and a watching crowd.",
]
tags = ["what if", "dancing plague", "1518", "strasbourg", "history", "animation", "story", "shorts"]
def ttl(i):
    t2 = f"{hooks[i]} 💃 Part {i + 1} #shorts"
    return t2 if len(t2) <= 60 else f"{hooks[i]} Part {i + 1} #shorts"
meta = {}
for i in range(8):
    meta[f"part{i + 1}"] = {
        "title": ttl(i), "short": True,
        "description": f"{blurbs[i]}\nAn original animated \"What if...?\" story by zylo, part {i + 1} of 8.\n\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #dancingplague #animation #shorts",
        "tags": tags, "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
meta["full"] = {
    "title": "What If Your Town Couldn't Stop Dancing? (Full Story)",
    "description": "In July 1518, a woman in Strasbourg started dancing in the street and couldn't stop, and soon dozens or hundreds joined her. The city's cure? More dancing. What if it happened in your town today?\nAn original animated \"What if...?\" story by zylo: all eight parts in one.\n\n{chapters}\nFollow for a new \"What if...?\" every day.\n\n#whatif #history #dancingplague #animation #story",
    "tags": [t for t in tags if t != "shorts"], "categoryId": "1", "privacy": "public", "madeForKids": False, "syntheticMedia": False}
mp = D / "metadata.json"
if mp.exists():
    old = json.loads(mp.read_text())
    for k, v in meta.items():
        if "publishAt" in old.get(k, {}): v["publishAt"] = old[k]["publishAt"]
mp.write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")

(D / "full").mkdir(exist_ok=True)
(D / "full/thumb.json").write_text(json.dumps({
 "text": "*CAN'T* STOP DANCING?!", "badge": "FULL STORY", "cropY": 880, "set": {"type": "street", "time": "night"},
 "fx": [{"type": "speedLines"}],
 "cast": [{"id": "mom", "x": 0.93, "pose": "dance", "expr": "scared", "scale": 1.0, "y": 1640, "facing": -1},
          {"id": "hero", "x": 0.72, "pose": "panic", "expr": "shocked", "scale": 1.3, "y": 1760},
          {"id": "bit", "x": 0.56, "expr": "shocked", "scale": 0.55, "y": 1215}]}, indent=1) + "\n")

for i, (t, ls) in enumerate(parts):
    spoken = [l for l in ls if not l.get("end")]
    w = sum(len(re.sub(r"[*\"]", "", l["say"]).split()) for l in spoken)
    long_ = [l["say"] for l in spoken if len(re.sub(r"[*\"]", "", l["say"]).split()) > 14]
    print(f"part{i + 1} {t!r}: {len(ls)} lines, {w} words", "LONG:" if long_ else "", long_ or "")
for k, v in meta.items():
    print(k, len(v["title"]), v["title"])
