"""python setup_generico.py <pasta>  (lê <pasta>/elenco.json) + confere cenas.txt"""
import json, sys, os
R = os.path.abspath(sys.argv[1]).replace("\\", "/"); E = json.load(open(R + "/elenco.json", encoding="utf-8"))
P, LOCS = E["P"], E["LOCS"]
t = n = 0; loc = None
for ln in open(R + "/cenas.txt", encoding="utf-8"):
    ln = ln.rstrip("\n")
    if ln.startswith("#"): loc = ln.split("|")[2].strip(); assert loc in LOCS, loc; continue
    if not ln.strip(): continue
    n += 1; c = ln.split("|"); assert len(c) == 5 and (c[3] == "" or c[3].strip()), (n, ln)
    for x in (c[1] + "," + c[2]).split(","): assert not x or x in P, (n, x)
    assert c[0].split("@")[0] not in ("OTS", "CUOTS", "GER34", "2S") or c[2], (n, "sem ouvinte")
    w = len(c[3].split()); t += 1.54 + 0.311 * w if w else 4.5
    if w and not 6 <= w <= 19: print("palavras", n, w, c[3])
print(n, "clipes", round(t / 60, 2), "min")
cfg = {"project_id": 0, "projeto": E["nome"], "pacote": E["nome"], "arquivo": E["arquivo"], "titulo": E["titulo"],
 "idioma": "Mexican Spanish with a natural Mexican accent",
 "style": f"Photorealistic cinematic vertical 9:16 film still, natural skin texture, {E['style']}, warm natural light.",
 "vozes": {k: [v[2], v[3]] for k, v in P.items()}, "elenco": {k: f"[{k}] ({v[4]})" for k, v in P.items()},
 "figurino": [], "locais": {k: f"[{k}] {v}" for k, v in LOCS.items()}, "fixi": {}, "ovr": {}, "aspecto": "9:16"}
per = {"base_url": "http://127.0.0.1:7812", "project_id": 0, "out": R + "/referencias", "loc_aspect": "9:16", "altura_label": "Altura",
 "chars": [{"tag": k, "label": v[0], "altura": v[1], "desc": v[4]} for k, v in P.items()], "flash": [],
 "locs": [{"tag": k, "desc": v} for k, v in LOCS.items()]}
if not os.path.exists(R + "/config.json"):
    for f, o in (("config.json", cfg), ("personagens.json", per)):
        json.dump(o, open(f"{R}/{f}", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
