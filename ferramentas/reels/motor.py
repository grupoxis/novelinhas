"""Roteiro 01 "La noche de bodas": imagens (Nano Banana 2) e vídeos (Low Priority) lidos do TXT do roteiro.
Uso: python gerar_es01.py prompts [N..] | img_submit [N..] | img_poll | vid_submit [N..] | vid_poll | vid_check
Chave: DARKPLANNER_API_KEY ou ../dp_key. Câmera: skill enquadramento-low-priority, Referência 3 (quem fala sempre de frente)."""
import os, sys, json, time, re, subprocess, requests
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, "..", "roteiros", "ROTEIRO_01_LA_NOCHE_DE_BODAS")
TXT = os.path.join(R, "ROTEIRO_01_LA_NOCHE_DE_BODAS.txt")
BASE = "http://127.0.0.1:7812"; PID = 11
KEY = os.environ.get("DARKPLANNER_API_KEY") or open(os.path.join(D, "..", "dp_key")).read().strip()
H = {"X-API-Key": KEY}
IMG_DIR, VID_DIR = os.path.join(R, "imagens"), os.path.join(R, "videos")
IMG_ST, VID_ST = os.path.join(R, "imagens_state.json"), os.path.join(R, "videos_state.json")
VOICE = {"Valeria": ("leda", "young adult female"), "Aurelio": ("algieba", "deep older male"), "Ivan": ("alnilam", "firm male"),
         "Lupe": ("gacrux", "elderly female"), "Rodrigo": ("iapetus", "young male")}
NAMES = {"Valeria": "Valeria", "Aurelio": "Aurelio", "Iván": "Ivan", "Lupe": "Lupe", "Rodrigo": "Rodrigo"}


def cast(ch):
    wed = ch in (1, 4, 5)
    val = ("[ValeriaNovia] (Valeria, 21-year-old adult Mexican woman, dark-brown hair in a single loose side braid, small gold stud earrings, modest ivory wedding gown with long lace sleeves and a high closed lace neckline)" if wed else
           "[Valeria] (21-year-old adult Mexican woman, dark-brown hair in a single loose side braid, small gold stud earrings, coral short-sleeve top, high-waist blue jeans)")
    if wed or ch == 12:
        au = "[AurelioTraje] (Aurelio, 69-year-old Mexican man, silver-white wavy hair combed back, short white beard, charcoal-grey three-piece suit, white shirt, dark wine tie)"
    else:
        au = "[Aurelio] (69-year-old Mexican man, silver-white wavy hair combed back, short white beard, cream long-sleeve linen guayabera shirt" + (", palm-straw hat)" if ch == 8 else ", no hat)")
    return {"Valeria": val, "Aurelio": au,
            "Ivan": "[Ivan] (38-year-old Mexican man, short black slicked-back hair, clean-shaven, tailored navy-blue suit, white shirt, no tie)",
            "Lupe": "[Lupe] (72-year-old short Mexican grandmother, grey braided bun, small round glasses, purple rebozo shawl over a white embroidered blouse, long dark-grey skirt)",
            "Rodrigo": "[Rodrigo] (25-year-old adult Mexican man, short curly dark hair, light stubble, thin black-frame glasses, light-blue dress shirt, slim grey tie, dark-grey trousers)"}


LOC = {
 "SalitaSuite": "[SalitaSuite] INTERIOR sitting room of an old Mexican hacienda at NIGHT, leather armchairs, small dark wooden table with a brass lamp, ochre walls, tall carved wooden door, dark night outside the window, warm lamplight, no bed",
 "PasilloHacienda": "[PasilloHacienda] INTERIOR hacienda corridor at NIGHT, terracotta floor, white arches, warm iron wall lanterns, carved wooden door",
 "PatioLupe": "[PatioLupe] EXTERIOR small humble courtyard of an adobe house in Tlaquepaque, blue and terracotta walls, clay flowerpots, bougainvillea, wooden table with plastic chairs, iron gate",
 "PlazaCafe": "[PlazaCafe] EXTERIOR small cafe terrace under the arcades of the main square of Tequila, Jalisco, in the MORNING, metal tables, white kiosk behind, soft sunlight",
 "JardinBoda": "[JardinBoda] EXTERIOR garden of an ochre-walled hacienda decorated for a small civil wedding, late AFTERNOON, stone arches, blank white papel picado, white chairs, warm sunlight",
 "ComedorHacienda": "[ComedorHacienda] INTERIOR hacienda dining room in the MORNING, long dark wooden table, clay coffee pot, pan dulce, talavera tiles, big sunny window",
 "NotariaInt": "[NotariaInt] INTERIOR waiting room of an old notary office in DAYLIGHT, wooden benches, filing cabinets, frosted glass doors without lettering",
 "NotariaExt": "[NotariaExt] EXTERIOR street in Guadalajara in DAYLIGHT, colonial stone facade of the notary office, wrought-iron balconies, a parked white pickup truck, no signs",
 "CampoAgave": "[CampoAgave] EXTERIOR blue agave field in Jalisco at GOLDEN HOUR, straight rows of blue agave to the hills, red earth paths",
 "OficinaDestileria": "[OficinaDestileria] INTERIOR executive office in an old stone tequila distillery at NIGHT, big desk, oak barrels behind a glass wall, warm desk lamp",
 "PasilloDest": "INTERIOR dark stone hallway of an old tequila distillery at NIGHT, outside the closed glass door of a warmly lit office, oak barrels along the wall",
 "DestExt": "EXTERIOR old stone tequila distillery building at NIGHT with warm lights in its windows, agave plants in front, no signs",
 "CamionetaInt": "INTERIOR cab of a white pickup truck driving at NIGHT, left-hand drive, soft dashboard glow without readable numbers, pitch-dark agave fields outside the windows",
 "CamionetaTras": "[CamionetaInt] INTERIOR cab of the pickup truck, but now at NIGHT: dark sky, soft dashboard glow, dirt road lit only by the headlights",
 "Camino": "EXTERIOR dirt road between blue agave fields at NIGHT under a dark blue sky",
 "PasilloJuzgado": "[PasilloJuzgado] INTERIOR hallway of an old Mexican courthouse in the MORNING, quarry stone floor, tall wooden doors, wooden benches, daylight from tall windows, no signs",
 "JuzgadoExt": "EXTERIOR colonial courthouse facade in Guadalajara in the MORNING, wide quarry-stone staircase, columns, no signs, no flags",
}
CHLOC = {1: "SalitaSuite", 2: "PatioLupe", 3: "PlazaCafe", 4: "JardinBoda", 5: "SalitaSuite", 6: "ComedorHacienda", 7: "NotariaInt", 8: "CampoAgave",
         9: "OficinaDestileria", 10: "CamionetaInt", 11: "PatioLupe", 12: "PasilloJuzgado", 13: "SalitaSuite"}
CLOC = {12: "PasilloHacienda", 80: "NotariaExt", 91: "NotariaExt", 92: "NotariaExt", 105: "DestExt", 106: "PasilloDest", 112: "PasilloDest", 115: "OficinaDestileria",
        116: "Camino", 121: "CamionetaTras", 139: "JuzgadoExt", 164: "PatioLupe"}
TIME = {2: "late AFTERNOON, warm golden light", 11: "MORNING, soft fresh sunlight", 13: "MORNING, bright sunlight, walls freshly painted"}

# clipes sem fala: (pessoas visíveis, ação em inglês)
SIL = {
 2: (["Valeria"], "Standing beside the wooden table near the closed door, she looks down as she gently sets a thin gold ring on the table top with one hand"),
 11: (["Valeria"], "She holds her breath, shocked, eyes wide, looking slightly past the camera"),
 15: (["Valeria"], "Standing at the table, she calmly slides the thin gold ring back on her own ring finger, determined look"),
 17: ([], "Quiet establishing view of the whole courtyard and the modest house"),
 23: (["Valeria"], "Her eyes are moist as she looks around at the courtyard, holding back tears"),
 24: (["Rodrigo"], "He steps into the courtyard through the open iron gate, black backpack on one shoulder, full body"),
 29: (["Rodrigo"], "He avoids eye contact, looking down and away, guilty"),
 30: ([], "Quiet establishing view of the square, the white kiosk and the empty cafe tables under the arcades"),
 36: (["Valeria"], "She is frozen in surprise, a metal coffee pot held still in one hand, lips slightly parted"),
 41: (["Ivan"], "He walks across the square toward the camera with a determined stride, full body"),
 44: (["Ivan"], "He gives a thin, forced smile that does not reach his eyes"),
 45: ([], "Quiet establishing view of the hacienda garden and arches"),
 54: (["Ivan"], "He clenches his jaw, staring coldly past the camera"),
 60: (["Valeria"], "She sits in silence looking down at the thin gold ring on her hand resting on her lap, thoughtful"),
 66: (["Aurelio", "Valeria"], "The two sit in separate leather armchairs far apart, he on the left resting quietly, she on the right beside the window looking out, peaceful and respectful distance"),
 72: (["Valeria"], "She lowers her eyes, her annoyance melting into tenderness"),
 75: (["Valeria"], "Seated at the table, an open folder with a document in front of her, she points at the bottom of the page with one finger; the page only has blurred unreadable lines"),
 79: (["Aurelio"], "He slowly lowers a clay coffee mug to the table, realizing something serious"),
 80: ([], "Quiet establishing view of the colonial facade"),
 86: (["Lupe"], "Seated on the bench, she narrows her eyes over her glasses, watching someone off-screen knowingly"),
 93: ([], "Quiet establishing view of the endless agave field"),
 94: (["Aurelio", "Valeria"], "They walk side by side with space between them along the red earth path between the agave rows, toward the camera, full bodies"),
 104: (["Aurelio"], "He smiles sincerely for the first time, eyes warm"),
 105: ([], "Quiet establishing view of the distillery at night"),
 106: (["Valeria"], "She walks quietly down the dark hallway toward the glowing glass door, warm light on her face"),
 112: (["Valeria"], "Hidden beside the glass door in the shadows, she covers her mouth with one hand, shocked"),
 116: ([], "A white pickup truck drives along the dirt road toward the camera with its headlights on; nobody is visible inside"),
 121: (["Valeria", "Aurelio"], "Seen from the back seat: Valeria drives in the LEFT seat, Aurelio sits in the RIGHT passenger seat, both seen only from behind, dark road ahead through the windshield"),
 126: (["Aurelio"], "In the passenger seat, he laughs quietly to himself, looking ahead at the road"),
 134: (["Rodrigo"], "Seated at the wooden table, he places a plain brown envelope on the table with one hand, ashamed, black backpack on his lap"),
 138: (["Rodrigo"], "He nods slowly, defeated, eyes down"),
 139: ([], "Quiet establishing view of the courthouse and its staircase"),
 144: (["Ivan"], "He stands completely still, stunned, color gone from his face"),
 149: (["Ivan"], "He stands alone in the middle of the empty hallway, shoulders down, full body small in the large space"),
 155: (["Valeria"], "Standing at the table, she gently sets the thin gold ring on top of a plain document with blurred unreadable lines"),
 157: (["Valeria"], "Standing at the table, she slides the thin gold ring back on her own ring finger with a soft smile"),
 161: (["Aurelio"], "He is moved, eyes shining, speechless"),
}
# encenação extra das falas
ACT = {
 1: "He looks straight ahead, serious and gentle.", 5: "They stand on opposite sides of the small table; a plain cardboard folder lies on the table under his hand.",
 6: "She holds an open document in one hand; only its blank back side is visible.", 7: "She looks down at a document in her hand, only its blank back side visible.",
 12: "He stands in the corridor beside the closed wooden door, one fist raised near the door, angry.", 13: "Both have turned toward the closed wooden door behind them.",
 18: "Lupe waters her flowerpots with a small metal watering can; Valeria has just come in holding a plain envelope.", 19: "She holds a plain envelope.",
 31: "He is seated at a cafe table; she stands beside it serving him coffee from a metal pot.", 33: "Seated at the cafe table.", 35: "He is seated at the cafe table.", 38: "Seated at the cafe table.", 40: "Seated at the cafe table.",
 42: "Iván stands facing the camera behind the table; Aurelio is seated.", 46: "Lupe holds a small white flower in one hand, smiling mischievously.",
 55: "He sits in a leather armchair; she stands on the other side of the table.", 57: "Seated in the leather armchair.", 65: "They sit in two separate armchairs with a table between them; he smiles.",
 67: "They sit at opposite sides of the dining table, a clay mug in front of him.", 68: "Seated at the dining table.", 69: "Seated at the dining table.", 70: "Seated at the dining table.", 71: "Seated at the dining table; he laughs softly.",
 73: "Seated at the dining table.", 74: "Seated at the dining table, nostalgic.", 76: "Seated at the dining table, looking down at a document off the lower edge of the frame.", 77: "Seated at the dining table.", 78: "Seated at the dining table, sudden realization.",
 81: "Lupe sits on a wooden bench, Valeria stands beside her.", 83: "Rodrigo has just come out of an office door.", 85: "He nervously touches his own earlobe with one hand.", 90: "He nervously touches his own earlobe with one hand.",
 91: "They walk along the sidewalk.", 115: "He turns toward the glass door, alarmed; behind the glass in the dark hallway a blurred silhouette of a woman is barely visible.",
 127: "Lupe is seated at the wooden table; Rodrigo stands by it.", 131: "Seated at the wooden table, ashamed.", 133: "Seated at the wooden table, confessing.", 136: "Seated at the wooden table.",
 135: "They sit at the wooden table, a plain brown envelope between them.",
 143: "Rodrigo stands facing the camera, empty hands.", 150: "He holds a plain cardboard folder in one hand.", 164: "She stands proudly beside her flowerpots, a brown hen calmly on the ground near her.",
}

# correções da curadoria de 15/12: quem fala de frente, sem intrusos
FR = " VERY IMPORTANT: the camera is placed behind the listener, so the listener is nearer to the camera with the back fully turned to it, and the speaker stands farther away facing STRAIGHT toward the camera: full frontal face, both eyes visible, NOT a side profile."
FIX = {n: FR for n in (5, 46, 49, 67, 71, 81, 140, 162)}
FIX.update({10: " Empty room behind him, nothing dark or blurred at the right edge of the frame.", 35: " The terrace and the square are completely empty behind them: no other people in the background.",
            115: " His face is turned three-quarter toward the camera, both eyes visible, NOT a side profile.", 123: " The dashboard gauges are NOT visible; only the upper rim of the steering wheel at the bottom of the frame.",
            126: " Seat belt on, no steering wheel in front of him, no logos.", 164: " She faces STRAIGHT toward the camera: full frontal face, both eyes visible, NOT a side profile."})
CAMN = {126: "CAR-P", 149: "ACAO"}  # 149: câmera parada (o dolly-out virou fusão com outra cena)

# cenas refeitas do zero (filtro de pessoa famosa / fala errada): n -> (plano, quem aparece, encenação da imagem, ação do vídeo)
OVR = {
 5: ("Wide shot, 28mm lens, eye level, full body, the whole room visible", ["Aurelio"], "He sits in a leather armchair beside the brass lamp, body and face toward the camera, a plain closed cardboard folder resting on his knees with one hand on top of it, calm and serious, lips slightly parted", "An elderly man sits in an armchair with a closed folder on his knees and talks calmly to someone off-screen"),
 146: ("Wide shot, 28mm lens, eye level, full body, the long hallway visible", ["Ivan"], "He sits on a wooden bench against the wall, leaning forward with his forearms on his knees, face toward the camera, defeated, lips slightly parted", "A man in a navy suit sits on a bench, defeated, and talks to someone off-screen in a low, pleading tone"),
 147: ("Medium-wide shot, 35mm lens, eye level, visible from the knees up", ["Aurelio"], "He stands beside a tall bright window, soft daylight on one side of his face, holding his closed cardboard folder against his chest with one hand, face toward the camera, sad but firm, lips slightly parted", "An elderly man in a grey suit stands by the window and talks firmly and sadly to someone off-screen"),
 83: ("Medium shot from the waist up, 50mm lens, eye level", ["Rodrigo"], "He stands in front of the filing cabinets holding a stack of plain folders against his chest, face toward the camera, a nervous surprised smile", "A young man with glasses holds some folders and greets someone off-screen with nervous surprise"),
 128: ("Medium close-up from the chest up, 50mm lens, eye level, flowerpots softly blurred behind", ["Rodrigo"], "He is seated at the wooden table, face toward the camera, worried and pleading, lips slightly parted", "A young man with glasses sits at a table and pleads with someone off-screen, worried, speaking slowly and clearly"),
}

STILL = "Locked-off static camera, cinema tripod stability, zero jitter"
PUSH = "Slow, almost imperceptible dolly-in, steady tripod feel, sharp facial focus throughout"
CAM = {
 "GER34": ("Wide three-quarter shot, 35mm lens, eye level, both bodies visible from head to at least the knees", STILL),
 "AER": ("Establishing wide shot from a slightly elevated angle, 24mm lens", "Very slow smooth forward drift"),
 "OTS": ("Over-the-shoulder medium shot, 50mm lens", STILL), "CUOTS": ("Tight over-the-shoulder close-up, 85mm lens", STILL),
 "SOLO": ("Medium shot from the chest up, 50mm lens, eye level, the location clearly visible behind", STILL),
 "MCU": ("Medium close-up from the chest up, 50mm lens, eye level, softly blurred background", STILL),
 "CU": ("Close-up of the face, 85mm portrait lens, creamy bokeh background", STILL), "CU+DI": ("Close-up of the face, 85mm portrait lens, creamy bokeh background", PUSH),
 "REA": ("Close-up reaction shot, 85mm portrait lens, shallow depth of field", STILL), "ACAO": ("Medium-wide shot, 35mm lens, eye level", STILL),
 "TRIO": ("Medium-wide shot of three people, 35mm lens, eye level", STILL), "2S": ("Medium two-shot, 50mm lens, balanced composition", STILL),
 "LOW": ("Subtle low-angle medium shot looking slightly upward, 50mm lens", PUSH), "HIGH": ("Subtle high-angle close-up looking slightly downward, 85mm lens", STILL),
 "MS+DO": ("Wide-medium shot, 35mm lens", "Very slow dolly-out revealing the room"),
 "ECU": ("Extreme close-up detail shot of the object, 85mm macro-style focus, shallow depth of field", STILL),
 "CAR-EXT": ("Exterior wide shot, 35mm lens", STILL), "CAR-T": ("Two-shot from the back seat, 35mm lens", "Static camera inside the car, gentle road vibration only"),
 "CAR-M": ("Medium close-up, FRONTAL view of the face, camera mounted on top of the dashboard right in front of the person and pointing back at them, both eyes and both cheeks visible, seat headrest and dark rear window behind the head, NOT a side profile", "Static camera inside the car, gentle road vibration only"),
 "CAR-P": ("Medium close-up, FRONTAL view of the face, camera mounted on top of the dashboard right in front of the person and pointing back at them, both eyes and both cheeks visible, seat headrest and dark rear window behind the head, NOT a side profile", "Static camera inside the car, gentle road vibration only"),
}
RULES = ("Correct human anatomy: every person has exactly two arms and two hands attached to their own body; no extra or detached limbs. "
         "No subtitles, no captions, no on-screen text, no watermark, no letters, numbers or words written anywhere in the frame; papers and signs stay blank or unreadable. "
         "No particles, dust, sparkles or visual effects.")
ASPECT = "16:9"
STYLE = "Photorealistic cinematic 16:9 film still, natural skin texture, like a high-end Mexican streaming drama, warm natural light."


def parse():
    out, ch = [], 0
    for ln in open(TXT, encoding="utf-8"):
        ln = ln.strip()
        m = re.match(r"CAPÍTULO (\d+)", ln)
        if m: ch = int(m.group(1)); continue
        m = re.match(r"^(\d{3}) \[([A-Z0-9+\-]+)\] (\d)s \| (.*)$", ln)
        if not m or not ch: continue
        n, code, dur, rest = int(m[1]), m[2], int(m[3]), m[4]
        f = re.search(r"(VALERIA|AURELIO|IVÁN|LUPE|RODRIGO): (.+)$", rest)
        who = {"IVÁN": "Ivan"}.get(f[1], f[1].capitalize()) if f else None
        cos = re.search(r"COSTAS: ([^|]*)", rest)
        back = [NAMES[x] for x in re.findall(r"Valeria|Aurelio|Iván|Lupe|Rodrigo", cos[1])] if cos else []
        out.append(dict(n=n, ch=ch, code=code, dur=dur, who=who, text=f[2].strip() if f else None, back=back))
    return out


def build():
    P = []
    for c in parse():
        n, ch, code = c["n"], c["ch"], c["code"]
        loc = CLOC.get(n, CHLOC[ch]); C = cast(ch); shot, move = CAM[CAMN.get(n, code)]
        L = LOC[loc] + (", " + TIME[ch] if loc == "PatioLupe" else "")
        a, b = ("LEFT", "RIGHT") if n % 2 else ("RIGHT", "LEFT")
        if c["text"]:
            w = c["who"]; vis = [w] + c["back"]
            s = f"{C[w]} is the main subject, in sharp focus, face clearly visible and turned toward the camera, speaking, mouth slightly open mid-sentence, looking just past the lens. "
            if code in ("OTS", "CUOTS"):
                o = c["back"][0]
                s += f"{w} is on the {b} side of the frame. In the foreground at the {a} edge, {C[o]} is seen ONLY FROM BEHIND: blurred back of the head and one shoulder, face not visible, listening. Only these two people. "
            elif code == "TRIO":
                s += f"In the foreground at the {a} edge, {C[c['back'][0]]} is seen from behind, blurred; {C[c['back'][1]]} stands at the {b} side in profile, listening silently with the mouth closed. Exactly three people. "
            elif c["back"]:
                s += f"{w} is on the {b} side. " + " and ".join(C[o] for o in c["back"]) + f" on the {a} side, turned away from the camera in three-quarter back view, listening silently. Exactly {len(vis)} people. "
            elif code.startswith("CAR"):
                seat = "drives, in the LEFT driver seat with the steering wheel in front of her and both hands on it" if code == "CAR-M" else "sits in the RIGHT passenger seat with the seat belt on, no steering wheel in front of him"
                s += f"{w} {seat}, alone in the frame. "
            elif n != 115:
                s += f"{w} is completely ALONE in the frame; no other person, not even a partial body or shoulder at the edges. Camera slightly to the {a.lower()} of the face. "
            s += ACT.get(n, "")
        else:
            vis, act = SIL[n]
            s = ("; ".join(C[v] for v in vis) + ". " if vis else "No people in frame. ") + act + ". "
            if len(vis) == 1: s += f"{vis[0]} is completely ALONE in the frame, mouth closed. "
        ip = f"{STYLE} {shot}; shallow depth of field. Location: {L}. {s}{FIX.get(n, '')} ONE single cinematic still, not a reference sheet, no split panels. {RULES}"
        if n in OVR:
            shot, vis, sc, _ = OVR[n]; move = STILL
            ip = f"{STYLE} {shot}. Location: {L}. {C[vis[0]]}. {sc}. An ordinary, unknown person with a unique everyday face, not resembling any celebrity, actor or politician. Completely ALONE in the frame, no other person, not even at the edges. ONE single cinematic still, not a reference sheet, no split panels. {RULES}"
        P.append(dict(c, loc=loc, vis=vis, shot=shot, move=move, img_prompt=re.sub(r"\s+", " ", ip).strip()))
    return P


def vprompt(p):
    n = p["n"]; base = f"{p['shot']}. Camera: {p['move']}. "
    if n in OVR:
        g = VOICE[p["who"]][1]
        return (f"{OVR[n][3]}. Static camera. In a natural {g} voice, in Mexican Spanish, the exact spoken words being: {p['text']} "
                "Nothing is said before or after the line; it is said once, with clear lip sync, then silence. Nobody else appears. No music, only quiet room sound. "
                "Keep the framing, face and clothes of the start image. No subtitles, no captions, no text anywhere in the frame. No visual effects.")
    if p["text"]:
        v, g = VOICE[p["who"]]; w = p["who"]
        base += (f"{ACT.get(n, '')} {w}, the person facing the camera, speaks in Mexican Spanish with a natural Mexican accent, in {"an" if g[0] in "aeiou" else "a"} {g} voice, natural conversational tone, with clear lip sync. "
                 f"The exact spoken words being: {p['text']} The line is said exactly once, never repeated, then silence. Speech starts within the first second. "
                 f"Only {w} speaks; no second voice; every other person stays silent with the mouth closed and nearly still. ")
        if len(p["vis"]) == 1 and n != 115: base += f"{w} is the ONLY person visible during the entire clip; nobody enters. "
    else:
        base += SIL[n][1] + ". No dialogue: nobody speaks. Slow, simple, natural movement. "
    base += "Quiet natural ambient sound only. NO music. ONE continuous shot from the start image, no cut, keep framing, faces and wardrobe unchanged. " + RULES
    return re.sub(r"\s+", " ", base).strip()


def load(f): return json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
def save(f, s):
    json.dump(s, open(f + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(f + ".tmp", f)


def api(method, path, **kw):
    kw["timeout"] = max(kw.get("timeout") or 0, 240)
    for i in range(30):
        try: return requests.request(method, BASE + path, headers=H, **kw)
        except requests.exceptions.ConnectionError: print("Dark Planner fora do ar, aguardando", flush=True); time.sleep(20)
    raise SystemExit("Dark Planner fora do ar há 10 min")


def img_submit(only=None):
    s = load(IMG_ST)
    for p in build():
        k = f"{p['n']:03d}"
        if (only and p["n"] not in only) or (k in s and not only): continue
        r = api("POST", f"/api/projects/{PID}/jobs", json={"type": "image", "params": {"prompt": p["img_prompt"], "model": "nano_banana_2", "aspect_ratio": ASPECT}}, timeout=30)
        r.raise_for_status(); s[k] = {"job": r.json()["job_id"]}; save(IMG_ST, s); print("enviado", k, flush=True)


def poll(stfile, outdir, ext, kind):
    os.makedirs(outdir, exist_ok=True)
    while True:
        s = load(stfile); pend = [k for k, v in s.items() if v.get("status") in (None, "pending")]
        if not pend: break
        time.sleep(10)
        jobs = {j["id"]: j for j in api("GET", f"/api/projects/{PID}/jobs", timeout=60).json()}
        for k in pend:
            t = s[k]["tries"][-1] if kind == "vid" else s[k]
            j = jobs.get(t["job"])
            if not j: continue
            if j["status"] == "done":
                r = api("GET", f"/api/jobs/{j['id']}/file", timeout=180)
                if r.status_code != 200 or len(r.content) < 5000: continue
                name = f"{k}.{ext}" if kind == "img" else f"{k}_t{len(s[k]['tries'])}.{ext}"
                open(os.path.join(outdir, name), "wb").write(r.content)
                if kind == "img": s[k].update(status="done", media_id=j.get("media_id"))
                else: t["file"] = os.path.join(outdir, name); s[k]["status"] = "downloaded"
                print("ok", k, flush=True)
            elif j["status"] == "failed":
                t["error"] = j.get("error"); s[k]["status"] = "failed"; print("FALHOU", k, j.get("error"), flush=True)
        save(stfile, s)


def vid_submit(only=None):
    s = load(VID_ST); im = load(IMG_ST)
    for p in build():
        k = f"{p['n']:03d}"
        if (only and p["n"] not in only) or (k in s and not only): continue
        if im.get(k, {}).get("status") != "done": print("sem imagem", k); continue
        tries = len(s.get(k, {}).get("tries", []))
        prm = {"prompt": vprompt(p), "quality": "relaxed", "start_image_id": im[k]["media_id"], "aspect_ratio": ASPECT,
               "duration": min(8, max(6, p["dur"]) + (2 if tries >= 2 else 0)) if p["text"] else p["dur"]}
        if p["text"]: prm["voice"] = VOICE[p["who"]][0]
        if os.environ.get("VID_MODEL"): prm["quality"] = os.environ["VID_MODEL"]
        r = api("POST", f"/api/projects/{PID}/jobs", json={"type": "video", "params": prm}, timeout=30)
        if r.status_code >= 400: print("ERRO", k, r.status_code, r.text[:160]); continue
        s.setdefault(k, {"tries": []}); s[k]["tries"].append({"job": r.json()["job_id"], "dur": prm["duration"]}); s[k]["status"] = "pending"; save(VID_ST, s); print("enviado", k, flush=True)


def vid_check():
    s = load(VID_ST); byn = {f"{p['n']:03d}": p for p in build()}
    for k, v in sorted(s.items()):
        if v.get("status") != "downloaded": continue
        f = v["tries"][-1]["file"]; v["status"] = "ok"
        if byn[k]["text"]:
            m = re.search(r"mean_volume: (-?[\d.]+) dB", subprocess.run(["ffmpeg", "-i", f, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True, errors="ignore").stderr)
            v["audio_db"] = db = float(m[1]) if m else None
            if db is None or db <= -38: v["status"] = "sem_audio"; print(k, "sem_audio", db)
    save(VID_ST, s)


def vid_auto(only=None):
    """envia, baixa, confere o áudio a cada rodada e refaz na hora (até 5 tentativas)."""
    os.makedirs(VID_DIR, exist_ok=True); vid_submit(only)
    while True:
        s = load(VID_ST); pend = [k for k, v in s.items() if v.get("status") == "pending"]
        jobs = {j["id"]: j for j in api("GET", f"/api/projects/{PID}/jobs", timeout=240).json()} if pend else {}
        for k in pend:
            t = s[k]["tries"][-1]; j = jobs.get(t["job"])
            if j and j["status"] == "done":
                r = api("GET", f"/api/jobs/{j['id']}/file", timeout=180)
                if r.status_code != 200 or len(r.content) < 5000: continue
                t["file"] = os.path.join(VID_DIR, f"{k}_t{len(s[k]['tries'])}.mp4"); open(t["file"], "wb").write(r.content)
                s[k]["status"] = "downloaded"; print("ok", k, flush=True)
            elif j and j["status"] in ("failed", "cancelled", "canceled"):
                t["error"] = j.get("error"); s[k]["status"] = "failed"; print("FALHOU", k, j.get("error"), flush=True)
        save(VID_ST, s); vid_check(); s = load(VID_ST)
        bad = {int(k) for k, v in s.items() if v.get("status") in ("failed", "sem_audio") and len(v["tries"]) < 5}
        if bad: print("refazendo", sorted(bad), flush=True); vid_submit(bad)
        elif not any(v.get("status") == "pending" for v in s.values()): break
        time.sleep(15)
    print("FIM", sum(v["status"] == "ok" for v in s.values()), "ok; pendentes:", {k: (v["status"], v["tries"][-1].get("error")) for k, v in s.items() if v["status"] != "ok"}, flush=True)


if __name__ == "__main__":
    a = sys.argv[1]; nums = {int(x) for x in sys.argv[2:]} or None
    if a == "prompts":
        P = build(); json.dump(P, open(os.path.join(R, "prompts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(len(P), "clipes", sum(1 for p in P if p["text"]), "com fala")
        for p in P:
            if nums and p["n"] in nums: print(f"\n# {p['n']}", p["img_prompt"], "\n  VIDEO:", vprompt(p))
    elif a == "img_submit": img_submit(nums)
    elif a == "img_poll": poll(IMG_ST, IMG_DIR, "jpg", "img")
    elif a == "vid_submit": vid_submit(nums)
    elif a == "vid_poll": poll(VID_ST, VID_DIR, "mp4", "vid")
    elif a == "vid_auto": vid_auto(nums)
    elif a == "vid_check": vid_check()
