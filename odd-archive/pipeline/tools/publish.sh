#!/bin/bash
# tools/publish.sh <week-tag> <file> [file ...]
# Force-pushes this week's finished files (in folder <week-tag>/) to the single orphan branch "media" of this
# public repo, replacing last week's, and prints raw download URLs. Metricool copies each file to its own storage
# the moment a post is created, so overwriting next week is safe. Files must be < 100 MB (run tools/fit100.sh first).
# (Deleting branches is not allowed from this session type; force-pushing one branch keeps the repo small.)
set -e
tag=$1; shift
root=$(cd "$(dirname "$0")/.." && pwd)
repo_url=$(git -C "$root" remote get-url origin)
repo=$(echo "$repo_url" | sed -E 's#.*github.com[:/]##; s#\.git$##')
work=$(mktemp -d)
git clone -q --depth 1 "$repo_url" "$work/m"
cd "$work/m"
git checkout -q --orphan media
git rm -rqf --cached . >/dev/null; git clean -fdxq
mkdir -p "$tag"; for f in "$@"; do cp "$f" "$tag/"; git add -f "$tag/$(basename "$f")"; done
git -c user.name="Creepy Studio Bot" -c user.email="bot@creepystudio.local" commit -qm "media $tag"
git push -q -f origin media
sleep 20
for f in "$@"; do
  u="https://raw.githubusercontent.com/$repo/media/$tag/$(basename "$f")"
  for i in 1 2 3 4 5 6; do code=$(curl -s -o /dev/null -w "%{http_code}" -r 0-99 "$u"); [ "$code" = "200" -o "$code" = "206" ] && break; sleep 15; done
  echo "$u  ($code)"
done
rm -rf "$work"
