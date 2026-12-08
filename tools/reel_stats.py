#!/usr/bin/env python3
"""Instagram Reel scoreboard for both accounts: sort by SAVES and SENDS, not likes.

  python3 tools/reel_stats.py stats/instagram.md          # write the report (run by .github/workflows/reel-stats.yml)

Why (2026-12-08): a like says "nice", a save says "I can't lose this", a send says "you have to see this".
Instagram counts sends per reach as its strongest signal for reaching new people, so the weekly review
ranks Reels by (saves + sends) per 1,000 views and by follows per Reel, and copies the winners' format.

Uses the same secrets as tools/ig_post.py (IG_TOKEN / IG_USER_ID, IG_TOKEN_CREEPY / IG_USER_ID_CREEPY).
Metrics a token is not allowed to read are left blank (the report says which), so it never fails a run.
"""
import datetime as dt, json, os, sys, urllib.error, urllib.parse, urllib.request

ACCOUNTS = [("Odd Archive", "oddarchive124", "IG_TOKEN", "IG_USER_ID"),
            ("Creepy Studios", "creepystudio124", "IG_TOKEN_CREEPY", "IG_USER_ID_CREEPY")]
ERRORS = {}
WANT = ["views", "reach", "saved", "shares", "likes", "comments", "follows", "profile_visits", "ig_reels_avg_watch_time"]


def api(tok): return "https://graph.instagram.com/v23.0" if tok.startswith("IG") else "https://graph.facebook.com/v23.0"


def get(tok, path, **p):
    p["access_token"] = tok
    try:
        with urllib.request.urlopen(f"{api(tok)}/{path}?{urllib.parse.urlencode(p)}", timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code}: {e.read().decode()[:300]}")


def insights(tok, mid, missing):
    """Ask for all metrics at once; if Instagram refuses, ask one by one and note the ones it won't give."""
    def parse(js): return {d["name"]: (d.get("values") or [{}])[0].get("value", d.get("total_value", {}).get("value")) for d in js.get("data", [])}
    try:
        return parse(get(tok, f"{mid}/insights", metric=",".join(m for m in WANT if m not in missing)))
    except RuntimeError:
        out = {}
        for m in WANT:
            if m in missing: continue
            try: out.update(parse(get(tok, f"{mid}/insights", metric=m)))
            except RuntimeError as e:
                missing.add(m); ERRORS.setdefault(str(e)[:200], m)
        return out


def per_k(n, views): return round(1000 * n / views, 1) if views else None


def account_report(label, user, tok, uid):
    lines = [f"## {label} (@{user})", ""]
    if not tok:
        return lines + ["Token not set, skipped.", ""]
    try:
        if not uid and tok.startswith("IG"): uid = get(tok, "me", fields="user_id")["user_id"]
        prof = get(tok, uid, fields="followers_count,media_count")
        media = get(tok, f"{uid}/media", fields="id,caption,permalink,timestamp,media_product_type,like_count,comments_count", limit=50).get("data", [])
    except RuntimeError as e:
        return lines + [f"Could not read the account: {e}", ""]
    lines += [f"Followers: **{prof.get('followers_count', '?')}** · posts: {prof.get('media_count', '?')}", ""]
    kind = "Instagram-login token (IG...)" if tok.startswith("IG") else "Facebook/system-user token (EA...)"
    try:
        if tok.startswith("IG"): perms = "not listed for this token type"
        else: perms = ", ".join(sorted(p["permission"] for p in get(tok, "me/permissions").get("data", []) if p.get("status") == "granted")) or "none"
    except RuntimeError as e:
        perms = f"could not list ({str(e)[:120]})"
    lines += [f"Token: {kind}; granted: {perms}", ""]
    missing, rows = set(), []
    for m in media:
        s = insights(tok, m["id"], missing)
        v = s.get("views") or s.get("reach")
        sv, sh = s.get("saved"), s.get("shares")
        rows.append(dict(date=m["timestamp"][:10], title=(m.get("caption") or "").split("\n")[0][:60].replace("|", "/"),
                         link=m.get("permalink", ""), views=v, saves=sv, sends=sh, likes=s.get("likes", m.get("like_count", 0)),
                         comments=s.get("comments", m.get("comments_count", 0)), follows=s.get("follows"),
                         score=per_k(sv + sh, v) if None not in (sv, sh, v) else None, watch=s.get("ig_reels_avg_watch_time")))
    rows.sort(key=lambda r: (r["score"] is not None, r["score"] or 0, r["views"] or 0), reverse=True)
    lines += ["Sorted by (saves + sends) per 1,000 views. Reels under 48 h old are too early to judge.", "",
              "| Posted | Reel | Views | Saves | Sends | Likes | Comments | Follows | Saves+sends /1k | Avg watch s |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        w = round(r["watch"] / 1000, 1) if isinstance(r["watch"], (int, float)) else ""
        b = lambda x: "" if x is None else x
        lines.append(f"| {r['date']} | [{r['title'] or 'Reel'}]({r['link']}) | {b(r['views'])} | {b(r['saves'])} | {b(r['sends'])} | {r['likes']} | "
                     f"{r['comments']} | {'' if r['follows'] is None else r['follows']} | {'' if r['score'] is None else r['score']} | {w} |")
    if missing:
        lines += ["", f"Instagram would not give: {', '.join(sorted(missing))} (token permission or metric not offered for Reels)."]
        lines += [f"Instagram said: `{e}`" for e in list(ERRORS)[:2]]
    return lines + [""]


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "stats/instagram.md"
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=11))).strftime("%Y-%m-%d %H:%M Sydney")
    lines = [f"# Instagram scoreboard ({now})", "",
             "Judge Reels by saves and sends (shares) per 1,000 views and by follows, not by likes.", ""]
    for label, user, tv, iv in ACCOUNTS:
        lines += account_report(label, user, os.environ.get(tv, "").strip(), os.environ.get(iv, "").strip())
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    open(out, "w").write("\n".join(lines) + "\n")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
