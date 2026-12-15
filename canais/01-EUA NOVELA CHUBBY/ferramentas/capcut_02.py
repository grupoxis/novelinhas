"""Monta o rascunho do CapCut do roteiro 02: 176 clipes em ordem numa trilha só, sem transições.
Molde: o rascunho CHUBBY01_SIT_WITH_ME (salvo pelo CapCut 9.5), que está na lixeira do CapCut.
Uso: python capcut_02.py   (depois fechar e reabrir o CapCut)"""
import json, os, copy, uuid, shutil, subprocess, time
CH = r"C:/Users/italo/Downloads/DarkPlanner/creator/01-EUA NOVELA CHUBBY"
R = CH + "/roteiros/ROTEIRO_02_RIDE_WITH_ME"
ROOT = r"C:/Users/italo/AppData/Local/CapCut/User Data/Projects/com.lveditor.draft"
MOLDE = ROOT + "/.recycle_bin/CHUBBY01_SIT_WITH_ME"
TL = "26BFC5C2-17A6-42e3-8F54-47CCB159D78B"
NAME = "CHUBBY02_RIDE_WITH_ME"
DST = f"{ROOT}/{NAME}"
MON = R + "/montagem"
SKIP = {"transitions", "material_animations"}

def U(): return str(uuid.uuid4()).upper()
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())

# 1. clipes finais em ordem (montagem/NNN.mp4)
os.makedirs(MON, exist_ok=True)
st = json.load(open(R + "/videos_state.json", encoding="utf-8"))
files = []
for n in range(1, 177):
    k = f"{n:03d}"; v = st[k]; assert v["status"] == "ok", k
    out = f"{MON}/{k}.mp4"; shutil.copyfile(v["tries"][-1]["file"], out); files.append(out)

# 2. pasta do rascunho a partir do molde
assert not os.path.exists(DST), "já existe " + DST
shutil.copytree(MOLDE, DST)
c = json.load(open(f"{MOLDE}/Timelines/{TL}/draft_content.json", encoding="utf-8"))
seg0 = c["tracks"][0]["segments"][0]; vt = c["materials"]["videos"][0]
ex = {}
for key, l in c["materials"].items():
    if isinstance(l, list):
        for m in l:
            if m.get("id") in seg0["extra_material_refs"] and key not in SKIP: ex[key] = m
for key, l in c["materials"].items():
    if isinstance(l, list): c["materials"][key] = []
segs = []; T = 0
for f in files:
    d = int(round(dur(f) * 1e6)); name = os.path.basename(f)
    vm = copy.deepcopy(vt); vm.update(id=U(), path=f, material_name=name, duration=d, width=1280, height=720, has_audio=True)
    c["materials"]["videos"].append(vm)
    s = copy.deepcopy(seg0); s.update(id=U(), material_id=vm["id"], source_timerange={"start": 0, "duration": d}, target_timerange={"start": T, "duration": d})
    refs = []
    for key, m in ex.items():
        cl = copy.deepcopy(m); cl["id"] = U(); c["materials"][key].append(cl); refs.append(cl["id"])
    s["extra_material_refs"] = refs
    segs.append(s); T += d
c["tracks"] = [dict(c["tracks"][0], id=U(), segments=segs)]
c["duration"] = T; c["name"] = NAME
txt = json.dumps(c, ensure_ascii=False)
for p in (f"{DST}/Timelines/{TL}/draft_content.json", f"{DST}/Timelines/{TL}/draft_content.json.bak", f"{DST}/Timelines/{TL}/template-2.tmp",
          f"{DST}/draft_content.json", f"{DST}/draft_content.json.bak", f"{DST}/template-2.tmp"):
    open(p, "w", encoding="utf-8").write(txt)

# 3. capa, metadados e lista de mídia
for p in (f"{DST}/draft_cover.jpg", f"{DST}/Timelines/{TL}/draft_cover.jpg"):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", R + "/imagens/001.jpg", "-vf", "scale=640:360", p], check=True)
now = int(time.time() * 1e6); did = U()
m = json.load(open(f"{DST}/draft_meta_info.json", encoding="utf-8"))
m.update(draft_id=did, draft_name=NAME, draft_fold_path=DST, draft_root_path=ROOT, tm_duration=T, tm_draft_create=now, tm_draft_modified=now, tm_draft_removed=0,
         draft_timeline_materials_size_=sum(os.path.getsize(f) for f in files))
for blk in m.get("draft_materials", []): blk["value"] = []
json.dump(m, open(f"{DST}/draft_meta_info.json", "w", encoding="utf-8"), ensure_ascii=False)
vs = json.load(open(f"{DST}/draft_virtual_store.json", encoding="utf-8"))
for blk in vs.get("draft_virtual_store", []):
    if blk.get("type") == 1: blk["value"] = []
json.dump(vs, open(f"{DST}/draft_virtual_store.json", "w", encoding="utf-8"), ensure_ascii=False)

# 4. registrar no índice do CapCut (com backup)
rm = f"{ROOT}/root_meta_info.json"
shutil.copyfile(rm, rm + ".antes-chubby02.bak")
idx = json.load(open(rm, encoding="utf-8"))
modelo = json.load(open(rm + ".antes-chubby01.bak", encoding="utf-8"))["all_draft_store"][0]
e = dict(modelo, draft_cover=f"{DST}\\draft_cover.jpg", draft_fold_path=DST, draft_id=did, draft_json_file=f"{DST}\\draft_content.json", draft_name=NAME,
         draft_root_path=ROOT.replace("/", "\\"), draft_timeline_materials_size=m["draft_timeline_materials_size_"], tm_draft_create=now, tm_draft_modified=now, tm_draft_removed=0, tm_duration=T)
idx["all_draft_store"] = [x for x in idx["all_draft_store"] if x.get("draft_name") != NAME] + [e]
json.dump(idx, open(rm, "w", encoding="utf-8"), ensure_ascii=False)
print(len(segs), "clipes,", round(T / 1e6, 1), "s =", f"{int(T/6e7)}:{int(T/1e6)%60:02d}")
