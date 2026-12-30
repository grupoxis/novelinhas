import json
R = "E:/NOVELINHAS REELS/ESP_LA_JINETE_DE_NEGRO"
P = {  # tag: (label, altura, voz, tom, descricao)
 "Catalina": ("CATALINA", "1,68 m", "kore", "strong confident young female", "27-year-old adult Mexican woman, long thick black braid over one shoulder, dark intense eyes, strong arched eyebrows, sun-kissed skin, black flat-brimmed hat, black fitted riding shirt, black leather vest, black bandana tied loose around the neck, black riding trousers, black boots"),
 "Gael": ("GAEL", "1,84 m", "orus", "firm warm young adult male", "32-year-old adult Mexican man, short dark hair, trimmed dark beard, honest brown eyes, navy-blue rural captain uniform jacket with brass buttons, tan belt, dark trousers, brown riding boots"),
 "Baltasar": ("BALTASAR", "1,78 m", "charon", "deep cold older male", "62-year-old adult Mexican man, slicked silver hair, thick silver mustache, heavy brows, elegant cream-colored three-piece suit, gold watch chain, dark red necktie"),
 "Rufino": ("RUFINO", "1,75 m", "fenrir", "rough mocking adult male", "42-year-old adult Mexican man, black drooping mustache, stubble, brown leather vest over a grey shirt, red neckerchief, worn brown hat"),
 "Maite": ("MAITE", "1,62 m", "leda", "young adult female, soft and emotional", "22-year-old adult Mexican woman, wavy dark-brown hair half tied with a ribbon, big brown eyes, mustard-yellow long cotton dress with short sleeves, white apron"),
 "Eusebio": ("EUSEBIO", "1,70 m", "algieba", "raspy elderly male", "72-year-old Mexican man, white beard and white hair, deeply lined face, faded olive-green wool poncho over a beige shirt, old straw hat"),
 "Leonor": ("LEONOR", "1,66 m", "vindemiatrix", "elegant mature female", "50-year-old adult Mexican woman, dark hair with grey strands in an elegant low bun, wine-red high-collared long dress, small pearl earrings"),
 "Lazaro": ("LÁZARO", "1,82 m", "enceladus", "relaxed sly adult male", "38-year-old adult Mexican man, shoulder-length dark-brown hair, short goatee, long ochre-yellow duster coat, wide tan hat, coiled rope on his belt"),
}
LOCS = {
 "Sierra": "rocky Mexican mountain range path with cacti, dry grass and huge boulders, wide valley behind, no people",
 "Estudio": "dark wooden study of a rich Mexican hacienda around 1910: heavy desk, oil lamp, leather chair, wooden door, shelves with ledgers, no lettering",
 "Fonda": "small humble Mexican coffee house around 1910: clay pots, wooden tables, wood-fired stove, whitewashed walls, window to a cobbled plaza, no signs, no lettering",
 "Cueva": "inside a wide mountain cave with a small campfire, warm orange light on rough rock walls, a small wooden chest on the ground, no people",
 "Rio": "rocky bank of a wide mountain river with willows and mist, no people",
 "Mina": "old Mexican silver mine entrance sealed with heavy wooden beams and fallen rocks, a simple wooden cross, mountains behind, no lettering",
 "Puente": "old iron railway bridge over a deep Mexican canyon, railway track with a vintage steam train stopped on it, rear wagon with a small open platform and railing, no lettering",
}
HORSE = {}
cfg = {"project_id": 0, "projeto": "ESP LA JINETE DE NEGRO", "pacote": "ESP LA JINETE DE NEGRO", "arquivo": "LA_JINETE_DE_NEGRO",
 "titulo": "LA JINETE DE NEGRO 🐎 | La Ladrona Más Buscada y el Capitán que Debe Entregarla 💔🔥",
 "idioma": "Mexican Spanish with a natural Mexican accent",
 "style": "Photorealistic cinematic vertical 9:16 film still, natural skin texture, like a high-end Mexican period western drama series set around 1910, warm natural light.",
 "vozes": {k: [v[2], v[3]] for k, v in P.items()}, "elenco": {k: f"[{k}] ({v[4]})" for k, v in P.items()},
 "figurino": [], "locais": {k: f"[{k}] {v}" for k, v in LOCS.items()}, "fixi": {}, "ovr": {}, "aspecto": "9:16"}
per = {"base_url": "http://127.0.0.1:7812", "project_id": 0, "out": R + "/referencias", "loc_aspect": "9:16", "altura_label": "Altura",
 "chars": [{"tag": k, "label": v[0], "altura": v[1], "desc": v[4]} for k, v in P.items()], "flash": [],
 "locs": [{"tag": k, "desc": v} for k, v in LOCS.items()]}
for f, o in (("config.json", cfg), ("personagens.json", per)):
    json.dump(o, open(f"{R}/{f}", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
