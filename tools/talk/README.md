# Every line spoken

Voices for what was still only text: neighbours, notice board customers, Nell and Sandra, Hattie in Geordie, chatter, memory films, family letters, publicans and the letters on the reviews site.

Apply to both stamped pages, after `pie_apply.py` and before `music_apply.py`:

    python3 talk_apply.py index.html

Safe to run again. It needs the files beside it, and on the canal page these recordings: `audio/vox-p2 c2 d2`, `vox-t2n v j m l p q r`, `pie2.mp3`, `tea2.json`, `hb2/`, and `lessons/qNN.mp3`. The fells page needs only `vox-p2 c2 d2`. The recordings are kept with the project's files (`game/audio`, `game/lessons-q`), not here.

**This repository's `index.html` is not patched.** It does not have the notice board jobs yet (pull request 6), which the voices hook into.

- `lines.json`: every line, its speaker and key. `voices.json`: ElevenLabs voice ids, model and accent tag.
- `render.py` records, `chk.py` checks the words by speech recognition, `enc.py new` packs (24 kHz mono, 32 kbps).
- `lesenc.py`: lesson voices at half the size, pictures untouched. `slim.py`: the same for the pie, Cream Teas and Honesty Box.
- `plc.py`, `plb.py`: lines that name a place, recorded as halves plus place names and joined in the page (`plj.py` measures the joins). `png_small.py`: smaller PNG files with identical pixels.
- `cast.py`, `pubs.py`, `posts.py`: how the voices were designed. `acc.py` measures how American a voice sounds.
- `tests/voices-test.js`: drives the game headless (`node voices-test.js c ll pub|pubr|post|let|hat|job|mem|chat|les`).

Paths inside the scripts are those of the machine they were made on.
