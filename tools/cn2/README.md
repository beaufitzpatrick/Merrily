# Canal walls, towpaths, lawns (1 January 2027)

Picture only. `python3 tools/cn2/cn2_apply.py index.html`, after `tools/cnl` and before the pie chapter; safe to run twice. Off with "Lifelike plants, stone and sky", and never part of Original graphics.

- `cn2surf.glsl`: lock sides and canal walls in gritstone blocks (surface 85), the towpath (86), coping, bridge top stones, tarmac, crop rows, town lawn beds and kerbs, ragged edges on the fell lanes.
- `cn2sky.glsl`: layered hills on the canal horizon.
- `cn2town.glsl`: streets inside the town models.
- Lawn blades in the towns are in `tools/cnl/cnlgrass.js`; its bed test must match the one in `cn2surf.glsl`.

Walls and towpath count their pattern from every 64th metre (`vUV.x`), because the distance along the map is too large to draw fine joints from.
`window.__NOC2=1` leaves the new walls, towpath and lawn blades out, for comparing.

Second round, the same day: stone bridges in real blocks (surface 28, and 89 for the arch bridges that used to share the house stone, 80, which is unchanged), and wide water whose far ripples and silt no longer repeat in rows (`C2WN`, `C2WS`). Never put text inside what `fx_apply.py` inserted: it then inserts it twice.

## Steps on the steep fell paths
`cn2step.js` and `cn2step.glsl` (surface 90) lay flat worn slabs with a short rise where a stone path is steeper than 1 in 5. Picture only: the ground walked on is unchanged.
