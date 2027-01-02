"""Junta VARIOS rascunhos prontos do CapCut em UM projeto novo, cada rascunho em uma faixa (todas comecando em 0:00).
Uso: python juntar_capcut.py NOME_DO_LOTE PROJETO1 PROJETO2 ... (nomes dos rascunhos do CapCut)
- Nao altera os rascunhos de origem (o usuario pode estar editando); cria um projeto novo (_v2, _v3... se o nome existir).
- Os clipes continuam sendo os arquivos originais (montagem_*/NNN.mp4): nao apagar nem mover.
- Nunca fecha o CapCut: aberto, espera ele listar sozinho; se nao listar em 3 min, espera o usuario fechar.
Faixa 1 = primeiro projeto da lista (fica embaixo); as seguintes vao por cima.
Copia velocidade, transicoes e clipe composto como o usuario deixou."""
import json, os, sys, copy, uuid, shutil, subprocess, time, glob
AQUI = os.path.dirname(os.path.abspath(__file__)); MOLDE = AQUI + "/molde"
CC = os.path.expandvars(r"%LOCALAPPDATA%\CapCut").replace("\\", "/")
ROOT = CC + "/User Data/Projects/com.lveditor.draft"
TL = "26BFC5C2-17A6-42e3-8F54-47CCB159D78B"; SKIP = {"transitions", "material_animations"}

def U(): return str(uuid.uuid4()).upper()
def ler(p): return json.load(open(p, encoding="utf-8"))
def gravar(p, o): json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False)
def aberto(): return "CapCut.exe" in subprocess.run(["tasklist", "/FI", "IMAGENAME eq CapCut.exe"], capture_output=True, text=True, errors="ignore").stdout

NAME0 = sys.argv[1]; FONTES = sys.argv[2:]
if not FONTES: sys.exit("Uso: juntar_capcut.py NOME_DO_LOTE PROJETO1 PROJETO2 ...")
NAME, i = NAME0, 2
while os.path.exists(f"{ROOT}/{NAME}"): NAME = f"{NAME0}_v{i}"; i += 1
DST = f"{ROOT}/{NAME}"

c = ler(f"{MOLDE}/Timelines/{TL}/draft_content.json")
seg0 = c["tracks"][0]["segments"][0]; trk0 = c["tracks"][0]
ex = {key: m for key, l in c["materials"].items() if isinstance(l, list) and key not in SKIP for m in l if m.get("id") in seg0["extra_material_refs"]}
for key, l in c["materials"].items():
    if isinstance(l, list): c["materials"][key] = []

tracks, total, tam, W, H = [], 0, 0, 0, 0
for n in FONTES:
    d = ler(f"{ROOT}/{n}/draft_content.json")   # copia as faixas e os materiais como estao (preserva velocidade, transicoes e clipe composto do usuario)
    for key, l in d["materials"].items():
        if isinstance(l, list) and l: c["materials"].setdefault(key, []).extend(copy.deepcopy(l))
    for m in d["materials"]["videos"]:
        p = m.get("path", "")
        if p and os.path.exists(p): tam += os.path.getsize(p); W, H = m.get("width", W), m.get("height", H)
        elif p: sys.exit(f"{n}: arquivo sumiu: {p}")
    vt = [t for t in d["tracks"] if t["type"] == "video"]
    fim = 0
    for t in vt:
        tr = copy.deepcopy(t); tr["id"] = U(); tracks.append(tr)
        for sg in t["segments"]: fim = max(fim, sg["target_timerange"]["start"] + sg["target_timerange"]["duration"])
    total = max(total, fim)
    print(f"  {n}: {len(vt)} faixa(s), {fim/1e6:.0f}s", flush=True)
c["tracks"] = tracks; c["duration"] = total; c["name"] = NAME
if not (H and W) or H > W: c["canvas_config"].update(ratio="9:16", width=1080, height=1920)
shutil.copytree(MOLDE, DST)
capa = f"{ROOT}/{FONTES[0]}/draft_cover.jpg"
for b in (DST, f"{DST}/Timelines/{TL}"):
    for a in ("draft_content.json", "draft_content.json.bak", "template-2.tmp"): gravar(f"{b}/{a}", c)
    if os.path.exists(capa): shutil.copyfile(capa, b + "/draft_cover.jpg")

now = int(time.time() * 1e6); did = U()
m = ler(DST + "/draft_meta_info.json")
m.update(draft_id=did, draft_name=NAME, draft_fold_path=DST, draft_root_path=ROOT, tm_duration=total, tm_draft_create=now, tm_draft_modified=now, tm_draft_removed=0, draft_timeline_materials_size_=tam)
for blk in m.get("draft_materials", []): blk["value"] = []
gravar(DST + "/draft_meta_info.json", m)
vs = ler(DST + "/draft_virtual_store.json")
for blk in vs.get("draft_virtual_store", []):
    if blk.get("type") == 1: blk["value"] = []
gravar(DST + "/draft_virtual_store.json", vs)
print(f"projeto {NAME}: {len(tracks)} faixas, {int(total/6e7)}:{int(total/1e6)%60:02d} (a mais longa)", flush=True)

def no_indice(): return any(x.get("draft_name") == NAME for x in ler(ROOT + "/root_meta_info.json")["all_draft_store"])
if aberto():
    for _ in range(60):
        time.sleep(3)
        try:
            if no_indice(): print("o CapCut ja listou o projeto, sem precisar fechar", flush=True); sys.exit(0)
        except (ValueError, OSError): pass
    print("CapCut aberto e projeto ainda fora da lista: esperando o usuario fechar", flush=True)
    while aberto():
        time.sleep(3)
        try:
            if no_indice(): print("o CapCut ja listou o projeto", flush=True); sys.exit(0)
        except (ValueError, OSError): pass
    time.sleep(3)
rm = ROOT + "/root_meta_info.json"; shutil.copyfile(rm, f"{rm}.antes-{NAME}.bak"); idx = ler(rm)
e = dict(ler(AQUI + "/molde_indice.json"), draft_cover=DST + "\\draft_cover.jpg", draft_fold_path=DST, draft_id=did, draft_json_file=DST + "\\draft_content.json", draft_name=NAME,
         draft_root_path=ROOT.replace("/", "\\"), draft_timeline_materials_size=tam, tm_draft_create=now, tm_draft_modified=now, tm_draft_removed=0, tm_duration=total)
idx["all_draft_store"] = [e] + [x for x in idx["all_draft_store"] if x.get("draft_name") != NAME]; gravar(rm, idx)
exe = sorted(glob.glob(CC + "/[0-9]*/CapCut.exe"), key=os.path.getmtime)
if exe: subprocess.Popen([exe[-1]], cwd=os.path.dirname(exe[-1]), creationflags=0x8 | 0x200, close_fds=True)
print("registrado" + (" e CapCut aberto" if exe else "; CapCut.exe nao encontrado, abrir a mao"), flush=True)
