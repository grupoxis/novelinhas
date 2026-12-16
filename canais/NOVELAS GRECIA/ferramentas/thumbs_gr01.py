"""Thumbs do GR01 (Nano Banana 2 + ingredientes, sem texto). Uso: python thumbs_gr01.py  (chave: arquivo dp_key na pasta do canal)"""
import json, os, time, requests
R = "roteiros/ROTEIRO_01_I_ALKYONI"; C = json.load(open(R + "/config.json", encoding="utf-8")); D = C["elenco"]; PID = C["project_id"]
B = "http://127.0.0.1:7812"; H = {"X-API-Key": open("dp_key").read().strip()}
OUT = R + "/thumbs"; os.makedirs(OUT, exist_ok=True)
STYLE = ("YouTube drama thumbnail, photorealistic, 16:9, bright high-key cinematic lighting, vivid saturated colors, crisp sharp faces, three people framed from mid-chest up, faces LARGE and filling most of the frame, "
 "two characters in the foreground and one in the background CENTER between them, all three faces clearly visible and turned toward the camera, strong readable emotions, shallow depth of field but the background character still recognizable. "
 "Ordinary unknown people, not resembling any celebrity. Nobody touches anybody, respectful distance, modest clothes, adults. NO text, no letters, no logos, no watermark. Correct anatomy, exactly two hands per person. ONE single image, no split panels. ")
T = {
 "thumb1_caja": STYLE + f"Foreground LEFT: {D['DanaiNyfi']}, shocked, eyes wide, lips parted. Foreground RIGHT: {D['Leonidas']}, grave and calm, holding a small plain wooden box with both hands. Background CENTER between them: {D['Myrto']}, standing in an open arched terrace doorway, cold suspicious stare. Setting: luxurious neoclassical villa sitting room on a Greek island at night, warm golden lamplight, white marble, dark sea behind the doorway.",
 "thumb2_naufragio": STYLE + f"Foreground LEFT: {D['DanaiDytria']}, wet hair, determined look straight to the camera, holding a small black waterproof logbook. Foreground RIGHT: {D['Leonidas']}, worried, eyes shining. Background CENTER between them: {D['Petros']}, serious. Setting: deck of a small blue-and-white Greek fishing boat on the bright blue Aegean sea at midday.",
 "thumb3_astilero": STYLE + f"Foreground LEFT: {D['DanaiStoli']}, proud, a small tearful smile. Foreground RIGHT: {D['Leonidas']}, deeply moved, one hand on his own chest. Background CENTER between them: {D['Myrto']}, caught and nervous, sweating, looking away. Setting: bright shipyard on a Greek island, the huge white bow of a new ferry with blue ribbons behind them, blue sea.",
}
jobs = {}
for k, p in T.items():
    r = requests.post(f"{B}/api/projects/{PID}/jobs", headers=H, json={"type": "image", "params": {"prompt": p, "model": "nano_banana_2", "aspect_ratio": "16:9"}}, timeout=30); r.raise_for_status(); jobs[k] = r.json()["job_id"]; print("enviado", k, flush=True)
done = set()
while len(done) < len(jobs):
    time.sleep(8)
    J = {j["id"]: j for j in requests.get(f"{B}/api/projects/{PID}/jobs", headers=H, timeout=30).json()}
    for k, i in jobs.items():
        if k in done: continue
        j = J.get(i)
        if j and j["status"] == "done":
            r = requests.get(f"{B}/api/jobs/{i}/file", headers=H, timeout=60)
            if r.status_code == 200 and r.headers.get("content-type", "").startswith("image"): open(f"{OUT}/{k}.jpg", "wb").write(r.content); done.add(k); print("ok", k, flush=True)
        elif j and j["status"] == "failed": done.add(k); print("FALHOU", k, j.get("error"), flush=True)
