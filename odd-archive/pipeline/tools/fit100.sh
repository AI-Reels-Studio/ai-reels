#!/bin/bash
# tools/fit100.sh in.mp4 out.mp4 -> re-encodes (one pass, bitrate-capped) to <= ~92 MB (GitHub file limit is 100 MB) if needed
set -e
in=$1; out=$2
size=$(stat -c %s "$in")
if [ "$size" -lt 96000000 ]; then cp "$in" "$out"; echo "already small: $size"; exit 0; fi
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
vb=$(python3 -c "print(int((92*8*1000*1000/$dur - 160000)/1000))")
echo "duration $dur s -> video ${vb}k"
ffmpeg -v error -y -i "$in" -c:v libx264 -preset veryfast -crf 23 -maxrate ${vb}k -bufsize $((vb*2))k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$out.tmp.mp4" && mv "$out.tmp.mp4" "$out"
ls -la "$out"
