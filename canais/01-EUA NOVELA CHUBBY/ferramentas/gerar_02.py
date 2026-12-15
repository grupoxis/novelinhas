"""Roteiro 02 "Ride With Me": imagens (Nano Banana 2) e vídeos (Low Priority) lidos direto do ROTEIRO_02_RIDE_WITH_ME.md.
Uso: python gerar_02.py prompts | ambientes | img_submit [N ...] | img_poll | vid_submit [N ...] | vid_poll | vid_check
Chave: DARKPLANNER_API_KEY ou ../dp_key. Câmera: catálogo da skill enquadramento-low-priority (14/12/2026)."""
import os, sys, json, time, re, subprocess, requests
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, "..", "roteiros", "ROTEIRO_02_RIDE_WITH_ME")
MD = os.path.join(R, "ROTEIRO_02_RIDE_WITH_ME.md")
BASE = "http://127.0.0.1:7812"; PID = 7
KEY = os.environ.get("DARKPLANNER_API_KEY") or open(os.path.join(D, "..", "dp_key")).read().strip()
H = {"X-API-Key": KEY}
IMG_DIR, VID_DIR = os.path.join(R, "imagens"), os.path.join(R, "videos")
IMG_ST, VID_ST = os.path.join(R, "imagens_state.json"), os.path.join(R, "videos_state.json")
VOICE = {"Hazel": ("despina", "female"), "Owen": ("iapetus", "male"), "Gus": ("rasalgethi", "older male"),
         "Marlene": ("vindemiatrix", "older female"), "Rita": ("kore", "female")}

# ---------- elenco (descrição fixa, igual em todo prompt) ----------
HAZ = "[Hazel] (31-year-old woman with a very large body about 150 kg (330 lb), big deep round belly, very wide hips, thick heavy arms and thighs, wide body exactly as in her reference sheet, full round freckled face with a soft double chin, bright green eyes, shoulder-length curly honey-blonde hair, small gold hoop earrings"
def hazel(coat): return HAZ + (", roomy mustard-yellow wool coat worn open over a forest-green knit sweater dress)" if coat else ", forest-green knit sweater dress, no coat)")
OWN = "[Owen] (40-year-old tall man, neatly combed dark-blond hair, short trimmed dark-blond beard, grey-green eyes"
def owen(coat, gloves=False): return OWN + (", camel wool overcoat over a black turtleneck" + (", brown leather gloves" if gloves else "") + ")" if coat else ", black turtleneck, no coat)")
def gus(vest): return "[Gus] (66-year-old broad-shouldered man, short white hair, thick white mustache, weathered kind face, red-and-black buffalo plaid wool jacket" + (" with a bright orange high-visibility safety vest over it" if vest else "") + ", no hat, bare hands)"
MAR = "[Marlene] (64-year-old woman, silver chin-length bob, warm brown eyes, reading glasses on a beaded chain, teal diner dress with a white apron)"
RIT = "[Rita] (45-year-old woman, dark hair in a neat low bun, navy blazer uniform with a red neck scarf, blank name badge)"

LOC = {
 "AluguelCarros": "[AluguelCarros] INTERIOR quiet airport car-rental hall at night on Christmas Eve, one lit rental counter without signage or logos, tall glass wall with heavy snowfall outside",
 "CalcadaAeroporto": "[CalcadaAeroporto] EXTERIOR airport departures curb at night in heavy snowfall, covered walkway with warm lights, no signs",
 "SUVOwen": "[SUVOwen] INTERIOR of a black luxury SUV at night, left-hand drive (Owen drives on the LEFT seat, Hazel is the passenger on the RIGHT seat), dashboard screen dark with no clock visible, wipers, snow streaming on the windshield",
 "EstradaNeve": "[EstradaNeve] EXTERIOR two-lane rural highway in Michigan at night in a snowstorm, snow-covered pines, no road signs",
 "LanchoneteExt": "[LanchoneteExt] EXTERIOR small classic American roadside diner at night in snowfall, warm light from big windows, a sign with no letters, glass door with no signs",
 "LanchoneteInt": "[LanchoneteInt] INTERIOR small classic American roadside diner at night on Christmas Eve, long counter with red vinyl stools, window booths, Christmas garland, snow visible through the windows, warm light, no text anywhere",
 "BarreiraNeve": "[BarreiraNeve] EXTERIOR snowy rural county road at night, a plain unmarked road barrier with flashing amber lights, deep snowdrifts, snow-covered pines, no signs or lettering",
 "CasaQuinnNoite": "[CasaQuinnNoite] EXTERIOR small white wooden house at night in snowfall, covered front porch with the porch light on, a pine tree beside the porch",
 "CasaQuinnManha": "[CasaQuinnManha] EXTERIOR the same small white wooden house on a bright sunny winter morning, blue sky, fresh snow, pine tree beside the porch with warm string lights on",
}
PLOW = " [LimpaNeve] an unmarked orange county snowplow with amber roof lights, no numbers, no logos, no lettering."

# ---------- câmera (catálogo do usuário) ----------
LENS = "50mm or 85mm portrait lens, shallow depth of field, creamy background bokeh, sharp focus on eyes and facial micro-expressions"
CAM = {
 "GER": ("Wide establishing shot, 35mm lens, eye level, full bodies visible, balanced cinematic composition", "Locked-off static camera with subtle, organic micro-breathing motion, zero jitter"),
 "AER": ("Establishing wide shot from a slightly elevated drone-like angle, 24mm lens", "Very slow forward drift, perfectly smooth"),
 "OTS": ("Over-the-shoulder medium shot, 50mm lens, foreground character slightly out of focus, sharp focus on the speaking character's face, natural eyeline match", "Locked-off static camera with subtle, organic micro-breathing motion, cinema tripod stability, zero jitter"),
 "MCU": ("Medium close-up shot from chest up, 50mm lens, eye-level angle, crisp facial details, softly blurred background", "Locked-off static camera with subtle, organic micro-breathing motion, cinema tripod stability, zero jitter"),
 "CU": ("Close-up shot, 85mm portrait lens, shallow depth of field with creamy bokeh background, sharp focus on eyes", "Locked-off static camera with subtle, organic micro-breathing motion, zero jitter"),
 "CU+DI": ("Close-up shot, 85mm portrait lens, shallow depth of field with creamy bokeh background, sharp focus on eyes", "Slow, almost imperceptible dolly-in, steady tripod feel, maintaining sharp facial focus throughout the take"),
 "MS+DO": ("Medium shot, 50mm lens, subject centered", "Very slow dolly-out, gradually revealing the surroundings while keeping the subject centered and in focus"),
 "2S": ("Medium two-shot, characters framed together in warm light, 50mm lens, balanced cinematic composition, subtle foreground framing", "Locked-off static camera, zero jitter"),
 "2S+TR": ("Medium two-shot, 50mm lens, characters framed together", "Subtle, ultra-slow lateral truck movement, gliding smoothly across the scene, maintaining shallow depth of field"),
 "RACK": ("Static 85mm shot", "Smooth, slow rack focus shifting from the foreground to the background subject"),
 "ECU": ("Extreme close-up detail shot, 85mm macro-style focus, shallow depth of field, emphasizing subtle hand movement or the symbolic prop", "Locked-off static camera, zero jitter"),
 "LOW": ("Subtle low-angle medium shot looking slightly upward, 50mm lens", "Slow, almost imperceptible dolly-in, steady tripod feel"),
 "HIGH": ("Subtle high-angle close-up looking slightly downward, 85mm lens", "Locked-off static camera with subtle micro-breathing motion, zero jitter"),
 "REA": ("Close-up shot, 85mm portrait lens, shallow depth of field, sharp focus on eyes", "Locked-off static camera with subtle micro-breathing motion, zero jitter"),
 "CAR-T": ("Two-shot from the back seat of the SUV, 35mm lens: both front-seat people seen from behind (backs of heads and shoulders), the windshield and the road ahead in view", "Locked-off static camera inside the car, gentle road vibration only"),
 "CAR-M": ("Medium close-up profile of the DRIVER (Owen) seen from the passenger side, 50mm lens, he faces the road through the windshield on the right side of the frame, steering wheel visible", "Locked-off static camera inside the car, gentle road vibration only"),
 "CAR-P": ("Medium close-up of the PASSENGER (Hazel) seen from the driver's side, 50mm lens, her side window with snowy night behind her, she faces left toward the windshield and turns slightly toward the driver", "Locked-off static camera inside the car, gentle road vibration only"),
 "CAR-EXT": ("Exterior wide shot of the black SUV on the snowy road at night, 35mm lens, headlights cutting the snowfall", "Smooth slow tracking movement alongside the car"),
}
RULES = ("Correct human anatomy: every person has exactly two arms and two hands, all attached to their own body; no extra, floating or detached hands or limbs. "
         "No subtitles, no captions, no on-screen text, no watermark, no letters, numbers or words written anywhere in the frame (signs, screens, badges, vehicles stay blank). "
         "No particles, dust, sparkles or visual effects.")
STYLE = "Photorealistic cinematic 16:9 film still, natural skin texture, shot like a high-end streaming holiday drama, warm golden interior light against cold blue snowy night."

def parse():
    out = []; cur = None
    for ln in open(MD, encoding="utf-8"):
        m = re.match(r"^(\d{3}) `\[([A-Z0-9+\-]+)(?: (\w+)→(\w+))?\]` (\d)s( REA)? — (.*)$", ln.strip())
        if m:
            n, code, who, to, dur, rea, rest = m.groups()
            fala = re.match(r'"(.+)"\s*$', rest)
            cur = dict(n=int(n), code=code, who=who, to=to, dur=int(dur), rea=bool(rea), text=fala.group(1) if fala else None,
                       desc="" if fala else re.sub(r"\s*Sem fala\.?.*$", "", rest).strip(), act="")
            out.append(cur)
        elif cur and ln.startswith("_") and not ln.startswith("_**") and not ln.startswith("_Edição") and not ln.startswith("_Ela ri"):
            cur["act"] += " " + ln.strip().strip("_")
            cur = None
        else:
            cur = None
    return out

def env(n):
    """cenário, figurinos e extras por clipe (mapa de ambientes da bíblia)."""
    if n <= 15 or n in (18, 20, 22) or 23 <= n <= 26: loc = "AluguelCarros"
    elif n in (16, 17, 19, 21): loc = "CasaQuinnNoite"
    elif n in (27, 28): loc = "CalcadaAeroporto"
    elif n in (37, 50, 103, 120, 151): loc = "EstradaNeve"
    elif n in (73, 74, 101, 102): loc = "LanchoneteExt"
    elif 75 <= n <= 100: loc = "LanchoneteInt"
    elif n == 130 or 131 <= n <= 150: loc = "BarreiraNeve"
    elif 155 <= n <= 169: loc = "CasaQuinnNoite"
    elif n >= 170: loc = "CasaQuinnManha"
    else: loc = "SUVOwen"
    coat = not (80 <= n <= 100)
    outdoor = loc not in ("AluguelCarros", "SUVOwen", "LanchoneteInt")
    cast = {"Hazel": hazel(coat), "Owen": owen(coat, gloves=outdoor), "Gus": gus(vest=131 <= n <= 169), "Marlene": MAR, "Rita": RIT}
    extra = ""
    if loc == "BarreiraNeve" or n == 151 or 155 <= n <= 169: extra += PLOW
    if 121 <= n <= 129: extra += " Through the windshield: a plain unmarked road barrier with flashing amber lights and deep snow beyond it; the car is stopped."
    if loc == "CasaQuinnNoite": extra += (" The pine tree's string lights are ON, glowing warm gold." if n >= 160 else " The pine tree's string lights are OFF (unlit).")
    return loc, cast, extra

SIDE = {"AluguelCarros": {"Hazel": "on the LEFT of frame facing right", "Owen": "on the RIGHT of frame facing left", "Rita": "behind the counter facing Hazel"},
        "LanchoneteInt": {"Hazel": "on the LEFT of frame facing right", "Owen": "on the RIGHT of frame facing left", "Marlene": "behind the counter on the RIGHT facing left"},
        "BarreiraNeve": {"Hazel": "on the LEFT of frame facing right", "Owen": "on the LEFT of frame facing right", "Gus": "on the RIGHT of frame facing left"},
        "CasaQuinnNoite": {"Hazel": "on the LEFT of frame facing right", "Owen": "on the LEFT of frame facing right", "Gus": "on the RIGHT of frame facing left"}}

SUV = " The car is the BLACK luxury SUV (glossy black paint), never silver or grey."
LHD = " LEFT-hand-drive car: the steering wheel is on the LEFT side; Owen sits in the left driver seat; the camera is on the passenger side looking left at him."
FIX = {28: " The two hands belong to Hazel: sleeves of her mustard-yellow wool coat, bare hands, curly honey-blonde hair at the frame edge." + SUV,
       40: LHD, 60: LHD + " Tight close-up on Owen's face, 85mm.",
       101: SUV, 171: SUV, 176: SUV,
       106: " Three-quarter FRONT view of Owen's face (not a side profile), camera low on the passenger side, soft dashboard glow on his face.",
       154: " Three-quarter FRONT view of Owen's face (not a side profile), camera low on the passenger side, amber plow lights glowing far ahead through the windshield.",
       137: " The hand is Owen's: a brown leather glove and the camel wool coat sleeve.",
       164: " Hazel wears NO gloves: bare hands on the porch rail."}

def visible(c, cast):
    t = c["desc"] + " " + c["act"]
    v = []
    if c["who"] in cast: v.append(c["who"])
    for nm in cast:
        if nm not in v and re.search(r"\b" + nm + r"\b", t): v.append(nm)
    if c["code"] == "ECU": v = []
    if c["code"] == "CAR-T": v = ["Owen", "Hazel"]
    if c["code"] == "RACK" and "Rack focus from" in t: v = [x for x in ("Owen", "Hazel", "Marlene") if x in t] or v
    return v

def build():
    P = []
    for c in parse():
        n = c["n"]; loc, cast, extra = env(n)
        shot, move = CAM[c["code"]]
        vis = visible(c, cast)
        side = SIDE.get(loc, {})
        people = "; ".join(f"{cast[v]} {side.get(v, '')}".strip() for v in vis)
        scene = c["desc"] or c["act"].strip()
        if c["code"] == "ECU" and "hand" in scene.lower(): scene += " Exactly one hand of one person, five fingers, attached to its arm; no other hands."
        solo = ""
        if len(vis) == 1 and c["code"] not in ("GER", "AER", "CAR-T", "CAR-EXT", "2S", "2S+TR"):
            solo = (f" {vis[0]} is completely ALONE in the frame; no other person, not even a partial body, shoulder, hair or silhouette at the edges; whoever they talk to is off-screen.")
        if c["code"] == "OTS" and c["to"] in cast:
            solo = f" The listener {cast[c['to']]} is seen only from behind (back of the head, hair and the shoulder of that exact outfit), blurred at the edge of the frame, silent, mouth closed."
            people = f"{cast[c['who']]} {side.get(c['who'], '')}"
        if loc in ("AluguelCarros", "LanchoneteInt"): extra += " No other customers or staff anywhere; only the named characters."
        ip = f"{STYLE} {shot}; {LENS}. Location: {LOC[loc]}.{extra} " + (f"People: {people}. " if people else "No people in frame. ")
        ip += (f"Scene: {scene} " if scene else "") + (f"{c['who']} is speaking, mouth slightly open mid-sentence. " if c["text"] else "")
        ip += solo + FIX.get(n, "") + " ONE cinematic still. " + RULES
        P.append(dict(c, loc=loc, vis=vis, img_prompt=re.sub(r"\s+", " ", ip).strip(), move=move, shot=shot))
    return P

def vprompt(p):
    d = p["desc"] or p["act"].strip() or ""
    base = f"{p['shot']}. Camera: {p['move']}. {d} "
    if p["text"]:
        v, g = VOICE[p["who"]]
        base += (f"{p['who']} speaks in American English, in {'an' if g[0] in 'aeiou' else 'a'} {g} voice, natural conversational tone, NOT singing, with clear lip sync. "
                 f"The exact spoken words being: {p['text']} The line is said exactly once, never repeated, then silence. Speech starts within the first second. "
                 f"Only {p['who']} speaks; nobody else speaks, no second voice; every other person keeps the mouth closed. ")
        if len(p["vis"]) == 1: base += f"{p['who']} is the ONLY person visible during the entire clip; nobody enters or appears at the edges. "
    else:
        base += "No dialogue: nobody speaks. "
    base += "Ambient sound only: soft room tone or car hum, faint snow wind. ONE continuous shot from the start image, no cut, keep framing, faces and wardrobe. NO music. " + RULES
    return re.sub(r"\s+", " ", base).strip()

def load(f): return json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
def save(f, s): json.dump(s, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def img_submit(only=None):
    s = load(IMG_ST)
    for p in build():
        k = f"{p['n']:03d}"
        if (only and p["n"] not in only) or (k in s and not only): continue
        r = requests.post(f"{BASE}/api/projects/{PID}/jobs", headers=H, json={"type": "image", "params": {"prompt": p["img_prompt"], "model": "nano_banana_2", "aspect_ratio": "16:9"}}, timeout=30)
        r.raise_for_status(); s[k] = {"job": r.json()["job_id"]}; save(IMG_ST, s); print("enviado", k, flush=True)

def poll(stfile, outdir, ext, kind):
    os.makedirs(outdir, exist_ok=True)
    while True:
        s = load(stfile); pend = [k for k, v in s.items() if v.get("status") in (None, "pending")]
        if not pend: break
        time.sleep(10)
        jobs = {j["id"]: j for j in requests.get(f"{BASE}/api/projects/{PID}/jobs", headers=H, timeout=60).json()}
        for k in pend:
            t = s[k]["tries"][-1] if kind == "vid" else s[k]
            j = jobs.get(t["job"])
            if not j: continue
            if j["status"] == "done":
                r = requests.get(f"{BASE}/api/jobs/{j['id']}/file", headers=H, timeout=180)
                if r.status_code != 200 or len(r.content) < 5000: continue
                name = f"{k}.{ext}" if kind == "img" else f"{k}_t{len(s[k]['tries'])}.{ext}"
                open(os.path.join(outdir, name), "wb").write(r.content)
                if kind == "img": s[k].update(status="done", media_id=j.get("media_id"))
                else: t["file"] = os.path.join(outdir, name); s[k]["status"] = "downloaded"
                print("ok", k, flush=True)
            elif j["status"] == "failed":
                (s[k] if kind == "img" else t).update(error=j.get("error")); s[k]["status"] = "failed"; print("FALHOU", k, j.get("error"), flush=True)
        save(stfile, s)

def vid_submit(only=None, dur=None):
    s = load(VID_ST); im = load(IMG_ST)
    for p in build():
        k = f"{p['n']:03d}"
        if (only and p["n"] not in only) or (k in s and not only): continue
        if im.get(k, {}).get("status") != "done": print("sem imagem", k); continue
        prm = {"prompt": vprompt(p), "quality": "relaxed", "start_image_id": im[k]["media_id"], "aspect_ratio": "16:9", "duration": (dur or {}).get(p["n"], p["dur"])}
        if p["text"]: prm["voice"] = VOICE[p["who"]][0]
        r = requests.post(f"{BASE}/api/projects/{PID}/jobs", headers=H, json={"type": "video", "params": prm}, timeout=30)
        if r.status_code >= 400: print("ERRO", k, r.status_code, r.text[:160]); continue
        s.setdefault(k, {"tries": []}); s[k]["tries"].append({"job": r.json()["job_id"], "dur": prm["duration"]}); s[k]["status"] = "pending"; save(VID_ST, s); print("enviado", k, flush=True)

def vid_check():
    s = load(VID_ST); byn = {f"{p['n']:03d}": p for p in build()}
    for k, v in sorted(s.items()):
        if v.get("status") != "downloaded": continue
        f = v["tries"][-1]["file"]
        if byn[k]["text"]:
            a = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_type", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()
            m = re.search(r"mean_volume: (-?[\d.]+) dB", subprocess.run(["ffmpeg", "-i", f, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr) if a else None
            db = float(m.group(1)) if m else None; v["audio_db"] = db
            v["status"] = "ok" if (db is not None and db > -38) else "sem_audio"; print(k, v["status"], db)
        else: v["status"] = "ok"
    save(VID_ST, s)

if __name__ == "__main__":
    a = sys.argv[1]; nums = {int(x) for x in sys.argv[2:]} or None
    if a == "prompts":
        P = build(); json.dump(P, open(os.path.join(R, "prompts_02.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(len(P), "clipes", sum(1 for p in P if p["text"]), "com fala")
        for i in nums or (1, 2, 30, 80, 135): print(f"\n# {i}", build()[i - 1]["img_prompt"], "\n  VIDEO:", vprompt(build()[i - 1]))
    elif a == "ambientes":
        cur = None
        for p in build():
            if p["loc"] != cur: print(f"{p['n']:03d}: {p['loc']}"); cur = p["loc"]
    elif a == "img_submit": img_submit(nums)
    elif a == "img_poll": poll(IMG_ST, IMG_DIR, "jpg", "img")
    elif a == "vid_submit": vid_submit(nums)
    elif a == "vid_poll": poll(VID_ST, VID_DIR, "mp4", "vid")
    elif a == "vid_check": vid_check()
