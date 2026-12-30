#!/bin/sh
# uso: rend.sh cN N semilla
cd /home/claude/v0 && python3 ren.py $1 /home/claude/v0/v_$1.mp4 >/dev/null && python3 aud.py _$1.json a_$1.wav $3 >/dev/null && ffmpeg -v error -y -i v_$1.mp4 -i a_$1.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart clase-0-$2.tmp.mp4 && mv clase-0-$2.tmp.mp4 clase-0-$2.mp4 && echo "LISTO $1"
