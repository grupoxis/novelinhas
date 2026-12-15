"""Thumbs do roteiro 02 (Nano Banana 2 + ingredientes, sem texto). Uso: python thumbs_es02.py [nome..]"""
import os, sys
import gerar_es02 as e
g, D = e.g, e.DESC
R = os.path.join(e.R, "thumbs"); os.makedirs(R, exist_ok=True); ST = os.path.join(R, "thumbs_state.json")
STYLE = ("YouTube drama thumbnail, photorealistic, 16:9, bright high-key cinematic lighting, vivid saturated colors, crisp sharp faces, three people framed from mid-chest up, faces LARGE and filling most of the frame, "
 "two characters in the foreground and one in the background CENTER between them, all three faces clearly visible and turned toward the camera, strong readable emotions, shallow depth of field but the background character still recognizable. "
 "Ordinary unknown people, not resembling any celebrity. Nobody touches anybody, respectful distance, no bed, modest clothes. NO text, no letters, no logos, no watermark. Correct anatomy, exactly two hands per person. ONE single image, no split panels. ")
T = {
 "thumb1_papel": STYLE + f"Foreground LEFT: {D['AbrilGala']}, shocked, eyes wide, lips parted, holding up a plain sheet of paper with only blurred unreadable lines. Foreground RIGHT: {D['Nasser']}, grave, raising one finger in front of his lips asking for silence. Background CENTER between them: {D['Tarik']}, standing in an open carved wooden doorway, suspicious cold stare. Setting: luxurious Arabian palace library at night, warm golden lamplight, carved wood, dark blue night behind the door.",
 "thumb2_desierto": STYLE + f"Foreground LEFT: {D['AbrilGala']}, suspicious sideways glance toward the older man, one eyebrow raised. Foreground RIGHT: {D['Nasser']}, calm with a knowing half-smile, looking at the camera. Background CENTER between them: {D['Tarik']}, jaw clenched, cold stare. Setting: golden Saudi desert dunes at sunset with a luxurious lantern-lit Bedouin tent, bright golden light.",
 "thumb3_cartas": STYLE + f"Foreground LEFT: {D['Nur']}, eyes full of tears, holding a bundle of old plain envelopes tied with a ribbon. Foreground RIGHT: {D['Nasser']}, deeply moved, eyes shining, one hand on his own chest. Background CENTER between them: {D['Tarik']}, caught and nervous, sweating, looking away. Setting: large Bedouin tent at night, red woven walls, many glowing brass lanterns, warm bright light.",
}
s = g.load(ST)
for k, p in T.items():
    if len(sys.argv) > 1 and k not in sys.argv[1:] or (k in s and len(sys.argv) == 1): continue
    r = g.api("POST", f"/api/projects/{g.PID}/jobs", json={"type": "image", "params": {"prompt": p, "model": "nano_banana_2", "aspect_ratio": "16:9"}}, timeout=30); r.raise_for_status(); s[k] = {"job": r.json()["job_id"]}
g.save(ST, s); g.poll(ST, R, "jpg", "img")
