#!/bin/bash
# tools/proof.sh <work_dir> <video_folder>
# Saves proof that a person-directed process made this video, for a YouTube human review / appeal:
# every script version, the shot code, the build log, preview frames, a contact sheet of the final video
# and a manifest with timestamps + hashes. Run it after the final render, before originality_check.py.
# During the build, save drafts with:  cp s_lines.json "s_lines.v$(date +%H%M).json"   and log commands with
#   ... 2>&1 | tee -a build.log
set -e
work=$(cd "$1" && pwd); dest="$2/proof"; mkdir -p "$dest/scripts" "$dest/previews"
cp "$work"/*lines*.json "$work"/say.json "$dest/scripts/" 2>/dev/null || true
cp "$work"/*.py "$dest/scripts/" 2>/dev/null || true
cp "$work"/prev_*.jpg "$dest/previews/" 2>/dev/null || true
cp "$work"/build.log "$dest/" 2>/dev/null || true
vid=$(ls "$2"/*.mp4 2>/dev/null | head -1)
if [ -n "$vid" ]; then
  ffmpeg -loglevel error -y -i "$vid" -vf "fps=1/3,scale=270:-1,tile=6x3" -frames:v 1 "$dest/contact-sheet.jpg" || true
fi
{ echo "# Proof of work: $(basename "$2")"; echo "made: $(date -u +%FT%TZ)"; echo "engine: own code (pipeline/engine), own story, own animation";
  echo; echo "## files (sha256)"; (cd "$work" && sha256sum *lines*.json *.py 2>/dev/null) ; } > "$dest/manifest.md"
echo "proof saved to $dest"
