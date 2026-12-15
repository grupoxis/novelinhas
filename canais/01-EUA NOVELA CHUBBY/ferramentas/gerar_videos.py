"""Gera o video de cada clipe (Low Priority) a partir da imagem aprovada. Fala = voz do personagem (sempre).
Uso: python gerar_videos.py submit [N ...] | poll | audio | retry
Estado: videos_state.json. Saida: ../roteiros/ROTEIRO_01_CHUBBY_CHRISTMAS/videos/NNN.mp4"""
import os, sys, json, time, re, subprocess, requests
D = os.path.dirname(os.path.abspath(__file__))
ns = {"__file__": os.path.join(D, "build_roteiro.py"), "__name__": "br"}
exec(compile(open(os.path.join(D, "build_roteiro.py"), encoding="utf-8").read(), "build_roteiro.py", "exec"), ns)
SC = ns["S"]
BASE = "http://127.0.0.1:7812"; PID = 2
KEY = os.environ.get("DARKPLANNER_API_KEY") or open(os.path.join(D, "..", "dp_key")).read().strip()
H = {"X-API-Key": KEY}
OUT = os.path.join(D, "..", "roteiros", "ROTEIRO_01_CHUBBY_CHRISTMAS", "videos")
IMG = json.load(open(os.path.join(D, "imagens_state.json"), encoding="utf-8"))
STATE = os.path.join(D, "videos_state.json")
VOICE = {"Josie": ("leda", "female"), "Daniel": ("orus", "male"), "Walt": ("algieba", "male"), "Linda": ("sulafat", "female")}
END = ("ONE continuous shot from the start image: no cut, no zoom to a new framing. Keep framing, faces and wardrobe. "
       "NO music of any kind, no score, no singing. No subtitles, no captions, no on-screen text, no watermark, no letters or words written in the frame. "
       "No particles, no dust, no sparkles, no visual effects. Correct human anatomy: exactly two arms and two hands per person, no extra or floating hands; hands stay still unless the action needs them.")

def clips():
    n = 0; out = []
    for si, (title, narr, cl) in enumerate(SC):
        for (plano, dur, who, to, text, desc) in cl:
            n += 1; out.append(dict(n=n, scene=si, plano=plano, dur=dur, who=who, to=to, text=text, desc=desc))
    return out

def vprompt(c, attempt=0):
    d = re.sub(r"^\[IMG\]\s*", "", c["desc"])
    if c["text"]:
        v, g = VOICE[c["who"]]
        p = (f"{d} {c['who']} speaks in American English, in a {g} voice, calm natural conversational tone, NOT singing, NOT humming, no melody, with clear lip sync. "
             f"The exact spoken words being: {c['text']} The line is said exactly once, never repeated, then silence. Speech starts within the first second and ends before the clip ends. "
             f"Only {c['who']} speaks; nobody else speaks, no second voice. ")
        if c["plano"] in ("MCU", "CU", "MS"):
            p += f"{c['who']} is the ONLY person visible during the entire clip; nobody enters or appears at the edges. "
        p += "Ambient sound: soft room tone and faint snow wind. "
    else:
        p = f"{d} No dialogue: nobody speaks. Ambient sound only: soft room tone, faint snow wind, small natural sounds. "
    return p + END

def load(): return json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
def save(s): json.dump(s, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

def submit(only=None, dur_override=None):
    s = load()
    for c in clips():
        k = f"{c['n']:03d}"
        if c["desc"].startswith("[IMG]"): continue
        if (only and c["n"] not in only) or (k in s and not only): continue
        dur = (dur_override or {}).get(c["n"], c["dur"])
        params = {"prompt": vprompt(c), "quality": "relaxed", "start_image_id": IMG[k]["media_id"], "aspect_ratio": "16:9", "duration": dur}
        if c["text"]: params["voice"] = VOICE[c["who"]][0]
        r = requests.post(f"{BASE}/api/projects/{PID}/jobs", headers=H, json={"type": "video", "params": params}, timeout=30)
        if r.status_code >= 400: print("ERRO", k, r.status_code, r.text[:160]); continue
        s.setdefault(k, {"tries": []}); s[k]["tries"].append({"job": r.json()["job_id"], "dur": dur}); s[k]["status"] = "pending"; save(s); print("enviado", k, dur, "s", "voz" if c["text"] else "sem fala")

def poll():
    os.makedirs(OUT, exist_ok=True)
    while True:
        s = load(); pend = [k for k, v in s.items() if v.get("status") == "pending"]
        if not pend: break
        time.sleep(15)
        jobs = {j["id"]: j for j in requests.get(f"{BASE}/api/projects/{PID}/jobs", headers=H, timeout=30).json()}
        for k in pend:
            t = s[k]["tries"][-1]; j = jobs.get(t["job"])
            if not j: continue
            if j["status"] == "done":
                r = requests.get(f"{BASE}/api/jobs/{j['id']}/file", headers=H, timeout=180)
                if r.status_code != 200 or len(r.content) < 10000: continue
                f = os.path.join(OUT, f"{k}_t{len(s[k]['tries'])}.mp4"); open(f, "wb").write(r.content)
                t["file"] = f; s[k]["status"] = "downloaded"; print("ok", k, flush=True)
            elif j["status"] == "failed":
                t["error"] = j.get("error"); s[k]["status"] = "failed"; print("FALHOU", k, j.get("error"), flush=True)
        save(s)

def audio_ok(f):
    ff = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_type", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip()
    if not ff: return False, None
    m = subprocess.run(["ffmpeg", "-i", f, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
    g = re.search(r"mean_volume: (-?[\d.]+) dB", m)
    return (g is not None and float(g.group(1)) > -38), (float(g.group(1)) if g else None)

def check():
    s = load(); byn = {c["n"]: c for c in clips()}
    for k, v in sorted(s.items()):
        if v.get("status") != "downloaded": continue
        c = byn[int(k)]; f = v["tries"][-1]["file"]
        if c["text"]:
            ok, db = audio_ok(f); v["audio_db"] = db
            v["status"] = "ok" if ok else "sem_audio"
            print(k, "OK" if ok else "SEM AUDIO", db)
        else: v["status"] = "ok"
    save(s)

if __name__ == "__main__":
    a = sys.argv[1]
    if a == "prompt":
        cs = clips(); print(len(cs), "clipes;", sum(1 for x in cs if x["desc"].startswith("[IMG]")), "[IMG] (imagem parada);", sum(1 for x in cs if x["text"]), "com fala")
        for i in (1, 2, 17): print("\n#", cs[i]["n"], "\n", vprompt(cs[i]))
    elif a == "submit": submit({int(x) for x in sys.argv[2:]} or None)
    elif a == "poll": poll()
    elif a == "check": check()
