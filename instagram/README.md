# Instagram poster (free, no third-party tools)

GitHub Actions posts the Reels in `queue.json` to Instagram with the official Instagram API, every 30 minutes, once they are due.

- **Token:** repository secret `IG_TOKEN` (long-lived Instagram user token from your own Meta app, "API setup with Instagram login"). It lasts 60 days: generate a new one in the Meta app and replace the secret.
- **Add a Reel:** append an item to `queue.json` (public `video_url` + `cover_url` JPEG, `caption` with at most 5 hashtags, `first_comment`, `post_at` with a time-zone offset). Posted items get `media_id` and `permalink` written back.
- **Check the token:** Actions → Post Instagram Reels → Run workflow → tick "check only".
- Every Reel is posted with Instagram's AI label (`is_ai_generated`).
- Media files live on the `media-oddarchive` branch of AI-Reels-Studio/ai-reels (raw.githubusercontent.com links).
