#!/bin/bash
# tools/publish.sh <tag> <file> [file ...]
# Uploads finished files as assets of a GitHub release in this (public) repo and prints their public download URLs.
# Metricool fetches the videos from these URLs when it publishes.
set -e
tag=$1; shift
repo=$(git -C "$(dirname "$0")/.." remote get-url origin | sed -E 's#.*github.com[:/]##; s#\.git$##')
gh release view "$tag" --repo "$repo" >/dev/null 2>&1 || gh release create "$tag" --repo "$repo" --title "$tag" --notes "Automated horror video upload $tag"
gh release upload "$tag" "$@" --repo "$repo" --clobber
for f in "$@"; do
  name=$(basename "$f" | sed 's/ /./g')
  echo "https://github.com/$repo/releases/download/$tag/$name"
done
