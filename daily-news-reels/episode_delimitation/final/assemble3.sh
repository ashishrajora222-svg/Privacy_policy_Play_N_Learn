set -e
S=/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad
OUT=${OUT:-Delimitation_UP_final_v3.mp4}
printf "file 'p3_0.mp4'\nfile 'p3_1.mp4'\nfile 'p3_2.mp4'\nfile 'p3_3.mp4'\n" > parts3.txt
ffmpeg -v error -y -f concat -safe 0 -i parts3.txt -c copy full3.mp4
read IF F0 F1 <<< $(python3 -c "import json;d=json.load(open('patch3.json'));print(d['IF'],d['F0'],d['F1'])")
IT=$(python3 -c "print($IF/30)")
ffmpeg -v error -y -i full3.mp4 -i patch3.mp4 -i $S/comp/intro16.mp4 -i mix3.wav -filter_complex "
[0:v]split=3[a][b][c];
[a]trim=start_frame=0:end_frame=$IF,setpts=PTS-STARTPTS[v1];
[b]trim=start_frame=$IF:end_frame=$F0,setpts=PTS-STARTPTS[v2];
[c]trim=start_frame=$F1,setpts=PTS-STARTPTS[v4];
[1:v]setpts=PTS-STARTPTS[v3];
[2:v]scale=1920:1080,fps=30,setsar=1,setpts=PTS-STARTPTS[vi];
[3:a]asplit=2[m1][m2];
[m1]atrim=0:$IT,asetpts=PTS-STARTPTS[a1];
[m2]atrim=$IT,asetpts=PTS-STARTPTS[a2];
[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-3dB,atrim=0:4.8,asetpts=PTS-STARTPTS[ai];
[v1][a1][vi][ai]concat=n=2:v=1:a=1[va][aa];
[v2][v3][v4]concat=n=3:v=1:a=0[vb];
[va][vb]concat=n=2:v=1:a=0[vout];
[aa][a2]concat=n=2:v=0:a=1[aout]" -map "[vout]" -map "[aout]" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart $OUT
ffprobe -v error -show_entries format=duration,size -of compact $OUT
