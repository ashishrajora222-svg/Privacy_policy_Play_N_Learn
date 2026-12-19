set -e
R=/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/raw_delim
F=/tmp/claude-0/-home-user-Privacy-policy-Play-N-Learn/89a2b175-7f72-5ea2-8b12-3d3b62c12b21/scratchpad/final
cd $R
while pgrep -f "render.py pieces_v4" >/dev/null; do sleep 20; done
OUT=rough_edit_v4.mp4 python3 render.py pieces_v4.json 2>&1 | tail -2
PIECES=pieces_v4.json STOUT=sent_times_v4.json python3 sent_timeline.py | grep -E "back|main_end"
cd $F
for w in 0 1 2 3; do python3 final3.py video $w 4 > log3_$w.txt 2>&1 & done
nice python3 patch3.py; nice python3 mix3.py
wait
for p in p3_*.mp4; do ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $p; done
bash assemble3.sh 2>&1 | tail -2
