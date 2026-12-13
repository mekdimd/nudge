"""Normalize a Playwright recording that mixes 1x frames (1280x713 in the top-left),
2x frames cut at 713 CSS rows and full 2x frames into clean 1280x800 frames.
Missing bottom rows come from the latest complete frame. A few frames arrive at a
narrower width with a grey strip on the right; those repeat the previous frame."""
import subprocess, sys, numpy as np
# Usage: python scripts/normalize_recording.py assets/browser/bank.webm assets/browser/bank-1x.mp4
src, dst = sys.argv[1], sys.argv[2]
W, H, CUT = 2560, 1600, 713
def frames():
    dec = subprocess.Popen(["ffmpeg","-v","error","-i",src,"-f","rawvideo","-pix_fmt","rgb24","-"], stdout=subprocess.PIPE)
    while True:
        buf = dec.stdout.read(W*H*3)
        if len(buf) < W*H*3: break
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    dec.wait()
def grey(a):
    a = a.astype(int); return abs(a.mean() - 128) < 4 and a.std() < 8
def classify(f):
    if grey(f[100:700:8, 1400:2560:8]):
        return f[:800, :1280], CUT
    half = f.reshape(800, 2, 1280, 2, 3).mean(axis=(1, 3)).astype(np.uint8)
    return half, (CUT if grey(f[1480:1600:4, 1300:2560:4]) else 800)
first = next(img for img, h in map(classify, frames()) if h == 800)
enc = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1280x800","-r","25","-i","-",
    "-c:v","libx264","-preset","slow","-crf","14","-pix_fmt","yuv420p","-an",dst], stdin=subprocess.PIPE)
last, prev, counts = first, first, {}
for f in frames():
    img, h = classify(f)
    out = last.copy(); out[:h] = img[:h]
    if grey(out[100:700:4, 1210:1280:2]):
        out, h = prev, "narrow"
    elif h == 800: last = out
    prev = out
    counts[h] = counts.get(h, 0) + 1
    enc.stdin.write(np.ascontiguousarray(out).tobytes())
enc.stdin.close(); enc.wait()
print(src, counts)
