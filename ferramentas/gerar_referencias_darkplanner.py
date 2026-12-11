import json, sys, time, os, requests

BASE = "http://127.0.0.1:7812"
H = {"X-API-Key": os.environ["DARKPLANNER_API_KEY"]}
PID = 1
DIR = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(DIR, "state.json")
OUT = r"C:\Users\italo\Documents\pesquisa-natal-novelas-youtube\roteiros\ROTEIRO_01_DECUPAGEM_LOW_PRIORITY\referencias"

SHEET = (
    "Professional photorealistic character reference sheet, 16:9, plain neutral grey seamless studio backdrop, "
    "soft even studio lighting, sharp focus, realistic skin texture. Three panels side by side of the SAME person: "
    "LEFT panel: full body FRONT view standing straight, arms relaxed at the sides, framed from the neck down so the "
    "head is cut off by the top of the frame (no head visible), showing the complete outfit down to the shoes. "
    "MIDDLE panel: full body BACK view standing straight, back of the head visible, down to the shoes. "
    "RIGHT panel (larger, about 40% of the width): close-up portrait of the face, front view, neutral expression, "
    "from the top of the head to the upper chest. "
    'Top-left corner: white bold sans-serif text "{label}". Top-right corner: small white text "Altura: {h}". '
    "No other text. Character: {desc}"
)

# tag, rótulo, altura, descrição
CHARS = [
    ("Aurora", "AURORA", "1,58 m", "72-year-old Brazilian woman, silver hair in a low bun, ivory long-sleeve lace blouse, reading glasses hanging on a thin gold chain around the neck, dark grey midi skirt, low black closed shoes, kind but firm face, slightly wrinkled hands."),
    ("Renato", "RENATO", "1,85 m", "52-year-old Brazilian man, tall, short grey hair, clean-shaven, navy blue polo shirt, large silver wristwatch on the left wrist, khaki chino trousers, brown leather belt, brown leather loafers, tense expression."),
    ("Claudia", "CLÁUDIA", "1,68 m", "49-year-old Brazilian woman, straight brown shoulder-length hair, elegant bottle-green knee-length dress, pearl earrings, nude low heels, cold elegant expression."),
    ("Bia", "BIA", "1,63 m", "23-year-old Brazilian woman, curly dark hair tied up, red knit sweater, dark blue jeans, white sneakers, bright intelligent eyes."),
    ("Marta", "MARTA", "1,62 m", "47-year-old Brazilian woman, wavy brown shoulder-length hair, discreet cream midi dress with small navy blue flowers, flat beige shoes, tired eyes."),
    ("Jair", "JAIR", "1,72 m", "50-year-old Brazilian man, mechanic, short dark hair greying at the sides, clean-shaven, beige long-sleeve dress shirt buttoned, dark grey trousers, black work shoes, dark grease stains under the fingernails, calm face."),
    ("Davi", "DAVI", "1,78 m", "43-year-old Brazilian man, short dark hair, short beard, tanned skin, dark denim jacket over a white shirt, black jeans, brown leather boots."),
    ("Osvaldo", "OSVALDO", "1,70 m", "70-year-old Brazilian man, thin, white hair combed back, clean-shaven, neatly ironed blue and brown plaid long-sleeve shirt tucked in, grey trousers, old polished black shoes, gentle humble face."),
    ("Helena", "HELENA", "1,65 m", "36-year-old Brazilian woman, nursing technician, dark hair tied back in a low ponytail, white blouse, grey knit cardigan, black trousers, black flat shoes, serene firm face."),
    ("Helio", "HÉLIO", "1,72 m", "76-year-old Brazilian man, pale and thin, sparse white hair, light blue striped pajamas, brown slippers, tired gentle eyes."),
    ("Antenor", "DR. ANTENOR", "1,74 m", "65-year-old Brazilian lawyer, bald with a short grey beard, round glasses, dark grey suit, white shirt, dark tie, black dress shoes."),
]

# flashback: tag, rótulo, altura, base (tag de referência), descrição
FLASH = [
    ("Helio1998", "HÉLIO (1998)", "1,72 m", "Helio", "the same man as in the reference image but 28 years younger: 48-year-old Brazilian man, dark hair with grey temples, healthy, white shirt with rolled-up sleeves, brown trousers, brown work boots."),
    ("Helio2011", "HÉLIO (2011)", "1,72 m", "Helio", "the same man as in the reference image but 15 years younger: 61-year-old Brazilian man, grey hair, healthy, white short-sleeve dress shirt, grey trousers, black shoes."),
    ("Osvaldo1998", "OSVALDO (1998)", "1,70 m", "Osvaldo", "the same man as in the reference image but 28 years younger: 42-year-old Brazilian man, thin, dark hair combed back, khaki work shirt covered in sawdust, jeans, work boots."),
    ("Osvaldo2011", "OSVALDO (2011)", "1,70 m", "Osvaldo", "the same man as in the reference image but 15 years younger: 55-year-old Brazilian man, thin, greying messy hair, unshaven, wrinkled plaid shirt untucked, worn trousers, old shoes, tired bloodshot eyes."),
    ("Renato2011", "RENATO (2011)", "1,85 m", "Renato", "the same man as in the reference image but 15 years younger: 37-year-old Brazilian man, tall, short dark hair, navy blue polo shirt, large silver wristwatch, khaki chinos, brown loafers."),
    ("Davi2011", "DAVI (2011)", "1,78 m", "Davi", "the same man as in the reference image but 15 years younger: 28-year-old Brazilian man, clean-shaven, short dark hair, grey t-shirt, blue jeans, sneakers."),
    ("Marta2011", "MARTA (2011)", "1,62 m", "Marta", "the same woman as in the reference image but 15 years younger: 32-year-old Brazilian woman, wavy brown hair down, white nightgown with a beige cardigan over it, slippers."),
    ("Aurora2011", "AURORA (2011)", "1,58 m", "Aurora", "the same woman as in the reference image but 15 years younger: 57-year-old Brazilian woman, dark grey hair in a low bun, ivory blouse, dark grey midi skirt, black closed shoes."),
]

LOC = (
    "Photorealistic cinematic establishing shot, 16:9, wide angle, eye level, no people, empty scene, "
    "natural realistic lighting, high detail, no text. Location: {desc}"
)
LOCS = [
    ("Sala", "a simple Brazilian country house dining room at night, a dark wooden table set for nine with white plates, a small Christmas tree in the corner with warm yellow string lights, a dark wooden sideboard, an old wooden wall clock on the wall, warm low light, small-town Minas Gerais."),
    ("Cozinha", "a simple Brazilian country house kitchen at dusk, wooden counter, old patterned tiles, a small wooden stool, a gas stove, warm light through a window."),
    ("Fachada", "a simple white Brazilian country house with a front porch, yellow Christmas string lights on the porch, golden late-afternoon light, pine trees, a small mountain town of Minas Gerais."),
    ("Varanda", "the front porch of a simple Brazilian country house at night, wooden railing, yellow Christmas string lights, dark backyard behind."),
    ("Edicula", "a small simple back-house room in Brazil, a single bed, a small mirror on the wall, a wooden wardrobe, late-afternoon light through a small window."),
    ("Quintal", "the backyard of a Brazilian country house at dusk, a grass path between a small back-house and the main house, a clothesline, fruit trees."),
    ("Madeireira1998", "a small old sawmill office at night in 1998 in Brazil, a wooden desk covered with piles of invoices, a single desk lamp, wood planks stacked outside the window, warm dim light, slightly faded film look."),
    ("Rua2011", "an empty small-town Brazilian street at night in 2011, in front of a closed sawmill with a small side door, a single weak streetlight, slightly faded film look."),
    ("CozinhaMarta2011", "a small simple Brazilian kitchen at night in 2011, a small table with two chairs, a single ceiling light, slightly faded film look."),
    ("Madeireira2011", "an old sawmill office in the morning in 2011 in Brazil, wooden desk, filing cabinets, daylight through a dusty window, slightly faded film look."),
    ("EscritorioBH", "a modern small law office in Belo Horizonte in the late afternoon, a desk with a computer monitor and a printer, law books on shelves, golden window light."),
    ("QuartoBia", "a small young woman's bedroom at night in Brazil, a single bed, a nightstand with a thick law book, dim light from the window."),
    ("QuartoCasal", "a comfortable modern master bedroom at night in Brazil, a double bed, a single bedside lamp, dark window."),
    ("HomeOffice", "a small home office at dawn in Brazil, a desk with a laptop, blue early-morning light through a window."),
    ("Oficina", "a small Brazilian car repair workshop in the daytime, disassembled cars, tools on a wooden workbench with drawers, a wall calendar, daylight through an open garage door."),
    ("QuartoHelio", "a simple bedroom in a Brazilian country house, a bed with white sheets, a bedside table with medicine bottles, an armchair in the corner, soft daylight through a window."),
    ("EscritorioAntenor", "a traditional lawyer's office in the daytime in Brazil, a dark wooden desk full of folders, two chairs facing the desk, bookshelves with law books, daylight through blinds."),
    ("MadeireiraFachada", "the front of an old small-town Brazilian sawmill at dawn, light mist, a hand-painted wooden sign above the entrance that reads NOGUEIRA, stacked lumber."),
    ("CidadeNoite", "a small mountain town of Minas Gerais at midnight, a small white church with lit windows, Christmas lights on houses, hills in the dark."),
    ("Corredor", "a dim hallway of a simple Brazilian country house at night, wooden floor, a wooden front door at the end, warm light coming from a dining room on the side."),
]


def load():
    return json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}


def save(s):
    json.dump(s, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def submit(params):
    r = requests.post(f"{BASE}/api/projects/{PID}/jobs", headers=H,
                      json={"type": "image", "params": params}, timeout=30)
    r.raise_for_status()
    return r.json()["job_id"]


def phase1():
    s = load()
    for tag, label, h, desc in CHARS:
        if tag in s: continue
        jid = submit({"prompt": SHEET.format(label=label, h=h, desc=desc), "model": "nano_banana_3", "aspect_ratio": "16:9"})
        s[tag] = {"job": jid, "kind": "char"}; save(s); print("char", tag, jid)
    for tag, desc in LOCS:
        if tag in s: continue
        jid = submit({"prompt": LOC.format(desc=desc), "model": "nano_banana_3", "aspect_ratio": "16:9"})
        s[tag] = {"job": jid, "kind": "loc"}; save(s); print("loc", tag, jid)


def phase2():
    s = load()
    for tag, label, h, base, desc in FLASH:
        if tag in s: continue
        mid = s[base].get("media_id")
        if not mid:
            print("sem media_id para", base); continue
        jid = submit({"prompt": SHEET.format(label=label, h=h, desc=desc), "model": "nano_banana_3",
                      "aspect_ratio": "16:9", "reference_image_ids": [mid]})
        s[tag] = {"job": jid, "kind": "char", "ref": base}; save(s); print("flash", tag, jid)


def poll():
    os.makedirs(OUT, exist_ok=True)
    while True:
        s = load()
        pend = {t for t, v in s.items() if v.get("status") not in ("done", "failed")}
        if not pend: break
        time.sleep(5)
        jobs = {j["id"]: j for j in requests.get(f"{BASE}/api/projects/{PID}/jobs", headers=H, timeout=30).json()}
        for t in list(pend):
            j = jobs.get(s[t]["job"])
            if not j: continue
            if j["status"] == "done":
                r = requests.get(f"{BASE}/api/jobs/{j['id']}/file", headers=H, timeout=60)
                if r.status_code != 200 or not r.headers.get("content-type", "").startswith("image"):
                    continue  # arquivo ainda não pronto
                open(os.path.join(OUT, f"{t}.jpg"), "wb").write(r.content)
                s[t].update(status="done", media_id=j.get("media_id"))
                print("ok", t)
            elif j["status"] == "failed":
                s[t].update(status="failed", error=j.get("error")); print("FALHOU", t, j.get("error"))
            elif j.get("waiting_reason"):
                s[t]["waiting"] = j["waiting_reason"]
        save(s)
        print("pendentes:", len([1 for v in s.values() if v.get("status") not in ("done", "failed")]), flush=True)


if __name__ == "__main__":
    {"p1": phase1, "p2": phase2, "poll": poll}[sys.argv[1]]()
