#!/usr/bin/env python3
"""Originality gate: run before every upload (both channels). Exit 1 = do not post, fix and re-run.

usage: originality_check.py <channel: cs|oa> <video_folder> "<title>"
Needs in <video_folder>: s_lines.json (or *_lines.json), upload-pack.md or episode.md, proof/ (tools/proof.sh).
Reads the title log (creepy-studios/title-log.md or odd-archive/title-log.md) and past scripts in sibling folders.
On PASS it appends the title + shape to the title log.

Why: YouTube reviews the whole channel and removes pay for "generic or repetitive" (template look, same title
formula, recycled storyline) and "unsatisfying or off-putting" (bait titles, shock for views) content.
See creepy-studios/originality-rules.md.
"""
import sys, os, re, json, glob, datetime

ROOT = "/mnt/project-files"
LOG = {"cs": f"{ROOT}/creepy-studios/title-log.md", "oa": f"{ROOT}/odd-archive/title-log.md"}
PAST = {"cs": [f"{ROOT}/creepy-studios/shorts/*", f"{ROOT}/creepy-studios/long/*"], "oa": [f"{ROOT}/odd-archive/episodes/*"]}
BAIT = ["shocking", "insane", "you won't believe", "won't believe", "gone wrong", "must watch", "omg", "creepiest ever",
        "scariest ever", "100% real", "real footage", "not clickbait", "terrifying", "disturbing", "graphic", "true story"]

def shape(t):
    t0 = re.sub(r"[^\w\s'?:]", "", t).strip()
    low = t0.lower()
    if re.search(r"\bpart \d+\b", low): return "series"   # a "Your Call" series part (series-your-call.md)
    if t0.endswith("?"): return "question"
    if re.match(r"^(never|don'?t|if you|if your|always|do not)\b", low): return "rule"
    if re.match(r"^\d", low): return "number"
    if re.match(r"^the \w+( \w+)? kept\b", low) or re.search(r"\bkept \w+ing\b", low): return "kept-doing"
    if re.match(r"^(she|he|it|they)\b", low): return "pronoun-action"
    if re.match(r"^(i|i'?m|my|we)\b", low): return "first-person"
    if '"' in t or ":" in t or "said" in low: return "quote"
    if re.match(r"^(the|a|an) ", low): return "noun-phrase"
    return "other"

def lines_text(folder):
    out = []
    for f in glob.glob(os.path.join(folder, "**", "*lines.json"), recursive=True):
        try: out += [l[0] for l in json.load(open(f))]
        except Exception: pass
    return " ".join(out)

def grams(s, n=4):
    w = re.findall(r"[a-z']+", s.lower()); return {" ".join(w[i:i+n]) for i in range(len(w)-n+1)}

def main():
    ch, folder, title = sys.argv[1], os.path.realpath(sys.argv[2]), sys.argv[3]
    fails, warns = [], []
    low = title.lower()
    for b in BAIT:
        if b in low: fails.append(f"bait word in title: '{b}'")
    if sum(c.isupper() for c in title) > 0.5 * max(1, sum(c.isalpha() for c in title)): fails.append("title mostly CAPS")
    sh = shape(title)
    log = LOG[ch]; rows = []
    if os.path.exists(log):
        rows = [l.split("|") for l in open(log) if l.startswith("|") and not l.startswith("|---") and "Title" not in l]
    recent = [r[3].strip() for r in rows[-3:] if len(r) > 3]
    # Parts of one series may follow each other once (P1, P2), but never 3 in a row.
    if recent and recent[-1] == sh and sh != "series": fails.append(f"same title shape as the last upload ({sh}); pick another shape")
    if recent.count(sh) >= 2: fails.append(f"title shape '{sh}' used {recent.count(sh)}x in the last 3")
    for r in rows:
        if len(r) > 2 and r[2].strip().lower() == title.lower(): fails.append("title already used")
    mine = lines_text(folder)
    if not mine: fails.append("no *lines.json script found")
    else:
        g = grams(mine); first = " ".join(mine.split()[:3]).lower()
        for pat in PAST[ch]:
            for other in glob.glob(pat):
                if os.path.realpath(other) == folder: continue
                o = lines_text(other)
                if not o: continue
                og = grams(o); ov = len(g & og) / max(1, len(g))
                if ov > 0.12: fails.append(f"script shares {ov:.0%} of 4-word phrases with {os.path.basename(other)}")
                elif ov > 0.06: warns.append(f"{ov:.0%} phrase overlap with {os.path.basename(other)}")
                if " ".join(o.split()[:3]).lower() == first: fails.append(f"same opening words as {os.path.basename(other)}")
    pack = (glob.glob(os.path.join(folder, "upload-pack.md")) + glob.glob(os.path.join(folder, "episode.md")))
    if not pack: fails.append("no upload-pack.md / episode.md")
    else:
        p = open(pack[0]).read().lower()
        if not re.search(r"(altered|synthetic)[^\n]*yes", p): fails.append("upload pack must say altered/synthetic content = Yes")
        if ch == "oa" and "source" not in p: fails.append("Odd Archive pack must list sources")
    if not os.path.isdir(os.path.join(folder, "proof")): fails.append("no proof/ folder (run tools/proof.sh)")
    for w in warns: print("WARN ", w)
    for f in fails: print("FAIL ", f)
    if fails: print("BLOCKED: fix the above before posting."); sys.exit(1)
    new = not os.path.exists(log)
    with open(log, "a") as fh:
        if new: fh.write("# Title log (originality_check.py appends here)\n\n| Date | Title | Shape |\n|---|---|---|\n")
        fh.write(f"| {datetime.date.today()} | {title} | {sh} |\n")
    print(f"PASS  shape={sh}")

if __name__ == "__main__":
    main()
