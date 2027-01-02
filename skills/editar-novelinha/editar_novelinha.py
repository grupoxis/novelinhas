#!/usr/bin/env python3
"""Edicao final de novelinha (Reels 9:16): nome do personagem, legenda por palavra,
marca d'agua, e opcionalmente velocidade e transicoes. Tudo vem do pagina.json.

Uso:
  python editar_novelinha.py "E:/NOVELINHAS REELS/ESP_LA_BRIGADISTA" \
      --pagina "C:/Users/italo/Documents/novelinhas/paginas/almas-que-tocan/pagina.json" \
      --saida "E:/VIDEOS FACEBOOK NOVELA PRONTO"

Ordem dos clipes: le o rascunho do CapCut com o mesmo nome da pasta (respeita cortes e
velocidade que o usuario fez); sem rascunho, usa montagem_<pasta>/001.mp4... em ordem.
Falas: linha N de cenas.txt = clipe N. Tempo de cada palavra: faster-whisper.
"""
import argparse, difflib, json, os, re, shutil, subprocess, sys, unicodedata

DRAFTS = "C:/Users/italo/AppData/Local/CapCut/User Data/Projects/com.lveditor.draft"
DEFAULT = {
    "marca_dagua": {"texto": "", "opacidade_branco": 42, "opacidade_sombra": 22, "periodo_segundos": 9,
                    "y": 1080, "ondulacao_y": 50, "tamanho": 62},
    "nome_personagem": {"ativo": True, "segundos": 2.5, "x": 50, "y": 170, "tamanho": 58},
    "legenda": {"ativo": True, "estilo": "fade_por_palavra", "fade_ms": 260, "tamanho": 66,
                "contorno": 7, "margem_inferior": 270},
    "velocidade": 1.0, "transicoes": [], "transicao_segundos": 0.3,
    "fonte": "C:/Windows/Fonts/Montserrat-ExtraBold.ttf", "fonte_nome_ass": "Montserrat ExtraBold",
    "idioma_whisper": "es",
}


def log(*a):
    print(*a, flush=True)


def cfg_load(path):
    c = json.load(open(path, encoding="utf-8"))
    for k, v in DEFAULT.items():
        if isinstance(v, dict):
            c[k] = {**v, **c.get(k, {})}
        else:
            c.setdefault(k, v)
    return c


def run(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)


def probe_dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", p], text=True).strip())


def segmentos(proj, nome, usar_rascunho):
    dj = f"{DRAFTS}/{nome}/draft_content.json"
    if usar_rascunho and os.path.exists(dj):
        d = json.load(open(dj, encoding="utf-8"))
        mats = {m["id"]: m for m in d["materials"]["videos"]}
        segs = []
        for t in d["tracks"]:
            if t["type"] == "video":
                segs += t["segments"]
        segs.sort(key=lambda s: s["target_timerange"]["start"])
        out = []
        for s in segs:
            m = mats.get(s["material_id"])
            p = (m or {}).get("path", "")
            if not p or not os.path.exists(p):
                raise SystemExit(f"Rascunho {nome}: clipe sem arquivo ({p!r}). Use --sem-rascunho ou veja o caso a parte.")
            out.append({"path": p, "start": s["source_timerange"]["start"] / 1e6,
                        "dur": s["source_timerange"]["duration"] / 1e6, "speed": s.get("speed", 1.0) or 1.0})
        return out
    mont = f"{proj}/montagem_{nome}"
    fs = sorted(f for f in os.listdir(mont) if re.fullmatch(r"\d+\.mp4", f))
    return [{"path": f"{mont}/{f}", "start": 0.0, "dur": probe_dur(f"{mont}/{f}"), "speed": 1.0} for f in fs]


def ler_cenas(proj):
    rows = []
    for l in open(f"{proj}/cenas.txt", encoding="utf-8"):
        if not l.strip() or l.startswith("#"):
            continue
        f = l.rstrip("\n").split("|")
        rows.append({"cod": f[0], "quem": f[1] if len(f) > 1 else "", "texto": f[3].strip() if len(f) > 3 else ""})
    return rows


def nomes_exibicao(proj):
    try:
        P = json.load(open(f"{proj}/elenco.json", encoding="utf-8"))["P"]
        return {k: v[0] for k, v in P.items()}
    except Exception:
        return {}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9 ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def ts(x):
    return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"


HID = "{\\1a&HFF&\\3a&HFF&\\4a&HFF&}"


def escreve_ass(words, t0, fim, path, c):
    L = c["legenda"]
    n = len(words)
    total = sum(len(w) for w in words)
    k = max(1, -(-total // 34))  # no maximo ~34 caracteres por linha (cabe em 1080 px)
    marks, q, acc = [], 1, 0
    for j, w in enumerate(words):
        acc += len(w) + 1
        if q < k and acc >= total * q / k and j + 1 < n:
            marks.append(j + 1)
            q += 1
    brks = set(marks)
    fade = int(L["fade_ms"])
    ev = []
    for i in range(n):
        a = t0[i] if i else 0.0
        b = t0[i + 1] if i + 1 < n else fim
        if b <= a:
            b = a + 0.05
        parts = []
        for j, w in enumerate(words):
            if j < i:
                t = w
            elif j == i:
                t = "{\\1a&HFF&\\3a&HFF&\\t(0,%d,\\1a&H00&\\3a&H00&)}" % fade + w + "{\\r}"
            else:
                t = HID + w + "{\\r}"
            parts.append(t)
            parts.append("\\N" if (j + 1) in brks else " ")
        ev.append(f"Dialogue: 0,{ts(a)},{ts(b)},D,,0,0,0,,{''.join(parts).replace(' \\N', chr(92) + 'N')}")
    hdr = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\n"
           "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,"
           "Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,"
           "MarginV,Encoding\n"
           f"Style: D,{c['fonte_nome_ass']},{L['tamanho']},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,"
           f"100,100,0,0,1,{L['contorno']},0,2,30,30,{L['margem_inferior']},1\n\n[Events]\n"
           "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n")
    open(path, "w", encoding="utf-8").write(hdr + "\n".join(ev) + "\n")


def png_nome(nome, c, path):
    from PIL import Image, ImageDraw, ImageFont
    N = c["nome_personagem"]
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(c["fonte"], N["tamanho"])
    w = d.textlength(nome, font=f)
    x, y = N["x"], N["y"]
    d.rounded_rectangle((x, y, x + w + 74, y + 100), 16, fill=(0, 0, 0, 170))
    d.rectangle((x + 20, y + 22, x + 30, y + 78), fill=(255, 204, 0, 255))
    d.text((x + 50, y + 50), nome, font=f, fill="white", anchor="lm")
    im.save(path)


def png_marca(c, path):
    from PIL import Image, ImageDraw, ImageFont
    M = c["marca_dagua"]
    f = ImageFont.truetype(c["fonte"], M["tamanho"])
    w = int(ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(M["texto"], font=f)) + 40
    im = Image.new("RGBA", (w, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((22, 62), M["texto"], font=f, fill=(0, 0, 0, M["opacidade_sombra"]), anchor="lm")
    d.text((20, 60), M["texto"], font=f, fill=(255, 255, 255, M["opacidade_branco"]), anchor="lm")
    im.save(path)


def palavras_whisper(model, path, idioma, cache):
    if path in cache:
        return cache[path]
    segs, _ = model.transcribe(path, language=idioma, word_timestamps=True)
    ws = [(w.word.strip(), float(w.start), float(w.end)) for s in segs for w in s.words]
    cache[path] = ws
    return ws


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("projeto")
    ap.add_argument("--pagina", required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--rascunho", help="nome do rascunho do CapCut (padrao: nome da pasta)")
    ap.add_argument("--sem-rascunho", action="store_true")
    ap.add_argument("--limite", type=int, help="so os N primeiros clipes (teste)")
    ap.add_argument("--velocidade", type=float)
    ap.add_argument("--sem-transicoes", action="store_true")
    a = ap.parse_args()

    c = cfg_load(a.pagina)
    if a.velocidade:
        c["velocidade"] = a.velocidade
    if a.sem_transicoes:
        c["transicoes"] = []
    proj = a.projeto.rstrip("/\\").replace("\\", "/")
    nome = os.path.basename(proj)
    out_dir = f"{a.saida}/{nome}" + ("_TESTE" if a.limite else "")
    final = f"{out_dir}/{nome}.mp4"
    if os.path.exists(final):
        raise SystemExit(f"Ja existe: {final} (nao sobrescrevo; apague ou mude a saida)")
    os.makedirs(out_dir, exist_ok=True)
    work = f"{out_dir}/_trabalho"
    os.makedirs(f"{work}/fonts", exist_ok=True)
    shutil.copy(c["fonte"], f"{work}/fonts/")

    segs = segmentos(proj, a.rascunho or nome, not a.sem_rascunho)
    cenas = ler_cenas(proj)
    exib = nomes_exibicao(proj)
    if a.limite:
        segs = segs[:a.limite]
    log(f"{nome}: {len(segs)} clipes, {len(cenas)} linhas de cena")

    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8")
    cache, vistos, partes, durs = {}, set(), [], []
    SP = c["velocidade"]
    png_marca(c, f"{work}/wm.png") if c["marca_dagua"]["texto"] else None

    for i, s in enumerate(segs):
        n = i + 1
        sp = SP * s["speed"]
        texto = cenas[i]["texto"] if i < len(cenas) else ""
        quem = cenas[i]["quem"] if i < len(cenas) else ""
        cap = None
        if texto and c["legenda"]["ativo"]:
            ws = palavras_whisper(model, s["path"], c["idioma_whisper"], cache)
            ws = [(w, st - s["start"], en - s["start"]) for w, st, en in ws if s["start"] - 0.05 <= st <= s["start"] + s["dur"]]
            if ws:
                script = texto.split()
                ratio = difflib.SequenceMatcher(None, norm(texto), norm(" ".join(w for w, _, _ in ws))).ratio()
                if ratio < 0.55:
                    log(f"  clipe {n}: fala do roteiro nao bate com o audio ({ratio:.2f}); uso o que foi ouvido")
                    script = [w for w, _, _ in ws]
                    t0 = [st / sp for _, st, _ in ws]
                elif len(ws) == len(script):
                    t0 = [st / sp for _, st, _ in ws]
                else:
                    a0, b0 = ws[0][1], ws[-1][2]
                    tot = sum(len(w) + 1 for w in script)
                    acc, t0 = 0, []
                    for w in script:
                        t0.append((a0 + (b0 - a0) * acc / tot) / sp)
                        acc += len(w) + 1
                fim = min(s["dur"] / sp, ws[-1][2] / sp + 0.6)
                escreve_ass(script, t0, fim, f"{work}/c{n}.ass", c)
                cap = (t0[0], n)
            else:
                log(f"  clipe {n}: sem fala detectada, sem legenda")
        inp = ["-ss", f"{s['start']:.3f}", "-t", f"{s['dur']:.3f}", "-i", s["path"]]
        chain = (f"[0:v]setpts=PTS/{sp},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
                 f"fps=30,format=yuv420p[v]")
        last = "v"
        if cap and c["nome_personagem"]["ativo"] and quem and quem not in vistos:
            vistos.add(quem)
            rotulo = exib.get(quem, quem).upper()
            png_nome(rotulo, c, f"{work}/tag{n}.png")
            inp += ["-i", f"tag{n}.png"]
            ini = cap[0]
            chain += f";[v][1:v]overlay=enable='between(t,{ini:.2f},{ini + c['nome_personagem']['segundos']:.2f})'[w]"
            last = "w"
        if cap:
            chain += f";[{last}]ass=c{n}.ass:fontsdir=fonts[o]"
            last = "o"
        chain += f";[{last}]null[ov]"
        chain += f";[0:a]{'atempo=%s,' % sp if abs(sp - 1) > 1e-6 else ''}aresample=44100[s]"
        run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", chain, "-map", "[ov]", "-map", "[s]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", f"p{n}.mp4"], cwd=work)
        partes.append(f"p{n}.mp4")
        durs.append(s["dur"] / sp)
        if n % 10 == 0:
            log(f"  {n}/{len(segs)} clipes")

    # juntar
    T = c["transicao_segundos"]
    tipos = c["transicoes"]
    if tipos and len(partes) > 1:
        args, fc = [], []
        for p in partes:
            args += ["-i", p]
        cv, ca, acc = "0:v", "0:a", durs[0]
        for i in range(1, len(partes)):
            fc.append(f"[{cv}][{i}:v]xfade=transition={tipos[(i - 1) % len(tipos)]}:duration={T}:offset={acc - T:.3f}[x{i}]")
            fc.append(f"[{ca}][{i}:a]acrossfade=d={T}[y{i}]")
            cv, ca = f"x{i}", f"y{i}"
            acc += durs[i] - T
        run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", ";".join(fc), "-map", f"[{cv}]", "-map", f"[{ca}]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
             "junto.mp4"], cwd=work)
    else:
        open(f"{work}/lista.txt", "w").write("".join(f"file '{p}'\n" for p in partes))
        run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-c", "copy", "junto.mp4"], cwd=work)

    # marca d'agua (passagem final)
    M = c["marca_dagua"]
    if M["texto"]:
        P = M["periodo_segundos"]
        fc = (f"[0:v][1:v]overlay=x='-w+(W+w)*mod(t,{P})/{P}':y='{M['y']}+{M['ondulacao_y']}*sin(t*0.7)'[o]")
        run(["ffmpeg", "-v", "error", "-y", "-i", "junto.mp4", "-i", "wm.png", "-filter_complex", fc, "-map", "[o]",
             "-map", "0:a", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy",
             os.path.abspath(final)], cwd=work)
    else:
        shutil.copy(f"{work}/junto.mp4", final)

    for f in ("capa.jpg", "PUBLICACAO.txt"):
        if os.path.exists(f"{proj}/{f}"):
            shutil.copy(f"{proj}/{f}", f"{out_dir}/{f}")
        else:
            log(f"  AVISO: {f} nao existe em {proj}")
    shutil.rmtree(work, ignore_errors=True)
    log(f"PRONTO: {final} ({probe_dur(final):.1f}s)")


if __name__ == "__main__":
    main()
