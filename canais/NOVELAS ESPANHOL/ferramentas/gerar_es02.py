"""Roteiro 02 "La voz del desierto". Lê cenas.txt (CÓDIGO[@Local]|quem fala ou aparece|quem ouve|fala|encenação em inglês).
Uso: python gerar_es02.py txt | prompts [N..] | pacote | img_submit [N..] | img_poll | vid_auto [N..]
Motor (fila, download, conferência de som) = gerar_es01.py. Enquadramento = skill cenas-novelinha."""
import os, sys, json, re
import gerar_es01 as g
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..", "roteiros", "ROTEIRO_02_LA_VOZ_DEL_DESIERTO")
CFG = json.load(open(os.path.join(R, "personagens.json"), encoding="utf-8"))
g.R, g.PID = R, CFG["project_id"]
g.IMG_DIR, g.VID_DIR = os.path.join(R, "imagens"), os.path.join(R, "videos")
g.IMG_ST, g.VID_ST = os.path.join(R, "imagens_state.json"), os.path.join(R, "videos_state.json")
TITULO = "Aceptó casarse con un árabe rico de 71 años — pero no sabía lo que..."
STYLE = "Photorealistic cinematic 16:9 film still, natural skin texture, like a high-end international drama series, rich natural light."
g.VOICE = {"Abril": ("sulafat", "warm adult female"), "Nasser": ("charon", "deep older male"), "Tarik": ("schedar", "smooth middle-aged male"),
           "Samira": ("autonoe", "lively middle-aged female"), "Nur": ("kore", "adult female")}
ACC = {"Abril": "Mexican Spanish with a natural Mexican accent"}
OUTROS = "fluent neutral Spanish with a very slight Arabic accent"
DESC = {"Abril": "[Abril] (33-year-old Mexican woman, curly black chin-length bob, light freckles, small turquoise earrings, long burnt-orange dress with an open light-sand abaya over it)",
        "AbrilGala": "[AbrilGala] (Abril, 33-year-old Mexican woman, curly black chin-length bob, light freckles, modest floor-length emerald-green kaftan with gold embroidery, closed neckline)",
        "Nasser": "[Nasser] (71-year-old Saudi gentleman, round face, short white beard, long white thobe, white ghutra headdress with a black agal cord)",
        "Tarik": "[Tarik] (52-year-old man, long narrow face, black hair with grey temples, thin black mustache, chocolate-brown suit, olive-green tie)",
        "Samira": "[Samira] (48-year-old plump cheerful woman, cream hijab, long teal-blue dress, white apron)",
        "Nur": "[Nur] (38-year-old woman, long black hair with a few grey strands in a low knot, burgundy blazer, black turtleneck)"}
LOC = {"Biblioteca": "INTERIOR luxurious library of a wealthy restored Najdi palace in Saudi Arabia, smooth sand-colored walls, carved dark wood bookshelves, big polished desk with a brass lamp, red rug, carved wooden window, no bed",
 "PatioPalacio": "EXTERIOR immaculate luxurious courtyard of a wealthy restored Najdi palace, large tiled fountain with running water, trimmed date palms, low carved table with cushions",
 "Majlis": "INTERIOR traditional Saudi majlis hall, low sofas with red and cream woven cushions, carved plaster walls, wooden screens, large rug",
 "Dunas": "EXTERIOR vast golden dunes of the Saudi desert, orange and peach sky, no buildings",
 "Zoco": "EXTERIOR traditional market lane in old Riyadh, stalls of dates and spices, brass lanterns, fabric awnings, earthen walls, no signs",
 "EstudioAbril": "INTERIOR elegant cozy study of the wealthy palace, smooth sand-colored walls, small polished desk with a brass lamp, one cream armchair, arched window over date palms, no bed",
 "PisoMadrid": "INTERIOR architect's studio in a top-floor apartment in Madrid at dusk, drawing table with house sketches, small cardboard house models, big window over old rooftops",
 "ClinicaRiad": "INTERIOR elegant consultation room of a modern clinic in Riyadh, light wood, beige armchairs, sheer white curtains, palm trees outside, no medical machines",
 "Jaima": "INTERIOR large Bedouin tent in the desert, black and red woven walls, rugs, low cushions, hanging brass lanterns, low brass table",
 "CabinaCeiba": "INTERIOR small old community radio booth in Merida, Yucatan, wooden desk with a big vintage studio microphone, turquoise walls, cork panels, window with a huge ceiba tree outside"}
LOC = {k: f"[{k}] {v}" for k, v in LOC.items()}
LOC.update({"ExtMadrid": "EXTERIOR old tiled rooftops of Madrid at dusk, warm windows lighting up, no signs",
 "ExtClinica": "EXTERIOR modern white clinic building in Riyadh in the MORNING, palm trees, clean street, no signs, no lettering",
 "ExtJaima": "EXTERIOR Saudi desert at NIGHT, one large Bedouin tent glowing from inside with lantern light, starry sky, dunes",
 "ExtPalacio": "EXTERIOR old Najdi mud-brick palace with crenellated walls among date palms at SUNRISE, desert behind, no signs",
 "ExtCeiba": "EXTERIOR little turquoise one-story house with a wooden door and an antenna on the roof, under a giant ceiba tree, Merida, Yucatan, at NIGHT, warm porch light, no signs, no lettering"})
TRAVA = " Everyone is fully and modestly dressed, adults keep a respectful distance and nobody touches anybody."
g.CAM["GER34"] = (g.CAM["GER34"][0], g.STILL); g.CAM["MS+DO"] = (g.CAM["MS+DO"][0], g.STILL)  # dolly-out virou fusão no ES01
# cenas refeitas do zero: n -> (plano, encenação da imagem, ação do vídeo)
OVR = {
 11: ('Medium wide shot, from the knees up, 40mm lens, eye level', 'He stands beside the big desk, one hand resting on the desk top, stunned, speaking, face toward the camera', 'The older man stands by the desk and speaks, stunned'),
 30: ('Wide shot, full body, 35mm lens, eye level', 'He sits on the edge of the tiled fountain, holding a wooden cane upright with one hand, speaking sincerely, face toward the camera', 'The older man sits by the fountain and speaks sincerely'),
 54: ('Wide shot, full body, 35mm lens, eye level', 'He sits on a woven red rug on the sand, a small brass coffee pot in front of him, speaking with nostalgia, the dunes wide behind him, face toward the camera', 'The older man sits on the rug and speaks with nostalgia'),
 58: ('Wide shot, full body, 35mm lens, eye level', 'He stands on top of a dune leaning on a wooden cane, full of regret, speaking, face toward the camera, large golden dunes around him', 'The older man stands on the dune and speaks with regret'),
 62: ('Wide shot, full body, 35mm lens, eye level', 'He sits on a woven red rug on the sand, a wooden cane across his knees, head slightly raised, listening with a spark of hope, mouth closed', ''),
 95: ('Wide shot, full body, 35mm lens, eye level', 'He sits in a light armchair seen from a distance, both hands on top of a wooden cane, resigned, speaking, the bright room wide around him, face toward the camera', 'The older man sits in the armchair and speaks, resigned'),
 100: ('Medium wide shot, from the knees up, 40mm lens, eye level', 'He stands next to a beige armchair, one hand on its back, shocked, speaking, face toward the camera', 'The older man stands by the armchair and speaks, shocked'),
 102: ('Wide shot, full body, 35mm lens, eye level', 'He sits in a beige armchair by the sheer white curtains, head slightly lowered, one hand on his chest, moved, mouth closed', ''),
 105: ('Wide shot, full body, 35mm lens, eye level', 'He sits forward on the edge of a beige sofa near a large green plant, one open hand in front of him, trembling hope, speaking, face toward the camera', 'The older man sits forward and speaks with trembling hope'),
 113: ('Medium wide shot, from the knees up, 40mm lens, eye level', 'She stands by the small desk with the brass lamp, one hand on the back of the chair, worried, speaking, face toward the camera', 'The woman stands by the desk and speaks, worried'),
 132: ('Wide shot, full body, 35mm lens, eye level', 'He sits on low cushions inside the tent beside a low brass table, head lifted, listening and speaking, moved, lanterns above, face toward the camera', 'The older man sits on the cushions, lifts his head and speaks, moved'),
 143: ('Wide shot, full body, 35mm lens, eye level', 'He sits in a beige armchair by the window, no bandage, eyes open and amazed, looking at his own open hand in front of him, mouth closed', ''),
 144: ('Medium wide shot, from the knees up, 40mm lens, eye level', 'He stands by the sheer white curtains, no bandage, eyes clear and shining, a tender smile, speaking, face toward the camera', 'The older man stands by the window and speaks, deeply moved'),
 149: ('Wide shot, full body, 35mm lens, eye level', 'He stands in the middle of the bright room leaning on a wooden cane, no bandage, eyes full of happy tears, speaking, face toward the camera', 'The older man stands and speaks with happy tears'),
 159: ('Medium wide shot, from the knees up, 40mm lens, eye level', 'He stands beside the big desk with a small old grey cassette recorder on it, one hand resting next to it, warm smile, speaking, face toward the camera', 'The older man stands by the desk and speaks warmly'),
}
# correções da curadoria das imagens
F = " Full frontal face toward the camera, both eyes visible, NOT a side profile."
REC = " The cassette recorder is small, the size of a paperback book, grey plastic with a visible transparent cassette window and a row of buttons, clearly recognizable as a 1980s portable tape recorder, NOT a case, NOT a briefcase."
MIC = " The studio microphone stands far to the side of the desk; nothing covers her mouth or face."
FIXI = {85: F, 134: " She is standing." + F, 110: REC, 125: REC, 118: " The document is in Tarik's own hands, held at chest height; Nasser's hands are empty and not visible.",
        141: " The bandage is a straight horizontal band of clean white gauze under the headdress covering BOTH eyes completely and symmetrically; nose and mouth fully visible; frontal face.",
        165: MIC + " The door behind her is plain, with no letters or marks.", 167: MIC, 171: MIC}


def parse():
    out, n, ch, loc, tm, tit = [], 0, 0, None, None, None
    for ln in open(os.path.join(R, "cenas.txt"), encoding="utf-8"):
        ln = ln.rstrip("\n")
        if ln.startswith("#"):
            c, tit, loc, tm = [x.strip() for x in ln[1:].split("|")]; ch = int(c); continue
        if not ln.strip(): continue
        cod, who, back, txt, act = ln.split("|"); n += 1
        cod, _, l2 = cod.partition("@"); w = len(txt.split())
        out.append(dict(n=n, ch=ch, tit=tit, code=cod, loc=l2 or loc, tm=None if l2 else tm, who=who if txt else None, vis0=[x for x in who.split(",") if x],
                        back=[x for x in back.split(",") if x], text=txt or None, act=act, dur=(6 if w <= 12 else 8) if txt else (6 if cod in ("ACAO", "MS+DO") else 4)))
    return out


def build():
    P = []
    for c in parse():
        n, code = c["n"], c["code"]; shot, move = g.CAM[code]
        C = dict(DESC, Abril=DESC["AbrilGala"] if c["ch"] == 1 else DESC["Abril"])
        a, b = ("LEFT", "RIGHT") if n % 2 else ("RIGHT", "LEFT")
        L = LOC[c["loc"]] + (f", {c['tm']}" if c["tm"] else "")
        vis = c["vis0"] + c["back"]; fr = ""
        if c["text"]:
            w = c["who"]
            s = f"{C[w]} is the main subject, in sharp focus, face clearly visible and turned toward the camera, speaking, mouth slightly open mid-sentence, looking just past the lens. "
            if code in ("OTS", "CUOTS"):
                s += f"{w} is on the {b} side of the frame. In the foreground at the {a} edge, {C[c['back'][0]]} is seen ONLY FROM BEHIND: blurred back of the head and one shoulder, face not visible, listening. Only these two people. "
            elif code == "TRIO":
                s += f"In the foreground at the {a} edge, {C[c['back'][0]]} is seen from behind, blurred; {C[c['back'][1]]} sits at the {b} side in profile, listening silently with the mouth closed. Exactly three people. "
            elif c["back"]:
                s += f"{w} is on the {b} side. {C[c['back'][0]]} on the {a} side, turned away from the camera in three-quarter back view, listening silently. Exactly 2 people. "; fr = g.FR
            else:
                s += f"{w} is completely ALONE in the frame; no other person, not even a partial body or shoulder at the edges. Camera slightly to the {a.lower()} of the face. "
            s += c["act"]
        else:
            s = ("; ".join(C[v] for v in vis) + ". " if vis else "No people in frame. ") + c["act"] + ". "
            if len(vis) == 1: s += f"{vis[0]} is completely ALONE in the frame, mouth closed. "
        if n in OVR:
            shot, sc, _ = OVR[n]; move, vis, fr = g.STILL, [c["who"] or vis[0]], ""
            s = (f"{C[vis[0]]}. {sc}. An ordinary, unknown person with a unique everyday face, not resembling any celebrity, actor or politician. Completely ALONE in the frame, no other person, not even at the edges.")
        ip = f"{STYLE} {shot}; shallow depth of field. Location: {L}. {s}{fr}{FIXI.get(n, '')}{TRAVA if vis else ''} ONE single cinematic still, not a reference sheet, no split panels. {g.RULES}"
        P.append(dict(c, vis=vis, shot=shot, move=move, img_prompt=re.sub(r"\s+", " ", ip).strip()))
    return P


def vprompt(p):
    t = p["text"]
    if t:
        w = p["who"]; v = g.VOICE[w][1]; art = "an" if v[0] in "aeiou" else "a"; idioma = ACC.get(w, OUTROS)
    if p["n"] in OVR and t:
        return (f"{OVR[p['n']][2]}. Static camera. In a natural {v} voice, in {idioma}, the exact spoken words being: {t} Nothing is said before or after the line; it is said once, with clear lip sync, then silence. "
                "Nobody else appears. No music, only quiet natural sound. Keep the framing, face and clothes of the start image. No subtitles, no captions, no text anywhere in the frame. No visual effects.")
    b = f"{p['shot']}. Camera: {p['move']}. {p['act']} "
    if t:
        b += (f"{w}, the person facing the camera, speaks in {idioma}, in {art} {v} voice, natural conversational tone, with clear lip sync. The exact spoken words being: {t} "
              f"Nothing is said before or after the line; it is said exactly once, never repeated, then silence. Speech starts within the first second. Only {w} speaks; no second voice; every other person stays silent with the mouth closed and nearly still. ")
        if len(p["vis"]) == 1: b += f"{w} is the ONLY person visible during the entire clip; nobody enters. "
    else: b += ". No dialogue: nobody speaks. Slow, simple, natural movement. "
    return re.sub(r"\s+", " ", b + "Quiet natural ambient sound only. NO music. ONE continuous shot from the start image, no cut, no dissolve, keep framing, faces and wardrobe unchanged. " + g.RULES).strip()


g.parse, g.build, g.vprompt = parse, build, vprompt


def txt():
    L = ["ROTEIRO 02 — LA VOZ DEL DESIERTO", "Título: " + TITULO, "Idioma: espanhol. Sem narrador. História na Arábia Saudita (final em Mérida, México).", ""]
    ch = 0
    for p in parse():
        if p["ch"] != ch: ch = p["ch"]; L += ["", f"CAPÍTULO {ch} — {p['tit']}  [{p['loc'] if p['tm'] else ''}]".replace("  []", "")]
        q = f"FRENTE: {p['who']}" + (f" | COSTAS: {', '.join(p['back'])}" if p["back"] else "") + f" | {p['who'].upper()}: {p['text']}" if p["text"] else f"{', '.join(p['vis0']) or p['loc']} — sem fala: {p['act']}"
        L.append(f"{p['n']:03d} [{p['code']}] {p['dur']}s | {q}")
    open(os.path.join(R, "ROTEIRO_02_LA_VOZ_DEL_DESIERTO.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")


def pacote():
    s = json.load(open(os.path.join(R, "state.json"), encoding="utf-8")); assert all(v["status"] == "done" for v in s.values())
    r = g.api("POST", "/api/ingredient-packs", data={"name": "ESPANHOL 02"}, timeout=30); r.raise_for_status(); j = r.json(); pid = j.get("id") or j.get("pack_id") or j.get("pack", {}).get("id"); print("pacote", pid)
    for k, v in s.items():
        x = g.api("POST", f"/api/ingredient-packs/{pid}/items/from-job", data={"job_id": v["job"], "name": k}, timeout=60); print(k, x.status_code, "" if x.ok else x.text[:200])
    x = g.api("POST", f"/api/projects/{g.PID}/ingredients/import-pack", data={"pack_id": pid}, timeout=180); print("import", x.status_code, x.text[:200])


if __name__ == "__main__":
    a = sys.argv[1]; nums = {int(x) for x in sys.argv[2:]} or None
    if a == "txt": txt()
    elif a == "pacote": pacote()
    elif a == "prompts":
        P = build(); json.dump(P, open(os.path.join(R, "prompts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(len(P), "clipes", sum(1 for p in P if p["text"]), "com fala", round(sum(p["dur"] for p in P) / 60, 1), "min")
        for p in P:
            if nums and p["n"] in nums: print(f"\n# {p['n']}", p["img_prompt"], "\n  VIDEO:", vprompt(p))
    elif a == "img_submit": g.img_submit(nums)
    elif a == "img_poll": g.poll(g.IMG_ST, g.IMG_DIR, "jpg", "img")
    elif a == "vid_auto": g.vid_auto(nums)
