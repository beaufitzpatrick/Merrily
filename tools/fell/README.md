# The fells: hills, mist, boulders and fronds (31 December 2026)

Run after `scn3_apply.py` and before `pie_apply.py`: `python3 tools/fell/fell_apply.py index.html`. Safe to run twice.

- `fellrock.js`: boulders and path stones as real rock shapes. Places and solid boulders come from the unchanged `l3BoulderAt`.
- `fellfern.js`: bracken and ferns as arching fronds, in the same places.
- `fellgl.glsl`: crags, ledges, gullies and sward on the hillsides.
- `fellmist.glsl`: two drifting layers of mist. The tarn's low mist is now kept to the tarn's own bowl.

If `hx_apply.py` is run again, run every script after it too (play1230, face1230, fig2, scn2, scn3, fell, pie). On its own it drops the edit that moves Arthur's hair with his smile.

All of it follows the "Lifelike plants, stone and sky" switch, and Original graphics is unchanged.

Tests (`tests/`): pictures by place, walking and solid boulders, frame to frame flicker, camp. `t41_ending_test.js` starts the last walk but does not get past its first step here, on the old page either.

Not checked: real frame rate, full-speed play, the ending played through.
