# Weekly performance review (runs Sunday ~14:50 Sydney, before the 18:37 production run)

Goal: learn from real numbers every week and feed the lessons into next week's videos — without ever breaking Eddie's fixed decisions.

## Fixed decisions (never change these, whatever the data says)
- Minimum quality bar = car wash Short v4 (see PLAYBOOK.md). Quality can only go UP.
- Fully animated, original stories; never repeat docs/used-horror-ideas.md; PG-13; AI/synthetic flagged; not made for kids; titles never say "TRUE".
- Never use OpenArt. YouTube only. Exactly the 20 free Metricool posts per month (tools/quota.py).
Anything else may be tuned with evidence, **including the narration style** (v4's style is the starting default; test changes as experiments and tell Eddie in the report when it changes). Tunable: themes, settings, threat types, hooks, titles, thumbnails, story length within the rules, pacing, music level, shot mix, posting time within quota) may be tuned.

## Data sources (everything must stay FREE — Eddie won't pay for tools)
- **Windsor.ai (free trial only):** per-video stats, retention, comments (connector "youtube", account 155287, last 30 days). Never upgrade or enter payment. When the trial ends it stops working — that's expected.
- **Metricool Free (always available):** channel-wide daily numbers — YTEV01 subscribers, YTEV02 daily views, YTEV05/YTEV06 subs gained/lost (one row per day) — and the video list with publish times (YTVP17 title, YTVP02 published, over a wide date range). Per-video view fields come back empty on the free plan.
- **Metricool-only method:** line up each day's channel views and subscribers gained against what was published that day and the 2 days after. A video "owns" the views of its first 72 h unless another post landed in that window (then split them evenly and mark it "shared"). Spikes (e.g. 3,688 views on 2026-11-11) point to the winner. Treat these as estimates; only promote a lesson to the rules after it shows up at least twice.

## Steps
1. **Pull data** from Metricool (brand 7601775, timezone Australia/Sydney) for the last 28 days and the last 7 days:
   - per video (connector "all videos"): YTVV17 title, YTVV02 published, YTVV05 url, YTVV06 views, YTVV07 watch minutes, YTVV08 avg view duration, YTVV09 likes, YTVV11 comments, YTVV12 shares
   - channel: YTEV01 subscribers, YTEV05 gained, YTEV06 lost, YTEV02 views; traffic sources YTTS01/YTTS02
2. **Update `docs/metrics.csv`** (one row per video per review date: date, title, type short/long, published, views, watch_min, avg_view_s, likes, comments, shares, plus the video's tags from docs/used-horror-ideas.md: setting, threat, format, title style, length).
3. **Score each video** against the channel's own median of the same type (Shorts vs long):
   - Shorts: views, avg view duration ÷ length (≈ % viewed), **shares per 1k views** (the engagement score; likes count least, see ../../save-and-send.md), comments per 1k views.
   - Instagram: read `stats/instagram.md` (the Sunday scoreboard): rank by (saves + sends) per 1k views and follows per Reel; copy the format of the top Reels.
   - Long: views, avg view duration, watch minutes, subs gained in the 7 days after posting.
   Mark top and bottom performers. Videos younger than 72 h are "too early" — note them, don't judge them.
4. **Find patterns** (only claim a pattern with ≥ 3 videos on each side, or one huge outlier marked "hunch"): settings, threat types, hook styles, title wording, thumbnail words, length, posting day, music/sound choices, shot mix. Read a few comments if available to see what viewers reacted to.
5. **Run the experiment loop** in `docs/learnings.md`:
   - Close last week's experiment: compare its videos with the baseline, write the result (win / loss / unclear) and the numbers.
   - Promote a WIN (seen at least twice) into the rules: edit `docs/style-guide.md` or `docs/what-gets-views.md`, and record exactly what changed and why in the changelog of learnings.md (so it can be undone).
   - Retire a LOSS.
   - Pick ONE new experiment for the coming week (change one thing only, e.g. "titles as a question", "hook text names the threat", "rural settings", "Short length 45–50 s"), say which of the week's videos test it and what result would count as a win.
6. **Write "This week's brief"** at the top of `docs/learnings.md` (≤ 12 lines): what to do more of, what to avoid, the experiment to run, any theme suggestion. The production run reads this before writing stories.
7. Commit `docs/metrics.csv`, `docs/learnings.md` and any rule edits; push to main.
8. Send Eddie a short plain-English report (SendUserMessage): subscribers now and gained this week, best and worst video with one-line reasons, progress toward monetisation (1,000 subs + 4,000 watch hours or 10M Shorts views in 90 days; note the 500-sub early tier), last experiment's result, this week's experiment. Use a small table. No jargon.

## Guardrails
- One experiment at a time; never change more than 2 rules in a week.
- Never lower quality, length below the style guide's minimum, or any fixed decision.
- If Metricool data is missing or looks broken, write that in learnings.md, change nothing, and tell Eddie.
