# Instagram poster (free, no third-party tools)

GitHub Actions posts the Reels in `queue.json` to Instagram with the official Instagram API, every 30 minutes, once they are due.

- **Token:** repository secret `IG_TOKEN` (long-lived Instagram user token from your own Meta app, "API setup with Instagram login"). It lasts 60 days: generate a new one in the Meta app and replace the secret.
- **Add a Reel:** append an item to `queue.json` (public `video_url` + `cover_url` JPEG, `caption` with at most 5 hashtags, `first_comment`, `post_at` with a time-zone offset). Posted items get `media_id` and `permalink` written back.
- **Check the token:** Actions → Post Instagram Reels → Run workflow → tick "check only".
- Every Reel is posted with Instagram's AI label (`is_ai_generated`).
- Media files live on the `media-oddarchive` branch of AI-Reels-Studio/ai-reels (raw.githubusercontent.com links).

## Queue a new Reel (both platforms, one command)

`tools/queue_reel.py` uploads the video + cover to the channel's media branch and adds the Instagram item and the YouTube item to this queue (see `python3 tools/queue_reel.py -h`). Creepy Studios YouTube stays on Metricool for now, so it only adds the YouTube item there with `--youtube`.
Accounts: `oddarchive124` (secret `IG_TOKEN`) and `creepystudio124` (secret `IG_TOKEN_CREEPY`); the check run prints "Instagram login OK" for each.

## YouTube (same queue)

`tools/yt_post.py` uploads queue items that have `"platform": "youtube"` when they are due, with the AI (altered or synthetic) label on.

```json
{"id": "oa-05-slug-yt", "platform": "youtube", "channel": "oddarchive",
 "post_at": "2026-12-10T14:00:00+11:00", "video_url": "https://raw.githubusercontent.com/...mp4",
 "title": "...", "description": "...", "tags": ["history"], "category_id": "27",
 "thumbnail_url": "https://raw.githubusercontent.com/...jpg", "made_for_kids": false, "privacy": "public"}
```

`channel` is `oddarchive` or `creepystudio`. Secrets: `YT_CLIENT_ID`, `YT_CLIENT_SECRET` (one Google OAuth client), `YT_REFRESH_ODDARCHIVE`, `YT_REFRESH_CREEPY`.
A channel with no refresh token is skipped. Until Google approves the project's free API audit, YouTube keeps API uploads private.
Quota: about 6 uploads a day for the whole project.

## Trial Reels and "full story" links (from 2026-12-07)
- `--trial auto` on `tools/queue_reel.py` posts the Instagram Reel as a **Trial Reel**: Instagram shows it to non-followers first and shares it with followers automatically if it performs well (`trial_params.graduation_strategy = SS_PERFORMANCE`; `--trial manual` = graduate it yourself in the app). If the account can't use Trial Reels yet, `ig_post.py` posts it as a normal Reel. Use it for a second hook version of a story, or to test a new format on cold viewers.
- `--full-video <URL>` puts "▶ Full story: <URL>" as the first line of the YouTube description, so every Short leads to the long video.
- Captions: first line = the words people would search, 3–5 niche hashtags, no watermarks, AI label (automatic).
