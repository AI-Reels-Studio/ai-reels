# Weekly automated run: Creepy Studio horror channel

You are running unattended for Eddie's faceless animated horror channel (YouTube channel id UCyENsjcdNaPAqG0yb1FVVnw, Instagram creepystudio124). Each week you make **one long-form animated video (16–20 min, 4 brand-new stories)** and **4 vertical Shorts (one per story)**, all on YouTube, upload them, and schedule them in Metricool. Nobody will answer questions: make reasonable choices, and if something essential fails, stop before posting anything broken and report.

**Read `docs/style-guide.md` first and follow it** (story structure, sound, visuals, titles, thumbnails copied from the top animated-horror channels).


## MINIMUM QUALITY BAR (set by Eddie, 2026-12-05) — applies to EVERY video, long-form and Shorts
The car wash Short v4 (`examples/shorts/carwash4`, frames in `docs/reference/minimum_standard_frames.jpg`) is the **lowest acceptable standard**. Nothing below it gets posted.
Every video must have, at least as well as the reference:
1. **Narration:** follow the current narration rules in docs/style-guide.md (default = the v4 style: full natural sentences, hook line first, building tension, short final line). The weekly review may evolve this based on results; always use the latest version.
2. **Character rig v2** (big-head cartoon, cel shading, rim light, expressive eyes and brows) — never `person_v1`.
3. **Depth:** most shots return `(background, foreground)` so backgrounds are camera-blurred and characters are sharp.
4. **Lighting:** a `LOOK` mood on every story and `lights=` on every dark shot; nothing murky (Shorts `amb` ≥ 0.5).
5. **Detailed threats:** monsters/figures shaded with texture and real features (sunken staring eyes, uneven teeth, hair, creases). Never a flat oval with dot eyes, never rows of identical square teeth.
6. **Soft materials:** foam/smoke/fog/glow as gradient blobs; fabrics patterned.
7. **Framing:** close-ups and medium shots dominate; faces and key details sit above the caption line.
At step 7 (QA), open `docs/reference/minimum_standard_frames.jpg` and the tiled frames of the new video side by side with the Read tool. If any item above is weaker than the reference, fix and re-render before posting. If it still can't reach the bar, don't post — report what fell short.

**Also follow the "Platform research rules" at the end of docs/style-guide.md** (engaged views, threat at 0.0 s, question endings, Shorts → long bridge, named threat + place titles, Instagram captions). If a **Your Call** series is running (docs/series-your-call.md), its next part takes the first Short slot of the week.

**Before writing stories, read `docs/learnings.md` (This week's brief + the current experiment) and apply it.** The weekly review (docs/REVIEW.md) updates it every Sunday afternoon.

**Growth rules (docs/GROWTH.md):** every Short gets `firstCommentText` = a short either/or question about the story (e.g. "Would you have kept driving? Yes or no 👇"), and its description ends with "Full 4-story compilation on the channel every Wednesday." The long video's first comment asks which story was scariest (1, 2, 3 or 4).

## 0. Setup (5 min)
```
cd <repo>/creepy-studio && ./setup.sh          # deps, Kokoro voice model, fonts, sound kit
export STUDIO_ENGINE=$PWD/engine PYTHONPATH=$PWD/engine
mkdir -p videos/<YYYY-MM-DD>-<slug> && cd videos/<YYYY-MM-DD>-<slug>
```
Engine: `engine/anim.py` (frame-by-frame SVG animation, character rig `person()`, camera, captions), `engine/env.py` (rooms, windows, lamps, couch, cage/parrot, shadow figure, phone UI), `engine/woods.py` (forest, trunks, tent, campfire, torch beams, deer, beard/hat props). Study `examples/deep_woods/` and `examples/dont_look_back/` first: copy their patterns.

## 1. Pick the theme and 4 new stories
- Read `docs/what-gets-views.md` (packaging rules, theme rotation, seasonal timing) and `docs/used-horror-ideas.md`.
- Take the next theme in the rotation that fits the season (Dec: Christmas/Winter, then late Dec "Scariest of 2026").
- Write 4 stories that differ from EVERY row in used-horror-ideas (setting, threat AND twist). Relatable everyday setting, first-person, fast escalation, a twist ending, one hidden clue. PG-13: no gore, sexual content, self-harm or content aimed at children.

## 2. Scripts + voices
- Write `scripts.py` like the examples: INTRO (2 lines), A/B/C/D (~650–800 words each, 38–48 lines, structure from docs/style-guide.md), OUTRO (1 comment question). Lines are `text` or `(text, pause)` or `(text, pause, speed)`. Use longer pauses before twists.
- Vary narrators: am_michael, af_heart, bm_george (rotate per story).
- `python3 scripts.py` then for each part: `python3 $STUDIO_ENGINE/voice2.py <name> <voice>` (writes <name>_voice.wav + <name>_times.json).
- Total target: 16–20 min. Title format: `4 [Scary|Disturbing|Unsettling] [Everyday Place] Horror Stories Animated` (never "TRUE").
- Sound is automatic in mix.py: original score ducked under the voice, tension swell + silence before each `bass` SFX line (or `SCARES=[...]`), warm voice processing. Put `(0, "sting", 0.8)` in the intro's and outro's SFX. Chapter cards get the sting automatically.

## 3. Animate (the main work)
For each story write `story_<x>.py` with `RED` (scary phrases), `SHOTS` (one per 1–3 lines: `dict(line=i, draw=lambda t,T,c: ..., cam=(z0,cx0,cy0,z1,cx1,cy1), flash=bool, offset=s)`), `BED` and `SFX`.
- **Visual style: follow the Visuals section of docs/style-guide.md** (LOOK + lights on every dark shot, shot grammar with big close-ups and over-the-shoulder shots, foreground framing). Copy patterns from `examples/style_demo/demo.py`.
- Every shot must MOVE: walking, blinking (automatic), arms, head tilt, lip-flap on dialogue (`mouth=c.talk`), monsters approaching (`seg(t,a,b)`), lights flickering, weather, doors opening, camera push/pan.
- Reuse kit pieces; build new set pieces for the new settings (keep the flat cartoon style: thick #100b14 outlines, flat colours, one light source).
- **Always preview** before rendering: `python3 $STUDIO_ENGINE/preview.py story_<x> <x>` → open `prev_<x>.jpg` with the Read tool and fix anything unreadable (characters floating, faces behind captions, monster not visible, text overflow, things hidden by overlays). Captions sit at the bottom ~y 920–1040.
- Intro (4 teaser shots, one per story) and outro (1 shot) modules like the examples.

## 4. Render + sound
```
python3 $STUDIO_ENGINE/run.py story_a a && python3 $STUDIO_ENGINE/mix.py story_a a     # repeat for b, c, d, intro, outro
python3 ../../tools/cards.py titles.json        # titles.json: [{"title":"...","bg_video":"_a_final.mp4","at":5}, ...]
../../tools/assemble.sh long.mp4 _intro_final.mp4 card1.mp4 _a_final.mp4 card2.mp4 _b_final.mp4 card3.mp4 _c_final.mp4 card4.mp4 _d_final.mp4 _outro_final.mp4
```
assemble.sh prints each part's start time: use card1..card4 starts for chapters (first chapter 0:00 Intro).

## 5. Four Shorts (one per story)
- For each story write `short_<x>/s_lines.json` (**~95–110 words, 38–50 s; follow the Shorts rules in docs/style-guide.md**: hook line first, full natural sentences, twist at the end, last line loops into the first; copy examples/shorts/carwash4 for narration AND visuals) and a `story_short.py` that reuses that story's scene functions with portrait-friendly cams (see `examples/deep_woods/short/`). Add `HOOK = {"text": "2-4 WORDS", "red": ["WORD"], "seconds": 2.6}`.
- Voice with speed ×0.97 (copy voice2.py and change `* 0.9` to `* 0.97`), then render portrait: `ANIM_PORTRAIT=1 python3 $STUDIO_ENGINE/run.py story_short s && python3 $STUDIO_ENGINE/mix.py story_short s`, then loudness -14: `ffmpeg -i _s_final.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,alimiter=limit=0.84:level=0" -c:a aac -b:a 192k -movflags +faststart short_<x>.mp4`.
- Shorts 38–50 s.

## 6. Thumbnail
Render one strong frame (single focal point, the scariest moment, high contrast) with `anim.render_frame(mod, shot, t, T, ctx, None, t).save('thumb_frame.png')`, then `python3 ../../tools/thumbnail.py thumb_frame.png thumbnail.jpg "WHITE WORDS" "RED WORDS"` (2–4 words total). Look at it with Read.

**Every Short needs its own portrait thumbnail too (never skip this; a Short went out without one on 2026-12-06).** For each Short render its scariest portrait frame with `ANIM_PORTRAIT=1` and `anim.render_frame(...)` → `short_<x>/thumb_frame.png`, then `python3 ../../tools/thumbnail_short.py short_<x>/thumb_frame.png thumb_<slug>_<n>.jpg "WHITE WORDS" "RED WORDS"` (1080x1920, 2–4 words, the threat's face above the text band). Look at each with Read.

## 7. Quality checks (must pass before posting)
- **Compare against the MINIMUM QUALITY BAR** (top of this file) using `docs/reference/minimum_standard_frames.jpg`. Below the bar = fix or don't post.
- `ffmpeg -v error -i long.mp4 -f null -` decodes cleanly; same for each short.
- Loudness: long ≈ -16 LUFS, Shorts ≈ -14 LUFS, peak below -1 dBFS (`-af ebur128=peak=true`).
- Tile 12 frames of the long video and 4 of each Short and LOOK at them: no blank/black stretches, captions readable, characters visible.
- Long video 15–21 min; Shorts 38–50 s, 1080x1920.
- One thumbnail file exists for the long video AND for each Short (`thumb_<slug>.jpg` + `thumb_<slug>_1..4.jpg`), each under 2 MB.
If a check fails, fix and re-render that part. If it can't be fixed, post nothing and report.

## 8. Upload + schedule
- GitHub refuses files over 100 MB: `../../tools/fit100.sh long.mp4 long_<slug>.mp4` (single-pass re-encode to ~92 MB only if needed; ~5 min).
- File names without spaces: `long_<slug>.mp4`, `thumb_<slug>.jpg`, `short_<slug>_<n>.mp4`, `thumb_<slug>_<n>.jpg`.
- `../../tools/publish.sh <YYYY-MM-DD>-<slug> long_<slug>.mp4 thumb_<slug>.jpg short_<slug>_1.mp4 short_<slug>_2.mp4 short_<slug>_3.mp4 short_<slug>_4.mp4 thumb_<slug>_1.jpg thumb_<slug>_2.jpg thumb_<slug>_3.jpg thumb_<slug>_4.jpg` → force-pushes them to the branch `media` (folder `<tag>/`, replacing last week's files) and prints raw.githubusercontent.com URLs (each should show 200/206). GitHub Releases are NOT allowed from this session type; don't use them.
- Metricool copies each file to its own storage when the post is created, so overwriting the media branch next week is safe. Create all the week's posts in the same run, right after publishing.
- Schedule with Metricool `createScheduledPost`, blogId **7601775**, timezone Australia/Sydney, `autoPublish: true`, `draft: false`. **YouTube only** (no Instagram: on Metricool Free every network counts as a separate post, and only YouTube helps monetisation).
- **Use the full 20 posts a month, never more.** Build `used.json` = posts already published or scheduled per calendar month, counted per network (getScheduledPosts over this month and next month; count `len(providers)` for PUBLISHED/PENDING posts, skip failed). Then `python3 ../../tools/quota.py <next Monday YYYY-MM-DD> used.json` prints exactly which slots to fill: Wed 16:00 = long video, Mon/Tue/Thu/Fri 16:00 = Shorts (best days first: Thu, Fri, Tue, Mon). Normally that's all 5 slots; in months with 5 Wednesdays it drops a Short or two. Schedule exactly those slots, in story order (Short 1 = story with the strongest hook goes first on the earliest Short slot).
- If a Short slot isn't used, keep that Short's file anyway (it stays in the media branch for the week).
  - Long video: providers `[{"network":"youtube"}]`, media `[long URL]`, `videoThumbnailUrl` = thumbnail URL (if Metricool rejects it with VIDEO_THUMBNAIL_NOT_APPLICABLE, retry without it), text = description, `youtubeData: {"title": ..., "type": "video", "privacy": "public", "madeForKids": false, "isAiGeneratedContent": true, "category": "FILM_ANIMATION", "tags": [...]}`.
  - Each Short: providers `[{"network":"youtube"}]`, media `[short URL]`, **`videoThumbnailUrl` = that Short's `thumb_<slug>_<n>.jpg` URL (required)**, `youtubeData: {"title": "<≤50 chars, one emoji max>", "type": "short", "privacy": "public", "madeForKids": false, "isAiGeneratedContent": true, "category": "FILM_ANIMATION"}`, `firstCommentText` = the pinned-comment question.
  - Thumbnails: if Metricool rejects a post with VIDEO_THUMBNAIL_NOT_APPLICABLE, schedule it again without `videoThumbnailUrl`, and in the final message list each post that went out without a thumbnail with its thumbnail's raw URL and the YouTube Studio steps (Content → Shorts → the Short → Details → Thumbnail → Upload file → Save), so Eddie can add it by hand. Never drop a thumbnail silently.
  - Long description: a keyword-rich first line (setting + "horror stories animated"), an engagement question, chapters, "These stories are fictional. Animated horror stories.", 4–6 hashtags. Short descriptions: one teaser line + "Full video on the channel." + "This story is fictional." + #shorts #horror #scarystories.
- **Instagram (free, every Short):** after the Metricool posts, queue each scheduled Short for Instagram @creepystudio124 at the same time as its YouTube slot: from the repo root, `python3 tools/queue_reel.py --channel creepystudio --id cs-<YYYY-MM-DD>-<slug>-<n> --video <short file> --cover <its thumb jpg> --post-at <slot, ISO with +11:00/+10:00> --title "<Short title>" --caption "<teaser line + 'This story is fictional.' + at most 5 hashtags>" --first-comment "<pinned question>" --full-video <this week's long video URL once it is live, else last week's>`. It copies the files to the `media-creepystudio` branch (kept, unlike `media`) and the "Post Reels and Shorts" workflow posts them with the AI label. Don't add `--youtube` while Metricool does YouTube (that would upload twice).
- After scheduling, call `getScheduledPosts` for the week and confirm every planned post is there, and that no month goes over 20.

## 9. Record + report
- Append the 4 new rows to `docs/used-horror-ideas.md`; add a line to `docs/log.md` (date, title, theme, 4 Short titles, release tag).
- Commit and push the new `videos/<...>/` code (NOT the .mp4/.wav/.png files; .gitignore covers them) and the docs.
- Final message (SendUserMessage): the week's titles and post times (1 long + up to 4 Shorts) and how many of the month's 20 posts are used, the thumbnails (long + each Short), any post that went out without a thumbnail, anything that went wrong. Keep it short and plain.
- Also pull last week's numbers from Metricool (views, watch minutes, subscribers gained via getAnalyticsDataByMetrics, brand 7601775) and add one line to `docs/log.md`; if a theme clearly outperformed, prefer similar themes next week.
