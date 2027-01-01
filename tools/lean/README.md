# Lighter game (1 January 2027)
Run after tools/fell, before tools/cnl. Safe to run twice. Same picture, less work.
- `pack.py`: joins a lesson's voice and its pictures, byte for byte, into `lessons/pNN.mp3`; `pics.json` holds where each picture lies. A new lesson must go through it.
- `lean.js`: houses and land sections kept between frames, trees sent only when they can be seen, nearest first. `bm.js`: people drawn with shared corners.
- Tests: `l2.js` (every lesson loads), `same.js` and `cmp.py` (old and new page compared dot by dot).
