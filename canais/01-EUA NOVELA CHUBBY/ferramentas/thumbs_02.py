"""Thumbs do roteiro 02 no modelo de referência (3 personagens, rostos grandes, terceiro ao fundo com a mão na boca, sem texto). NB2 + ingredientes."""
import json, os, sys, time, requests
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, "..", "roteiros", "ROTEIRO_02_RIDE_WITH_ME", "thumbs")
H = {"X-API-Key": open(os.path.join(D, "..", "dp_key")).read().strip()}; B = "http://127.0.0.1:7812"; PID = 7
ST = os.path.join(R, "thumbs_state.json")
STYLE = ("YouTube drama thumbnail, photorealistic, 16:9, bright high-key cinematic lighting, vivid saturated colors, crisp sharp faces, "
 "three people framed from mid-chest up, faces LARGE and filling most of the frame, two characters in the foreground and one in the background CENTER between them, "
 "strong readable emotions, shallow depth of field but the background character still recognizable. NO text, no letters, no logos, no watermark, no captions. "
 "Correct anatomy, exactly two hands per person. ")
HAZ = "[Hazel] (31-year-old woman with a very large body about 150 kg, full round freckled face with a soft double chin, bright green eyes, curly honey-blonde shoulder-length hair, small gold hoops, mustard-yellow wool coat over a forest-green sweater dress), dignified and beautiful"
OWE = "[Owen] (40-year-old tall man, combed dark-blond hair, short dark-blond beard, grey-green eyes, camel wool overcoat over a black turtleneck)"
GUS = "[Gus] (66-year-old man, short white hair, thick white mustache, red-and-black buffalo plaid jacket under an orange high-visibility vest)"
MAR = "[Marlene] (64-year-old woman, silver bob, reading glasses on a beaded chain, teal diner dress with white apron)"
RIT = "[Rita] (45-year-old woman, dark hair in a low bun, navy blazer uniform with red neck scarf)"
T = {
 "thumb1_convite": STYLE + f"Foreground LEFT: {HAZ}, surprised, lips parted, eyebrows raised, looking at him. Foreground RIGHT: {OWE}, leaning toward her with a confident warm half-smile, holding up a black car key fob between them at face height. "
   f"Background CENTER between them: {RIT} behind a rental counter, hand over her mouth, eyes wide in shock. Setting: bright airport car-rental hall on Christmas Eve, a Christmas wreath on the counter, tall glass wall with heavy snowfall and a glossy black luxury SUV outside.",
 "thumb2_brinquedo": STYLE + f"Foreground RIGHT: {OWE} with tears in his eyes, holding out a small orange toy snowplow in his open palm (brown leather glove) toward the old man. Foreground LEFT: {GUS}, stunned, mouth open, staring at the toy, his hand reaching toward it. "
   f"Background CENTER between them: {HAZ}, both hands over her mouth, eyes wide and glistening. Setting: snowy road at night lit by the warm amber lights of a big orange snowplow truck and a road barrier, falling snow, bright faces.",
 "thumb3_lanchonete": STYLE + f"Foreground LEFT: {HAZ} with narrowed suspicious eyes and one raised eyebrow, looking sideways at him, holding a mug of cocoa with marshmallows. Foreground RIGHT: {OWE} without his coat (black turtleneck), looking away with a guilty secretive expression, holding a small orange toy snowplow half-hidden in his hand. "
   f"Background CENTER between them: {MAR} behind the counter, one hand pressed over her heart and the other over her mouth, eyes full of happy tears. Setting: bright classic American diner on Christmas Eve, red vinyl stools, Christmas garland, a slice of apple pie on the counter, snowy window.",
}
if sys.argv[1] == "submit":
    s = {}
    for k, p in T.items():
        r = requests.post(f"{B}/api/projects/{PID}/jobs", headers=H, json={"type": "image", "params": {"prompt": p, "model": "nano_banana_2", "aspect_ratio": "16:9"}}, timeout=30); r.raise_for_status()
        s[k] = {"job": r.json()["job_id"]}; print("enviado", k)
    json.dump(s, open(ST, "w"), indent=1)
else:
    s = json.load(open(ST))
    for _ in range(150):
        jobs = {j["id"]: j for j in requests.get(f"{B}/api/projects/{PID}/jobs", headers=H, timeout=60).json()}
        for k, v in s.items():
            if v.get("status"): continue
            j = jobs.get(v["job"])
            if j and j["status"] == "done":
                f = requests.get(f"{B}/api/jobs/{j['id']}/file", headers=H, timeout=60)
                if f.status_code == 200 and f.headers.get("content-type", "").startswith("image"):
                    open(os.path.join(R, k + ".jpg"), "wb").write(f.content); v["status"] = "done"; print("ok", k)
            elif j and j["status"] == "failed": v["status"] = "failed"; print("FALHOU", k, j.get("error"))
        json.dump(s, open(ST, "w"), indent=1)
        if all(v.get("status") for v in s.values()): break
        time.sleep(6)
