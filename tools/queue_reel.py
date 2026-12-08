#!/usr/bin/env python3
"""Queue a finished Reel/Short for its channel's Instagram AND YouTube (free, no third-party tools).

  python3 tools/queue_reel.py --channel oddarchive --id oa-05-slug \
      --video short.mp4 --cover thumbnail.jpg --post-at 2026-12-10T14:00:00+11:00 \
      --title "..." --description-file yt_description.txt \
      --caption-file ig_caption.txt --first-comment "..." --tags "history,weird history"

What it does (run from a clone of AI-Reels-Studio/ai-reels, on main):
 1. pushes the video + cover to the channel's media branch (media-oddarchive / media-creepystudio,
    folder reels/) and checks the raw URLs answer;
 2. adds two items to instagram/queue.json: one Instagram Reel (AI label on) and one YouTube Short
    (containsSyntheticMedia on), both due at --post-at;
 3. commits and pushes the queue to main. The "Post Reels and Shorts" workflow posts them when due.

Creepy Studios YouTube still goes through Metricool (PLAYBOOK) until Google approves the API audit,
so for --channel creepystudio the YouTube item is only added with --youtube.
Until that audit passes, API uploads to YouTube stay private.
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.request

REPO = "AI-Reels-Studio/ai-reels"
CHANNELS = {
    # channel: (Instagram account, media branch, YouTube category, YouTube by default)
    "oddarchive": ("oddarchive124", "media-oddarchive", "27", True),     # Education
    "creepystudio": ("creepystudio124", "media-creepystudio", "1", False),  # Film & Animation
}


def sh(*cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, check=True, text=True, capture_output=True).stdout.strip()


def push(cwd, branch, tries=4):
    for i in range(tries):
        try:
            sh("git", "push", "-q", "origin", f"HEAD:{branch}", cwd=cwd)
            return
        except subprocess.CalledProcessError as e:
            if i == tries - 1:
                raise RuntimeError(e.stderr)
            time.sleep(2 ** (i + 1))
            if branch == "main":  # the workflow also commits the queue: rebase onto it
                sh("git", "pull", "-q", "--rebase", "origin", "main", cwd=cwd)


def publish_queue(root, slug):
    """Push the queue commit to main; if direct pushes to main are refused, go through a merged PR."""
    try:
        push(root, "main", tries=2)
        return
    except RuntimeError:
        pass
    branch = f"queue-{slug}-{int(time.time())}"
    push(root, branch)
    pr = json.loads(sh("gh", "api", f"repos/{REPO}/pulls", "-f", f"title=Queue {slug}",
                       "-f", f"head={branch}", "-f", "base=main",
                       "-f", "body=Adds a Reel to the Instagram/YouTube queue (tools/queue_reel.py).", cwd=root))
    for _ in range(6):
        time.sleep(5)
        try:
            sh("gh", "api", "-X", "PUT", f"repos/{REPO}/pulls/{pr['number']}/merge",
               "-f", "merge_method=squash", cwd=root)
            print(f"queue merged via PR #{pr['number']}")
            sh("git", "checkout", "-q", "main", cwd=root)
            sh("git", "fetch", "-q", "origin", "main", cwd=root)
            sh("git", "reset", "-q", "--hard", "origin/main", cwd=root)
            return
        except subprocess.CalledProcessError:
            continue
    sys.exit(f"Could not merge PR #{pr['number']}: merge it by hand so the Reel gets posted.")


def upload_media(root, branch, files):
    """Add files to reels/ on the media branch (orphan branch, created if missing). Returns raw URLs."""
    origin = sh("git", "remote", "get-url", "origin", cwd=root)
    tmp = tempfile.mkdtemp()
    try:
        exists = sh("git", "ls-remote", "--heads", origin, branch, cwd=root)
        if exists:
            sh("git", "clone", "-q", "--depth", "1", "--branch", branch, origin, tmp)
        else:
            sh("git", "init", "-q", tmp)
            sh("git", "remote", "add", "origin", origin, cwd=tmp)
            sh("git", "checkout", "-q", "--orphan", branch, cwd=tmp)
        os.makedirs(os.path.join(tmp, "reels"), exist_ok=True)
        urls = []
        for src, name in files:
            if os.path.getsize(src) > 95 * 1024 * 1024:
                sys.exit(f"{src} is over 95 MB: GitHub refuses it. Shrink it first.")
            shutil.copy(src, os.path.join(tmp, "reels", name))
            sh("git", "add", f"reels/{name}", cwd=tmp)
            urls.append(f"https://raw.githubusercontent.com/{REPO}/{branch}/reels/{name}")
        if sh("git", "status", "--porcelain", cwd=tmp):
            sh("git", "-c", "user.name=Creepy Studio Bot", "-c", "user.email=bot@creepystudio.local",
               "commit", "-qm", "Add Reel media", cwd=tmp)
            push(tmp, branch)
        return urls
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def check_url(url):
    for _ in range(6):
        try:
            req = urllib.request.Request(url, method="HEAD")
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.status in (200, 206):
                    return True
        except Exception:
            pass
        time.sleep(10)
    return False


def read(text, path):
    if path:
        return open(path, encoding="utf-8").read().strip()
    return (text or "").strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--channel", required=True, choices=CHANNELS)
    ap.add_argument("--id", required=True, help="unique slug, e.g. oa-05-pig-war")
    ap.add_argument("--video", required=True)
    ap.add_argument("--cover", required=True, help="1080x1920 JPEG thumbnail")
    ap.add_argument("--post-at", required=True, help="ISO 8601 with offset, e.g. 2026-12-10T14:00:00+11:00")
    ap.add_argument("--title", required=True, help="YouTube title (<=100 chars)")
    ap.add_argument("--description"), ap.add_argument("--description-file")
    ap.add_argument("--caption"), ap.add_argument("--caption-file")
    ap.add_argument("--first-comment", default="")
    ap.add_argument("--tags", default="", help="comma-separated YouTube tags")
    ap.add_argument("--full-video", default="",
                    help="URL of the long video this Short leads to; becomes the first line of the YouTube description")
    ap.add_argument("--trial", choices=["auto", "manual"],
                    help="post the Instagram Reel as a Trial Reel (non-followers first); "
                         "auto = Instagram shares it with followers if it performs well")
    ap.add_argument("--youtube", action="store_true", help="also queue YouTube for creepystudio")
    ap.add_argument("--no-instagram", action="store_true")
    ap.add_argument("--no-youtube", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="print the queue items, change nothing")
    a = ap.parse_args()

    account, branch, category, yt_default = CHANNELS[a.channel]
    want_ig = not a.no_instagram
    want_yt = not a.no_youtube and (yt_default or a.youtube)
    description = read(a.description, a.description_file)
    caption = read(a.caption, a.caption_file) or description
    if a.full_video:
        description = f"\u25b6 Full story: {a.full_video}\n\n{description or ''}".rstrip()
    if len(a.title) > 100:
        sys.exit("YouTube title is over 100 characters")
    if caption.count("#") > 5:
        sys.exit("Instagram caption has more than 5 hashtags")
    if not re.search(r"\b(save|send|share)\b", caption, re.I):
        print("WARNING: the Instagram caption has no save/send line (see save-and-send.md, rule 2)", file=sys.stderr)

    root = sh("git", "rev-parse", "--show-toplevel")
    qpath = os.path.join(root, "instagram", "queue.json")
    sh("git", "pull", "-q", "--rebase", "origin", "main", cwd=root)
    queue = json.load(open(qpath, encoding="utf-8"))
    ids = {q["id"] for q in queue}
    ig_id, yt_id = a.id, f"{a.id}-yt"
    if (want_ig and ig_id in ids) or (want_yt and yt_id in ids):
        sys.exit(f"{a.id} is already in the queue")

    ext = os.path.splitext(a.cover)[1].lower() or ".jpg"
    files = [(a.video, f"{a.id}.mp4"), (a.cover, f"{a.id}-cover{ext}")]
    if a.dry_run:
        video_url = cover_url = "(dry run)"
    else:
        video_url, cover_url = upload_media(root, branch, files)
        for u in (video_url, cover_url):
            if not check_url(u):
                sys.exit(f"media URL not reachable yet: {u}")

    items = []
    if want_ig:
        items.append({"id": ig_id, "account": account, "post_at": a.post_at, "video_url": video_url,
                      "cover_url": cover_url, "caption": caption, "first_comment": a.first_comment})
        if a.trial:
            items[-1]["trial"] = {"auto": "SS_PERFORMANCE", "manual": "MANUAL"}[a.trial]
    if want_yt:
        items.append({"id": yt_id, "platform": "youtube", "channel": a.channel, "post_at": a.post_at,
                      "video_url": video_url, "title": a.title, "description": description,
                      "tags": [t.strip() for t in a.tags.split(",") if t.strip()],
                      "category_id": category, "thumbnail_url": cover_url,
                      "made_for_kids": False, "privacy": "public"})
    if not items:
        sys.exit("nothing to queue")
    if a.dry_run:
        print(json.dumps(items, ensure_ascii=False, indent=2))
        return

    queue.extend(items)
    with open(qpath, "w", encoding="utf-8") as f:
        json.dump(queue, f, ensure_ascii=False, indent=2)
    sh("git", "add", "instagram/queue.json", cwd=root)
    sh("git", "-c", "user.name=Creepy Studio Bot", "-c", "user.email=bot@creepystudio.local",
       "commit", "-qm", f"Queue {a.id} ({', '.join('Instagram' if 'account' in i else 'YouTube' for i in items)})",
       cwd=root)
    publish_queue(root, a.id)
    for i in items:
        where = f"Instagram @{account}" if "account" in i else f"YouTube {a.channel}"
        print(f"queued {i['id']} -> {where} at {a.post_at}")


if __name__ == "__main__":
    main()
