#!/bin/bash
# Usage: add_intro.sh reel.mp4 out.mp4  -> brand intro (last 3.8 s of the logo clip, NORMAL speed, alone) + reel, re-encoded under 25 MB
D="$(cd "$(dirname "$0")" && pwd)"
ffmpeg -y -v error -i "$D/brand/intro_end4s.mp4" -i "$1" -filter_complex \
 "[0:v]scale=1080:1920,setsar=1,fps=30[v0];[1:v]scale=1080:1920,setsar=1,fps=30[v1];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
 -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 26 -maxrate 1300k -bufsize 2600k -c:a aac -b:a 160k -movflags +faststart "$2"
