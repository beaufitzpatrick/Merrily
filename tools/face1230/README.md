# Arthur's face, 30 December 2026

Run after `play1230_apply.py` and before `pie_apply.py`: `python3 face1230_apply.py index.html` (safe to run twice).

- Eyelids and irises are drawn over the eyes in the shader (`FCE`: eye places in each look's picture). Smile and brows move the head's own vertices, with the moustache and beard strands (`faceMove`).
- `faceTick` decides when he blinks, sleeps and smiles. He never smiles over the ashes, during a spoken line or at the end of the walk (`faceGrave`).
- Follows the "Lifelike plants, stone and sky" switch. `window.__FACE={b,s,br,gx,gy}` poses it by hand.
