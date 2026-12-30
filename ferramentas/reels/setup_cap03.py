import json
B = "E:/NOVELINHAS REELS/ENG_FIVE_DOLLAR_BOYFRIEND"; R = B + "/CAPITULO_03"
cfg = json.load(open(B + "/CAPITULO_02/config.json", encoding="utf-8"))
PAJ = ("the same 10-year-old boy as in the reference image with the same face, freckles and sandy-brown hair, now wearing "
       "cozy light-blue cotton pajamas with long sleeves and long pants, grey socks")
LOCS = {
 "Apartment": "small modest but tidy apartment living room at night: a worn fabric sofa with a knitted blanket, a small wooden table with two chairs and one lit table lamp, a tiny kitchen corner behind, one window, no people, no lettering",
 "ApartmentFront": "modest old four-story brick apartment building on a quiet street at night, one warm lit window, a small entrance stoop, a streetlamp, no people, no signs, no lettering",
}
# trechos pelo local do cabeçalho: (local do capítulo) -> figurinos
loc = None; n = 0; lugar = {}
for ln in open(R + "/cenas.txt", encoding="utf-8").read().splitlines():
    if ln.startswith("#"): loc = ln.split("|")[2].strip()
    elif ln.strip(): n += 1; lugar[n] = loc
def faixas(tag, nome, locs):
    res = []
    for k in sorted(k for k, v in lugar.items() if v in locs):
        if res and res[-1][3] == k - 1: res[-1][3] = k
        else: res.append([nome, tag, k, k])
    return res
cfg["figurino"] = (faixas("NoraMaid", "Nora", {"Gala", "Mansion"}) + faixas("NoraCasual", "Nora", {"BusStop", "Apartment"})
                   + faixas("EthanWork", "Ethan", {"Gala", "Mansion"}) + faixas("BenjiPajamas", "Benji", {"Apartment"}))
cfg["elenco"]["BenjiPajamas"] = "[BenjiPajamas] (Benji, cozy light-blue cotton pajamas)"
for nome, tag in (("Apartment", "Apartment"), ("ApartmentFront", "ApartmentFront")): cfg["locais"][nome] = f"[{tag}] {LOCS[tag]}"
cfg["fixi"] = {}; cfg["ovr"] = {}
cfg.update(arquivo="CAPITULO_03", pacote="ENG FIVE DOLLAR BOYFRIEND CAP 03", projeto="ENG01 FIVE DOLLAR BOYFRIEND - CAP 03")
per = {"base_url": "http://127.0.0.1:7812", "project_id": cfg["project_id"], "out": R + "/referencias", "loc_aspect": "9:16", "chars": [],
 "flash": [{"tag": "BenjiPajamas", "label": "BENJIPAJAMAS", "altura": "4'6\"", "base": "Benji", "desc": PAJ, "inteiro": True}],
 "locs": [{"tag": k, "desc": v} for k, v in LOCS.items()]}
json.dump(cfg, open(R + "/config.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(per, open(R + "/personagens.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
s1 = json.load(open(B + "/CAPITULO_01/state.json", encoding="utf-8"))
json.dump({"Benji": s1["Benji"]}, open(R + "/state.json", "w", encoding="utf-8"), indent=1)
print(n, cfg["figurino"], list(cfg["locais"]))
