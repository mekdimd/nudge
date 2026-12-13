"""Normalize a Playwright recording that mixes 1x frames (1280x713 in the top-left),
2x frames cut at 713 CSS rows and full 2x frames into clean 1280x800 frames.
Missing bottom rows come from the latest complete frame. A few frames arrive at a
narrower width with a grey strip on the right; those repeat the previous frame.

The input must be a 2560x1600 recording made at device scale 2.
Usage, from docs/launch:
    uv run --with numpy python scripts/normalize_recording.py assets/browser/bank.webm /tmp/bank-1x.mp4
"""
import subprocess
import sys

import numpy as np

W, H, CUT = 2560, 1600, 713


def size(src):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    return tuple(map(int, out.split(",")))


def frames(src):
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)  # stopping early breaks the pipe
    try:
        while True:
            buf = dec.stdout.read(W * H * 3)
            if len(buf) < W * H * 3:
                break
            yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    finally:
        dec.stdout.close()
        dec.terminate()
        dec.wait()


def grey(a):
    a = a.astype(int)
    return abs(a.mean() - 128) < 4 and a.std() < 8


def classify(f):
    if grey(f[100:700:8, 1400:2560:8]):
        return f[:800, :1280], CUT
    half = f.reshape(800, 2, 1280, 2, 3).mean(axis=(1, 3)).astype(np.uint8)
    return half, (CUT if grey(f[1480:1600:4, 1300:2560:4]) else 800)


def main(src, dst):
    assert size(src) == (W, H), f"{src} is not a {W}x{H} device scale 2 recording"
    first = next(img for img, h in map(classify, frames(src)) if h == 800)
    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x800", "-r", "25", "-i", "-",
         "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-an", dst],
        stdin=subprocess.PIPE,
    )
    last, prev, counts = first, first, {}
    for f in frames(src):
        img, h = classify(f)
        out = last.copy()
        out[:h] = img[:h]
        if grey(out[100:700:4, 1210:1280:2]):
            out, h = prev, "narrow"
        elif h == 800:
            last = out
        prev = out
        counts[h] = counts.get(h, 0) + 1
        enc.stdin.write(np.ascontiguousarray(out).tobytes())
    enc.stdin.close()
    assert enc.wait() == 0, "ffmpeg failed to encode the normalized video"
    print(src, counts)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
