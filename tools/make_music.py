"""Original ambient news-bed music. usage: python3 make_music.py out.wav seconds variant(0-2)"""
import sys, wave, numpy as np
out, dur, var = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 0
sr = 44100; t = np.arange(int(sr * dur)) / sr
progs = [
 [[220.0,277.18,329.63],[196.0,246.94,293.66],[174.61,220.0,261.63],[196.0,246.94,329.63]],
 [[261.63,329.63,392.0],[220.0,261.63,329.63],[174.61,220.0,261.63],[196.0,246.94,293.66]],
 [[293.66,349.23,440.0],[233.08,293.66,349.23],[261.63,329.63,392.0],[220.0,277.18,329.63]],
]
chords = progs[var % 3]; bpm = [90, 84, 96][var % 3]
seg = 8.0; outw = np.zeros_like(t); rng = np.random.default_rng(var)
for i in range(int(dur / seg) + 1):
    c = chords[i % 4]; s = int(i * seg * sr); e = min(len(t), int((i + 1) * seg * sr + sr))
    if s >= len(t): break
    tt = t[s:e] - i * seg
    env = np.minimum(1, tt / 2.0) * np.minimum(1, np.maximum(0, (seg + 1 - tt) / 2.0))
    for f in c:
        for det in (0.997, 1.003): outw[s:e] += 0.05 * env * np.sin(2 * np.pi * f * det * tt)
        outw[s:e] += 0.02 * env * np.sin(2 * np.pi * f / 2 * tt)
    # arpeggio sparkle
    step = 60 / bpm / 2
    for k in range(int(seg / step)):
        n0 = s + int(k * step * sr); n1 = min(e, n0 + int(0.5 * sr))
        if n0 >= n1: continue
        f = c[k % 3] * 2; tn = (np.arange(n1 - n0)) / sr
        outw[n0:n1] += 0.018 * np.exp(-tn * 6) * np.sin(2 * np.pi * f * tn)
beat = 60 / bpm; ph = (t % beat) / beat
bass_f = np.array([chords[int(x / seg) % 4][0] / 2 for x in t])
outw += 0.06 * np.exp(-ph * 6) * np.sin(2 * np.pi * bass_f * t)
ph2 = (t % (beat / 2)) / (beat / 2)
outw += 0.008 * np.exp(-ph2 * 40) * rng.standard_normal(len(t))
outw *= np.minimum(1, t / 3) * np.minimum(1, (dur - t) / 3)
outw = outw / np.max(np.abs(outw)) * 0.7
w = wave.open(out, 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((outw * 32767).astype(np.int16).tobytes()); w.close()
