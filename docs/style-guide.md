# Creepy Studio style guide (from the top animated-horror channels, 2026-12-05)

We copy the *conventions* that make the big channels work, never their characters, art, names, logos, music or stories.

## What the leaders do
- **Llama Arts** (~2.6M subs): first-person stories animated as cartoons and collected into long compilations; its biggest video is a ~53-minute compilation (~23M views). Stories open on something ordinary, the first wrong thing appears about a quarter of the way in, they end without explaining the wrong thing, and they use 2–6 quoted lines. The narrator *remembering* drives the story.
- **IamRocker** (~1.2M subs): a weekly ~20-minute compilation in one fixed series format ("3 … HORROR STORIES ANIMATED") set in ultra-relatable everyday places; the consistent format builds anticipation.
- **Mr. Nightmare** (7M+ subs, narration): ~99% of views from long multi-story compilations averaging ~24 min; 3–4 stories per video keeps pacing fast.
- Sound: a quiet ambient bed under the voice, effects only on meaningful story events, a short musical identity at the start and end, and never an impact on top of a key word. Slow narration with room for silence before a scare.
- Thumbnails: one focal point, high contrast, implied action. Avoid "horror bait" (giant open mouths, red arrows, buzzwords like "shocking").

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

**Shorts (refined 2026-12-05 from research on the most-viewed Shorts/Reels/TikToks; reference: examples/shorts/carwash2)**
- **Length 25–35 s** (about 60–75 words of narration at Short speed). The most-viewed Shorts are short (median ~22 s, 70% under 30 s); a story needs a little more, so cut everything that is not a beat.
- **Payoff first:** the first frame is the scariest / strangest image of the story (cold open), with no intro. Spoken hook starts at 0.2 s and describes that image. The twist stays hidden.
- **A face inside 3 s:** cut to the narrator's frightened face (big, lit) by ~1.7 s.
- **A new visual every 2–3 s** (new shot or a strong push-in); split long lines into two shots with `offset=`.
- **Works on mute:** every beat must be readable from the picture + 3-word captions alone. Mark the key nouns red.
- **Loop:** the last line must flow into the first line (e.g. ends "Look at the windscreen." → restarts "There was a face on my windscreen."). No outro, no trailing silence (last pause ≤ 0.1 s).
- **Readable, not murky:** Shorts use `LOOK = dict(base="night", amb=0.5+)`; the subject fills the frame (close-ups and medium shots, not wides).
- Hook text (2–3 words, top of frame, first 2.2 s) names the setting or the question, not the twist.
- One hidden clue early (rear window, mirror, reflection) for rewatches and comments.

**Thumbnails**
- Render with `anim.render_frame` (so the thumbnail gets the same lighting/grade). The scariest moment, one focal point (the threat facing the viewer or the victim), high contrast, 2–4 words (white + one red), no arrows, no exaggerated mouths.
