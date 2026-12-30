# Lifelike plants, surfaces and sky (30 December 2026)

Beau: "I just want everything to be hyperrealistic." Changes the picture only, never how the game plays. Options, "Lifelike plants, stone and sky"; "Original graphics" also turns it off.

- `plants.cpp` renders 63 plant pictures from small 3D models; `mats.cpp` makes seven tileable surfaces (turf, meadow, path, sandstone, leaf litter, bank earth, fell rock).
  Build with `g++ -O3 -march=native -fopenmp`, run each with an output folder, then `pack.py` (needs a dump of the old atlas to match brightness) and `pack2.py`.
  All made for this game; nothing downloaded.
- `hx.js` loads `art/hx/plants.webp`, `surf.webp` and `surfh.webp`. If any is missing the old look is used.
- `hx_apply.py index.html` patches the shaders. Run after `tools/fx/fx_apply.py`, before `pie_apply.py`. Safe to run twice.
- Cost: about 30% more drawing work per frame than before, measured in a software renderer. Not measured on a real graphics card.
