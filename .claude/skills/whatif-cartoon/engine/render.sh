#!/bin/bash
# bash render.sh film.mp4 [sound.wav] [how many at once, 3]
set -e; cd "$PWD"; E="$(cd "$(dirname "$0")" && pwd)"; O=${1:-film.mp4}; W=${2:-sound.wav}; N=${3:-3}; D="$PWD/.frames"; rm -rf "$D"; mkdir "$D"
T=$(python3 -c "import json;print(json.load(open('cues.json'))['frames'])"); echo "drawing $T pictures, $N at a time"
P=(); for ((i=0;i<N;i++)); do node "$E/draw.mjs" part "$D" $i $N & P+=($!); done
while kill -0 "${P[@]}" 2>/dev/null; do sleep 5; echo "$(ls "$D" | wc -l | tr -d ' ') of $T"; done
for p in "${P[@]}"; do wait $p; done
H=$(ls "$D" | wc -l | tr -d ' '); [ "$H" = "$T" ] || { echo "only $H of $T pictures, not joining"; exit 1; }
A=(); [ -f "$W" ] && A=(-i "$W" -c:a aac -b:a 256k -shortest)
ffmpeg -v error -y -framerate 24 -i "$D/%05d.jpg" "${A[@]}" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -movflags +faststart "$O"; rm -rf "$D"; echo "done: $O"
