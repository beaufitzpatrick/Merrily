# Play-through fixes (1 January 2027)

Faults found by playing from Skipton to the ending. `python3 tools/pt0101/pt0101_apply.py index.html`, after `tools/cn2` and before the pie chapter; safe to run twice. The numbered notes in `pt0101.js` say what each part mends.

- Figaro reads the wording of `lockHint` to work a lock. Only the hints shown while the player has the tiller may be reworded.
- The walk over the fells saves to `merrily-l3-save-v1`, never in the middle of a scene, and is cleared at the ending.
