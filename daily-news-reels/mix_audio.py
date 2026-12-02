"""Mix voice + ducked music + SFX for a reel.
Voice polish chain: de-clip, low cut, FFT denoise, -2.5 dB mud cut at 250 Hz, +2.5 dB presence at 3.2 kHz,
de-esser, compressor, loudness -16 LUFS. Run voice_qc.py on the raw voice first and report it.
Usage: python3 mix_audio.py voice_file voice_offset duration card_starts_csv out.m4a
[info_hold]: for image-led cards, seconds after each card start when the info card slides in.
voice_offset: seconds cut from the start of the voice file (reel t=0 is voice t=offset).
"""
import subprocess, sys, os
BR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "brand") + "/"
voice, off, dur, cards, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
cards = [float(x) for x in cards.split(",")]
if len(sys.argv) > 7 and sys.argv[7] == "collage":  # montage cuts, riser, bass drop at the collage slam, stopwatch ticks
    cut = float(os.environ.get('MONT_CUT', '0.36')); nimg = int(os.environ.get('NIMG', '5')); rep = int(os.environ.get('MONT_REP', '1'))
    mend = cut * nimg * rep
    sfx = [("whoosh", k * cut, 0.45) for k in range(nimg * rep)] + [("impact", k * cut, 0.55 if k else 0.9) for k in range(nimg * rep)]
    sfx += [("riser", max(0, mend - 1.3), 0.6), ("drop", mend, 1.0), ("impact", mend, 0.8), ("glitch", mend + 0.05, 0.4), ("ding", mend + 0.8, 0.5)]
    sfx += [("tick", mend + 1.2 + 0.5 * k, 0.3) for k in range(max(0, int((cards[0] - mend - 1.6) / 0.5)))]
else:
    sfx = [("whoosh", 0.0, 0.7), ("ding", 0.6, 0.5)]
for c in cards[:-1]:
    sfx += [("whoosh", max(0, c - 0.15), 0.55), ("ding", c + 0.3, 0.35)]
sfx += [("whoosh", cards[-1] - 0.1, 0.6), ("boom", cards[-1] + 0.1, 0.6)]  # outro
if len(sys.argv) > 6:  # image-led cards: soft whoosh + tick when the info card slides in
    hold = float(sys.argv[6])
    for c in cards[:-1]:
        sfx += [("whoosh", c + hold - 0.05, 0.3), ("tick", c + hold + 0.35, 0.5)]
PRE = os.environ.get('PREPOLISHED') == '1'
args = ["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-i", voice, "-stream_loop", "-1", "-i", BR + "music.mp3"]
IA = os.environ.get("INTRO_AUDIO")
if IA: sfx = [s_ for s_ in sfx if s_[1] > 2.4]  # brand intro carries its own sound in the first 2.5 s
for n, _, _ in sfx: args += ["-i", BR + n + ".wav"]
if IA: args += ["-i", IA]
fc = [
  # voice: clean low rumble, gentle compression, loudness
  ("[0:a]asetpts=PTS-STARTPTS," + ("" if PRE else "adeclip,highpass=f=80,afftdn=nf=-30,equalizer=f=250:t=q:w=1.2:g=-2.5,equalizer=f=3200:t=q:w=1:g=2.5,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=200,loudnorm=I=-16:TP=-1.5:LRA=9,") + f"aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dur}[v]"),
  f"[1:a]atrim=0:{dur},asetpts=PTS-STARTPTS,highpass=f=120,equalizer=f=3000:t=q:w=1.5:g=-5,volume={os.environ.get('MUSIC_VOL','0.6')},afade=t=in:d=0.3,afade=t=out:st={dur-1.5}:d=1.5[mus]",
  "[v]asplit=2[v1][vk]",
  "[mus][vk]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=300:makeup=1[md]",
]
labs = ["[v1]", "[md]"]
for i, (n, t, vol) in enumerate(sfx):
    ms = int(t * 1000)
    fc.append(f"[{i+2}:a]volume={vol},adelay={ms}|{ms}[s{i}]"); labs.append(f"[s{i}]")
if IA:
    fc.append(f"[{len(sfx)+2}:a]volume={os.environ.get('INTRO_VOL','0.35')},apad[ia]"); labs.append("[ia]")
fc.append("".join(labs) + f"amix=inputs={len(labs)}:normalize=0:duration=first,volume=1.0,alimiter=limit=0.89:attack=5:release=80:level=disabled[a]")
args += ["-filter_complex", ";".join(fc), "-map", "[a]", "-t", str(dur), "-c:a", "aac", "-b:a", "192k", out]
subprocess.run(args, check=True); print("audio", out)
