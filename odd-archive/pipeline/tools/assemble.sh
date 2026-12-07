#!/bin/bash
# tools/assemble.sh out.mp4 part1.mp4 part2.mp4 ...  -> concatenated, loudness-normalised (-16 LUFS); prints chapter start times
set -e
out=$1; shift
: > _list.txt; t=0
for f in "$@"; do echo "file '$f'" >> _list.txt; echo "$f starts at $t s"; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); t=$(python3 -c "print(round($t+$d,2))"); done
ffmpeg -v error -y -f concat -safe 0 -i _list.txt -c copy _joined.mp4
ffmpeg -v error -y -i _joined.mp4 -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,alimiter=limit=0.84:level=0" -c:a aac -b:a 192k -movflags +faststart "$out"
rm -f _joined.mp4; echo "total $t s -> $out"
