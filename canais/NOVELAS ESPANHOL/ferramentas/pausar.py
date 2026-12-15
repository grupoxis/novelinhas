"""Pausa: tira da fila do Dark Planner só os vídeos pendentes destes roteiros; o vid_auto reenvia depois.
Uso: python pausar.py <project_id> <pasta do roteiro> [<project_id> <pasta> ...]"""
import sys, os, collections
import gerar_es01 as g
a = sys.argv[1:]
for pid, R in zip(a[::2], a[1::2]):
    f = os.path.join(R, "videos_state.json"); s = g.load(f); n = 0
    st = {j["id"]: j["status"] for j in g.api("GET", f"/api/projects/{pid}/jobs", timeout=60).json()}
    for k in sorted(s, reverse=True):  # do fim para o começo, para o app não puxar o próximo
        v = s[k]
        if v["status"] != "pending" or st.get(v["tries"][-1]["job"]) != "pending": continue
        if g.api("DELETE", f"/api/jobs/{v['tries'][-1]['job']}", timeout=30).status_code >= 400: continue
        v["tries"].pop(); n += 1
        if v["tries"]: v["status"] = "failed"
        else: del s[k]
    g.save(f, s); print(pid, "tirados da fila", n, collections.Counter(v["status"] for v in s.values()))
    print("  na fila do app:", collections.Counter(j["status"] for j in g.api("GET", f"/api/projects/{pid}/jobs", timeout=60).json() if j["type"].startswith("video")))
