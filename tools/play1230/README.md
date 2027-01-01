# Play-through fixes, 30 December 2026

Run after `hx_apply.py` and before `pie_apply.py`: `python3 play1230_apply.py index.html` (safe to run twice).

- `still.js`: tree colours, grass and lawn kerbs are worked out from the ground, not the camera, so nothing slides or flashes as the boat moves.
- `bridge1230.js`: road and motorway bridges as sandstone arches. `window.__OLDBR` shows the old ones.
- `play1230.js`: lessons spaced out as far as Lancaster, a different name for every boat, the Esc panel with named saves, and "The day the crate came" set aside (empty `MEMOFF` to bring it back).
- Arthur and Figaro stand inside the stern railings.
- `../hx/hair_curly.js` is the earlier, curlier hair.

Tests are in `tests/`; they expect the page on a local server.
