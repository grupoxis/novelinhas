"""Gera a imagem inicial de cada clipe (Nano Banana 2) a partir do roteiro.
Uso: python gerar_imagens.py prompts | submit [N N ...] | poll
Chave: DARKPLANNER_API_KEY ou ../dp_key. Estado em imagens_state.json (clipe -> job, media_id)."""
import os, sys, json, time, re, requests
D = os.path.dirname(os.path.abspath(__file__))
ns = {"__file__": os.path.join(D, "build_roteiro.py"), "__name__": "br"}
exec(compile(open(os.path.join(D, "build_roteiro.py"), encoding="utf-8").read(), "build_roteiro.py", "exec"), ns)
SC = ns["S"]
BASE = "http://127.0.0.1:7812"; PID = 2
KEY = os.environ.get("DARKPLANNER_API_KEY") or open(os.path.join(D, "..", "dp_key")).read().strip()
H = {"X-API-Key": KEY}
OUTDIR = os.path.join(D, "..", "roteiros", "ROTEIRO_01_CHUBBY_CHRISTMAS", "imagens")
STATE = os.path.join(D, "imagens_state.json")

JOS_IN = "[Josie] (32-year-old very obese full-figured woman, full round face, dark auburn hair in a loose low braid, cream cable-knit sweater)"
JOS_OUT = "[Josie] (32-year-old very obese full-figured woman, full round face, dark auburn hair in a loose low braid, roomy cranberry-red wool coat over a cream cable-knit sweater, tartan scarf)"
DAN_IN = "[Daniel] (42-year-old tall man, longer dark brown hair swept back with grey at the temples, thick full beard, blue eyes, navy suit and white shirt, no tie, no coat)"
DAN_OUT = "[Daniel] (42-year-old tall man, longer dark brown hair swept back with grey at the temples, thick full beard, blue eyes, charcoal wool overcoat over a navy suit and white shirt, no tie)"
WALT = "[Walt] (60-year-old man, silver hair neatly combed, black vest, white shirt, black bow tie)"
LIND = "[Linda] (38-year-old slim woman, shoulder-length light brown hair, forest-green wool coat over a white blouse)"
LOCS = {"Aldine": "[Aldine] elegant small American restaurant on Christmas Eve, white tablecloths, candles, tall windows with heavy snowfall, discreet Christmas tree, warm amber light",
        "Apt": "[ApartamentoJosie] small cozy American apartment at dusk, twinkle lights, small Christmas tree, red tin on the counter, snow in the window",
        "Rua": "[RuaNeve] big-city American street at night in heavy snowfall, street lamps, snowy sidewalks",
        "Carro": "[CarroDaniel] back seat of a dark luxury sedan at night, snow outside the windows, soft dashboard glow",
        "Cafe": "[CafeManha] warm simple American corner cafe on Christmas morning, wooden tables, sunlight through frosted windows, small wreath"}
SCENE_LOC = {0: "Aldine", 1: "Apt", 2: "Rua", 3: "Aldine", 4: "Aldine", 5: "Aldine", 6: "Aldine", 7: "Aldine", 8: "Aldine", 9: "Aldine", 10: "Aldine", 11: "Rua", 12: "Cafe", 13: "Aldine"}
SHOT = {"INS": "Extreme close-up detail shot, 85mm macro lens, shallow depth of field", "CU": "Close-up, 85mm lens, shallow depth of field, eye level",
        "MCU": "Medium close-up from the chest up, 50mm lens, eye level", "MS": "Medium shot from the waist up, 50mm lens, eye level",
        "OTS": "Over-the-shoulder medium shot, 50mm lens, eye level", "WIDE": "Wide shot, 35mm lens, eye level"}
RULES = ("Static camera, ONE cinematic still. Correct human anatomy: every person has exactly two arms and two hands, all attached to their own body; no extra, floating or detached hands or limbs. "
         "Mouths gently closed or very slightly open. No subtitles, no captions, no on-screen text, no watermark, no letters or words written anywhere in the frame; any handwriting or screen is soft unreadable scribbles. "
         "No particles, dust, sparkles or visual effects.")
STYLE = "Photorealistic cinematic 16:9 film still, natural skin texture, soft warm cinematic lighting, shot like a high-end streaming drama."

def build():
    out = []; n = 0
    for si, (title, narr, clips) in enumerate(SC):
        for ci, (plano, dur, who, to, text, desc) in enumerate(clips):
            n += 1
            loc = SCENE_LOC[si]; d = desc
            low = d.lower()
            if "sedan" in low and ("back seat" in low or "door closing" in low or "in the back seat" in low) or (si == 10 and ci >= 7): loc = "Carro"
            elif si == 10 and ci == 6: loc = "Rua"
            elif si == 2 and "facade" in low: loc = "Rua"
            elif si == 2 and "interior reveal" in low: loc = "Aldine"
            elif si == 11 and ("sedan stops" in low): loc = "Rua"
            coat_j = (si == 2) or (si == 3 and ci < 4) or (si == 10 and ci >= 4) or si in (11, 12)
            coat_d = (si == 10 and ci >= 4) or si in (11, 12)
            J = JOS_OUT if coat_j else JOS_IN; Dn = DAN_OUT if coat_d else DAN_IN
            if si == 1 and ci >= 9: J = JOS_OUT
            cast = {"Josie": J, "Daniel": Dn, "Walt": WALT, "Linda": LIND}
            vis = []
            if who in cast: vis.append(who)
            if to in cast and plano in ("OTS", "WIDE"): vis.append(to)
            for nm in cast:
                if nm in d and nm not in vis and plano != "INS": vis.append(nm)
            if plano == "INS": vis = []
            people = []
            side = {"Josie": "on the left of frame facing right", "Daniel": "on the right of frame facing left", "Walt": "standing, facing the table", "Linda": "on the left facing right"}
            if si == 11: side["Josie"] = "on the right of frame facing left"
            for nm in vis:
                people.append(f"{cast[nm]} {side[nm]}")
            if plano in ("MCU", "CU", "MS") and len(vis) == 1:
                solo = (f" {vis[0]} is completely ALONE in the frame; no other person, not even partial body, shoulder, hair or silhouette at the edges; "
                        "whoever they talk to is off-screen. Subject centered with empty background on both sides.")
            elif plano == "OTS" and to in cast:
                solo = f" The listener ({to}) is seen only from behind, head and shoulder blurred at the edge of the frame, silent."
            else: solo = ""
            if "facade" in low: d = d + " EXTERIOR view from the snowy street: the restaurant facade with lit windows, NOT the interior."
            speaker = f"{who} is speaking, mouth slightly open mid-sentence. " if text else ""
            ptxt = (f"{STYLE} {SHOT[plano]}. Location: {LOCS[loc]}. {'; '.join(people)}." if people else f"{STYLE} {SHOT[plano]}. Location: {LOCS[loc]}. No people in frame.")
            if loc == "Aldine" and si != 0: ptxt += " The restaurant is completely EMPTY tonight: no other guests, no other diners, no other staff, no silhouettes in the background; only the named characters are present."
            if loc == "Apt": ptxt += " Nobody else is in the apartment except the named characters; no other person anywhere."
            ptxt += f" Scene: {d} {speaker}{solo} {RULES}"
            out.append({"n": n, "scene": si, "plano": plano, "dur": dur, "who": who, "text": text, "prompt": ptxt})
    return out

def load(): return json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
def save(s): json.dump(s, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def submit(only=None):
    s = load(); P = build()
    for it in P:
        k = f"{it['n']:03d}"
        if (only and it["n"] not in only) or k in s: continue
        r = requests.post(f"{BASE}/api/projects/{PID}/jobs", headers=H, json={"type": "image", "params": {"prompt": it["prompt"], "model": "nano_banana_2", "aspect_ratio": "16:9"}}, timeout=30)
        r.raise_for_status(); s[k] = {"job": r.json()["job_id"]}; save(s); print("enviado", k)

def poll():
    os.makedirs(OUTDIR, exist_ok=True)
    while True:
        s = load(); pend = [k for k, v in s.items() if v.get("status") not in ("done", "failed")]
        if not pend: break
        time.sleep(8)
        jobs = {j["id"]: j for j in requests.get(f"{BASE}/api/projects/{PID}/jobs", headers=H, timeout=30).json()}
        for k in pend:
            j = jobs.get(s[k]["job"])
            if not j: continue
            if j["status"] == "done":
                r = requests.get(f"{BASE}/api/jobs/{j['id']}/file", headers=H, timeout=60)
                if r.status_code != 200 or not r.headers.get("content-type", "").startswith("image"): continue
                open(os.path.join(OUTDIR, f"{k}.jpg"), "wb").write(r.content)
                s[k].update(status="done", media_id=j.get("media_id")); print("ok", k, flush=True)
            elif j["status"] == "failed":
                s[k].update(status="failed", error=j.get("error")); print("FALHOU", k, j.get("error"), flush=True)
        save(s)

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "prompts":
        P = build(); json.dump(P, open(os.path.join(D, "prompts_imagens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(len(P), "prompts")
        for i in (0, 1, 3, 48, 64, 92, 111): print("\n#", P[i]["n"], P[i]["plano"], "\n", P[i]["prompt"])
    elif a == "ambientes":
        import re as _re
        cur = None
        for it in build():
            loc = _re.search(r"Location: \[(\w+)\]", it["prompt"]).group(1)
            if (it["scene"], loc) != cur: print(f"cena {it['scene']:>2} clipe {it['n']:03d}: {loc}"); cur = (it["scene"], loc)
    elif a == "submit": submit({int(x) for x in sys.argv[2:]} or None)
    elif a == "poll": poll()
