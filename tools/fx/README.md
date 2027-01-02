# The enhancement layer (2026-12-26)

Graphics, the living main menu, the walk to the helm on Continue, and the quiet look round. It is a patch on the built page and runs **last**:

    python3 tools/fx/fx_apply.py index.html      # safe to run twice

| File | What it holds |
| --- | --- |
| `fxpre.js` | the switches (`merrily-fx` in localStorage) |
| `fxgl.js` | light, lingering weather, the finishing pass |
| `fxscn.js` | the menu scenes: figures, props, hands |
| `fx.js` | scene choice, title and menu, Scene 41's lock, camera walk, look round, options |
| `fx_apply.py` | puts the blocks in and makes the small shader and rig hooks |

**Rules kept**
- The menu works on a copy of the save and puts the real game state back after every frame. It never writes a save.
- Every part has its own switch on the Options page. "Original graphics" gives the old picture, pixel for pixel. The old picture menu is still there and returns by itself if the live one fails or runs too slowly.
- Physics, locks, mooring, lessons, money and progress are not touched.
- Level 3 is drawn exactly as before.

**Scene 41, The Empty Chair** opens only for a journey whose last scene has finished with Arthur gone. The end card writes `merrily-complete`, which names that journey (`merrily-journey`) and carries a checksum. Starting, continuing or loading any journey changes the name, so the record then opens nothing. It is not in the list the random choice uses. Without a valid record the ordinary menu shows.

**A new scene** is one line in `MMSC` (fx.js) and one drawing function in `FXSC` (fxscn.js).

**Storage keys**: `merrily-fx`, `merrily-menu-seen`, `merrily-mooring`, `merrily-env`, `merrily-journey`, `merrily-complete`, `merrily-41`. None is part of a saved game.

**Tests** (`tests/`, need a local server from `srv.py`): `lock.js` scene 41's lock, `reg.js` and `regl.js` old page against new page, `off.js` original graphics, `glide.js` camera walk and look round, `l3.js` Level 3.
