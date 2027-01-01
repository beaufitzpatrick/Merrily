# The last sixteen main menu scenes

The book, the first drop, the swan, the kingfisher, the disappearing provisions, the mooring rope, the watering can, the solar panels, the inspection, the walking stick, the reflection, the passing boat, the wet washing, the stubborn drawer, the photograph and the old runner. All 40 are now built.

`python3 tools/scn4/scn4_apply.py index.html` puts them in. Run it after `tools/scn3`, and before `tools/fell` and the Burscough pie. It is safe to run twice.

- **Scenes that follow the story.** The photograph waits until the saved journey holds the talk about the ashes, or one of Arthur's memories. The old runner waits for his memory of the fells. With no save, or a damaged one, both stay out. The save is only read.
- **Sitting down.** `dn` (0 standing, 1 seated) bends Figaro's knees on the way to a chair. Without it every figure is drawn as before.
- **Arthur's head** turned away from what he looked at in every menu scene. The sign is put right in `tools/fx/fxscn.js`.

Tests: `tests/gates.js` (when the two scenes may show), `tests/smooth-page.py` then `tests/smooth.js` (anything that jumps). `tools/fx/tests/lock.js` still guards The Empty Chair.
