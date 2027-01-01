# Eight more main menu scenes

The vegetable garden, the autumn breeze, the robin, the morning mist, the stars, the shoulder, the map and the stove. With the first eight in `tools/fx`, 16 of the 40 are built.

`python3 tools/scn2/scn2_apply.py index.html` puts them in. Run it after `tools/fig2` and before the Burscough pie. It is safe to run twice.

- `scn2.js`: the scenes and their props (`FXSC`).
- `scn2ui.js`: when each may be chosen (`MMSC`), its camera (`MMCAM`), and the season rule.

Tests, using the helpers in `tools/fx/tests`:

- `pictures.js` draws a scene from its real menu camera at a given second.
- `choosing.js` checks which scenes are chosen for each season, hour and weather, and that no saved journey changes.
- `smooth.js` steps through each scene and lists anything that jumps. It needs a page where `window.__cap` catches the poses.
