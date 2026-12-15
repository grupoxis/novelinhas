"""Thumbs do roteiro 01 croata (Nano Banana 2 + ingredientes, sem texto)."""
import os, sys
import gerar_hr01 as h
g = h.g; R = os.path.join(h.R, "thumbs"); os.makedirs(R, exist_ok=True); ST = os.path.join(R, "thumbs_state.json")
C1, C6 = h.cast(1), h.cast(6)
STYLE = ("YouTube drama thumbnail, photorealistic, 16:9, bright high-key cinematic lighting, vivid saturated colors, crisp sharp faces, three people framed from mid-chest up, faces LARGE and filling most of the frame, "
 "two characters in the foreground and one in the background CENTER between them, all three faces clearly visible and turned toward the camera, strong readable emotions, shallow depth of field but the background character still recognizable. "
 "The young woman is clearly an adult. Nobody touches anybody, respectful distance, no bed. NO text, no letters, no logos, no watermark. Correct anatomy, exactly two hands per person. ONE single image, no split panels. ")
T = {
 "thumb1_prsten": STYLE + f"Foreground LEFT: {C1['Lucija']}, shocked, eyes wide and glistening, lips parted, holding up a thin silver wedding ring between two fingers at face height. Foreground RIGHT: {C1['Ante']}, grave and worried, holding up a plain folded document with no writing toward her. Background CENTER between them: {C1['Domagoj']} standing in an open heavy wooden doorway, furious and tense. Setting: old Dalmatian stone villa sitting room at night, warm golden lamplight, white limestone walls, green shutters, dark blue night in the window.",
 "thumb2_vjencanje": STYLE + f"Foreground LEFT: {C1['Lucija']}, suspicious sideways glance, one eyebrow raised, holding a small bouquet of lavender and white flowers. Foreground RIGHT: {C1['Ante']}, calm with a knowing half-smile, looking at the camera. Background CENTER between them: {C1['Domagoj']}, jaw clenched, jealous cold stare. Setting: sunny garden of a white stone villa above the bright blue Adriatic sea, olive trees, white chairs, golden afternoon light.",
 "thumb3_potpis": STYLE + f"Foreground LEFT: {C6['Lucija']}, indignant, mouth open, holding up a plain sheet of paper with only blurred unreadable lines. Foreground RIGHT: {C6['Mate']}, guilty and nervous, eyes looking away, adjusting his round glasses with one hand. Background CENTER between them: {C6['Tonka']}, hand over her mouth, eyes wide in shock. Setting: bright stone courtyard in Split, green shutters, red geraniums, grapevine pergola, sunlight.",
}
s = g.load(ST)
for k, p in T.items():
    if k in s and k not in sys.argv[1:]: continue
    r = g.api("POST", f"/api/projects/{g.PID}/jobs", json={"type": "image", "params": {"prompt": p, "model": "nano_banana_2", "aspect_ratio": "16:9"}}, timeout=30); r.raise_for_status(); s[k] = {"job": r.json()["job_id"]}
g.save(ST, s); g.poll(ST, R, "jpg", "img")
