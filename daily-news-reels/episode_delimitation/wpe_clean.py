"""dereverb (WPE) for a mono wav: python3 wpe_clean.py in.wav out.wav"""
import sys, numpy as np, soundfile as sf
from nara_wpe.wpe import wpe
from nara_wpe.utils import stft, istft
x, sr = sf.read(sys.argv[1], dtype="float32")
size, shift = 1024, 256
out = np.zeros_like(x)
blk = sr * 30                       # 30 s blocks, 1 s overlap crossfade
pos = 0
while pos < len(x):
    a = max(0, pos - sr); b = min(len(x), pos + blk)
    seg = x[a:b]
    Y = stft(seg[None], size=size, shift=shift).transpose(2, 0, 1)
    Z = wpe(Y, taps=10, delay=3, iterations=3, statistics_mode="full").transpose(1, 2, 0)
    z = istft(Z, size=size, shift=shift)[0][:len(seg)]
    z = 0.8 * z + 0.2 * seg          # keep a little room so it stays natural
    s0 = pos - a
    if pos == 0:
        out[a:b] = z
    else:
        fade = np.linspace(0, 1, s0)
        out[a:pos] = out[a:pos] * (1 - fade) + z[:s0] * fade
        out[pos:b] = z[s0:]
    pos = b
sf.write(sys.argv[2], out, sr)
