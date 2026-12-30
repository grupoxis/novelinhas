"""Monta o projeto do CapCut de uma novelinha: todos os clipes em ordem (001..N) numa trilha só, sem cortes nem transições.
Uso: python montar_capcut.py "<pasta do roteiro>" NOME_DO_PROJETO [--parcial] [--aparar]
--aparar: só nas novelinhas NOVAS (corta o silêncio depois da fala). Não usar nos capítulos já prontos.
A pasta do roteiro precisa de videos_state.json e imagens/001.jpg.
Nunca fecha o CapCut: aberto, ele costuma listar o projeto sozinho; se não listar em 3 min, espera o usuário fechar, registra e abre de novo."""
import json, os, sys, copy, uuid, shutil, subprocess, time, glob
AQUI = os.path.dirname(os.path.abspath(__file__)); MOLDE = AQUI + "/molde"
CC = os.path.expandvars(r"%LOCALAPPDATA%\CapCut").replace("\\", "/")
ROOT = CC + "/User Data/Projects/com.lveditor.draft"
TL = "26BFC5C2-17A6-42e3-8F54-47CCB159D78B"; SKIP = {"transitions", "material_animations"}

def U(): return str(uuid.uuid4()).upper()
def ler(p): return json.load(open(p, encoding="utf-8"))
def gravar(p, o): json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False)
def aberto(): return "CapCut.exe" in subprocess.run(["tasklist", "/FI", "IMAGENAME eq CapCut.exe"], capture_output=True, text=True, errors="ignore").stdout
def info(f):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height", "-of", "json", f], capture_output=True, text=True, check=True).stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    return int(round(float(j["format"]["duration"]) * 1e6)), v["width"], v["height"], any(s["codec_type"] == "audio" for s in j["streams"])

R = os.path.abspath(sys.argv[1]).replace("\\", "/"); NAME = sys.argv[2]; PARCIAL = "--parcial" in sys.argv
base, i = NAME, 2
while os.path.exists(f"{ROOT}/{NAME}"): NAME = f"{base}_v{i}"; i += 1   # nunca sobrescreve uma edição existente
DST = f"{ROOT}/{NAME}"

# 1. clipes finais em ordem: montagem/NNN.mp4 (hardlink, não ocupa espaço em dobro)
st = ler(R + "/videos_state.json"); faltam = [k for k, v in sorted(st.items()) if v["status"] != "ok"]
total = len(glob.glob(R + "/imagens/[0-9][0-9][0-9].jpg"))
if (faltam or len(st) != total) and not PARCIAL: sys.exit(f"Incompleto: {len(st)} vídeos de {total}; não prontos: {faltam}. Termine antes ou use --parcial.")
MON = R + "/montagem_" + NAME; os.makedirs(MON, exist_ok=True); files = []   # uma pasta por projeto: o CapCut aberto segura os arquivos da anterior
APARAR = "--aparar" in sys.argv   # SÓ para novelinhas novas: corta cada clipe logo depois da última palavra falada
if APARAR:
    sys.path.insert(0, AQUI); from aparar_fala import aparar
    _i = ler(R + "/config.json").get("idioma", "").lower(); IDI = "es" if "spanish" in _i else "el" if "greek" in _i else "hr" if "croatian" in _i else "en" if "english" in _i else "ro" if "romanian" in _i else None
for k in sorted(st):
    if k in faltam: continue
    src, out = st[k]["tries"][-1]["file"], f"{MON}/{k}.mp4"
    if os.path.exists(out): os.remove(out)
    if APARAR and st[k].get("audio_db"): a0, a1 = aparar(src, out, IDI); print(f"  {k}: {a0:.1f}s -> {a1:.1f}s", flush=True)
    else:
        try: os.link(src, out)
        except OSError: shutil.copyfile(src, out)
    files.append(out)

# 2. rascunho a partir do molde
c = ler(f"{MOLDE}/Timelines/{TL}/draft_content.json")
seg0 = c["tracks"][0]["segments"][0]; vt = c["materials"]["videos"][0]
ex = {key: m for key, l in c["materials"].items() if isinstance(l, list) and key not in SKIP for m in l if m.get("id") in seg0["extra_material_refs"]}
for key, l in c["materials"].items():
    if isinstance(l, list): c["materials"][key] = []
segs, T = [], 0
for f in files:
    d, w, h, au = info(f)
    vm = copy.deepcopy(vt); vm.update(id=U(), path=f, material_name=os.path.basename(f), duration=d, width=w, height=h, has_audio=au); c["materials"]["videos"].append(vm)
    s = copy.deepcopy(seg0); s.update(id=U(), material_id=vm["id"], source_timerange={"start": 0, "duration": d}, target_timerange={"start": T, "duration": d}, extra_material_refs=[])
    for key, m in ex.items():
        cl = copy.deepcopy(m); cl["id"] = U(); c["materials"][key].append(cl); s["extra_material_refs"].append(cl["id"])
    segs.append(s); T += d
c["tracks"] = [dict(c["tracks"][0], id=U(), segments=segs)]; c["duration"] = T; c["name"] = NAME
if h > w: c["canvas_config"].update(ratio="9:16", width=1080, height=1920)  # clipes verticais (Reels): tela vertical
shutil.copytree(MOLDE, DST)
for b in (DST, f"{DST}/Timelines/{TL}"):
    for a in ("draft_content.json", "draft_content.json.bak", "template-2.tmp"): gravar(f"{b}/{a}", c)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", R + "/imagens/001.jpg", "-vf", "scale=640:360" if w >= h else "scale=360:640", b + "/draft_cover.jpg"], check=True)

# 3. metadados
now = int(time.time() * 1e6); did = U(); tam = sum(os.path.getsize(f) for f in files)
m = ler(DST + "/draft_meta_info.json")
m.update(draft_id=did, draft_name=NAME, draft_fold_path=DST, draft_root_path=ROOT, tm_duration=T, tm_draft_create=now, tm_draft_modified=now, tm_draft_removed=0, draft_timeline_materials_size_=tam)
for blk in m.get("draft_materials", []): blk["value"] = []
gravar(DST + "/draft_meta_info.json", m)
vs = ler(DST + "/draft_virtual_store.json")
for blk in vs.get("draft_virtual_store", []):
    if blk.get("type") == 1: blk["value"] = []
gravar(DST + "/draft_virtual_store.json", vs)
print(f"projeto {NAME}: {len(segs)} clipes, {int(T/6e7)}:{int(T/1e6)%60:02d}", flush=True)

# 4. índice do CapCut (só com ele fechado, senão ele apaga a entrada ao sair) e abertura
def no_indice(): return any(x.get("draft_name") == NAME for x in ler(ROOT + "/root_meta_info.json")["all_draft_store"])
if aberto():   # em 15/12/2026 o CapCut 9.5 aberto achou a pasta nova e a pôs na lista sozinho
    for _ in range(60):
        time.sleep(3)
        try:
            if no_indice(): print("o CapCut já listou o projeto, sem precisar fechar", flush=True); sys.exit(0)
        except (ValueError, OSError): pass
    print("CapCut aberto e projeto ainda fora da lista: esperando o usuário fechar", flush=True)
    while aberto():
        time.sleep(3)
        try:
            if no_indice(): print("o CapCut já listou o projeto", flush=True); sys.exit(0)
        except (ValueError, OSError): pass
    time.sleep(3)
rm = ROOT + "/root_meta_info.json"; shutil.copyfile(rm, f"{rm}.antes-{NAME}.bak"); idx = ler(rm)
e = dict(ler(AQUI + "/molde_indice.json"), draft_cover=DST + "\\draft_cover.jpg", draft_fold_path=DST, draft_id=did, draft_json_file=DST + "\\draft_content.json", draft_name=NAME,
         draft_root_path=ROOT.replace("/", "\\"), draft_timeline_materials_size=tam, tm_draft_create=now, tm_draft_modified=now, tm_draft_removed=0, tm_duration=T)
idx["all_draft_store"] = [e] + [x for x in idx["all_draft_store"] if x.get("draft_name") != NAME]; gravar(rm, idx)
exe = sorted(glob.glob(CC + "/[0-9]*/CapCut.exe"), key=os.path.getmtime)
if exe: subprocess.Popen([exe[-1]], cwd=os.path.dirname(exe[-1]), creationflags=0x8 | 0x200, close_fds=True)
print("registrado" + (" e CapCut aberto" if exe else "; CapCut.exe não encontrado, abrir à mão"), flush=True)
