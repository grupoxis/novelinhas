"""Uso: python setup_cap0405.py 4|5"""
import json, sys
B = "E:/NOVELINHAS REELS/ENG_FIVE_DOLLAR_BOYFRIEND"; N = int(sys.argv[1]); R = f"{B}/CAPITULO_0{N}"
cfg = json.load(open(f"{B}/CAPITULO_0{N-1}/config.json", encoding="utf-8"))
CHARS = {4: ("Doctor", "DOCTOR HAYES", "5'7\"", "kore", "calm mature female",
             "50-year-old adult American woman doctor, short dark-brown hair with grey streaks, warm brown eyes, white medical coat over teal scrubs, stethoscope around her neck, no name tag"),
         5: ("Shaw", "DOCTOR SHAW", "6'0\"", "orus", "firm older male",
             "58-year-old adult American man surgeon, short salt-and-pepper hair, neat grey beard, rimless glasses, long dark charcoal coat over navy scrubs, no name tag")}
LOCS = {"Hospital": "quiet hallway of a modern children's hospital: a padded bench, white walls with soft blue accents, closed double doors at the far end, a tall window, no people, no signs, no lettering",
        "HospitalFront": "exterior of a modern children's hospital building: large glass entrance, small garden with a path, calm sky, no people, no vehicles, no signs, no lettering"} if N == 4 else {}
loc = tm = None; n = 0; lugar = {}
for ln in open(R + "/cenas.txt", encoding="utf-8").read().splitlines():
    if ln.startswith("#"): loc, tm = [x.strip() for x in ln.split("|")[2:4]]
    elif ln.strip(): n += 1; lugar[n] = (loc, tm)
def faixas(tag, nome, cond):
    res = []
    for k in sorted(k for k, v in lugar.items() if cond(*v)):
        if res and res[-1][3] == k - 1: res[-1][3] = k
        else: res.append([nome, tag, k, k])
    return res
cfg["figurino"] = (faixas("NoraCasual", "Nora", lambda l, t: l in ("Apartment", "Hospital", "Garden"))
                   + faixas("BenjiPajamas", "Benji", lambda l, t: l == "Apartment" and t.startswith("NIGHT")))
tag, label, alt, voz, tom, desc = CHARS[N]
cfg["vozes"][tag] = [voz, tom]; cfg["elenco"][tag] = f"[{tag}] ({desc})"
for k, v in LOCS.items(): cfg["locais"][k] = f"[{k}] {v}"
cfg["fixi"] = {}; cfg["ovr"] = {}
cfg.update(arquivo=f"CAPITULO_0{N}", pacote=f"ENG FIVE DOLLAR BOYFRIEND CAP 0{N}", projeto=f"ENG01 FIVE DOLLAR BOYFRIEND - CAP 0{N}")
per = {"base_url": "http://127.0.0.1:7812", "project_id": cfg["project_id"], "out": R + "/referencias", "loc_aspect": "9:16",
       "chars": [{"tag": tag, "label": label, "altura": alt, "desc": desc}], "flash": [], "locs": [{"tag": k, "desc": v} for k, v in LOCS.items()]}
json.dump(cfg, open(R + "/config.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(per, open(R + "/personagens.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(n, cfg["figurino"])
