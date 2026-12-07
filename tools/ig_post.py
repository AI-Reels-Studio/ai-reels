#!/usr/bin/env python3
"""Free Instagram Reel poster (Instagram API with Instagram Login), run by GitHub Actions.

  python3 tools/ig_post.py instagram/queue.json          # post every queued Reel that is due
  python3 tools/ig_post.py instagram/queue.json --check  # only check the token and list what is due

IG_TOKEN (repository secret) is a long-lived Instagram user token for the account.
Each queue item: id, post_at (ISO 8601 with offset), video_url, cover_url (public JPEG or ""),
caption, first_comment, optional trial ("SS_PERFORMANCE" or "MANUAL"), and once posted: posted_at, media_id, permalink (written back by this script).
Instagram publishes immediately, so the schedule comes from post_at + the workflow's cron.
"""
import datetime as dt, json, os, sys, time, urllib.error, urllib.parse, urllib.request

# One token + Instagram user id per account. Odd Archive keeps the original IG_TOKEN / IG_USER_ID.
ACCOUNTS = {
    "oddarchive124": ("IG_TOKEN", "IG_USER_ID"),
    "creepystudio124": ("IG_TOKEN_CREEPY", "IG_USER_ID_CREEPY"),
}
TOKEN = os.environ.get("IG_TOKEN", "").strip()
# Instagram-Login tokens start with "IG" and use graph.instagram.com; tokens from the
# Unified/Facebook login (system-user tokens, start with "EA") use graph.facebook.com.
API = ("https://graph.instagram.com/v23.0" if TOKEN.startswith("IG")
       else "https://graph.facebook.com/v23.0")
IG_USER_ID = os.environ.get("IG_USER_ID", "")


def use_account(name):
    """Switch TOKEN / API / IG_USER_ID to the queue item's account. Returns False if not configured."""
    global TOKEN, API, IG_USER_ID
    tok_var, id_var = ACCOUNTS.get(name, ACCOUNTS["oddarchive124"])
    TOKEN = os.environ.get(tok_var, "").strip()
    IG_USER_ID = os.environ.get(id_var, "")
    API = ("https://graph.instagram.com/v23.0" if TOKEN.startswith("IG")
           else "https://graph.facebook.com/v23.0")
    return bool(TOKEN)


def call(method, path, **params):
    params["access_token"] = TOKEN
    q = urllib.parse.urlencode(params)
    if method == "GET":
        req = urllib.request.Request(f"{API}/{path}?{q}")
    else:
        req = urllib.request.Request(f"{API}/{path}", data=q.encode(), method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Instagram API {e.code}: {e.read().decode()[:400]}")


def whoami():
    if API.startswith("https://graph.instagram.com"):
        return call("GET", "me", fields="user_id,username")
    if not IG_USER_ID:
        raise RuntimeError("Instagram user id not set for this account")
    me = call("GET", IG_USER_ID, fields="username")
    me["user_id"] = IG_USER_ID
    return me


def post(uid, item):
    params = dict(media_type="REELS", video_url=item["video_url"], caption=item["caption"],
                  share_to_feed="true", is_ai_generated="true")
    if item.get("cover_url"):
        params["cover_url"] = item["cover_url"]
    if item.get("trial"):
        # Trial Reel: shown to non-followers first. SS_PERFORMANCE = Instagram shares it with
        # followers automatically if it does well; MANUAL = graduate it in the app.
        params["trial_params"] = json.dumps({"graduation_strategy": item["trial"]})
    try:
        cid = call("POST", f"{uid}/media", **params)["id"]
    except RuntimeError as e:
        if "trial_params" in params and "trial" in str(e).lower():
            # Trial Reels not available for this account: post it as a normal Reel instead.
            print("Trial Reel not accepted; posting as a normal Reel")
            params.pop("trial_params")
            cid = call("POST", f"{uid}/media", **params)["id"]
            return finish(uid, cid, item)
        if "is_ai_generated" not in str(e):
            raise
        # API version without the AI-label field: keep the disclosure in the caption instead.
        print("AI label field not accepted; disclosing AI use in the caption")
        params.pop("is_ai_generated")
        params["caption"] = params["caption"] + "\n\nMade with AI (animation and voice)."
        cid = call("POST", f"{uid}/media", **params)["id"]
    return finish(uid, cid, item)


def finish(uid, cid, item):
    for _ in range(90):
        st = call("GET", cid, fields="status_code,status")
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"processing failed: {st}")
        time.sleep(10)
    else:
        raise RuntimeError("timed out waiting for Instagram to process the video")
    mid = call("POST", f"{uid}/media_publish", creation_id=cid)["id"]
    link = call("GET", mid, fields="permalink").get("permalink", "")
    if item.get("first_comment"):
        try:
            call("POST", f"{mid}/comments", message=item["first_comment"])
        except RuntimeError as e:
            print("first comment failed:", e)
    return mid, link


def main():
    path = sys.argv[1]
    check = "--check" in sys.argv
    queue = json.load(open(path, encoding="utf-8"))
    now = dt.datetime.now(dt.timezone.utc)
    failed = False
    if check:
        for acct in ACCOUNTS:
            if not use_account(acct):
                print(f"Instagram login missing: @{acct}")
                continue
            try:
                print(f"Instagram login OK: @{whoami()['username']} ({acct})")
            except RuntimeError as e:
                print(f"Instagram login FAILED: @{acct}: {e}")
                failed = True
    for item in queue:
        if item.get("media_id") or item.get("platform", "instagram") != "instagram":
            continue
        acct = item.get("account", "oddarchive124")
        if not use_account(acct):
            print(f"{item['id']}: no token configured for @{acct}, skipped")
            continue
        try:
            me = whoami()
        except RuntimeError as e:
            print(f"{item['id']}: token check failed for @{acct}: {e}")
            failed = True
            continue
        due = dt.datetime.fromisoformat(item["post_at"]) <= now
        print(f"{item['id']} @{me['username']}: {'DUE' if due else 'waiting'} ({item['post_at']})")
        if not due or check:
            continue
        try:
            mid, link = post(me["user_id"], item)
        except RuntimeError as e:
            print("  FAILED:", e)
            failed = True
            continue
        item.update(posted_at=now.isoformat(timespec="seconds"), media_id=mid, permalink=link)
        print("  posted:", link)
        json.dump(queue, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
