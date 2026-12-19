from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "work/libs"))
import numpy as np

x = np.fromfile("work/music.raw", dtype=np.float32)
a = np.pad(x, (0, (-len(x)) % 500 + 500)).reshape(-1, 500)
spec = np.abs(np.fft.rfft(a * np.hanning(500), axis=1))
env = np.mean(a * a, axis=1) ** 0.5
strength = np.maximum(0, np.diff(np.log(1 + spec[:, :90]), axis=0)).mean(1)
hit = np.minimum(1, strength / 0.16) ** 2
for i in range(1, len(hit)):
    hit[i] = max(hit[i - 1] * 0.67, hit[i])
np.save(
    "film/beat.npy",
    np.stack([hit, np.minimum(1, np.convolve(env, np.ones(7) / 7, "same")[:-1] / 0.23)], 1).astype(float),
)
for t in (49, 57, 97, 125, 147, 149, 164, 181, 189, 197, 212, 230, 251, 262, 269, 271, 288, 317, 337):
    m = strength[(t - 1) * 24 : (t + 2) * 24]
    print(t, round(t - 1 + (np.argmax(m) + 1) / 24, 2), m.max().round(3))
