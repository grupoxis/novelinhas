"""python capa.py <pasta>  -> lê <pasta>/capa.json {"prompt","refs":[tags]} e salva capa.jpg (nunca sobrescreve)."""
import json, os, sys, time, requests
R = sys.argv[1]
C = json.load(open(R + "/capa.json", encoding="utf-8"))
P = json.load(open(R + "/personagens.json", encoding="utf-8"))
S = json.load(open(R + "/state.json", encoding="utf-8"))
B, PID = P["base_url"], P["project_id"]
H = {"X-API-Key": os.environ["DARKPLANNER_API_KEY"]}
r = requests.post(f"{B}/api/projects/{PID}/jobs", headers=H, timeout=60, json={"type": "image", "params": {
    "prompt": C["prompt"], "model": "nano_banana_3", "aspect_ratio": "9:16",
    "reference_image_ids": [S[t]["media_id"] for t in C["refs"]]}})
r.raise_for_status(); jid = r.json()["job_id"]
for _ in range(120):
    time.sleep(5)
    j = next((x for x in requests.get(f"{B}/api/projects/{PID}/jobs", headers=H, timeout=240).json() if x["id"] == jid), None)
    if j and j["status"] == "done":
        f = requests.get(f"{B}/api/jobs/{jid}/file", headers=H, timeout=180)
        if f.status_code != 200 or not f.headers.get("content-type", "").startswith("image"): continue
        n, out = 2, R + "/capa.jpg"
        while os.path.exists(out): out = f"{R}/capa_v{n}.jpg"; n += 1
        open(out, "wb").write(f.content); print("ok", out); break
    if j and j["status"] == "failed": print("FALHOU", j.get("error")); break
