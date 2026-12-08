# Odd Archive: weird true history Shorts

**From 2026-12-06 every video also follows `../creepy-studios/originality-rules.md` (own narrator voice `oa_narrator`, title-shape variety, proof/ folder, `tools/originality_check.py` gate before posting).**

Second channel, run from the Creepy Studios project with the **same pipeline, rules and quality bar** as Creepy Studios. Odd Archive files stay in this folder only.

## What is the same as Creepy Studios
- Engine: `pipeline/engine` (copy of the Creepy Studios engine from github.com/CreepyStudio/creepy-studio): SVG frame animation, character rig v2, depth of field, LOOK grading, karaoke captions with red keywords, hook text, procedural score, SFX, mixer.
- Quality bar: the car wash Short v4 standard (rig v2, depth, lighting, detailed props, faces above the caption line, a new shot or push-in every ~3 s, something moving in every shot).
- Shorts rules: 38–50 s, ~95–110 words, hook line first, full natural sentences, one beat at a time, short last line that loops into line 1, one rewatch clue, no outro.
- No OpenArt. Everything is made in Claude.

## What is different
- **True stories only.** Every claim is checked against 2+ sources and logged in the episode's `episode.md` fact table. Legends are phrased as legends ("locals swore...").
- **Voice:** `oa_narrator` (own blend, see originality-rules.md) from 2026-12-06; before that Kokoro `af_bella` (American female storyteller), default since 2026-12-05 because Eddie didn't like George. Never "Mark" or `bm_george`. Alternatives in brand/voice-samples.mp3: bf_emma, am_fenrir, am_puck. TTS-only spellings go in the episode's `say.json` (e.g. `{"1919": "nineteen nineteen"}`); `voice_short.py` applies them.
- **Look:** `LOOK = dict(base="day", sat=0.86, hi=(1.0, 0.96, 0.86), sh=(0.05, 0.03, 0.02), vig=0.45, grain=0.03)`: warm, faded old-print daylight. Period clothes and props (caps, brick, riveted steel, streetcars).
- **Tone:** curious and wry, not gory. Deaths are stated plainly and shown with a quiet aftermath shot.
- **Packaging:** title ≤50 chars with one emoji, states the strangest fact; description gives the true story in 2 short paragraphs plus sources; category Education; altered/synthetic content = Yes. Pinned comment = a yes/no question.
- Hook text asks a question (e.g. "A WAVE OF WHAT?"). Cover: 2–3 words, white + one red word.

## Make one (in a cloud session)
```
cd /mnt/project-files/odd-archive/pipeline && ./setup.sh
export PYTHONPATH=/mnt/project-files/odd-archive/pipeline/engine
mkdir -p ~/oa/epNN && cd ~/oa/epNN        # work off the network mount, copy results back
# write s_lines.json, say.json, story_short.py (copy episodes/01-molasses-flood as the template)
python3 $PYTHONPATH/voice_short.py s oa_narrator   # needs models in pipeline/models (setup.sh)
ANIM_PORTRAIT=1 python3 $PYTHONPATH/preview.py story_short s     # look at prev_s.jpg, fix, repeat
ANIM_PORTRAIT=1 python3 $PYTHONPATH/run.py story_short s 4 && python3 $PYTHONPATH/mix.py story_short s
ffmpeg -i _s_final.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,alimiter=limit=0.84:level=0" -c:a aac -b:a 192k -movflags +faststart short.mp4
```
Then copy short.mp4, the cover, the code and episode.md to `episodes/NN-slug/`, and add a row to `used-ideas.md`.

## Long-form videos
Landscape 1920x1080, ~8 min, split into parts (p0 cold open + 5 chapters), each its own story module, voice at `VSPD=0.95`, chapter cards with `tools/cards_part.py`, joined with `tools/assemble.sh`. See `episodes/03-pig-war/episode.md` and its `code/` (shared world module + per-part shot lists). rig2 now also has hats wide/kepi/marine/bicorne/pickel/top and `whiskers=` tache/beard/mutton/goatee.

## Episodes
See `used-ideas.md`.


## Posting (every Reel, free)
When an episode's vertical Reel is finished and has passed the originality gate, queue it for **both** the Odd Archive Instagram (@oddarchive124) and the Odd Archive YouTube channel in one step, from the repo root:

```
python3 tools/queue_reel.py --channel oddarchive --id oa-<NN>-<slug> \
  --video <reel.mp4> --cover <thumbnail 1080x1920 .jpg> --post-at <YYYY-MM-DDT14:00:00+11:00> \
  --title "<YouTube title>" --description-file <yt_description.txt> \
  --caption-file <ig_caption.txt> --first-comment "<question>" --tags "weird history,history,true story"
```

Default slot: 2 PM Sydney, one Reel a day at most. The GitHub workflow posts both when due (AI label on both). YouTube uploads are private until Google approves the API audit. Long-form videos: add `--no-instagram` (Instagram gets a 60–90 s vertical cut instead).

## Platform research rules (from 2026-12-07)
Full research: `research/what-gets-views-2026-12.md` in project files (repo: creepy-studio/docs/research-2026-12.md). Also follow the "Platform research rules" at the end of the Creepy Studios style guide.
- **Long-form is the money engine.** History/education long videos earn about $15–18 per 1,000 views, Shorts about $0.07–0.20. Aim for one 8–12 min landscape episode a week (chapters, on-screen sources, 8+ min for mid-rolls), built like 03-pig-war.
- **Shorts are trailers for the long episodes.** Open on the strangest result at 0.0 s, end on an open question the long episode answers, and queue them with `--full-video <long URL>`. Eddie sets the Related video in YouTube Studio when he can.
- **Titles name the strangest specific thing and the place** ("A Wave of Molasses Killed 21 People"). Long videos: one clear promise that the first 30 s pays off; Eddie can run Test & Compare on thumbnails/titles (free).
- **Instagram:** first caption line = search words ("weird history", the event's name), 3–5 hashtags, sources in the caption; `--trial auto` for a second hook version.
- Judge each video at 48 h on engaged views, viewed-vs-swiped and % viewed, not public views.

## Save and send rules (from 2026-12-08)
Every Reel also follows `../save-and-send.md`: score by saves + sends (not likes), one save/send ask at the end of the Instagram caption (Odd Archive: a save, plus one extra fact not in the video), captions talk to the viewer, chapter tracker with a hidden last chapter in long videos.
