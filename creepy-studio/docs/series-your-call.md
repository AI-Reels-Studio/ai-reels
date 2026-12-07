# "Your Call" interactive horror series (Creepy Studios, from Dec 2026)

**Why:** the biggest horror uploads of Nov–Dec 2026 are interactive POV stories where each part ends on a choice and the parts are then compiled into one "Full Story" video with chapters (2.0–2.6M views in 3 weeks each; see docs/research-2026-12.md). Choices give viewers something to comment, and comments are a ranking signal on both YouTube and Instagram. A series also gives people a reason to subscribe and a ready-made long video (watch hours).

We copy the *format*, never another channel's name, story, characters or look. Don't call it "What Would You Do?" (a channel already uses that name). Our series name: **Your Call**.

## Shape of one series
- **5 parts**, one brand-new premise per series (log it in used-horror-ideas.md as one row, format "Your Call series"). Second person: "you" are the character. Everyday setting + one threat.
- **Each part = one Short / Reel**, following the Shorts rules in force (while `creepy-studios/retention-test.md` is running, its rules win: 28–35 s, no set-up line, threat + sound at 0.0 s, loop where possible).
- **Each part ends on a two-way choice**, spoken as the last line and shown on screen for the final ~2 s: `A: OPEN IT · B: HIDE` (2 words per option). The last line still flows back into line 1 where it can.
- **First comment** = the choice as a question: "A: open the door, or B: hide in the bathroom? 👇".
- **Part 2–5 open in action** with the result of the last vote shown as 2–3 words of on-screen text at 0.0 s ("YOU CHOSE B"), never a recap line in the narration.
- **Which branch wins:** majority of A/B comments on the previous part at 48 h (Windsor youtube connector comment_text, plus Instagram comments if readable). Tie or under 5 votes: take the scarier branch. Say in the pinned comment of the next part how the vote went ("62% of you chose B").
- **Titles:** `<Series title> · Part N: <the choice as a short question>` (≤ 50 chars incl. one emoji), e.g. "The Intercom · Part 2: Answer It? 📞". For originality_check.py this counts as the "question" shape; series parts may follow each other, but the standalone Short posted next to a part must use another shape.
- **Thumbnail/cover:** same layout across a series (series badge "YOUR CALL" top-left, part number), the threat changes each part.
- **Cadence:** one part every 2–3 days in the normal Short slots, so a series runs ~2 weeks. Never more than one series running at once; normal standalone Shorts fill the other slots.

## The "Full Story" long video (after part 5)
- Title: `<Series title>: The Full Story (All 5 Parts) | Your Call` + chapters (one per part, named by the choice).
- **Landscape 1920x1080, 8–12 min** (8+ min for mid-roll ads). Not stitched Shorts (originality rule 6): re-render the scenes with landscape cams, add the connective scenes between parts, and **show the branch not taken** after each choice ("If you'd opened it…"), so the long video has real new material.
- Ends on one final choice for the comments ("Would you have made it out?").
- When it is live, every Short of the series gets queued/edited with `--full-video <long URL>` (first line of the description: "▶ Full story: …"). Eddie sets each Short's Related video to it in YouTube Studio (no API for that field).

## Checklist per part
1. Story beat + choice written; branch choice recorded in `creepy-studios/series/<slug>/votes.md`.
2. Build with the normal pipeline + originality gate (`originality_check.py cs …`).
3. Queue: `python3 tools/queue_reel.py --channel creepystudio … --first-comment "A: … or B: …? 👇"` (Instagram; add `--trial auto` for a second hook version, see instagram/README.md). YouTube via Metricool until the API audit passes.
4. At 48 h: count votes, log them, log retention numbers in retention-test.md while the test runs.
