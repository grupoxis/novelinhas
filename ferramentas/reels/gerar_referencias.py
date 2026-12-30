"""Gera fichas de personagem, versões de outra idade e cenários no Dark Planner (genérico).
Uso:  python gerar_referencias.py personagens.json p1|p2|poll
Chave: variável DARKPLANNER_API_KEY (ou arquivo dp_key ao lado). Nunca coloque a chave no código.
personagens.json = {"base_url":"http://127.0.0.1:7812","project_id":1,"out":"referencias",
  "chars":[{"tag":"Aurora","label":"AURORA","altura":"1,58 m","desc":"..."}],
  "flash":[{"tag":"Aurora2011","label":"AURORA (2011)","altura":"1,58 m","base":"Aurora","desc":"the same woman as in the reference image but 15 years younger: ..."}],
  "locs":[{"tag":"Sala","desc":"..."}]}
p1 = fichas + cenários · p2 = versões de outra idade (usa media_id da ficha base) · poll = baixa os resultados.
Depois: pacote de ingredientes -> items/from-job (nome = tag) -> import-pack no projeto."""
import json, sys, time, os
import requests

CFG = json.load(open(sys.argv[1], encoding="utf-8"))
BASE = CFG.get("base_url", "http://127.0.0.1:7812")
KEY = os.environ.get("DARKPLANNER_API_KEY") or open("dp_key").read().strip()
H = {"X-API-Key": KEY}
PID = CFG["project_id"]
OUT = CFG.get("out", "referencias")
STATE = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "state.json")

SHEET = ("Professional photorealistic character reference sheet, 16:9, plain neutral grey seamless studio backdrop, "
    "soft even studio lighting, sharp focus, realistic skin texture. Three panels side by side of the SAME person: "
    "LEFT panel: full body FRONT view standing straight, arms relaxed at the sides, framed from the neck down so the head is cut off "
    "by the top of the frame (no head visible), showing the complete outfit down to the shoes. "
    "MIDDLE panel: full body BACK view standing straight, back of the head visible, down to the shoes. "
    "RIGHT panel (larger, about 40% of the width): close-up portrait of the face, front view, neutral expression, from the top of the head to the upper chest. "
    'Top-left corner: white bold sans-serif text "{label}". Top-right corner: small white text "{altura_txt}: {h}". No other text. '
    "Correct human anatomy, exactly two arms and two hands per person. Character: {desc}")
LOC = ("Unretouched documentary location photograph of a REAL place, {asp}, wide angle, eye level, no people, no animals, natural realistic lighting, "
    "high detail, NOT a painting, NOT CGI, no HDR, no text. Location: {desc}")


def load(): return json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
def save(s): json.dump(s, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def submit(params):
    r = requests.post(f"{BASE}/api/projects/{PID}/jobs", headers=H, json={"type": "image", "params": params}, timeout=30)
    r.raise_for_status()
    return r.json()["job_id"]


def sheet(c): return (SHEET.replace("framed from the neck down so the head is cut off "
    "by the top of the frame (no head visible), showing the complete outfit down to the shoes. ", "head fully visible, showing the complete outfit down to the shoes. ") if c.get("inteiro") else SHEET).format(label=c["label"], h=c["altura"], desc=c["desc"], altura_txt=CFG.get("altura_label", "Height"))


def phase1():
    s = load()
    for c in CFG.get("chars", []):
        if c["tag"] in s: continue
        s[c["tag"]] = {"job": submit({"prompt": sheet(c), "model": os.environ.get("DP_MODEL", "nano_banana_3"), "aspect_ratio": "16:9"}), "kind": "char"}; save(s); print("char", c["tag"])
    for l in CFG.get("locs", []):
        if l["tag"] in s: continue
        s[l["tag"]] = {"job": submit({"prompt": LOC.format(desc=l["desc"], asp=CFG.get("loc_aspect", "16:9") + (" vertical portrait" if CFG.get("loc_aspect")=="9:16" else "")), "model": os.environ.get("DP_MODEL", "nano_banana_3"), "aspect_ratio": CFG.get("loc_aspect", "16:9")}), "kind": "loc"}; save(s); print("loc", l["tag"])


def phase2():
    s = load()
    for c in CFG.get("flash", []):
        if c["tag"] in s: continue
        mid = s.get(c["base"], {}).get("media_id")
        if not mid: print("sem media_id para", c["base"]); continue
        s[c["tag"]] = {"job": submit({"prompt": sheet(c), "model": os.environ.get("DP_MODEL", "nano_banana_3"), "aspect_ratio": "16:9", "reference_image_ids": [mid]}), "kind": "char", "ref": c["base"]}; save(s); print("flash", c["tag"])


def poll():
    os.makedirs(OUT, exist_ok=True)
    while True:
        s = load()
        pend = {t for t, v in s.items() if v.get("status") not in ("done", "failed")}
        if not pend: break
        time.sleep(5)
        jobs = {j["id"]: j for j in requests.get(f"{BASE}/api/projects/{PID}/jobs", headers=H, timeout=30).json()}
        for t in list(pend):
            j = jobs.get(s[t]["job"])
            if not j: continue
            if j["status"] == "done":
                r = requests.get(f"{BASE}/api/jobs/{j['id']}/file", headers=H, timeout=60)
                if r.status_code != 200 or not r.headers.get("content-type", "").startswith("image"): continue  # arquivo ainda não pronto
                open(os.path.join(OUT, f"{t}.jpg"), "wb").write(r.content)
                s[t].update(status="done", media_id=j.get("media_id")); print("ok", t)
            elif j["status"] == "failed":
                s[t].update(status="failed", error=j.get("error")); print("FALHOU", t, j.get("error"))
        save(s)


if __name__ == "__main__":
    {"p1": phase1, "p2": phase2, "poll": poll}[sys.argv[2]]()
