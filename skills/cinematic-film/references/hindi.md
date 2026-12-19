# Hindi films and 9:16 Reels

## Hindi (Devanagari)

- Start from the Hindi starter: `new_project.py my-film --hindi`. Its `script.json`, `scene.py` (16:9) and
  `scene_reel.py` (9:16) are all in Devanagari.
- Write `text` and `spoken` in simple spoken Hindi. In `spoken`, write numbers as Hindi words
  ("200" -> "दो सौ"), because `doc.W(line, "word")` searches the spoken text: ask for `W(4, "दो")`.
- On-screen text can be Hindi, English or both in one string. The engine shapes any text with Devanagari
  in it as a whole (conjuncts, matras, reph), using a Devanagari face per role (`DEVA_ROLES` in
  `engine.py`, Noto Sans/Serif Devanagari by default). To force a face, drop `fonts/<role>_deva.ttf` in
  the project (e.g. `fonts/cond_deva.ttf`). Letter tracking is ignored for Devanagari: spacing breaks the
  top line (shirorekha).
- `.upper()` does nothing to Devanagari, so caps-only styles stay as written.
- Timing heuristics (split_takes, captions, doc.W, make_beats) count Devanagari letters and vowel signs;
  the danda (।) counts as a sentence break.
- Scratch voice: `tts_say.py --voice hi` (espeak-ng Hindi). It is robotic and only for timing. Record the
  final voice with any Hindi TTS or a person, one WAV per take in `audio/takes/`, then split and build again.

## 9:16 Reels (1080x1920)

- A Reel is its own tight cut with its own `scene_reel.py`, on the same voice and timing (or a shorter
  script in a separate project for a 30 to 90 second cut).
- On a 9:16 frame, zoom 1 shows 3840 x 6827 world units: lay clusters out in a column, keep items under
  about 3400 wide, and use zooms around 0.9 to 1.0 on each hero.
- Render: `render.py --scene scene_reel.py --size 1080x1920 --out out/reel.mp4 --audio audio/mix.m4a`.
- Burn captions for Reels: `burn_captions.py --video out/reel.mp4 --style highlighter ...`. On a tall frame
  captions are sized to the short side and lifted above the Reels buttons (bottom ~17%); keep big numbers
  out of the lower 38% of the frame.
- YouTube 16:9: `render.py --size 1920x1080` with `scene.py`, and upload the SRT instead of burning captions.
