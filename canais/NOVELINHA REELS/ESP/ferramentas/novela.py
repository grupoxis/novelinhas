"""Gerador genérico de novelinha. Lê cenas.txt + config.json na pasta do roteiro.
Uso: python ferramentas/novela.py <pasta do roteiro> projeto | txt | prompts [N..] | pacote | img_submit [N..] | img_poll | vid_auto [N..]
cenas.txt: CÓDIGO[@Local]|quem fala ou aparece|quem ouve|fala|encenação em inglês; capítulo = "# n | título | Local | hora e luz".
config.json: vozes, elenco, figurino [[nome, tag, do clipe, ao clipe]], locais, fixi {n: correção da imagem}, ovr {n: [plano, encenação, ação do vídeo]}."""
import os, sys, json, re
import motor as g
R = os.path.abspath(sys.argv[1]); CF = os.path.join(R, "config.json"); CFG = json.load(open(CF, encoding="utf-8"))
g.R, g.PID = R, CFG["project_id"]
g.IMG_DIR, g.VID_DIR = os.path.join(R, "imagens"), os.path.join(R, "videos")
g.IMG_ST, g.VID_ST = os.path.join(R, "imagens_state.json"), os.path.join(R, "videos_state.json")
STYLE, LOC, DESC, OUTROS, ACC = CFG["style"], CFG["locais"], CFG["elenco"], CFG["idioma"], CFG.get("idiomas", {})
g.ASPECT = CFG.get("aspecto", "16:9")
g.VOICE = {k: tuple(v) for k, v in CFG["vozes"].items()}
FIXI = {int(k): v for k, v in CFG["fixi"].items()}; OVR = {int(k): v for k, v in CFG["ovr"].items()}
TRAVA = " Everyone is fully and modestly dressed, adults keep a respectful distance and nobody touches anybody."
g.CAM["GER34"] = (g.CAM["GER34"][0], g.STILL); g.CAM["MS+DO"] = (g.CAM["MS+DO"][0], g.STILL)


def elenco(n):
    C = dict(DESC)
    for nome, tag, a, b in CFG["figurino"]:
        if a <= n <= b: C[nome] = DESC[tag]
    return C


def parse():
    out, n, ch, loc, tm, tit = [], 0, 0, None, None, None
    for ln in open(os.path.join(R, "cenas.txt"), encoding="utf-8"):
        ln = ln.rstrip("\n")
        if ln.startswith("#"):
            c, tit, loc, tm = [x.strip() for x in ln[1:].split("|")]; ch = int(c); continue
        if not ln.strip(): continue
        cod, who, back, txt, act = ln.split("|"); n += 1
        cod, _, l2 = cod.partition("@"); w = len(txt.split())
        out.append(dict(n=n, ch=ch, tit=tit, code=cod, loc=l2 or loc, tm=None if l2 else tm, who=who if txt else None, vis0=[x for x in who.split(",") if x],
                        back=[x for x in back.split(",") if x], text=txt or None, act=act, dur=(6 if w <= 12 else 8) if txt else (6 if cod in ("ACAO", "MS+DO") else 4)))
    return out


def build():
    P = []
    for c in parse():
        n, code = c["n"], c["code"]; shot, move = g.CAM[code]
        C = elenco(n)
        a, b = ("LEFT", "RIGHT") if n % 2 else ("RIGHT", "LEFT")
        L = LOC[c["loc"]] + (f", {c['tm']}" if c["tm"] else "")
        vis = c["vis0"] + c["back"]; fr = ""
        if c["text"]:
            w = c["who"]
            s = f"{C[w]} is the main subject, in sharp focus, face clearly visible and turned toward the camera, speaking, mouth slightly open mid-sentence, looking just past the lens. "
            if code in ("OTS", "CUOTS"):
                s += f"{w} is on the {b} side of the frame. In the foreground at the {a} edge, {C[c['back'][0]]} is seen ONLY FROM BEHIND: blurred back of the head and one shoulder, face not visible, listening. Only these two people. "
            elif code == "TRIO":
                s += f"In the foreground at the {a} edge, {C[c['back'][0]]} is seen from behind, blurred; {C[c['back'][1]]} sits at the {b} side in profile, listening silently with the mouth closed. Exactly three people. "
            elif c["back"]:
                s += f"{w} is on the {b} side. {C[c['back'][0]]} on the {a} side, turned away from the camera in three-quarter back view, listening silently. Exactly 2 people. "; fr = g.FR
            else:
                s += f"{w} is completely ALONE in the frame; no other person, not even a partial body or shoulder at the edges. Camera slightly to the {a.lower()} of the face. "
            s += c["act"]
        else:
            s = ("; ".join(C[v] for v in vis) + ". " if vis else "No people in frame. ") + c["act"] + ". "
            if len(vis) == 1: s += f"{vis[0]} is completely ALONE in the frame, mouth closed. "
        if n in OVR:
            shot, sc, _ = OVR[n]; move, vis, fr = g.STILL, [c["who"] or vis[0]], ""
            s = (f"{C[vis[0]]}. {sc}. An ordinary, unknown person with a unique everyday face, not resembling any celebrity, actor or politician. Completely ALONE in the frame, no other person, not even at the edges.")
        ip = f"{STYLE} {shot}; shallow depth of field. Location: {L}. {s}{fr}{FIXI.get(n, '')}{TRAVA if vis else ''} ONE single cinematic still, not a reference sheet, no split panels. {g.RULES}"
        P.append(dict(c, vis=vis, shot=shot, move=move, img_prompt=re.sub(r"\s+", " ", ip).strip()))
    return P


def vprompt(p):
    t = p["text"]
    if t:
        w = p["who"]; v = g.VOICE[w][1]; art = "an" if v[0] in "aeiou" else "a"; idioma = ACC.get(w, OUTROS)
    if p["n"] in OVR and t:
        return (f"{OVR[p['n']][2]}. Static camera. In a natural {v} voice, in {idioma}, the exact spoken words being: {t} Nothing is said before or after the line; it is said once, with clear lip sync, then silence. "
                "Nobody else appears. No music, only quiet natural sound. Keep the framing, face and clothes of the start image. No subtitles, no captions, no text anywhere in the frame. No visual effects.")
    b = f"{p['shot']}. Camera: {p['move']}. {p['act']} "
    if t:
        b += (f"{w}, the person facing the camera, speaks in {idioma}, in {art} {v} voice, natural conversational tone, with clear lip sync. The exact spoken words being: {t} "
              f"Nothing is said before or after the line; it is said exactly once, never repeated, then silence. Speech starts within the first second. Only {w} speaks; no second voice; every other person stays silent with the mouth closed and nearly still. ")
        if len(p["vis"]) == 1: b += f"{w} is the ONLY person visible during the entire clip; nobody enters. "
    else: b += ". No dialogue: nobody speaks. Slow, simple, natural movement. "
    return re.sub(r"\s+", " ", b + "Quiet natural ambient sound only. NO music. ONE continuous shot from the start image, no cut, no dissolve, keep framing, faces and wardrobe unchanged. " + g.RULES).strip()


g.parse, g.build, g.vprompt = parse, build, vprompt


def txt():
    L = [CFG["arquivo"], "Título: " + CFG["titulo"], "Sem narrador. Encenação em inglês só nos clipes sem fala.", ""]; ch = 0
    for p in parse():
        if p["ch"] != ch: ch = p["ch"]; L += ["", f"CAPÍTULO {ch} — {p['tit']}"]
        q = f"FRENTE: {p['who']}" + (f" | COSTAS: {', '.join(p['back'])}" if p["back"] else "") + f" | {p['who'].upper()}: {p['text']}" if p["text"] else f"{', '.join(p['vis0']) or p['loc']} — sem fala: {p['act']}"
        L.append(f"{p['n']:03d} [{p['code']}] {p['dur']}s | {q}")
    open(os.path.join(R, CFG["arquivo"] + ".txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")


def projeto():
    assert not CFG["project_id"], "já tem projeto"
    r = g.api("POST", "/api/projects", json={"name": CFG["projeto"]}, timeout=60); r.raise_for_status(); pid = r.json()["project_id"]
    for f in (CF, os.path.join(R, "personagens.json")):
        c = json.load(open(f, encoding="utf-8")); c["project_id"] = pid; json.dump(c, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("projeto", pid)


def pacote():
    s = json.load(open(os.path.join(R, "state.json"), encoding="utf-8")); assert all(v["status"] == "done" for v in s.values())
    r = g.api("POST", "/api/ingredient-packs", data={"name": CFG["pacote"]}, timeout=30); r.raise_for_status(); j = r.json(); pid = j.get("id") or j.get("pack_id") or j.get("pack", {}).get("id"); print("pacote", pid)
    for k, v in s.items():
        x = g.api("POST", f"/api/ingredient-packs/{pid}/items/from-job", data={"job_id": v["job"], "name": k}, timeout=60); print(k, x.status_code, "" if x.ok else x.text[:200])
    x = g.api("POST", f"/api/projects/{g.PID}/ingredients/import-pack", data={"pack_id": pid}, timeout=180); print("import", x.status_code, x.text[:200])


if __name__ == "__main__":
    a = sys.argv[2]; nums = {int(x) for x in sys.argv[3:]} or None
    if a == "txt": txt()
    elif a == "projeto": projeto()
    elif a == "pacote": pacote()
    elif a == "prompts":
        P = build(); json.dump(P, open(os.path.join(R, "prompts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(len(P), "clipes", sum(1 for p in P if p["text"]), "com fala", round(sum(p["dur"] for p in P) / 60, 1), "min")
        for p in P:
            if nums and p["n"] in nums: print(f"\n# {p['n']}", p["img_prompt"], "\n  VIDEO:", vprompt(p))
    elif a == "img_submit": g.img_submit(nums)
    elif a == "img_um":  # uma por vez, para não atrapalhar outra fila
        for p in build():
            k = f"{p['n']:03d}"
            for _ in range(3):
                st = g.load(g.IMG_ST).get(k, {}).get("status")
                if st == "done": break
                if k not in g.load(g.IMG_ST) or st == "failed": g.img_submit({p["n"]})
                g.poll(g.IMG_ST, g.IMG_DIR, "jpg", "img")
        print("FIM", sum(v.get("status") == "done" for v in g.load(g.IMG_ST).values()), flush=True)
    elif a == "img_poll": g.poll(g.IMG_ST, g.IMG_DIR, "jpg", "img")
    elif a == "vid_auto": g.vid_auto(nums)
