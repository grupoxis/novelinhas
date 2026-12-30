import json, os
R = "E:/NOVELINHAS REELS/ENG_FIVE_DOLLAR_BOYFRIEND/CAPITULO_01"
PEOPLE = {  # tag: (label, altura, voz, tom, descricao)
 "Nora": ("NORA", "5'6\"", "leda", "young adult female, warm and clear", "26-year-old adult American woman, honey-blonde hair in a loose low ponytail with face-framing strands, hazel eyes, light freckles, mustard-yellow diner uniform dress with short sleeves and a small white collar, white half apron"),
 "Benji": ("BENJI", "4'6\"", "puck", "young boy child", "10-year-old American boy, slim, tousled sandy-brown hair, big hazel eyes, freckles, bright red hoodie, blue jeans, white sneakers"),
 "Ethan": ("ETHAN", "6'1\"", "iapetus", "young adult male, calm warm voice", "32-year-old adult American man, short wavy dark-brown hair, light stubble, grey-blue eyes, worn tan-brown canvas jacket with frayed cuffs, plain white t-shirt, dark jeans, old brown boots"),
 "Tessa": ("TESSA", "5'7\"", "erinome", "sharp cold young female", "29-year-old adult American woman, sleek straight black bob, red lipstick, fitted hot-pink blazer and matching skirt, small designer-style handbag without logos"),
 "Dottie": ("DOTTIE", "5'4\"", "vindemiatrix", "warm older female", "64-year-old American woman, short curly silver hair, round reading glasses on a chain, plum-purple cardigan over a cream blouse, long charcoal skirt"),
 "Gordon": ("GORDON", "5'11\"", "charon", "deep formal older male", "60-year-old American butler, neatly combed white hair, clean-shaven, black three-piece suit, white shirt, black tie"),
 "Camille": ("CAMILLE", "5'8\"", "aoede", "bright playful young female", "28-year-old adult American woman, long auburn waves, green eyes, elegant emerald-green wrap dress, gold hoop earrings"),
}
EXTRA = {  # figurinos: tag: (base, descricao)
 "EthanWork": ("Ethan", "the same man as in the reference image with the same face and hair, now wearing a faded olive-green work shirt with sleeves rolled to the elbows, brown canvas gardening apron, khaki work trousers, brown boots"),
 "NoraMaid": ("Nora", "the same woman as in the reference image with the same face and hair, now wearing a modest sage-green housekeeping dress with short sleeves and a plain white apron, flat shoes"),
}
LOCS = {
 "CafeShop": "cozy American coffee shop in the afternoon: small round wooden tables, exposed brick wall, large front window with soft sunlight, hanging plants, no signs, no lettering",
 "Sidewalk": "city sidewalk just outside a coffee shop front window, brick facade, potted plant, a sleek black sedan parked at the curb with no visible badges or plates, no signs, no lettering",
 "Diner": "small American neighborhood diner: red vinyl booths, checkered floor, long counter with stools, warm pendant lamps, no signs, no menus with text, no lettering",
 "MansionHall": "grand entrance hall of an elegant American mansion: white marble floor, wide curved staircase, tall arched windows, big vase of white flowers, no lettering",
 "MansionFront": "front of a large elegant stone mansion with a green lawn, trimmed hedges, gravel driveway, blue sky, no people, no lettering",
}
NAMES = {"Cafe": "CafeShop", "Street": "Sidewalk", "Diner": "Diner", "Mansion": "MansionHall", "MansionFront": "MansionFront"}
# clipes por capitulo (numeracao 001..N) e clipes em outro local
txt = open(R + "/cenas.txt", encoding="utf-8").read().splitlines()
ch, n, chs, out = 0, 0, {}, []
for ln in txt:
    if ln.startswith("#"): ch = int(ln[1:].split("|")[0])
    elif ln.strip():
        n += 1; chs[n] = ch
        cod, who, back, t, act = ln.split("|")
        if "sidewalk" in act.lower() and "@" not in cod: cod += "@Street"
        if ch == 5 and cod == "AER": cod = "AER@MansionFront"
        ln = "|".join((cod, who, back, t, act))
    out.append(ln)
open(R + "/cenas.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
rng = lambda c: (min(k for k, v in chs.items() if v in c), max(k for k, v in chs.items() if v in c))
fig = [["Ethan", "EthanWork", *rng({5, 6})], ["Nora", "NoraMaid", *rng({5, 6})]]
desc = {k: f"[{k}] ({v[4]})" for k, v in PEOPLE.items()}
desc.update({k: f"[{k}] ({b}, {d.split(', now wearing ')[1]})" for k, (b, d) in EXTRA.items()})
locais = {k: f"[{v}] {LOCS[v]}" for k, v in NAMES.items()}
cfg = {"project_id": 0, "projeto": "ENG01 FIVE DOLLAR BOYFRIEND - CAP 01", "pacote": "ENG FIVE DOLLAR BOYFRIEND", "arquivo": "CAPITULO_01",
 "titulo": "A Poor Boy Offered a Stranger $5 to Be His Sister's Date... Unaware He Was a BILLIONAIRE!",
 "idioma": "American English with a natural American accent",
 "style": "Photorealistic cinematic vertical 9:16 film still, natural skin texture, like a high-end American streaming drama series, warm natural light.",
 "vozes": {k: [v[2], v[3]] for k, v in PEOPLE.items()}, "elenco": desc, "figurino": fig, "locais": locais, "fixi": {}, "ovr": {}, "aspecto": "9:16"}
per = {"base_url": "http://127.0.0.1:7812", "project_id": 0, "out": R + "/referencias", "loc_aspect": "9:16",
 "chars": [{"tag": k, "label": v[0], "altura": v[1], "desc": v[4], **({"inteiro": True} if k == "Benji" else {})} for k, v in PEOPLE.items()],
 "flash": [{"tag": k, "label": k.upper(), "altura": PEOPLE[b][1], "base": b, "desc": d} for k, (b, d) in EXTRA.items()],
 "locs": [{"tag": k, "desc": v} for k, v in LOCS.items()]}
for f, o in (("config.json", cfg), ("personagens.json", per)):
    json.dump(o, open(f"{R}/{f}", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(fig)
