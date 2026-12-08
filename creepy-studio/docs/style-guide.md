# Creepy Studio style guide (from the top animated-horror channels, 2026-12-05)

We copy the *conventions* that make the big channels work, never their characters, art, names, logos, music or stories.

## What the leaders do
- **Llama Arts** (~2.6M subs): first-person stories animated as cartoons and collected into long compilations; its biggest video is a ~53-minute compilation (~23M views). Stories open on something ordinary, the first wrong thing appears about a quarter of the way in, they end without explaining the wrong thing, and they use 2–6 quoted lines. The narrator *remembering* drives the story.
- **IamRocker** (~1.2M subs): a weekly ~20-minute compilation in one fixed series format ("3 … HORROR STORIES ANIMATED") set in ultra-relatable everyday places; the consistent format builds anticipation.
- **Mr. Nightmare** (7M+ subs, narration): ~99% of views from long multi-story compilations averaging ~24 min; 3–4 stories per video keeps pacing fast.
- Sound: a quiet ambient bed under the voice, effects only on meaningful story events, a short musical identity at the start and end, and never an impact on top of a key word. Slow narration with room for silence before a scare.
- Thumbnails: one focal point, high contrast, implied action. Avoid "horror bait" (giant open mouths, red arrows, buzzwords like "shocking").

## Minimum standard
The car wash Short v4 (examples/shorts/carwash4, docs/reference/minimum_standard_frames.jpg) is the minimum VISUAL quality for ALL videos, long-form and Shorts: characters, depth blur, lighting, detailed monsters, framing. See the checklist at the top of PLAYBOOK.md.

## Our rules (apply every week)
**Format**
- One long video a week, **16–20 minutes**: short cold-open intro (4 teaser shots), 4 stories of ~4–5 min each with chapter cards, short outro question.
- Title: `4 [Scary|Really Scary|Disturbing|Unsettling] [Everyday Place] Horror Stories Animated`. Same series format every week. Never "TRUE" (our stories are fiction; the description says so).

**Story structure (each story, 650–800 words)**
1. Line 1 = hook (the strangest specific detail, ≤ 15 words).
2. Then step back to the ordinary: who I was, the job/place, a normal detail.
3. First wrong thing ~25% in. Escalate in 3 beats, each stranger than the last.
4. 2–6 short quoted lines of dialogue.
5. Twist near the end; the ending does **not** explain the wrong thing. One hidden clue early.
6. First person, past tense, plain words, short sentences. The narrator is remembering.

**Narration**
- Kokoro at 0.9 speed (already), longer pauses (0.6–1.0 s) before reveals, slower last line (speed 0.88–0.92).
- Voices: am_michael (default male), af_heart (female narrators), bm_george (variety). Match narrator to the story's "I".
- The mixer warms the voice automatically (low boost, compression, slight room).

**Sound**
- Original procedural score on every story (engine/music.py via mix.py): drone + minor pads + sparse piano, ducked under the voice; it builds tension before each `bass` SFX line and drops to silence right before the hit. Mark extra scare lines with `SCARES = [...]` if needed.
- Channel sting (`kit/sting.wav`, three falling notes) on: the intro's first line, every chapter card, and the outro.
- SFX only on story events (knocks, doors, footsteps, phones). Max ~1 effect every 10 s. Never over a key word.
- Ambience bed per setting (room / wind / hum / rain).

**Visuals (engine v2, see examples/style_demo/demo.py for a working reference)**
- The engine now adds a film look to every frame (engine/look.py): colour grade, light pools, bloom, vignette, grain. Set `LOOK = "night"` (or day / dusk / interior / cctv / dread) at the top of each story module, and override per shot with `look=`. Use `"dread"` for the reveal shot.
- **Light every night/indoor shot** with `lights=[(x, y, radius, colour, strength), ...]` (world coords, or a function of t). One main light source per shot (torch, lamp, phone screen, TV, moon, window), plus at most one weak fill. Darkness should hide things; the light shows the viewer where to look. Under-light faces with a torch/phone for fear.
- **Shot grammar** (every story): roughly 25% wide establishing shots, 45% medium/close shots where the narrator is BIG (head + shoulders, `g(person(...), x, y, 1.8–2.4)`), 15% over-the-shoulder shots (`back=True`, character large in a lower corner, threat small in the distance), 15% inserts/close-ups (hands, phone screen, door handle, eyes). Never more than 2 wide shots in a row. Reaction close-up after every strange event.
- **Depth**: every exterior uses `forest(..., fg=True)` or other dark foreground framing on at least a third of shots; characters get contact shadows automatically; put something in front of and behind the character.
- **Depth of field:** scene functions should return `(background, foreground)`: the background is rendered soft (camera blur, `DOF = 2.5` default, per shot `dof=`) and the characters/props stay sharp. Put walls, skies, windows and distant things in the background; people, monsters, hands and the key prop in the foreground.
- **Soft materials:** foam, smoke, fog and glow use gradient blobs (`radialGradient` in `DEFS`), never hard flat circles. Fabrics get a pattern (tartan, stripes) clipped to the shape plus a fold shadow.
- **Monsters need detail at close range:** shading, sunken eyes, creases, hair/texture, not a flat oval with dots (see `pressed_face` in examples/shorts/carwash3).
- Characters (rig v2, engine/rig2.py): big-head cartoon proportions, cel shading with a rim light, volume hair with a highlight, hoodie with pocket/zip, mitten hands with thumbs. Faces in close-ups sit above the caption line (caption ≈ 65% down the frame in Shorts). Old rig: `person_v1`.
- Characters: the rig has bigger heads, shaded faces, eyebrows and expressive eyes. Use `face="worried"/"scared"/"angry"/"smile"/"sleep"` and `look=(x, y)` so the eyes point at the threat. Give the threat glowing eyes or a silhouette; reveal it slowly over 2–3 shots before the flash.
- Something moves in every shot (walk, breathing, head tilt, light flicker, fog drift, camera push). Scare shots: `flash=True` (adds camera shake automatically), max 3–4 per story.
- Night scenes must still have a readable focal point: check previews (preview.py now shows the final look) and raise `amb` (e.g. `look=dict(base="night", amb=0.55)`) if anything important is unreadable.
- Captions: big bold white with red keywords (automatic).

**Shorts (reference: examples/shorts/carwash4). Narration below is the current default; the weekly review may change it based on results (Eddie disliked the choppy "cold open" cut on 2026-12-05, so only retry that with strong evidence).**
- **Length 38–50 s**, about 95–110 words: a complete little story in full, natural sentences (no choppy fragment lists).
- **Line 1 = hook:** the strangest specific detail, said plainly (e.g. "The handprint appeared halfway through the car wash."). Then step back to the ordinary set-up, escalate one beat at a time, pause before the twist, and finish on a short line that loops back into line 1.
- Hook text on screen for the first ~2.6 s asks the question (e.g. "WHOSE HAND IS THAT?").
- One hidden clue early (rear window, mirror, reflection) for rewatches and comments.
- Visual: a new shot or strong push-in every ~3 s; the narrator's face appears early; close-ups sit above the caption line; Shorts use `LOOK = dict(base="night", amb=0.5)` so nothing is murky.
- No outro and no trailing silence after the last line.

**Thumbnails**
- Render with `anim.render_frame` (so the thumbnail gets the same lighting/grade). The scariest moment, one focal point (the threat facing the viewer or the victim), high contrast, 2–4 words (white + one red), no arrows, no exaggerated mouths.

## Platform research rules (from 2026-12-07, see research-2026-12.md / research/what-gets-views-2026-12.md)
While `creepy-studios/retention-test.md` is running, its rules win on Short structure and timing; everything below applies on top.
1. **Judge videos by engaged views, viewed-vs-swiped and avg % viewed** at 48 h, never by the public view count (public views count from the first frame since 24 Aug 2026; money and YPP use engaged views).
2. **Shorts open on the threat or strangest image, with sound, at 0.0 s.** No "normal life" set-up line. Target 28–35 s (under 30 s gets the most reach and clicks to long videos), seamless loop.
3. **End Shorts on a question viewers can answer** (a choice, a guess, yes/no), and put the same question in the first comment. No "subscribe" lines.
4. **Bridge every Short to the newest long video:** queue with `--full-video <long URL>` (first description line "▶ Full story: …") and end on an open question the long video answers. Eddie sets the Related video in YouTube Studio when he can (no API field for it).
5. **Long videos: the title + thumbnail promise one thing and the first 30 s delivers it.** Chapters on every long video, 8+ min. Eddie runs YouTube Studio "Test & Compare" (up to 3 thumbnails/titles) on each long video when he can; it is optional and free.
6. **Titles name a specific threat or legend and a specific place** (a named thing beats a generic "scary story"); still never "TRUE" for fiction, still varied per originality-rules.md.
7. **Instagram:** write the caption's first line with the words people would search ("scary doorbell story", "weird history"), 3–5 niche hashtags, no other-app watermarks, AI label on. Write stories people want to send to a friend. Use Trial Reels (`--trial auto`) for a second hook version of a story.

## Save and send rules (from 2026-12-08)
Every Reel also follows `../../save-and-send.md`: score by saves + sends (not likes), one save/send ask at the end of the Instagram caption (Creepy Studios: a send that fits the story), captions talk to the viewer, chapter tracker with a hidden last chapter in long videos.
