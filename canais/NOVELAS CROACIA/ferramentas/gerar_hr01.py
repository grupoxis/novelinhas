"""Roteiro 01 croata "Bračna noć". Usa gerar_base.py (cópia do gerador espanhol) trocando elenco, locais e idioma.
Uso: python gerar_hr01.py prompts [N..] | img_submit [N..] | img_poll | vid_auto [N..]"""
import os, sys, json, re
import gerar_base as g
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..", "roteiros", "ROTEIRO_01_BRACNA_NOC")
g.R, g.PID = R, 12
g.IMG_DIR, g.VID_DIR = os.path.join(R, "imagens"), os.path.join(R, "videos")
g.IMG_ST, g.VID_ST = os.path.join(R, "imagens_state.json"), os.path.join(R, "videos_state.json")
g.STYLE = "Photorealistic cinematic 16:9 film still, natural skin texture, like a high-end Croatian Adriatic family drama, natural Mediterranean light."
g.VOICE = {"Lucija": ("despina", "young adult female"), "Ante": ("rasalgethi", "deep older male"), "Domagoj": ("orus", "firm male"),
           "Tonka": ("vindemiatrix", "elderly female"), "Mate": ("achird", "young male")}


def cast(ch):
    wed = ch in (1, 4, 5)
    return {"Lucija": "[LucijaMlada] (Lucija, 21-year-old adult Croatian woman, light-brown hair in an elegant low bun, hazel-green eyes, small silver studs, modest ivory satin long-sleeve wedding dress with a closed boat neckline)" if wed else
            "[Lucija] (21-year-old adult Croatian woman, light-brown wavy hair in a low ponytail, hazel-green eyes, small silver studs, navy-and-white striped long-sleeve top, beige trousers)",
            "Ante": "[AnteOdijelo] (Ante, 69-year-old tall Croatian man, short grey-white hair, clean-shaven, sun-tanned, dark-navy three-piece suit, white shirt, silver-grey tie)" if wed or ch == 12 else
            "[Ante] (69-year-old tall Croatian man, short grey-white hair, clean-shaven, sun-tanned, light-blue linen shirt with rolled sleeves, beige chinos)",
            "Domagoj": "[Domagoj] (38-year-old Croatian man, short dark-blond hair, trimmed short beard, slim black suit, light-grey shirt, no tie)",
            "Tonka": "[Tonka] (72-year-old Dalmatian grandmother, short curly white hair, dark-green knit cardigan over a white blouse with tiny blue flowers, long navy skirt, small gold earrings)",
            "Mate": "[Mate] (25-year-old adult Croatian man, straight medium-brown hair with side fringe, clean-shaven, round tortoiseshell glasses, white shirt, burgundy thin-knit vest, grey trousers)"}


g.cast = cast
g.LOC = {
 "SalonVile": "[SalonVile] INTERIOR sitting room of an old Dalmatian stone villa at NIGHT, white limestone walls, dark wooden beams, two linen armchairs, small round table with a ceramic lamp, heavy wooden door, green-shuttered window with dark night outside, warm lamplight, no bed",
 "HodnikVile": "[HodnikVile] INTERIOR vaulted limestone corridor of the villa at NIGHT, warm wall lamps, heavy wooden door",
 "DvoristeNone": "[DvoristeNone] EXTERIOR tiny stone courtyard of an old house in Split, white limestone walls, green shutters, grapevine pergola, potted geraniums, stone stairway, wooden table with simple chairs, iron gate",
 "KavanaRiva": "[KavanaRiva] EXTERIOR cafe terrace on the seafront promenade of Split in the MORNING, white stone paving, palm trees, wicker chairs, small round tables, blank white parasols, sea with small boats",
 "VrtVjencanje": "[VrtVjencanje] EXTERIOR garden of a white stone villa on the island of Brac decorated for a small civil wedding, late AFTERNOON, olive trees, lavender, white wooden chairs, blue Adriatic in the distance",
 "Blagovaonica": "[Blagovaonica] INTERIOR dining room of the Dalmatian stone villa in the MORNING, long olive-wood table, small copper coffee pot, round homemade bread, dried figs, white stone walls, open green-shuttered window with sea view",
 "BiljeznikInt": "[BiljeznikInt] INTERIOR waiting room of an old notary office in Split in DAYLIGHT, parquet floor, wooden chairs along the wall, dark shelves with plain binders, frosted glass doors without lettering",
 "BiljeznikExt": "[BiljeznikExt] EXTERIOR old-town street in Split in DAYLIGHT, white limestone building with green shutters and an arched doorway, parked silver compact car with blank plate, no signs",
 "Maslinik": "[Maslinik] EXTERIOR old olive grove on the island of Brac at GOLDEN HOUR, gnarled silver-green olive trees, dry-stone walls, red earth, the Adriatic below",
 "UredUljare": "[UredUljare] INTERIOR office in an old stone olive-oil mill at NIGHT, big wooden desk, leather chairs, glass wall with a glass door to the hall with a large old millstone and steel tanks, warm desk lamp",
 "PasilloDest": "INTERIOR dark hall of an old stone olive-oil mill at NIGHT, large old millstone and steel tanks in the shadows, the closed glass door of a warmly lit office",
 "DestExt": "EXTERIOR old limestone olive-oil mill building on a Dalmatian island at NIGHT, warm lights in its windows, olive trees in front, no signs",
 "AutoInt": "INTERIOR of a compact white European car driving at NIGHT, left-hand drive, soft dashboard glow without readable numbers, pitch-dark olive groves outside the windows",
 "AutoTras": "[AutoInt] INTERIOR of the compact car at NIGHT, narrow road between dry-stone walls lit by the headlights",
 "Camino": "EXTERIOR narrow road between dry-stone walls and olive trees on a Dalmatian island at NIGHT under a dark blue sky",
 "HodnikSuda": "[HodnikSuda] INTERIOR hallway of an old Austro-Hungarian era courthouse in Split in the MORNING, terrazzo floor, tall white doors, wooden benches, big windows, no signs",
 "SudExt": "EXTERIOR Austro-Hungarian era courthouse facade in Split in the MORNING, pale stone, wide steps, no signs, no flags",
}
g.CHLOC = {1: "SalonVile", 2: "DvoristeNone", 3: "KavanaRiva", 4: "VrtVjencanje", 5: "SalonVile", 6: "Blagovaonica", 7: "BiljeznikInt", 8: "Maslinik", 9: "UredUljare",
           10: "AutoInt", 11: "DvoristeNone", 12: "HodnikSuda", 13: "SalonVile"}
g.CLOC = {12: "HodnikVile", 80: "BiljeznikExt", 91: "BiljeznikExt", 92: "BiljeznikExt", 105: "DestExt", 106: "PasilloDest", 112: "PasilloDest", 115: "UredUljare",
          116: "Camino", 121: "AutoTras", 139: "SudExt", 164: "DvoristeNone"}
NM = {"Valeria": "Lucija", "Aurelio": "Ante", "Iván": "Domagoj", "Ivan": "Domagoj", "Lupe": "Tonka", "Rodrigo": "Mate"}
def rn(t):
    for a, b in NM.items(): t = t.replace(a, b)
    return t.replace("leather armchair", "linen armchair").replace("pickup truck", "compact car")
g.SIL = {n: ([NM[v] for v in vs], rn(a)) for n, (vs, a) in g.SIL.items()}
g.ACT = {n: rn(a) for n, a in g.ACT.items()}
def sil(n, a): g.SIL[n] = (g.SIL[n][0], a)
sil(30, "Quiet establishing view of the seafront promenade, palm trees and the empty cafe terrace"); sil(36, "She is frozen in surprise, holding a small round tray with one coffee cup, lips slightly parted")
sil(41, "He walks along the promenade toward the camera with a determined stride, full body"); sil(45, "Quiet establishing view of the villa garden, the olive trees and the sea")
sil(86, "Seated on a chair, she narrows her eyes, watching someone off-screen knowingly"); sil(93, "Quiet establishing view of the olive grove and the sea")
sil(94, "They walk side by side with space between them along the path between the olive trees, toward the camera, full bodies"); sil(79, "He slowly lowers a small white coffee cup to the table, realizing something serious")
g.ACT.update({31: "He is seated at a cafe table; she stands beside it with a small tray, having just served him a coffee.", 67: "They sit at opposite sides of the dining table, a small coffee cup in front of him.",
 46: "Tonka holds a small sprig of lavender in one hand, smiling mischievously.", 81: "Tonka sits on a wooden chair, Lucija stands beside her.",
 85: "He nervously adjusts his round glasses with one hand.", 90: "He nervously adjusts his round glasses with one hand.", 91: "They walk along the stone street.",
 18: "Tonka waters her geraniums with a small metal watering can; Lucija has just come in holding a plain envelope."})
g.TIME = {2: g.TIME[2], 11: g.TIME[11], 13: g.TIME[13]}


def parse():
    out, ch = [], 0
    for ln in open(os.path.join(R, "ROTEIRO_01_BRACNA_NOC.txt"), encoding="utf-8"):
        m = re.match(r"CAPÍTULO (\d+)", ln)
        if m: ch = int(m[1]); continue
        m = re.match(r"^(\d{3}) \[([A-Z0-9+\-]+)\] (\d)s \| (.*)$", ln.strip())
        if not m or not ch: continue
        f = re.search(r"\| (LUCIJA|ANTE|DOMAGOJ|TONKA|MATE): (.+)$", m[4]); c = re.search(r"COSTAS: ([^|]*)", m[4])
        out.append(dict(n=int(m[1]), ch=ch, code=m[2], dur=int(m[3]), who=f[1].capitalize() if f else None, text=f[2].strip() if f else None,
                        back=re.findall("Lucija|Ante|Domagoj|Tonka|Mate", c[1]) if c else []))
    return out


g.parse = parse
# quem fala sempre de frente em todo plano com mais de uma pessoa (GER34 e 2S)
for c in parse():
    if c["code"] in ("GER34", "2S") and c["back"]: g.FIX[c["n"]] = g.FR
_b = g.build
def build():
    P = _b()
    for p in P:
        if p["loc"] == "DvoristeNone": p["img_prompt"] = p["img_prompt"].replace("wooden table with simple chairs, iron gate", "wooden table with simple chairs, iron gate, " + g.TIME[p["ch"]], 1)
        p["img_prompt"] = p["img_prompt"].replace("of the truck", "of the car")
    return P
g.build = build
_v = g.vprompt
g.vprompt = lambda p: _v(p).replace("Mexican Spanish with a natural Mexican accent", "Croatian (hrvatski jezik) with a natural native Croatian accent from Dalmatia").replace("inside the truck", "inside the car")

# cenas refeitas do zero (filtro de pessoa famosa ou defeito): n -> (plano, quem aparece, encenação da imagem, ação do vídeo)
OVR = {
 52: ("Wide shot, 28mm lens, eye level, full body, the garden visible all around", "Domagoj", "He stands on the stone path between the white wooden chairs, hands in his trouser pockets, face toward the camera, cold and annoyed, lips slightly parted", "A man in a black suit stands in a garden with white chairs and talks coldly to someone off-screen"),
 142: ("Wide shot, 28mm lens, eye level, full body, the long hallway visible", "Domagoj", "He stands beside a tall window with one hand resting on the window sill, face toward the camera, confused and uneasy, lips slightly parted", "A man in a black suit stands by a tall window and answers someone off-screen, confused and uneasy"),
 136: ("Medium-wide shot, 35mm lens, eye level, visible from the knees up", "Mate", "He stands beside the stone stairway with the potted geraniums, one hand on the back of a simple chair, face toward the camera, worried, lips slightly parted", "A young man with round glasses stands in a courtyard and speaks slowly and clearly to someone off-screen, worried"),
 147: ("Medium-wide shot, 35mm lens, eye level, visible from the knees up", "Ante", "He sits on a wooden bench by the wall, upright, both hands resting on his knees, soft daylight on one side of his face, face toward the camera, sad but firm, lips slightly parted", "An elderly man in a navy suit sits on a wooden bench and talks firmly and sadly to someone off-screen"),
}
_b2, _v2 = g.build, g.vprompt
def build2():
    P = _b2()
    for p in P:
        if p["n"] in OVR:
            shot, w, sc, _ = OVR[p["n"]]; p.update(shot=shot, vis=[w], move=g.STILL)
            p["img_prompt"] = (f"{g.STYLE} {shot}. Location: {g.LOC[p['loc']]}. {cast(p['ch'])[w]}. {sc}. An ordinary, unknown person with a unique everyday face, not resembling any celebrity, actor or politician. "
                               f"Completely ALONE in the frame, no other person, not even at the edges. ONE single cinematic still, not a reference sheet, no split panels. {g.RULES}")
    return P
g.build = build2
def vprompt2(p):
    if p["n"] not in OVR: return _v2(p)
    return (f"{OVR[p['n']][3]}. Static camera. In a natural {g.VOICE[p['who']][1]} voice, in Croatian (hrvatski jezik) with a native accent from Dalmatia, the exact spoken words being: {p['text']} "
            "Nothing is said before or after the line; it is said once, with clear lip sync, then silence. Nobody else appears. No music, only quiet natural sound. "
            "Keep the framing, face and clothes of the start image. No subtitles, no captions, no text anywhere in the frame. No visual effects.")
g.vprompt = vprompt2

if __name__ == "__main__":
    a = sys.argv[1]; nums = {int(x) for x in sys.argv[2:]} or None
    if a == "prompts":
        P = g.build(); json.dump(P, open(os.path.join(R, "prompts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(len(P), sum(1 for p in P if p["text"]))
        bad = [p["n"] for p in P if re.search(r"Valeria|Aurelio|Iv[aá]n|Lupe|Rodrigo|Mexic|Tequila|agave|truck|Tlaque", p["img_prompt"] + g.vprompt(p))]; print("restos mexicanos:", bad)
        for p in P:
            if nums and p["n"] in nums: print(f"\n# {p['n']}", p["img_prompt"][:900], "\n  VIDEO:", g.vprompt(p)[:500])
    elif a == "img_submit": g.img_submit(nums)
    elif a == "img_um":  # uma imagem por vez: só envia a próxima quando a anterior termina
        for p in g.build():
            k = f"{p['n']:03d}"
            if nums and p["n"] not in nums: continue
            for t in range(3):
                st = g.load(g.IMG_ST).get(k, {}).get("status")
                if st == "done" and not (nums and t == 0): break
                if k not in g.load(g.IMG_ST) or st in ("failed", "done"): g.img_submit({p["n"]})
                g.poll(g.IMG_ST, g.IMG_DIR, "jpg", "img"); g.time.sleep(int(os.environ.get("PAUSA", 60)))
        print("FIM", sum(v.get("status") == "done" for v in g.load(g.IMG_ST).values()), flush=True)
    elif a == "img_poll": g.poll(g.IMG_ST, g.IMG_DIR, "jpg", "img")
    elif a == "vid_auto": g.vid_auto(nums)
