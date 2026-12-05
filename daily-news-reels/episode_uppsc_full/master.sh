#!/bin/bash
# Assemble the full UPPSC episode: intro (4.8s) + hook (~10.2s) + parts 1,2,4,3 (body) + end card (5s); one music bed for the whole film.
set -e
S=/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad; C=$S/comp
BR=/home/user/Privacy_policy_Play_N_Learn/daily-news-reels/brand
cd $C
ffmpeg -y -v error -i intro16.mp4 -an -c copy intro_v.mp4
printf "file 'intro_v.mp4'\nfile 'hook_v.mp4'\nfile '$S/ep1/body.mp4'\nfile '$S/ep2/body.mp4'\nfile '$S/ep4/body.mp4'\nfile '$S/ep3/body.mp4'\nfile 'end_v.mp4'\n" > vlist.txt
ffmpeg -y -v error -f concat -safe 0 -i vlist.txt -c copy full_v.mp4
VD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 full_v.mp4)
# speech track (mono 48k): silence under intro, hook mix, stems, silence under end card
ffmpeg -y -v error -f lavfi -i anullsrc=r=48000:cl=mono -t 4.8 sil_in.wav
ffmpeg -y -v error -f lavfi -i anullsrc=r=48000:cl=mono -t 5.0 sil_end.wav
printf "file 'sil_in.wav'\nfile 'hook_a.wav'\nfile '$S/ep1/stem.wav'\nfile '$S/ep2/stem.wav'\nfile '$S/ep4/stem.wav'\nfile '$S/ep3/stem.wav'\nfile 'sil_end.wav'\n" > alist.txt
ffmpeg -y -v error -f concat -safe 0 -i alist.txt -c:a pcm_s16le -ar 48000 -ac 1 speech.wav
AD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 speech.wav)
echo "video $VD  speech $AD"
# music bed from the hook onward, ducked under speech, up on the end card, fade out
ffmpeg -y -v error -i speech.wav -stream_loop -1 -i $BR/music.mp3 -i intro16.mp4 -filter_complex "\
[0:a]asplit=2[sp1][sp2];\
[1:a]aresample=48000,atrim=0:$VD,volume=0.10,afade=t=in:st=4.6:d=1.2,afade=t=out:st=$(python3 -c "print($VD-3)"):d=3,adelay=0:all=1[mu0];\
[mu0][sp2]sidechaincompress=threshold=0.02:ratio=9:attack=15:release=500[mud];\
[2:a]aresample=48000,pan=mono|c0=0.5*c0+0.5*c1,apad=whole_dur=$VD[intro];\
[sp1][mud][intro]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.9:level=disabled[o]" -map "[o]" -t $VD -ar 48000 -ac 1 mix.wav
# loudness to -16 LUFS (softer) (single gain, no extra compression)
I=$(ffmpeg -i mix.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-16.0-($I),2))"); echo "loudness $I -> gain $G dB"
ffmpeg -y -v error -i full_v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af "volume=${G}dB,alimiter=limit=0.95:level=disabled" -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart UPPSC_full_16x9_v5.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 UPPSC_full_16x9_v5.mp4
ffmpeg -i UPPSC_full_16x9_v5.mp4 -af ebur128 -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
