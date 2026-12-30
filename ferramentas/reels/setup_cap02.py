import json
B = "E:/NOVELINHAS REELS/ENG_FIVE_DOLLAR_BOYFRIEND"; R = B + "/CAPITULO_02"
cfg = json.load(open(B + "/CAPITULO_01/config.json", encoding="utf-8"))
EXTRA = {
 "NoraCasual": ("Nora", "the same woman as in the reference image with the same face and hair, now wearing a faded blue denim jacket over a simple cream dress, flat ankle boots"),
 "CamilleGown": ("Camille", "the same woman as in the reference image with the same face and hair, now wearing an elegant modest navy-blue satin evening gown with short sleeves, small pearl earrings"),
}
LOCS = {
 "MansionGarden": "elegant mansion garden: flower beds with white and pink roses, a stone fountain, trimmed hedges, a stone bench, gravel paths, no people, no lettering",
 "BusShelter": "lonely glass bus shelter with a wooden bench on a quiet tree-lined street at night, one warm streetlamp, wet pavement reflecting light, light rain, no signs, no ads, no lettering",
 "GalaGarden": "elegant evening garden party on a mansion lawn: warm string lights, round tables with white cloths, lanterns, tall hedges, the lit mansion behind, no people, no lettering",
}
LAB = {"NoraCasual": ("NORACASUAL", "5'6\""), "CamilleGown": ("CAMILLEGOWN", "5'8\"")}
ch = 0; n = 0; chs = {}; out = []
for ln in open(R + "/cenas.txt", encoding="utf-8").read().splitlines():
    if ln.startswith("#"): ch = int(ln[1:].split("|")[0])
    elif ln.strip():
        n += 1; chs[n] = ch
        if ch == 7 and n and "tall window" not in ln: pass
    out.append(ln)
def faixas(tag, nome, caps):
    ns = sorted(k for k, v in chs.items() if v in caps); res = []
    for k in ns:
        if res and res[-1][3] == k - 1: res[-1][3] = k
        else: res.append([nome, tag, k, k])
    return res
todos = set(chs.values())
cfg["figurino"] = (faixas("EthanWork", "Ethan", todos - {5}) + faixas("NoraMaid", "Nora", todos - {5})
                   + faixas("NoraCasual", "Nora", {5}) + faixas("CamilleGown", "Camille", {6}))
for k, (b, d) in EXTRA.items(): cfg["elenco"][k] = f"[{k}] ({b}, {d.split(', now wearing ')[1]})"
for nome, tag in (("Garden", "MansionGarden"), ("BusStop", "BusShelter"), ("Gala", "GalaGarden")):
    cfg["locais"][nome] = f"[{tag}] {LOCS[tag]}"
cfg.update(arquivo="CAPITULO_02", pacote="ENG FIVE DOLLAR BOYFRIEND CAP 02", projeto="ENG01 FIVE DOLLAR BOYFRIEND - CAP 02")
per = {"base_url": "http://127.0.0.1:7812", "project_id": cfg["project_id"], "out": R + "/referencias", "loc_aspect": "9:16", "chars": [],
 "flash": [{"tag": k, "label": LAB[k][0], "altura": LAB[k][1], "base": b, "desc": d} for k, (b, d) in EXTRA.items()],
 "locs": [{"tag": k, "desc": v} for k, v in LOCS.items()]}
json.dump(cfg, open(R + "/config.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(per, open(R + "/personagens.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# fichas-base do capitulo 1 para os figurinos novos
s1 = json.load(open(B + "/CAPITULO_01/state.json", encoding="utf-8"))
json.dump({k: s1[k] for k in ("Nora", "Camille")}, open(R + "/state.json", "w", encoding="utf-8"), indent=1)
print(cfg["figurino"])
