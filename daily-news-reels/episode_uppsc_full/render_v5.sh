#!/bin/bash
S=/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad
for n in 1 2 4 3; do
  cd $S/ep$n; export BODY=1 SPEEDMAP=$S/ep$n/speedmap.json
  for w in 0 1 2 3; do python3 render.py video $w 4 > blog_$w.txt 2>&1 & done
  python3 audio.py stem.wav > blog_audio.txt 2>&1
  wait
  ffmpeg -y -v error -f concat -safe 0 -i bparts.txt -c copy body.mp4
  echo "ep$n body $(ffprobe -v error -show_entries format=duration -of csv=p=0 body.mp4) stem $(ffprobe -v error -show_entries format=duration -of csv=p=0 stem.wav) sync $(python3 $S/comp/synccheck.py voice_body.wav) | $(tail -qn1 blog_[0-3].txt | tr '\n' ' ')"
done
unset BODY SPEEDMAP
cd $S/comp && python3 hook.py video && python3 hook.py audio && ./master.sh 2>&1 | tail -6
echo V5DONE
