import os, sys, json, time, requests
D = os.path.dirname(os.path.abspath(__file__))
BASE = "http://127.0.0.1:7812"
KEY = os.environ.get("DARKPLANNER_API_KEY") or open(os.path.join(D, "..", "dp_key")).read().strip()
H = {"X-API-Key": KEY}
PID = json.load(open(os.path.join(D, "projeto.json")))["project_id"]
OUT = os.path.join(D, "..", "roteiros", "ROTEIRO_01_CHUBBY_CHRISTMAS", "thumbs"); os.makedirs(OUT, exist_ok=True)
PRE = "Photorealistic cinematic 16:9 YouTube thumbnail, ultra sharp, high contrast, saturated warm golden light against cool blue snow, very large expressive faces filling most of the frame, clean uncluttered composition, shot like a high-end streaming drama poster. "
SUF = " Correct human anatomy, exactly two arms and two hands per person. Everyone treated with dignity, warm genuine emotion. No text, no letters, no words, no subtitles, no logo, no watermark, no particles, no sparkles, no floating dust."
T = {
1: "Close two-shot. [Josie] on the left, warm surprised smile, bright glowing eyes, looking to the right. [Daniel] on the right, long hair, full thick beard, blue eyes, looking at her gently, extending a hand toward an empty chair at an elegant Christmas Eve dinner table. Empty elegant restaurant behind, soft blurred warm lights, window with falling snow in cool blue.",
2: "Extreme close portrait. [Josie] in the foreground, luminous curious smile, one eyebrow slightly raised, red coat, looking straight into the camera, holding a small cake with one lit candle, golden candlelight on her face. Behind her, blurred, [Daniel] with long hair, full beard and blue eyes watches her moved. Deep navy night background with snow in the window.",
3: "Wide cinematic shot, heavy snowstorm at night on a quiet American street. [Josie] in a red coat and scarf stands in three-quarter view looking toward a glowing golden restaurant window with no readable lettering. [Daniel] in a dark overcoat steps out of the door holding an open umbrella over her, looking at her with warmth. Strong contrast of golden window and blue snow, expression of relief and hope.",
4: "Symmetrical medium close shot. [Josie] and [Daniel] sit facing each other at a small Christmas Eve table set for two with a single candle and two plates, empty restaurant, both with shy happy smiles and eyes shining with joy, hands on the table almost touching. Warm golden light, blurred Christmas tree, snowy window.",
5: "Medium shot on a snowy winter morning. [Josie] and [Daniel] side by side, he warmly wraps an arm around her shoulders, she laughs genuinely with her head tilted toward him, red scarf, low golden sunrise light, clean white snow behind. Joyful, vibrant warm colors, large faces.",
}
BIG = " IMPORTANT: [Josie] is a very large plus-size woman, around 200 kg (440 lb), a notably fuller and wider body than her reference, with the same face, hair and warm personality; depicted with full dignity, beauty and confidence, radiant smile, never as a joke."
T[6] = "Medium two-shot at an elegant Christmas Eve dinner table. [Josie] on the left, radiant joyful smile, bright eyes, red coat and plaid scarf, looking to the right. [Daniel] on the right, long hair, full thick beard, blue eyes, looking at her tenderly and gently pulling out an empty chair for her. Warm golden restaurant, Christmas tree, snowy window in cool blue." + BIG
T[7] = "Medium shot on a snowy winter morning. [Josie] and [Daniel] side by side, he wraps an arm warmly around her shoulders, she laughs genuinely with her head tilted toward him, red coat and plaid scarf, low golden sunrise light, white snow behind. Joyful, vibrant warm colors, large faces." + BIG
a = sys.argv[1]
st_f = os.path.join(D, "thumbs_state.json")
st = json.load(open(st_f)) if os.path.exists(st_f) else {}
if a == "submit":
    for n, p in T.items():
        k = str(n)
        if k in st: continue
        r = requests.post(f"{BASE}/api/projects/{PID}/jobs", headers=H, json={"type": "image", "params": {"prompt": PRE + p + SUF, "model": "nano_banana_2", "aspect_ratio": "16:9"}}, timeout=30)
        r.raise_for_status(); st[k] = {"job": r.json()["job_id"]}; print("enviado", k)
    json.dump(st, open(st_f, "w"), indent=1)
else:
    while True:
        pend = [k for k, v in st.items() if v.get("status") not in ("done", "failed")]
        if not pend: break
        time.sleep(8)
        jobs = {j["id"]: j for j in requests.get(f"{BASE}/api/projects/{PID}/jobs", headers=H, timeout=30).json()}
        for k in pend:
            j = jobs.get(st[k]["job"])
            if not j: continue
            if j["status"] == "done":
                r = requests.get(f"{BASE}/api/jobs/{j['id']}/file", headers=H, timeout=60)
                if r.status_code == 200:
                    open(os.path.join(OUT, f"thumb_{k}.jpg"), "wb").write(r.content); st[k]["status"] = "done"; print("ok", k, flush=True)
            elif j["status"] == "failed": st[k]["status"] = "failed"; print("FALHOU", k, j.get("error"))
        json.dump(st, open(st_f, "w"), indent=1)
