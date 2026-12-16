import json,sys,re,difflib,unicodedata,os
from faster_whisper import WhisperModel
R,lang=sys.argv[1],sys.argv[2]
P=json.load(open(R+"/prompts.json",encoding="utf-8")); S=json.load(open(R+"/videos_state.json",encoding="utf-8"))
nz=lambda t:re.sub(r"[^a-z0-9 ]","",unicodedata.normalize("NFD",t.lower()).encode("ascii","ignore").decode()).split()
m=WhisperModel("small",compute_type="int8",cpu_threads=4); out={}
for p in P:
    k=f"{p['n']:03d}"; v=S.get(k)
    if not v or v["status"]!="ok" : continue
    t=" ".join(x.text.strip() for x in m.transcribe(v["tries"][-1]["file"],language=lang)[0]) if p["text"] or v.get("audio_db") else ""
    r=difflib.SequenceMatcher(None,nz(p["text"] or ""),nz(t)).ratio(); out[k]=[p["text"],t,round(r,2)]
    if (p["text"] and r<.85) or (not p["text"] and t): print(k,round(r,2),"|",p["text"],"|",t,flush=True)
json.dump(out,open(R+"/transcricao_videos.json","w",encoding="utf-8"),ensure_ascii=False,indent=1); print("FIM",len(out))
