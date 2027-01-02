# The fells: hills, mist, boulders and fronds (31 December 2026)

Run after `scn3_apply.py` and before `pie_apply.py`: `python3 tools/fell/fell_apply.py index.html`. Safe to run twice.

- `fellrock.js`: boulders and path stones as real rock shapes. Places and solid boulders come from the unchanged `l3BoulderAt`.
- `fellfern.js`: bracken and ferns as arching fronds, in the same places.
- `fellgl.glsl`: crags, ledges, gullies and sward on the hillsides.
- `fellmist.glsl`: two drifting layers of mist. The tarn's low mist is now kept to the tarn's own bowl.

Second round, the same evening:

- `fellgrass.js`: turf, pasture, tussocks, rushes and heather drawn blade by blade, in 8 m squares, planted by the unchanged `l3GrassGen`. Blades widen and calm down with distance so they do not shimmer. Nothing grows in the tarn or under boulders; turf overhangs paths and lanes.
- `fellpath.glsl`: slate path stones, trodden earth, moss in the joints.
- `fellwall.glsl`: drystone walls (dark slate, olive moss, lichen) and the lanes' old tarmac.
- In `fell_apply.py`: tree colour and trunks on the fells, darker becks that mirror their banks, and near ground lit by the sun like the plants on it (it used the horizon shadow and came out black).

Later rounds: `fellmir.js` draws the mirror in the lakes only when its water can be seen (box test, then an occlusion query). Fine cover on far slopes is sized separately across and along the line of sight, so it does not streak. `tests/ending.js` plays the ending from the ashes to the last card.

If `hx_apply.py` is run again, run every script after it too (play1230, face1230, fig2, scn2, scn3, fell, pie). On its own it drops the edit that moves Arthur's hair with his smile.

All of it follows the "Lifelike plants, stone and sky" switch, and Original graphics is unchanged.

Tests (`tests/`): pictures by place, walking and solid boulders, frame to frame flicker, camp. `t41_ending_test.js` starts the last walk but does not get past its first step here, on the old page either.

Not checked: real frame rate, full-speed play, the ending played through.
