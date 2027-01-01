# Canal walls, towpaths, lawns (1 January 2027)

Picture only. `python3 tools/cn2/cn2_apply.py index.html`, after `tools/cnl` and before the pie chapter; safe to run twice. Off with "Lifelike plants, stone and sky", and never part of Original graphics.

- `cn2surf.glsl`: lock sides and canal walls in gritstone blocks (surface 85), the towpath (86), coping, bridge top stones, tarmac, crop rows, town lawn beds and kerbs, ragged edges on the fell lanes.
- `cn2sky.glsl`: layered hills on the canal horizon.
- `cn2town.glsl`: streets inside the town models.
- Lawn blades in the towns are in `tools/cnl/cnlgrass.js`; its bed test must match the one in `cn2surf.glsl`.

Walls and towpath count their pattern from every 64th metre (`vUV.x`), because the distance along the map is too large to draw fine joints from.
`window.__NOC2=1` leaves the new walls, towpath and lawn blades out, for comparing.
