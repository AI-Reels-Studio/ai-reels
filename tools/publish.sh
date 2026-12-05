#!/bin/bash
# tools/publish.sh <week-tag> <file> [file ...]
# Pushes this week's finished files to an orphan branch "media-<week-tag>" of this public repo and prints
# raw download URLs (Metricool copies the files from these URLs when you schedule). Files must be < 100 MB
# (run tools/fit100.sh on the long video first). Also deletes media branches older than 21 days.
set -e
tag=$1; shift
root=$(cd "$(dirname "$0")/.." && pwd)
repo_url=$(git -C "$root" remote get-url origin)
repo=$(echo "$repo_url" | sed -E 's#.*github.com[:/]##; s#\.git$##')
work=$(mktemp -d)
git clone -q --depth 1 "$repo_url" "$work/m"
cd "$work/m"
git checkout -q --orphan "media-$tag"
git rm -rqf --cached . >/dev/null; git clean -fdxq
for f in "$@"; do cp "$f" .; git add -f "$(basename "$f")"; done
git -c user.name="Creepy Studio Bot" -c user.email="bot@creepystudio.local" commit -qm "media $tag"
git push -q -f origin "media-$tag"
# prune media branches older than 21 days (tag format YYYY-MM-DD-...)
cutoff=$(date -d "-21 days" +%Y-%m-%d)
for b in $(git ls-remote --heads origin 'media-*' | sed 's#.*refs/heads/##'); do
  d=$(echo "$b" | sed -E 's/^media-([0-9]{4}-[0-9]{2}-[0-9]{2}).*/\1/')
  if [[ "$d" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ && "$d" < "$cutoff" ]]; then git push -q origin --delete "$b" || true; fi
done
sleep 20
for f in "$@"; do
  u="https://raw.githubusercontent.com/$repo/media-$tag/$(basename "$f")"
  for i in 1 2 3 4 5 6; do code=$(curl -s -o /dev/null -w "%{http_code}" -r 0-99 "$u"); [ "$code" = "200" -o "$code" = "206" ] && break; sleep 15; done
  echo "$u  ($code)"
done
rm -rf "$work"
