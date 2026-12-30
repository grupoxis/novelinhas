import json
R = "E:/NOVELINHAS REELS/ESP_LA_HIJA_DEL_ENEMIGO"
P = {  # tag: (label, altura, voz, tom, descricao)
 "Alma": ("ALMA", "1,66 m", "kore", "strong confident young female", "24-year-old adult Mexican woman, long wavy chestnut-brown hair, lively dark eyes, sun-kissed skin, dusty-pink long riding dress with short puffed sleeves, brown leather belt, brown riding boots"),
 "Damian": ("DAMIÁN", "1,83 m", "iapetus", "warm young adult male", "27-year-old adult Mexican man, short black hair, light stubble, hazel eyes, black cowboy shirt, black jeans, black leather boots, black cowboy hat"),
 "Fermin": ("FERMÍN", "1,76 m", "charon", "deep stern older male", "58-year-old adult Mexican rancher, grey hair, thick grey mustache, weathered face, charcoal-grey charro jacket, white shirt, grey trousers"),
 "Rogelio": ("ROGELIO", "1,78 m", "algieba", "gravelly older male", "59-year-old adult Mexican rancher, white short beard, bald crown with white sides, dark forest-green suede jacket, beige shirt, brown trousers"),
 "Evaristo": ("EVARISTO", "1,72 m", "fenrir", "sly nasal adult male", "40-year-old adult Mexican ranch foreman, thin black mustache, narrow eyes, slicked black hair, mustard-orange shirt, brown leather chaps, worn brown hat"),
 "Chayo": ("CHAYO", "1,58 m", "vindemiatrix", "warm elderly female", "66-year-old Mexican nanny, grey braids, round kind face, royal-blue rebozo shawl, white embroidered blouse, long brown skirt"),
 "Toño": ("TOÑO", "1,74 m", "orus", "friendly young adult male", "26-year-old adult Mexican cowboy, curly short brown hair, clean-shaven, plain white shirt with rolled sleeves, tan vest, blue jeans, straw cowboy hat"),
 "Pili": ("PILI", "1,62 m", "leda", "sweet young adult female", "22-year-old adult Mexican woman, black hair in a single long braid, big brown eyes, lilac long cotton dress, white flower behind one ear"),
}
LOCS = {
 "Corredor": "arched corridor of a Mexican ranch house at Jalisco, terracotta floor, clay pots, iron lanterns, wooden doors, no people",
 "Roble": "giant old oak tree alone on an open golden plain in Jalisco, a simple wooden rail fence running beside it, blue agave fields far away, no people",
 "Cocina": "traditional Mexican ranch kitchen with talavera tiles, clay pots, wood stove, wooden table, no signs, no lettering",
 "Estudio": "rustic study of a Mexican ranch house: heavy wooden desk, oil lamp, leather chair, saddle on a stand, no lettering",
 "Establo": "wooden horse stable with hay, hanging saddles and leather straps, an old trunk, sun beams through the boards, no people",
 "Pista": "wide dirt race track on a ranch field with small colorful plain flags on poles, a giant oak tree far at the end, wooden fence, no people, no lettering",
}
HORSE = {}
cfg = {"project_id": 0, "projeto": "ESP LA HIJA DEL ENEMIGO", "pacote": "ESP LA HIJA DEL ENEMIGO", "arquivo": "LA_HIJA_DEL_ENEMIGO",
 "titulo": "LA HIJA DEL ENEMIGO 💔 | Dos Haciendas en guerra, un Roble y un Amor PROHIBIDO ❤️‍🔥🐎",
 "idioma": "Mexican Spanish with a natural Mexican accent",
 "style": "Photorealistic cinematic vertical 9:16 film still, natural skin texture, like a high-end Mexican ranch romance drama series, warm natural light.",
 "vozes": {k: [v[2], v[3]] for k, v in P.items()}, "elenco": {k: f"[{k}] ({v[4]})" for k, v in P.items()},
 "figurino": [], "locais": {k: f"[{k}] {v}" for k, v in LOCS.items()}, "fixi": {}, "ovr": {}, "aspecto": "9:16"}
per = {"base_url": "http://127.0.0.1:7812", "project_id": 0, "out": R + "/referencias", "loc_aspect": "9:16", "altura_label": "Altura",
 "chars": [{"tag": k, "label": v[0], "altura": v[1], "desc": v[4]} for k, v in P.items()], "flash": [],
 "locs": [{"tag": k, "desc": v} for k, v in LOCS.items()]}
for f, o in (("config.json", cfg), ("personagens.json", per)):
    json.dump(o, open(f"{R}/{f}", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
