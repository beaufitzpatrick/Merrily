# Lifelike plants, surfaces and sky (30 December 2026)

Beau: "I just want everything to be hyperrealistic." Changes the picture only, never how the game plays. Options, "Lifelike plants, stone and sky"; "Original graphics" also turns it off.

- `plants.cpp` renders 63 plant pictures from small 3D models; `mats.cpp` makes seven tileable surfaces (turf, meadow, path, sandstone, leaf litter, bank earth, fell rock).
  Build with `g++ -O3 -march=native -fopenmp`, run each with an output folder, then `pack.py` (needs a dump of the old atlas to match brightness) and `pack2.py`.
  All made for this game; nothing downloaded.
- `hx.js` loads `art/hx/plants.webp`, `surf.webp` and `surfh.webp`. If any is missing the old look is used.
- `hx_apply.py index.html` patches the shaders. Run after `tools/fx/fx_apply.py`, before `pie_apply.py`. Safe to run twice.
- Cost: about 30% more drawing work per frame than before, measured in a software renderer. Not measured on a real graphics card.

## Second stage: people, boat and houses

Shader work only, no new files, under the same switch.

- People: pores and warmth in skin, hair in strands, woven cloth, polished brass and enamel on Figaro (`HXP`).
- Merrily: enamel, tarred hull, oiled boards, cabin glass, solar cells (`HXBM`, `HXBG`, `HXP`). The design is unchanged.
- Houses: stone grain, slate, window glass that takes the sky, turf on the lawns (`HXW`, `HXP`, `HXTM`, `HXTG`, `HXHB`).
- Fix: leaves, petals and fruit shared a surface number with boulders, so the first stage drew the roof greens as grey stone.
- Draw time matched the first stage in the software renderer (about 1.9 s a frame for both at 480x270).

## Third stage: Arthur's head and the tree tops

- `hair.js` grows up to 2,600 curling strands (hair, beard, moustache, brows) from the pale hair on each of Arthur's six looks. The model underneath is unchanged. Strands thin out with distance and stop at 15 m.
- `face.py` lays the eyes, brow and nose of the original Arthur model on the four earlier looks at full sharpness; `face_pack.py` joins the patches into `art/hx/faces.webp` (69 KB). The game swaps the patch in or out with the switch.
- `tree3.js` adds a second set of leaves to every tree: sprays growing outward from the same branches, and willows as separate bending strands. Trunks, places and heights are unchanged. The old leaves stay in the buffer for when the switch is off.
- Checked: Original graphics pixel identical in a test view, tree positions identical, handling, locks and mooring identical, opening and scene 41 rules pass. Draw time in the software renderer at a wooded spot: 6.8 s against 6.4 s a frame.
- Limits: Arthur's face still has no movement.
