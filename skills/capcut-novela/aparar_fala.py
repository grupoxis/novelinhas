"""Corta o fim de cada clipe logo depois da última palavra falada (a IA deixa 1-4 s de silêncio/sobra no fim).
Uso: from aparar_fala import aparar ; aparar(origem, destino, idioma)  -> (duracao_antes, duracao_depois)
Usa faster-whisper (small) com timestamps de palavra: fim = última palavra + FOLGA. Clipe sem fala fica igual. O original nunca é alterado."""
import subprocess, shutil, os
FOLGA = 0.45     # segundos mantidos depois da última palavra
MIN_CORTE = 0.6  # só corta se sobrar pelo menos isso de sobra no fim
_M = None
def _modelo():
    global _M
    if _M is None:
        from faster_whisper import WhisperModel
        _M = WhisperModel("small", compute_type="int8", cpu_threads=4)
    return _M
def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True, check=True).stdout)
def fim_da_fala(f, idioma=None):
    seg, _ = _modelo().transcribe(f, language=idioma, word_timestamps=True, vad_filter=False)
    fins = [w.end for s in seg for w in (s.words or [])]
    return max(fins) if fins else None
def aparar(src, dst, idioma=None):
    d0 = dur(src); fim = fim_da_fala(src, idioma)
    if os.path.exists(dst): os.remove(dst)
    if fim is None or d0 - (fim + FOLGA) < MIN_CORTE:
        try: os.link(src, dst)
        except OSError: shutil.copyfile(src, dst)
        return d0, d0
    t = round(min(d0, fim + FOLGA), 2)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-t", str(t), "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", "-af", "afade=t=out:st=%s:d=0.15" % max(0, t - 0.15), "-movflags", "+faststart", dst], check=True)
    return d0, dur(dst)
if __name__ == "__main__":
    import sys
    a, b = aparar(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None); print(f"{a:.2f}s -> {b:.2f}s")
