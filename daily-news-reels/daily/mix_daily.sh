#!/bin/bash
# mix_daily.sh WORKDIR  -> WORKDIR/reel_noint.mp4 (video + voice + low music + light SFX), then WORKDIR/final.mp4 (no logo intro; hook first)
WD="$1"; B=/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$WD/voice_cut.mp4")
FO=$(python3 -c "print(max(0,$D-2.5))")
# sfx: time:file:vol
SFX="${SFX:-0.0:impact:0.55 1.6:ding:0.35 36.7:ding:0.30 53.4:ding:0.30 89.3:whoosh:0.45 110.3:ding:0.30 120.4:whoosh:0.45 161.9:ding:0.30}"
IN=(); FC=""; i=3; LBL=""
for s in $SFX; do IFS=: read t f v <<< "$s"; IN+=(-i "$B/$f.wav"); ms=$(python3 -c "print(int($t*1000))")
  FC+="[$i:a]volume=$v,adelay=${ms}|${ms},aformat=channel_layouts=stereo[s$i];"; LBL+="[s$i]"; i=$((i+1)); done
n=$((i-1))
ffmpeg -v error -y -i "$WD/video_noaudio.mp4" -i "$WD/voice_cut.mp4" -stream_loop -1 -i "$B/music.mp3" "${IN[@]}" -filter_complex \
"[1:a]aformat=channel_layouts=stereo,aresample=48000[v];[2:a]volume=0.07,atrim=0:$D,afade=t=out:st=$FO:d=2.5,aresample=48000,aformat=channel_layouts=stereo[m];${FC}[v][m]${LBL}amix=inputs=$((n)):normalize=0:duration=first[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest "$WD/reel_noint.mp4"
# 17 Dec rule: NO logo intro. Start with the 3-4 s hook. Encode for upload:
ffmpeg -v error -y -i "$WD/reel_noint.mp4" -c:v libx264 -preset medium -crf 24 -maxrate 2500k -bufsize 5000k -c:a aac -b:a 160k -movflags +faststart "$WD/final.mp4"
ffprobe -v error -show_entries format=duration:format=size -of csv=p=0 "$WD/final.mp4"
