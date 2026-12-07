#!/usr/bin/env python3
"""Free YouTube uploader (YouTube Data API v3), run by GitHub Actions from the same queue as Instagram.

Queue items with "platform": "youtube" are uploaded when due:
  id, platform="youtube", channel ("oddarchive" | "creepystudio"), post_at, video_url (public mp4),
  title, description, tags [..], category_id ("27" Education, "24" Entertainment, "1" Film),
  thumbnail_url (optional JPEG), made_for_kids (false), privacy ("public")
Secrets: YT_CLIENT_ID, YT_CLIENT_SECRET (one Google OAuth client) and one refresh token per channel:
  YT_REFRESH_ODDARCHIVE, YT_REFRESH_CREEPY.
Every upload declares altered/synthetic content (AI) via status.containsSyntheticMedia.
Note: until Google approves the project's API audit, YouTube keeps API uploads private.
Quota: 10,000 units/day per project, an upload costs ~1,600, so about 6 uploads a day.
"""
import datetime as dt, json, os, sys, tempfile, urllib.error, urllib.parse, urllib.request

CHANNELS = {"oddarchive": "YT_REFRESH_ODDARCHIVE", "creepystudio": "YT_REFRESH_CREEPY"}


def http(req, timeout=300):
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return r, (json.loads(body) if body else {})
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"YouTube API {e.code}: {e.read().decode()[:400]}")


def access_token(channel):
    refresh = os.environ.get(CHANNELS[channel], "").strip()
    if not refresh:
        return None
    data = urllib.parse.urlencode(dict(
        client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
        refresh_token=refresh, grant_type="refresh_token")).encode()
    _, j = http(urllib.request.Request("https://oauth2.googleapis.com/token", data=data))
    return j["access_token"]


def download(url, suffix):
    f = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    with urllib.request.urlopen(url, timeout=300) as r:
        f.write(r.read())
    f.close()
    return f.name


def upload(tok, item):
    path = download(item["video_url"], ".mp4")
    size = os.path.getsize(path)
    meta = {
        "snippet": {"title": item["title"][:100], "description": item.get("description", ""),
                    "tags": item.get("tags", []), "categoryId": item.get("category_id", "27")},
        "status": {"privacyStatus": item.get("privacy", "public"),
                   "selfDeclaredMadeForKids": bool(item.get("made_for_kids", False)),
                   "containsSyntheticMedia": True},
    }
    init = urllib.request.Request(
        "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        data=json.dumps(meta).encode(), method="POST",
        headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    r, _ = http(init)
    loc = r.headers["Location"]
    with open(path, "rb") as fh:
        put = urllib.request.Request(loc, data=fh.read(), method="PUT",
                                     headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"})
    _, video = http(put, timeout=900)
    vid = video["id"]
    if item.get("thumbnail_url"):
        try:
            jpg = download(item["thumbnail_url"], ".jpg")
            req = urllib.request.Request(
                f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",
                data=open(jpg, "rb").read(), method="POST",
                headers={"Authorization": f"Bearer {tok}", "Content-Type": "image/jpeg"})
            http(req)
        except RuntimeError as e:
            print("  thumbnail not set (channel may need phone verification):", e)
    return vid, video.get("status", {}).get("privacyStatus", "")


def main():
    path = sys.argv[1]
    check = "--check" in sys.argv
    queue = json.load(open(path, encoding="utf-8"))
    now = dt.datetime.now(dt.timezone.utc)
    failed = False
    tokens = {}
    if check:
        for ch, var in CHANNELS.items():
            if os.environ.get("YT_CLIENT_ID") and os.environ.get(var):
                try:
                    access_token(ch)
                    print(f"YouTube login OK: {ch}")
                except RuntimeError as e:
                    print(f"YouTube login FAILED: {ch}: {e}")
                    failed = True
            else:
                print(f"YouTube login missing: {ch}")
    for item in queue:
        if item.get("platform") != "youtube" or item.get("video_id"):
            continue
        ch = item.get("channel", "oddarchive")
        if not os.environ.get("YT_CLIENT_ID") or not os.environ.get(CHANNELS.get(ch, ""), ""):
            print(f"{item['id']}: no YouTube login configured for {ch}, skipped")
            continue
        due = dt.datetime.fromisoformat(item["post_at"]) <= now
        print(f"{item['id']} YouTube/{ch}: {'DUE' if due else 'waiting'} ({item['post_at']})")
        if not due or check:
            continue
        try:
            tokens.setdefault(ch, access_token(ch))
            vid, privacy = upload(tokens[ch], item)
        except (RuntimeError, KeyError) as e:
            print("  FAILED:", e)
            failed = True
            continue
        item.update(posted_at=now.isoformat(timespec="seconds"), video_id=vid,
                    url=f"https://youtube.com/shorts/{vid}", privacy_result=privacy)
        print("  uploaded:", item["url"], f"({privacy})")
        json.dump(queue, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
