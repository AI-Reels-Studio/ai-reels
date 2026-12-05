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

**Visuals**
- Same flat cartoon look every week (thick dark outlines, flat colours, one light source per scene, dark lower third for captions).
- Something moves in every shot. Faces readable. Scare reveals get a white flash + push-in; use at most 3–4 flashes per story.
- Night scenes still need a readable focal point (backlight the threat).
- Captions: big bold white with red keywords (already in the engine).

**Shorts**
- 45–58 s, hook text on screen for the first 2.6 s, the story's single best moment, ending that loops to the start, the channel sting under the final hit.

**Thumbnails**
- The scariest moment, one focal point (the threat facing the viewer or the victim), high contrast, 2–4 words (white + one red), no arrows, no exaggerated mouths.
