"""Thumbs do roteiro 01 (Nano Banana 2 + ingredientes, sem texto). Uso: python thumbs_es01.py"""
import os, sys, time
import gerar_es01 as g
R = os.path.join(g.R, "thumbs"); os.makedirs(R, exist_ok=True); ST = os.path.join(R, "thumbs_state.json")
C1, C6 = g.cast(1), g.cast(6)
STYLE = ("YouTube drama thumbnail, photorealistic, 16:9, bright high-key cinematic lighting, vivid saturated colors, crisp sharp faces, three people framed from mid-chest up, faces LARGE and filling most of the frame, "
 "two characters in the foreground and one in the background CENTER between them, all three faces clearly visible and turned toward the camera, strong readable emotions, shallow depth of field but the background character still recognizable. "
 "The young woman is clearly an adult. Nobody touches anybody, respectful distance, no bed. NO text, no letters, no logos, no watermark. Correct anatomy, exactly two hands per person. ONE single image, no split panels. ")
T = {
 "thumb1_anillo": STYLE + f"Foreground LEFT: {C1['Valeria']}, shocked, eyes wide and glistening, lips parted, holding up a thin gold wedding ring between two fingers at face height. Foreground RIGHT: {C1['Aurelio']}, grave and worried, holding up a plain folded document toward her. Background CENTER between them: {C1['Ivan']} standing in an open carved wooden doorway, furious and tense. Setting: old Mexican hacienda sitting room at night, warm golden lamplight, ochre walls, dark blue night in the window.",
 "thumb2_boda": STYLE + f"Foreground LEFT: {C1['Valeria']}, suspicious sideways glance toward the man in the blue suit, one eyebrow raised, holding a small bouquet of white flowers. Foreground RIGHT: {C1['Aurelio']}, calm with a knowing half-smile, looking at the camera. Background CENTER between them: {C1['Ivan']}, jaw clenched, jealous cold stare. Setting: sunny hacienda garden decorated for a small wedding, stone arches, blank white papel picado, bright golden afternoon light.",
 "thumb3_firma": STYLE + f"Foreground LEFT: {C6['Valeria']}, indignant, mouth open, holding up a plain sheet of paper with only blurred unreadable lines. Foreground RIGHT: {C6['Rodrigo']}, guilty and nervous, sweating slightly, eyes looking away, touching his own earlobe with one hand. Background CENTER between them: {C6['Lupe']}, hand over her mouth, eyes wide in shock behind her glasses. Setting: colorful courtyard with blue and terracotta walls, bougainvillea, bright sunlight.",
}
s = g.load(ST)
for k, p in T.items():
    if len(sys.argv) > 1 and k not in sys.argv[1:] or (k in s and len(sys.argv) == 1): continue
    r = g.api("POST", f"/api/projects/{g.PID}/jobs", json={"type": "image", "params": {"prompt": p, "model": "nano_banana_2", "aspect_ratio": "16:9"}}, timeout=30); r.raise_for_status(); s[k] = {"job": r.json()["job_id"]}
g.save(ST, s); g.poll(ST, R, "jpg", "img")
